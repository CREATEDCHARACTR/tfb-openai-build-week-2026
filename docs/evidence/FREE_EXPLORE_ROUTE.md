# Bee Free Explore Route — Admission Contract

## Decision

Do not replace the judged GPT-5.6 Sol route with a free model. Add a separate
**Explore** mode only after one free model survives the Bee-specific screen
below. Every result must name its route and model; Explore output must never be
presented as equivalent to the judged route.

## Preferred architecture

1. **Locked sample:** deterministic, public, and always available.
2. **Explore:** WebLLM in the visitor's browser, on compatible WebGPU devices.
   This creates no per-request inference bill and does not require a provider
   key in the page. Model artifacts must be integrity-pinned.
3. **Judged / serious:** server-side GPT-5.6 Sol with `store: false`, rate limits,
   an explicit budget ceiling, and no browser-visible credential.
4. **Fallback:** if WebGPU or the screened model is unavailable, return to the
   locked sample. Do not silently route Explore text to another model.

WebLLM documents in-browser WebGPU inference, structured JSON generation,
OpenAI-style APIs, Web Worker support, and optional integrity hashes:
<https://github.com/mlc-ai/web-llm>. A cloud-free router is not the preferred
default: OpenRouter documents a 50-request daily free-tier limit and warns that
free variants can differ in availability; Cloudflare Workers AI is the cleaner
server fallback because its Workers Free allocation stops after 10,000 neurons
per day instead of billing overage:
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
| Browser completion on the supported-device matrix | at least 95% |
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
could change a human decision. Until a candidate clears those gates, the public
page must say **Free model under evaluation**.
