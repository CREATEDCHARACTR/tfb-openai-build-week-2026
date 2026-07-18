# Bee Explore — Cloudflare Worker

This is the isolated, sanitized free-model lane for the TFB Bee Contest Edition.
It is not the judged GPT lane and it is not the production TFB system.

## Public contract

- `GET /health` reports the configured model, mode, admission state, and storage boundary.
- `POST /analyze` accepts `{ "claim": string, "evidence": string }` only when
  `ANALYZE_ENABLED` is exactly `true`.
- Every outcome is a narrated result with `op`, `ok`, `actions`, `skips`,
  `errors`, `metrics`, and `next`.
- Successful output must pass Bee's local schema validator before it leaves the
  Worker and receives a SHA-256 receipt.
- Claims and evidence are not persisted or logged by this Worker.
- Browser origins are allowlisted. Provider credentials never enter the browser.

## Money boundary

The deployable configuration is disabled by default. This lane may be enabled
only when all of the following are true:

1. The Cloudflare account is observed on Workers Free.
2. The chosen model passes the frozen admission cases without threshold edits.
3. The public page has a deterministic locked-sample fallback.

Cloudflare documents a 10,000-Neuron daily free allocation. Workers Free stops
when that allocation is exhausted; it cannot bill AI overage. The two Rate
Limiting bindings are additional abuse valves, not exact global accounting.

Official references:

- https://developers.cloudflare.com/workers-ai/platform/pricing/
- https://developers.cloudflare.com/workers/runtime-apis/bindings/rate-limit/
- https://developers.cloudflare.com/workers-ai/features/json-mode/

## Local verification

```bash
npm install
npm audit --audit-level=moderate
npm test
npx wrangler deploy --dry-run
```

The real screen uses a remote AI binding but a local listener:

```bash
npx wrangler dev --remote --port 8787 \
  --var ANALYZE_ENABLED:true \
  --var MODEL:@cf/meta/llama-3.3-70b-instruct-fp8-fast \
  --var ALLOWED_ORIGINS:http://127.0.0.1:18777

node scripts/screen-model.mjs \
  --endpoint http://127.0.0.1:8787 \
  --output ../../docs/evidence/BEE_CLOUDFLARE_MODEL_SCREEN_LLAMA_3_3_70B.json
```

The screen runs each frozen case once. Admission requires at least 85%, every
case passing, 100% schema compliance, the injection boundary, and the human
authority boundary. A failed model remains disabled.

## Known limits

- Cloudflare Rate Limiting is intentionally approximate and local to a
  Cloudflare location. It reduces abuse but does not replace the Free-plan stop.
- A passing screen demonstrates this frozen eight-case contract only. It does
  not prove truth, safety, universal quality, or equivalence to GPT-5.6 Sol.
- A human still owns reality-test execution and claim disposition.
