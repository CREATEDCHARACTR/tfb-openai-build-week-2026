# Bee Contest Edition

**Turn a confident software claim into the smallest reality test that could
prove it wrong.**

Bee Contest Edition is a clean-room Developer Tools entry. It accepts a claim
and the evidence available today, asks GPT-5.6 Sol to decompose the claim under
a strict schema, and returns wounds, surviving evidence, and executable reality
tests. It never certifies the claim. The human decides what to test and what the
result means.

This is a bounded contest edition, not the production TFB Bee system. It shares
no production database, prompts, authentication, routing, or private evidence.

## Judge path

```bash
cp .env.example .env
# Put the key after OPENAI_API_KEY= in .env. The file is ignored by git.
python3 app.py --port 8011
```

Open `http://127.0.0.1:8011`, use the seeded example or enter a claim, and press
**Hunt the claim**. A process-level `OPENAI_API_KEY` takes precedence when set;
otherwise the app reads the ignored repository-root `.env`. The API key remains server-side. Inputs are sent to the
OpenAI Responses API with `store: false`; this edition keeps no server-side
history and logs no claim bodies.

Without a key, **Load locked sample** demonstrates the interface using an
explicitly labeled fixture. Arbitrary analysis remains unavailable so fixture
output can never masquerade as GPT-5.6 output.

## Verify

From the repository root:

```bash
python3 -m unittest discover -s editions/bee-contest/tests -v
python3 editions/bee-contest/scripts/judge_test.py
```

## GPT-5.6 materiality

GPT-5.6 performs the semantic work that a deterministic baseline cannot:
separating compound claims, distinguishing missing evidence from contradiction,
preserving supported clauses, and designing a claim-specific falsifier. The
model output is constrained by JSON Schema and validated again locally.

`scripts/ablation.py` compares the live path against a deliberately boring
keyword baseline on a labeled public fixture set. A live ablation requires an
API key; the script refuses to claim a result without it.

## Limits

- Bee finds testable weaknesses; it does not establish truth.
- The quality of reality tests depends on the claim and supplied context.
- A content hash detects changed bytes but is not a cryptographic signature.
- The sample fixture proves the UI contract only, not model quality.
- Do not submit secrets, customer data, or regulated personal data.
