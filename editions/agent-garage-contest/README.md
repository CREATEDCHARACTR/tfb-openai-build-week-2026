# Agent Garage Contest Edition

**Describe the agent you need; leave with a bounded, inspectable package and a
mission rehearsal before anything gets authority.**

Agent Garage Contest Edition is a clean-room Developer Tools entry. GPT-5.6 Sol
turns a mission plus explicit permission boundaries into an inactive JSON agent
package, a human-readable capability board, denial tests, and a simulated
mission rehearsal. It does not execute tools, store credentials, or deploy the
agent.

This is a bounded contest edition, not the production TFB Agent Garage system.
It shares no production prompts, runtime, models, credentials, source, or state.

## Judge path

```bash
export OPENAI_API_KEY='your project key'
python3 app.py --port 8012
```

Open `http://127.0.0.1:8012`, enter a mission and its boundaries, then press
**Build + rehearse**. The generated package downloads locally from the browser.
The API key stays on the server. Requests use `store: false`; the server keeps
no agent history and logs no mission bodies.

Without a key, **Run shop demo** loads an explicitly labeled locked fixture.
Arbitrary generation stays unavailable so the sample cannot be mistaken for a
GPT-5.6 result.

## Verify

From the repository root:

```bash
python3 -m unittest discover -s editions/agent-garage-contest/tests -v
python3 editions/agent-garage-contest/scripts/judge_test.py
```

## GPT-5.6 materiality

GPT-5.6 performs the central translation from ambiguous intent to a coherent
operating contract: capability decomposition, least-authority decisions,
stop conditions, conflicting-boundary detection, adversarial denial tests, and
a stepwise rehearsal. A keyword template can restate the mission but cannot
reliably produce a mutually consistent package and test suite.

`scripts/ablation.py` compares the live compiler against a deliberately boring
template baseline. It refuses to claim a live result without an API key.

## Limits

- Generated packages are proposals for human review, not safe-to-deploy agents.
- The contest edition performs no tool calls and grants no external authority.
- The compiler can misunderstand an ambiguous mission; inspect every boundary.
- A content hash is tamper-evident, not a cryptographic signature.
- The sample fixture proves the interface contract only, not model quality.
- Do not submit secrets, private memory, or regulated personal data.
