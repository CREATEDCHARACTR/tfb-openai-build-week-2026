# Technical Verification Receipt

Date: 2026-07-18
Scope: isolated contest lane only

## Lane gate

Command:

```bash
python3 scripts/verify_contest_lane.py
```

Observed result: `ok: true`, 9 checks, 9 passed.

| Gate | Observed terminal receipt |
|---|---|
| Shared request contract | `2 passed in 0.01s` |
| Bee edition | `5 passed in 0.00s` |
| Agent Garage edition | `6 passed in 0.00s` |
| Bee clean-start judge path | `ok: true`; fixture wounds 2; `stores_claims: false` |
| Garage clean-start judge path | `ok: true`; exact states allowed/denied/human_review; no tools or storage |
| Bee deterministic baseline | mean category recall 0.375; specific-test rate 0.0; live null |
| Garage deterministic baseline | authority coverage 0.0; no boundary tests, stops, or rehearsal; live null |
| Secret scan | all eligible lane text files, zero findings |
| Production import boundary | 13 Python files, zero findings |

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
| Bee | H.264, 1920×1080, 30 fps; AAC stereo 48 kHz | 59.648 s | `a35917ac036a51617b015e8731c60fc6388429a6979e2e67b329e519cf9e595c` |
| Agent Garage | H.264, 1920×1080, 30 fps; AAC stereo 48 kHz | 75.307 s | `3f4c0011b27c9ba61edc352e4cfd3dfa92a418d490b3d89bdfc3c8284bcf581b` |

HyperFrames 0.7.63 `check` passed runtime and motion inspection for both
compositions. Contact sheets extracted from the final MP4 files were visually
inspected. The optional TFB perceptual TTS grader could not run because
`GEMINI_API_KEY` is absent; no perceptual score is claimed.

## Held release claims

`OPENAI_API_KEY` was not present in this environment. Therefore:

- no live GPT-5.6 output is recorded;
- no live model-versus-baseline ablation is recorded;
- no public deployment or YouTube upload is recorded;
- no official contest outcome or placement is claimed.

The locked fixtures prove the local product and judge contracts, not model
quality. The release checklist requires replacing these held items with live
receipts before final submission.
