# TFB OpenAI Build Week 2026 — Contest Editions

This standalone repository is the clean-room lane for two independently
judge-testable contest editions derived from TFB ideas.

No production TFB system is edited by this work. Production repositories are
read-only references; contest code is rebuilt here behind a deliberately small
public contract so the submission does not disclose the private substrate.

## Selected entries

### Primary — Bee Contest Edition

> Turn a confident software claim into the smallest reality test that could
> prove it wrong.

Run:

```bash
export OPENAI_API_KEY='your project key'
python3 editions/bee-contest/app.py --port 8011
```

Then open `http://127.0.0.1:8011`.

### Runner-up — Agent Garage Contest Edition

> Describe the agent you need; leave with a bounded, inspectable package and a
> mission rehearsal before anything gets authority.

Run:

```bash
export OPENAI_API_KEY='your project key'
python3 editions/agent-garage-contest/app.py --port 8012
```

Then open `http://127.0.0.1:8012`.

Both apps are stdlib-only, bind to loopback, keep API keys server-side, send
Responses API requests with `store: false`, and refuse to present their locked
fixtures as live model output.

## One-command verification

```bash
python3 scripts/verify_contest_lane.py
```

The latest clean public-clone receipt is 10/10 gates passed: shared request-contract tests,
edition tests in separate interpreters, clean-start judge probes, honest
baseline ablations, committed live-receipt validation, secret scanning, and
production-import isolation.

Public repository: <https://github.com/CREATEDCHARACTR/tfb-openai-build-week-2026>

## Contest artifacts

- selection: `docs/selection/CANDIDATE_MATRIX.md`;
- technical receipts: `docs/evidence/TECHNICAL_VERIFICATION.md`;
- calibrated Bee rounds: `docs/evidence/BEE_REVIEW_ROUNDS.md`;
- final submission copy: `docs/submission/`;
- provenance boundary: `docs/provenance/`;
- audible demo videos: `videos/*/renders/*.mp4`.

“Primary” and “runner-up” are the internal entry ranking, not an asserted
official placement. The Bee live comparison is a single frozen synthetic run,
not a generalized quality claim. YouTube publication remains a release gate
until its receipt exists.
