# Frozen Candidate Scorecard

Version: 1.0
Status: frozen before candidate scoring
Scale: 0–5 per criterion
Maximum: 70 points

The same evidence standard and weights apply to every candidate. Unknowns score
zero until observed; they are not filled with optimistic assumptions.

| Criterion | Weight | What a 5 requires |
|---|---:|---|
| Eligibility boundary | 1 | Pre-existing versus contest-period work is explicit and materially new work is demonstrable. |
| Codex build depth | 1 | Codex materially shaped and built the entered work, with a traceable `/feedback` session. |
| GPT-5.6 materiality | 2 | The product's central capability depends on GPT-5.6 and survives an ablation showing the difference. |
| Memorable promise | 1 | A specific human can repeat the value proposition after hearing it once. |
| End-to-end execution | 2 | A fresh judge can complete the core loop from input to useful outcome without operator rescue. |
| Product design | 1 | The interface communicates state, agency, evidence, errors, and next action clearly. |
| Idea quality and novelty | 1 | The combination is meaningfully differentiated from five current alternatives. |
| Potential impact | 1 | A named user has a consequential, frequent problem and the benefit is measurable. |
| Judge accessibility | 1 | Public install/use instructions work in a clean environment within the judging window. |
| Safety and privacy | 1 | Data boundaries, human control, failure modes, and abuse resistance are product architecture. |
| Sanitization feasibility | 1 | A strong edition can be rebuilt without substrate disclosure or production coupling. |
| Three-minute story | 1 | Problem, live transformation, proof, limitation, and why-now fit in under three minutes. |

## Required evidence per score

Each cell in the scored matrix must name a receipt: a file path, test command,
run identifier, screenshot, or recorded observation. A narrative opinion alone
may explain a score but cannot raise it.

## Selection gates

A candidate cannot be selected unless it also passes all gates below:

- no secret or private-substrate dependency in the contest edition;
- a material GPT-5.6 runtime path, not a decorative chat feature;
- one-command local start or comparably simple hosted judge path;
- deterministic fallback or graceful failure when the model is unavailable;
- explicit limitations and non-claims;
- a clean-room judge test;
- distinctness from the other selected entry.

## Tie-break order

1. higher end-to-end execution score;
2. higher GPT-5.6 materiality score;
3. lower clean-room and sanitation risk;
4. clearer three-minute live transformation;
5. stronger evidence, not stronger rhetoric.
