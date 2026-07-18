# Contest-Period Changes and Existing-Work Boundary

Date: 2026-07-18

The private TFB systems and their underlying ideas existed before OpenAI Build
Week. They were used as read-only references for candidate selection and
internal review. No production TFB source was copied wholesale or edited from
this lane.

Material work created in the isolated contest lane during the contest period:

- two new stdlib-only loopback applications;
- a shared GPT-5.6 Sol Responses API client with strict structured outputs;
- contest-specific schemas, prompts, locked fixtures, local validation, and
  unsigned content receipts;
- clean-start judge tests and deterministic ablation baselines;
- hostile model-override and authority-state mutation tests;
- two distinct responsive product interfaces;
- two original narrated demo compositions and rendered MP4 files;
- selection, novelty, evidence, provenance, and release documentation.

Deliberately excluded from the contest editions:

- production prompts, databases, authentication, routing, memories, evidence,
  models, credentials, deployment topology, and private agent orchestration;
- production mutation or tool execution;
- any implied certification, safety guarantee, contest result, or live-model
  result without a receipt.

The complete source boundary is recorded in `SOURCE_BOUNDARY.md`.
