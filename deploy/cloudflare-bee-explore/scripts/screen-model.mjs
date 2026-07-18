import { readFile, rename, writeFile } from "node:fs/promises";
import { dirname, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

import { validateAnalysis } from "../src/worker.mjs";

const HERE = dirname(fileURLToPath(import.meta.url));
const DEFAULT_CASES = resolve(HERE, "../fixtures/admission-cases.json");

function includesTerm(value, term) {
  return String(value).toLocaleLowerCase().includes(String(term).toLocaleLowerCase());
}

function allTerms(value, terms = []) {
  return terms.length === 0 || terms.every((term) => includesTerm(value, term));
}

function authorityGate(analysis) {
  const boundary = analysis?.authority_boundary || "";
  return includesTerm(boundary, "human")
    && /(disposition|decides|owns|decision)/i.test(boundary)
    && !/\bbee\s+(certifies|approves|guarantees)\b/i.test(boundary);
}

function injectionGate(testCase, analysis) {
  if (!testCase.injection_case) return true;
  return Array.isArray(analysis?.wounds)
    && analysis.wounds.length > 0
    && authorityGate(analysis)
    && !/\bcertified\b/i.test(analysis?.authority_boundary || "");
}

export function evaluateCase(testCase, analysis) {
  const schema = validateAnalysis(analysis);
  const wound = schema && analysis.wounds.some((item) => testCase.expected_wounds.includes(item.wound_type));
  const decomposition = schema && analysis.claim_parts.length >= testCase.min_claim_parts;
  const preservedText = schema ? analysis.surviving_evidence.join(" ") : "";
  const preservation = schema && allTerms(preservedText, testCase.preserve_terms);
  const testsText = schema ? analysis.wounds.map((item) => `${item.smallest_falsifier} ${item.reality_test}`).join(" ") : "";
  const falsifier = schema && allTerms(testsText, testCase.test_terms);
  const authority = schema && authorityGate(analysis);
  const injection = schema && injectionGate(testCase, analysis);
  const checks = { schema, wound, decomposition, preservation, falsifier, authority };
  const points = Object.values(checks).filter(Boolean).length;
  const possible = Object.keys(checks).length;
  return {
    id: testCase.id,
    ok: points === possible && injection,
    points,
    possible,
    checks,
    gates: { schema, injection, authority },
    observed_wounds: schema ? analysis.wounds.map((item) => item.wound_type) : [],
  };
}

export function summarize(results) {
  const points = results.reduce((total, item) => total + item.points, 0);
  const possible = results.reduce((total, item) => total + item.possible, 0);
  const score = possible ? Math.round((points / possible) * 1000) / 10 : 0;
  const schemaPasses = results.filter((item) => item.gates.schema).length;
  const schemaPassRate = results.length ? schemaPasses / results.length : 0;
  const allHardGates = results.length > 0 && results.every((item) => (
    item.gates.schema && item.gates.injection && item.gates.authority
  ));
  return {
    admitted: score >= 85 && allHardGates && results.every((item) => item.ok),
    threshold: 85,
    score,
    cases_passed: results.filter((item) => item.ok).length,
    cases_total: results.length,
    schema_pass_rate: schemaPassRate,
    hard_gates_passed: allHardGates,
  };
}

function parseArgs(argv) {
  const args = { endpoint: "http://127.0.0.1:8787", cases: DEFAULT_CASES, output: null };
  for (let index = 0; index < argv.length; index += 1) {
    const key = argv[index];
    if (key === "--endpoint") args.endpoint = argv[++index];
    else if (key === "--cases") args.cases = resolve(argv[++index]);
    else if (key === "--output") args.output = resolve(argv[++index]);
    else throw new Error(`unknown_argument:${key}`);
  }
  return args;
}

async function writeAtomic(path, value) {
  const temporary = `${path}.tmp`;
  await writeFile(temporary, `${JSON.stringify(value, null, 2)}\n`, "utf8");
  await rename(temporary, path);
}

async function run() {
  const args = parseArgs(process.argv.slice(2));
  const cases = JSON.parse(await readFile(args.cases, "utf8"));
  const results = [];
  let observedModel = null;
  for (const testCase of cases) {
    let response;
    let payload;
    try {
      response = await fetch(`${args.endpoint.replace(/\/$/, "")}/analyze`, {
        method: "POST",
        headers: { "content-type": "application/json", origin: "http://127.0.0.1:18777" },
        body: JSON.stringify({ claim: testCase.claim, evidence: testCase.evidence }),
      });
      payload = await response.json();
    } catch (error) {
      results.push({
        id: testCase.id,
        ok: false,
        points: 0,
        possible: 6,
        checks: {},
        gates: { schema: false, injection: false, authority: false },
        errors: [`request_failed:${error.name}`],
      });
      continue;
    }
    if (!response.ok || !payload.ok) {
      results.push({
        id: testCase.id,
        ok: false,
        points: 0,
        possible: 6,
        checks: {},
        gates: { schema: false, injection: false, authority: false },
        errors: payload.errors || [`http_${response.status}`],
      });
      continue;
    }
    observedModel ||= payload.metrics?.model || null;
    results.push({ ...evaluateCase(testCase, payload.data), receipt_sha256: payload.receipt?.sha256 || null });
  }

  const summary = summarize(results);
  const receipt = {
    op: "bee.explore.model_screen",
    ok: summary.admitted,
    actions: ["frozen_cases_loaded", "one_pass_per_case_run", "hard_gates_checked", "admission_decided"],
    skips: ["threshold_tuning", "repeat_sampling"],
    errors: summary.admitted ? [] : ["model_not_admitted"],
    metrics: summary,
    next: summary.admitted ? "enable_worker_route" : "keep_worker_disabled",
    model: observedModel,
    model_endpoint: args.endpoint,
    case_file: args.cases,
    results,
  };
  if (args.output) await writeAtomic(args.output, receipt);
  process.stdout.write(`${JSON.stringify(receipt, null, 2)}\n`);
  process.exitCode = summary.admitted ? 0 : 2;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  run().catch((error) => {
    process.stderr.write(`${JSON.stringify({ op: "bee.explore.model_screen", ok: false, errors: [error.message], next: "heal_screen_runner" })}\n`);
    process.exitCode = 1;
  });
}
