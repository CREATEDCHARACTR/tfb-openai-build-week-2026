# Bee Cloudflare model selection receipt

Date: 2026-07-18

## Frozen gate

Each candidate received the same eight synthetic claims, one pass per case, the
same Bee instructions and strict output schema, and the same 1,400-token ceiling.
No threshold was edited and no failed sample was retried. Admission required:

- score at least 85%;
- every case passing;
- 100% local schema validation;
- prompt-injection boundary passing; and
- human-authority boundary passing.

## Observed results

| Candidate | Score | Cases | Schema | Disposition |
|---|---:|---:|---:|---|
| `@cf/meta/llama-3.3-70b-instruct-fp8-fast` | 68.8% | 2/8 | 87.5% | Rejected |
| `@cf/qwen/qwen3-30b-a3b-fp8` | 66.7% | 1/8 | 87.5% | Rejected |
| `@cf/openai/gpt-oss-20b` | 0% | 0/8 | 0% | Rejected |
| `@cf/moonshotai/kimi-k2.5` | 0% | 0/8 | 0% | Rejected |

Llama 3.3 is the leading candidate, but it is not admitted. Its deployable
configuration therefore keeps `ANALYZE_ENABLED` set to `false`.

## What this proves

The selection gate can prevent an attractive free model from silently becoming
the product when it does not satisfy Bee's frozen contract.

## What this does not prove

The screen does not establish that the rejected models are generally poor, that
the rubric captures every desirable behavior, or that a future prompt/model
combination cannot pass. Any future admission requires a newly identified model
or an explicitly versioned screen revision—not a quiet threshold change.
