# Technical Verification Receipt

Date: 2026-07-18
Scope: isolated contest lane only

## Lane gate

Command:

```bash
python3 scripts/verify_contest_lane.py
```

Observed result from a fresh public HTTPS clone: `ok: true`, 10 checks, 10
passed.

| Gate | Observed terminal receipt |
|---|---|
| Shared request contract | `8 passed in 0.11s` |
| Bee edition | `6 passed in 0.01s` |
| Agent Garage edition | `6 passed in 0.01s` |
| Bee clean-start judge path | `ok: true`; fixture wounds 2; `stores_claims: false` |
| Garage clean-start judge path | `ok: true`; exact states allowed/denied/human_review; no tools or storage |
| Bee deterministic baseline | mean category recall 0.375; specific-test rate 0.0; live null |
| Garage deterministic baseline | authority coverage 0.0; no boundary tests, stops, or rehearsal; live null |
| Bee committed live receipts | 2 expected; 2 valid |
| Secret scan | 92 eligible lane text files, zero findings |
| Production import boundary | 14 Python files, zero findings |

The edition suites run in separate Python interpreters. A combined process was
rejected after it exposed a same-name `core.py` import collision; separate
processes match the clean-install judge boundary and prevent cross-edition
module contamination.

## OpenAI request contract

Observed source SHA-256:

- `contest_common/openai_responses.py`: `865f049cb5af98dd1ce2aa539abcd0571696377da2bea443b332ce005755319c`
- `contest_common/receipts.py`: `7b1cca564e4e59bb4e3af577e1df5ed380889b23b204dbc167f1780881592b7f`

The request builder declares `DEFAULT_MODEL = "gpt-5.6-sol"`, ignores an
`OPENAI_MODEL` environment override, sends low reasoning effort, uses a strict
JSON Schema under `text.format`, and sets `store` to `false`. A hostile
environment test confirms the emitted request remains pinned to
`gpt-5.6-sol`.

## Edition source identities

| File | SHA-256 |
|---|---|
| Bee `core.py` | `4ce12a487b71ae402aa82a766516735c58ea1aa341957333c7c18ef9fefe08b2` |
| Bee `app.py` | `481f68272312441a331b99419fc50940d1252aaf81c58fcefe1ad8692f49e11b` |
| Garage `core.py` | `d9d93045767190980ec3aed551a4ea16e99716d016c7d191148c33f9d85380c6` |
| Garage `app.py` | `11e6b5af156e1a4f7e308ec4ebc8bd27056432c8122ca417221f43f82ac04339` |

## Video receipts

| Demo | Stream receipt | Duration | SHA-256 |
|---|---|---:|---|
| Bee | H.264, 1920×1080, 30 fps; AAC stereo 48 kHz | 59.633 s | `389263d996e48904414cb7f1cdf875feca3a5957a98da2caf27d82b515f04dad` |
| Agent Garage | H.264, 1920×1080, 30 fps; AAC stereo 48 kHz | 75.307 s | `3f4c0011b27c9ba61edc352e4cfd3dfa92a418d490b3d89bdfc3c8284bcf581b` |

HyperFrames 0.7.63 `check` passed runtime and motion inspection for both
compositions. Contact sheets extracted from the final MP4 files were visually
inspected. The optional TFB perceptual TTS grader could not run because
`GEMINI_API_KEY` is absent; no perceptual score is claimed.

## Live GPT-5.6 receipts

The server-side key was present without being exposed to the browser or output.
An API-key-backed synthetic claim returned a strict-schema live receipt from
`gpt-5.6-sol` with `store: false`. The planted claim said an endpoint was
unreachable while the evidence named two unauthenticated HTTP 200 probes; Bee
returned the expected `contradiction` wound and left disposition with a human.

The fresh four-case ablation recorded 1.0 mean expected-category recall for the
live route and 0.375 for the keyword baseline. This is one frozen synthetic run,
not a generalized quality or superiority claim. The exact per-case observations
and limitations are recorded in:

- `docs/evidence/BEE_LIVE_CLAIM_RECEIPT_20260718.json`;
- `docs/evidence/BEE_LIVE_ABLATION_20260718.json`.

After the final receipt-copy reconciliation, the planted contradiction was run
again through the live server. It returned `contradiction`, preserved human
disposition, and emitted receipt SHA-256
`cf231689084b8702f88c67018645eaab6db4ad12adc582dc9296475c47e5bb57`.

The source is public at
<https://github.com/CREATEDCHARACTR/tfb-openai-build-week-2026>. A fresh HTTPS
clone completed and passed the 10-check verifier above. Primary Codex build
session: `019f7481-bf71-71e3-a3bd-d63bbb9814b6`.

YouTube publication remains held until a public video URL exists. No official
contest outcome or placement is claimed.
