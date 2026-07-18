# Cloudflare zero-overage boundary receipt

Observed: 2026-07-18 through the owner-authorized Cloudflare dashboard.

## Claim under test

The Bee Explore Worker can be screened and, if admitted, served without a
Workers AI overage charge.

## Boring alternative

The account could be on Workers Paid, in which case calls beyond the daily free
allocation could be billed even if application rate limiting is present.

## Discriminating test

Inspect **Manage account → Billing → Subscriptions** and look specifically for
an active Workers Paid subscription. Do not infer the plan from successful
Cloudflare login or from the existence of another metered Cloudflare product.

## Observation

The subscription table listed `Teams Free Base` and `R2 Paid`. It did not list
Workers Paid. No purchase, upgrade, subscription change, or payment-method
change was made.

## Disposition

For this observation window, Workers AI is bounded by the Workers Free behavior
documented by Cloudflare: 10,000 Neurons per day at no charge, then further AI
operations fail. The plan must be rechecked before any future enablement because
account state can change.

Source: https://developers.cloudflare.com/workers-ai/platform/pricing/
