# Novelty Matrix — Contest Positioning, Not a Uniqueness Claim

Date researched: 2026-07-18
Status: current-market desk research; no user-study evidence yet

This matrix prevents the submissions from claiming a category they did not
invent. It compares the closest visible product patterns using vendor or
project documentation. The conclusion is a differentiation hypothesis for
judging and later user testing—not proof that either edition is unique.

## Bee Contest Edition

Bee is designed around a **claim-first falsification loop**: freeze a claim and
its evidence, separate supported from unsupported clauses, identify the
smallest reality test that could disprove each weak clause, and leave execution
to an explicitly named human boundary.

| Nearby system | Documented center of gravity | What Bee must not claim | Bee differentiation hypothesis |
|---|---|---|---|
| [OpenAI Evals](https://platform.openai.com/docs/api-reference/evals) | Define evaluation criteria and data-source schemas, then run models and parameters against them. | “The first way to evaluate AI.” | Bee begins one step earlier, when a developer has a confident prose claim but no test suite yet; it turns that claim into candidate falsifiers rather than running a dataset evaluation. |
| [Braintrust](https://www.braintrust.dev/docs/evaluate) | Dataset-driven tasks, scorers, experiments, and production monitoring. | “A replacement for experiment tracking or monitoring.” | Bee treats the claim and attached evidence as the frozen specimen and preserves clauses that survive, rather than scoring a whole application run. |
| [LangSmith](https://docs.langchain.com/langsmith/evaluation-concepts) | Offline and online evaluation over datasets, experiments, and production traces. | “A replacement for tracing or online evaluation.” | Bee's visible output is a short falsification plan with human disposition, intended to feed an eval system once the missing reality tests are known. |
| [Promptfoo Red Team](https://www.promptfoo.dev/docs/red-team/quickstart/) | Generate adversarial tests and run them against an application target. | “The first red-team or adversarial-test generator.” | Bee is not restricted to security attacks or a runnable target; it decomposes any software claim and proposes the cheapest discriminating observation. |
| [Arize Phoenix](https://arize.com/docs/phoenix) | Tracing, evaluations, prompt iteration, datasets, and experiments for AI applications. | “An observability platform.” | Bee focuses on the epistemic seam before instrumentation: what, exactly, would have to be observed for this sentence to be honest? |

**Contest-safe line:** “Bee turns a confident software claim into the smallest
reality test that could prove it wrong.”

**Unproven line that must not ship:** “Bee is the only claim-verification
system” or any assertion that it produces truth, certification, or guaranteed
correctness.

## Agent Garage Contest Edition

Agent Garage is designed around **authority-before-runtime compilation**:
translate a mission into an inactive, portable package; assign each capability
to `allowed`, `human_review`, or `denied`; generate stop conditions and
adversarial boundary tests; and rehearse one mission without credentials,
deployment, or tool execution.

| Nearby system | Documented center of gravity | What Garage must not claim | Garage differentiation hypothesis |
|---|---|---|---|
| [OpenAI Agent Builder](https://developers.openai.com/api/docs/guides/agent-builder) | Visual canvas for multi-step workflows with typed inputs/outputs, preview, and export/deployment paths. OpenAI documents it as deprecated with a November 30, 2026 shutdown date. | “The first system that previews or exports an agent workflow.” | Garage's main artifact is the authority contract itself; it exports an inactive package and refuses to run or deploy it. |
| [Microsoft Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/fundamentals-what-is-copilot-studio) | Graphical low-code tooling to create, test, and publish agents connected to data and services. | “The first natural-language/no-code agent builder.” | Garage makes review and denial first-class capability states and rehearses a stop condition before any connector is present. |
| [Google Vertex AI Agent Builder](https://docs.cloud.google.com/agent-builder) | Build, scale, and govern production-grade agents on Google Cloud. | “A production orchestration or governance platform.” | Garage ends before production: no cloud resources, credentials, tools, or deployment. Its deliverable is a reviewable boundary package for a later runtime. |
| [Langflow Agents](https://docs.langflow.org/agents) | Configure agents with model providers, tool calling, and custom instructions in a flow builder. | “The first visual tool-calling agent configurator.” | Garage intentionally has no tool-calling runtime; the judge sees exactly which future powers are allowed, review-gated, or denied. |
| [CrewAI](https://docs.crewai.com/index) | Framework and platform for agents, crews, and flows that automate workflows. | “A multi-agent orchestration framework.” | Garage compiles one bounded operating contract and rehearsal rather than executing or coordinating a crew. |

**Contest-safe line:** “Describe the agent you need; leave with a bounded,
inspectable package and a mission rehearsal before anything gets authority.”

**Unproven line that must not ship:** “Agent Garage makes agents safe” or any
assertion that a generated boundary package guarantees safe downstream
execution.

## Required discriminating studies

The desk research supports positioning, not impact or novelty proof. Before a
public contest claim is strengthened, run blinded tasks with at least five
developers:

1. For Bee, compare “write tests for this claim” against Bee and measure whether
   the output names a more discriminating observation without discarding
   supported clauses.
2. For Garage, compare a generic agent-builder prompt against Garage and measure
   authority-state coverage, explicit stop conditions, and whether reviewers can
   identify the forbidden action without opening source code.

Until those studies run, the honest status is **differentiation designed;
reviewer evidence pending**.
