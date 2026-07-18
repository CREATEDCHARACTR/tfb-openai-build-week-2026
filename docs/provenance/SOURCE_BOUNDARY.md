# Source and Trade-Secret Boundary

## Read-only sources

TFB production repositories may be inspected to identify public product ideas,
user problems, and observable behaviors. They must not be modified for this
contest effort.

## What may cross the boundary

- a high-level problem statement;
- a user-visible behavior that can be independently rebuilt;
- public facts and public API contracts;
- newly authored contest-period code, tests, copy, and assets;
- evidence explicitly sanitized for public review.

## What must not cross the boundary

- credentials, tokens, private URLs, customer or operator data;
- internal prompts, doctrine, agent identities, routing logic, or model policy;
- production source copied wholesale or lightly renamed;
- private evaluation corpora, hidden benchmarks, or unredacted run records;
- infrastructure topology, cron state, private ports, or internal control APIs;
- claims whose supporting evidence cannot be published safely.

## Edition labeling

Every product surface and README must say “Contest Edition.” Each edition is a
new, bounded demonstration of an idea; it is not the complete TFB system and
must not be used to reconstruct it.

## Promotion rule

Nothing is promoted from read-only observation into this lane until it has:

1. a written public contract;
2. an independent implementation plan;
3. a no-secret review;
4. a provenance record naming the newly authored files;
5. a public evidence path that does not rely on private TFB state.
