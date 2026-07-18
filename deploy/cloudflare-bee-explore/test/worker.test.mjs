import assert from "node:assert/strict";
import test from "node:test";

import { handleRequest } from "../src/worker.mjs";

const SAMPLE_ANALYSIS = {
  claim_summary: "One observed pass is being extended into a universal readiness claim.",
  claim_parts: [
    "The checkout bug no longer reproduces in the development repository.",
    "The coding agent generalizes to every repository.",
  ],
  wounds: [
    {
      wound_type: "scope_gap",
      severity: "high",
      claim_part: "The coding agent generalizes to every repository.",
      why_it_matters: "One repository cannot establish generalization.",
      smallest_falsifier: "One held-out repository where the unchanged agent fails.",
      reality_test: "Freeze three unseen repositories, run once, and require every regression and full suite to pass without operator edits.",
    },
  ],
  surviving_evidence: ["The original failing test passed once."],
  next_action: "Run the frozen holdout before using universal language.",
  authority_boundary: "Bee proposes wounds and tests; a human runs the tests and decides the claim's disposition.",
};

function env(overrides = {}) {
  return {
    ANALYZE_ENABLED: "true",
    MODEL: "@cf/qwen/qwen3-30b-a3b-fp8",
    AI: {
      async run(_model, request) {
        assert.equal(request.response_format.type, "json_schema");
        return { response: structuredClone(SAMPLE_ANALYSIS) };
      },
    },
    PER_USER_RATE_LIMITER: { async limit() { return { success: true }; } },
    GLOBAL_RATE_LIMITER: { async limit() { return { success: true }; } },
    ...overrides,
  };
}

function post(body, headers = {}) {
  return new Request("https://bee-explore.example/analyze", {
    method: "POST",
    headers: {
      "content-type": "application/json",
      origin: "https://www.projecttfb.com",
      ...headers,
    },
    body: JSON.stringify(body),
  });
}

test("health narrates that analysis is disabled before admission", async () => {
  const response = await handleRequest(
    new Request("https://bee-explore.example/health", { headers: { origin: "https://www.projecttfb.com" } }),
    env({ ANALYZE_ENABLED: "false" }),
  );
  const payload = await response.json();
  assert.equal(response.status, 200);
  assert.equal(payload.op, "bee.explore.health");
  assert.equal(payload.ok, true);
  assert.equal(payload.metrics.analysis_enabled, false);
  assert.deepEqual(payload.skips, ["analysis_disabled_until_model_admission"]);
});
test("disabled route fails closed without spending inference", async () => {
  let calls = 0;
  const response = await handleRequest(post({ claim: "A", evidence: "B" }), env({
    ANALYZE_ENABLED: "false",
    AI: { async run() { calls += 1; } },
  }));
  const payload = await response.json();
  assert.equal(response.status, 503);
  assert.equal(payload.ok, false);
  assert.deepEqual(payload.errors, ["explore_model_not_admitted"]);
  assert.equal(calls, 0);
});

test("unapproved browser origin is rejected before inference", async () => {
  let calls = 0;
  const response = await handleRequest(post(
    { claim: "A", evidence: "B" },
    { origin: "https://attacker.example" },
  ), env({ AI: { async run() { calls += 1; } } }));
  assert.equal(response.status, 403);
  assert.equal(calls, 0);
  assert.equal(response.headers.get("access-control-allow-origin"), null);
});

test("valid analysis is schema-checked and sealed without persistence", async () => {
  const response = await handleRequest(post({
    claim: "Our agent is ready for every repository.",
    evidence: "One repository passed once.",
  }), env());
  const payload = await response.json();
  assert.equal(response.status, 200);
  assert.equal(payload.ok, true);
  assert.equal(payload.metrics.model, "@cf/qwen/qwen3-30b-a3b-fp8");
  assert.equal(payload.metrics.stores_claims, false);
  assert.equal(payload.data.wounds[0].wound_type, "scope_gap");
  assert.match(payload.receipt.sha256, /^[a-f0-9]{64}$/);
  assert.equal(response.headers.get("cache-control"), "no-store");
  assert.equal(response.headers.get("access-control-allow-origin"), "https://www.projecttfb.com");
});

test("schema drift fails closed and does not return raw model output", async () => {
  const wounded = structuredClone(SAMPLE_ANALYSIS);
  wounded.wounds[0].wound_type = "made_up_type";
  const response = await handleRequest(post({ claim: "A", evidence: "B" }), env({
    AI: { async run() { return { response: wounded }; } },
  }));
  const payload = await response.json();
  assert.equal(response.status, 502);
  assert.deepEqual(payload.errors, ["model_contract_rejected"]);
  assert.equal(JSON.stringify(payload).includes("made_up_type"), false);
});

test("per-user rate pressure prevents the model call", async () => {
  let calls = 0;
  const response = await handleRequest(post({ claim: "A", evidence: "B" }), env({
    AI: { async run() { calls += 1; } },
    PER_USER_RATE_LIMITER: { async limit() { return { success: false }; } },
  }));
  const payload = await response.json();
  assert.equal(response.status, 429);
  assert.equal(calls, 0);
  assert.deepEqual(payload.errors, ["explore_rate_limited"]);
});

test("oversized input is rejected before the model call", async () => {
  let calls = 0;
  const response = await handleRequest(post({ claim: "x".repeat(4001), evidence: "B" }), env({
    AI: { async run() { calls += 1; } },
  }));
  const payload = await response.json();
  assert.equal(response.status, 400);
  assert.equal(calls, 0);
  assert.deepEqual(payload.errors, ["claim_too_long"]);
});
