# Agent Garage Contest Edition — Submission Copy

Track: Developer Tools
Status: runner-up release candidate; do not paste into the form until every release gate below has a receipt

## One-line promise

Describe the agent you need; leave with a bounded, inspectable package and a
mission rehearsal before anything gets authority.

## Project statement

Most agent builders begin with capabilities: connect a tool, write a prompt,
press deploy. Agent Garage begins with the brake. Before a proposed agent can do
anything, the builder must separate what it may do, what requires human review,
and what it must never do.

Give Agent Garage a mission and explicit boundaries. GPT-5.6 Sol turns that
ambiguous intent into a coherent operating contract: named capabilities,
triggers, stop conditions, allowed/human-review/denied authority states,
adversarial boundary tests, and a step-by-step mission rehearsal. The output is
an inactive downloadable JSON package and a human-readable shop board—not a
running bot. No credentials are collected, no tools are executed, and no agent
is deployed.

The model's job is the hard translation between intent and consistent
authority. A deliberately boring template baseline can repeat the mission, but
on the included fixtures it produces zero authority coverage, zero boundary
tests, no stop conditions, and no rehearsal. A live comparison has not been run
in this environment. It is required before release, and this copy must be
reconciled to its observed result.

Codex built the clean-room edition, strict GPT-5.6 schema, local validator,
clean-start judge path, three-state mutation harness, interface, evidence, and
narrated demo. Responses API requests use `store: false`; the local server
stores no agent history. The locked shop fixture is visibly labeled and cannot
be confused with a live compile.

The underlying TFB Agent Garage idea predates Build Week. The isolated GPT-5.6
compiler, portable public contract, visible permission boundary, rehearsal,
tests, baseline, and demo are the material contest-period extension.

## Existing versus new

Existing before Build Week: the private Agent Garage idea and production
prototype.
New during Build Week: this independent contest codebase and every public
surface named above. Production prompts, models, state, credentials, runtime,
and trade secrets are excluded.

## Release gates

- [ ] API-key-backed arbitrary-mission run recorded from a clean checkout
- [ ] live GPT-5.6-versus-baseline ablation recorded without overclaim
- [ ] public repository URL inserted
- [ ] public YouTube URL with audio inserted
- [ ] primary Codex `/feedback` session ID inserted
- [ ] five-developer blind review completed or omission disclosed
