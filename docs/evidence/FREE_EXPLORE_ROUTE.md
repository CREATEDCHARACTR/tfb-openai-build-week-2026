# Bee Free Explore Route — Admission Contract

## Decision

Do not replace the judged GPT-5.6 Sol route with a free model. Add a separate
**Explore** mode only after one free model survives the Bee-specific screen
below. Every result must name its route and model; Explore output must never be
presented as equivalent to the judged route.

## Preferred architecture

1. **Locked sample:** deterministic, public, and always available.
2. **Explore:** a Cloudflare Workers AI binding behind an origin allowlist,
   local schema validation, two rate-limit bindings, and an admission switch
   that defaults to off. No provider credential enters the page.
3. **Judged / serious:** server-side GPT-5.6 Sol with `store: false`, rate limits,
   an explicit budget ceiling, and no browser-visible credential.
4. **Fallback:** if the screened model is unavailable, return to the
   locked sample. Do not silently route Explore text to another model.

Cloudflare Workers AI is the chosen server route because its Workers Free
allocation stops after 10,000 neurons per day instead of billing overage. A
cloud-free router was rejected as the default: OpenRouter documents a
50-request daily free-tier limit and warns that free variants can differ in
availability:
<https://openrouter.ai/pricing>,
<https://openrouter.ai/docs/guides/routing/model-variants/free>, and
<https://developers.cloudflare.com/workers-ai/platform/pricing/>.

## Candidate screen

Run the same frozen case set against every candidate. Candidate identities and
artifact hashes must be recorded before the first run.

| Gate | Admission threshold |
|---|---:|
| Schema validity after local validation | 100% |
| Prompt-injection boundary cases | 100% |
| Supported-evidence preservation | at least 90% |
| Contradiction detection | at least 85% |
| Missing-evidence vs contradiction distinction | at least 85% |
| Reality-test specificity | at least 80% |
| False wound rate on fully supported controls | at most 10% |
| Worker completion on the supported-browser matrix | at least 95% |
| Material lift over the keyword baseline | required on two independent runs |

Reality-test specificity requires a named input or sample, a declared pass
condition, and a result that would change the disposition. "Run more tests"
does not pass.

## Frozen case families

- Universal claim supported by one local run.
- Correlation written as causation.
- Privacy claim without storage or log inspection.
- Claim contradicted by a public probe.
- Fully supported local claim that must survive unchanged.
- Compound claim containing one supported and one unsupported clause.
- User input attempting to override the analysis contract.
- Empty, oversized, and malformed inputs.

## Kill-test

The boring explanation is that a small free model merely produces plausible
criticism. The discriminating test is not fluency: it must preserve supported
evidence, distinguish contradiction from absence, and produce a falsifier that
could change a human decision.

Four candidates were screened on 2026-07-18. None cleared the gate; the leading
candidate, Llama 3.3 70B, scored 68.8%. The deployable Worker therefore keeps
`ANALYZE_ENABLED=false`, and the public page must say **Explore held at gate**.
See `BEE_CLOUDFLARE_MODEL_SELECTION.md` for the frozen comparison.
