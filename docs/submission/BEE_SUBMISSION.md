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
design. A deliberately boring keyword baseline reaches only 0.375 mean wound-
category recall on the included fixtures and produces no specific reality test.
A live comparison has not been run in this environment. It is required before
release, and this copy must be reconciled to its observed result.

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

- [ ] API-key-backed arbitrary-claim run recorded from a clean checkout
- [ ] live GPT-5.6-versus-baseline ablation recorded without overclaim
- [ ] public repository URL inserted
- [ ] public YouTube URL with audio inserted
- [ ] primary Codex `/feedback` session ID inserted
- [ ] five-developer blind review completed or omission disclosed
