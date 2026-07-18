# Bee Explore Cloudflare deployment receipt

Observed: 2026-07-18

Worker: `tfb-bee-explore`

URL: <https://tfb-bee-explore.tfb-projecttfb.workers.dev>

Version: `cf41ab2b-971f-4db7-bc4b-36e5eb3a2517`

## Bound configuration

- Workers AI binding: present
- Per-user limiter: 6 requests / 60 seconds
- shared limiter: 60 requests / 60 seconds per Cloudflare location
- `ANALYZE_ENABLED`: `false`
- candidate model: `@cf/meta/llama-3.3-70b-instruct-fp8-fast`
- allowed production origins: `projecttfb.com` and `www.projecttfb.com`

## Public probes

1. Allowed-origin `GET /health` returned HTTP 200 with
   `analysis_enabled:false`, `stores_claims:false`, and
   `analysis_disabled_until_model_admission`.
2. Allowed-origin `POST /analyze` returned HTTP 503 with Bee's narrated
   `explore_model_not_admitted` result before body processing or inference.
3. Unapproved-origin `GET /health` returned HTTP 403 with
   `origin_not_allowed` and no CORS allow-origin header.

The first POST probe received a transient Cloudflare-generated error 1104. Two
immediate repeat probes returned the expected narrated 503. Cloudflare documents
unclassified 11xx Worker errors as runtime-side errors; this transient is kept
in the receipt instead of being erased from the result.

## Disposition

The Worker boundary is live. Model analysis is not live. Enabling it requires a
new candidate to pass the frozen Bee screen and a fresh plan check.
