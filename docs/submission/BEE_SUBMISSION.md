# Bee Contest Edition — Submission Copy

Track: Developer Tools
Status: release candidate; do not paste into the form until every release gate below has a receipt

## One-line promise

Turn a confident software claim into the smallest reality test that could prove
it wrong.

## Project statement

AI can now write code faster than most teams can verify what it claims. “The
build is finished.” “This works in every repository.” “The migration is safe.”
Those sentences often bundle one observed fact with several untested leaps.

Bee Contest Edition gives developers a reality-testing workbench for that gap.
Paste a software claim and the evidence available today. GPT-5.6 Sol separates
the claim into testable clauses, preserves what the evidence actually supports,
names missing or contradictory evidence, and proposes the smallest executable
test that could falsify each unsupported leap. The result is not a score or a
certificate. It is an inspectable case file: what survived, what remains
wounded, what test comes next, and what decision still belongs to a human.

The model is doing material work, not decorating a deterministic checker:
claim decomposition, evidence-to-clause reasoning, and claim-specific test
design. On one frozen four-case synthetic run, a deliberately boring keyword
baseline reached 0.375 mean expected-category recall and produced no specific
reality test. GPT-5.6 Sol reached 1.0 mean expected-category recall and caught
the planted contradiction. This is an observed lab comparison, not evidence of
general superiority or run-to-run stability; the public receipt names those
limits.

Codex built this isolated contest edition end to end: the loopback application,
strict GPT-5.6 schema, local validator, clean-start judge path, adversarial
tests, baseline, interface, and narrated demo. Requests use `store: false`; the
server keeps no claim history, logs no claim bodies, and never certifies the
user's conclusion. A locked sample is clearly labeled and cannot masquerade as
live model output.

The underlying TFB idea predates Build Week. The clean-room GPT-5.6 product,
public contract, interface, tests, ablation harness, and demo were created as
the material contest-period extension.

## Existing versus new

Existing before Build Week: the private TFB Bee idea and production system.
New during Build Week: this independent contest codebase and every public
surface named above. Production prompts, state, routing, credentials, and trade
secrets are excluded.

## Release gates

- [x] API-key-backed arbitrary-claim run recorded from a clean checkout
- [x] live GPT-5.6-versus-baseline ablation recorded without overclaim
- [x] public repository URL inserted
- [ ] public YouTube URL with audio inserted
- [x] primary Codex `/feedback` session ID inserted
- [x] five-developer blind review completed or omission disclosed

Public source: <https://github.com/CREATEDCHARACTR/tfb-openai-build-week-2026>

Primary Codex build session: `019f7481-bf71-71e3-a3bd-d63bbb9814b6`

Blind-review disclosure: no five-developer outside cohort was completed before
release preparation. Local TFBthumb, Honey, adversarial, and clean-start checks
are reported as internal verification only and do not substitute for that
cohort.
