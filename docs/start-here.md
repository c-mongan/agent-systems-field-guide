# Build an agent system

Use this guide with a person who owns a real workflow. Finish each gate before increasing the agent's authority.

Use the [glossary](glossary.md) for terms such as checkpoint, idempotency, and shadow mode. A gate is a review that requires evidence before work proceeds.

**Status:** this is a design and delivery method, not a production certification. The offline examples demonstrate control logic. They do not measure model quality.

## Give a coding agent this task

> Read `AGENTS.md`, then `docs/start-here.md`. Help me turn my idea into the smallest useful system. Ask for the missing workflow, examples, constraints, and owner before choosing a framework. Use `.agents/skills/agent-delivery/SKILL.md` as your procedure. Produce the design packet, implement one bounded path, and run its acceptance checks. Keep unknowns visible. Do not execute live writes, install integrations, or deploy without my authorization.

The [delivery skill](../.agents/skills/agent-delivery/SKILL.md) contains the procedure. The [architecture review skill](../.agents/skills/architecture-review/SKILL.md) helps decide whether a measured failure needs a separate component.

## Choose your starting point

| Your situation | Start here | Leave with |
|---|---|---|
| An idea, but no observed workflow | [Discovery](delivery/discovery.md) | A task brief and a decision to build, investigate, or stop |
| A repeatable task with representative examples | [Architecture](delivery/architecture.md) | A bounded design and explicit authority contracts |
| A prototype that sometimes works | [Evaluation](delivery/evaluation.md) | Frozen cases, failure classes, and a keep-or-revert decision |
| An agent about to affect real people or systems | [Operations](delivery/operations.md) | Shadow evidence, named sign-off, rollout, and rollback |
| An existing router with domain agents | [Refactor toward one loop](decomposition/single-loop.md) | Evidence to fold, merge, call as a tool, or keep each agent |
| Other complexity without a clear cause | [Decomposition method](decomposition/index.md) | The cheapest change that fixes an observed failure |

Use the [design packet](delivery/design-packet.md) throughout. Copy it into your project. Mark missing facts as unknown.

## Deliver in gates

![Delivery gates](../diagrams/delivery-lifecycle.png)

| Gate | Work | Evidence required to leave |
|---|---|---|
| 1. Select | Compare manual work, ordinary code, retrieval, a fixed workflow, and an agent | A concrete benefit, task owner, and simpler-solution decision |
| 2. Discover | Observe normal work, exceptions, policies, and available data | Representative cases, missing-information log, and approved data access |
| 3. Design | Separate judgment from exact work and authority | Task and platform responsibilities, tool contracts, state model, and acceptance criteria |
| 4. Prototype | Build one end-to-end path against snapshots and mocks | Inspectable traces and explicit mock-fidelity limits |
| 5. Evaluate | Freeze cases and graders, then test one change at a time | Quality, safety, and cost results with held-out cases and honest failures |
| 6. Prepare | Test the real deployment boundary without live side effects | Shadow reconciliation, permissions, recovery rehearsal, and owner approval |
| 7. Operate | Roll out within agreed limits | Monitors, stop conditions, rollback, incident owner, and updated operating procedures |

This sequence is an original operational synthesis of Anthropic's delivery method. Gate names are this guide's organization, not an upstream standard. **Evidence:** `delivery-lifecycle`.

The [source map](../sources/article-research.md#1-primary-article-coverage-verdict) preserves the article's original five phases and thirteen steps. This guide groups those steps into seven working gates, while the diagram separates individual review and recovery decisions.

## Learn with a complete case

1. Follow [support resolution](../examples/support-resolution/README.md). A model can propose a refund. Code owns approval binding, budgets, replay protection, shadow mode, and uncertain write outcomes.
2. Compare the [incident response example](../examples/incident-response/README.md). Correlation can support an investigation without granting remediation authority. Its [delivery walkthrough](delivery/incident-walkthrough.md) shows how the gates apply when the correct action is escalation.
3. Use the existing [frozen labs](../labs/README.md) to test whether a skill, reference, tool boundary, or subagent earns its cost.

Use the [framework comparison](frameworks.md) after you know the control and state requirements. Neither offline example requires a framework.

For a live integration, choose one [official example](examples-and-templates.md). Check the [dated vendor guidance](vendor-research.md) before copying version-sensitive APIs. Do not install every framework to complete this guide.

## Know what has been proved

| Evidence | What it supports | What it does not support |
|---|---|---|
| Offline example and regression tests | Specified branches and state transitions under supplied inputs | Reliable model judgment or a real provider's transaction semantics |
| Frozen structural labs | A controlled structural difference on committed fixtures | Universal latency, token, or task-success improvements |
| Live model evaluation | Behavior for recorded cases, exact models, settings, and dates | Safety outside the tested distribution |
| Production shadow and controlled rollout | Deployment-specific observations under stated constraints | Permission to remove approvals or broaden the scope |

The [source coverage index](../sources/research-index.md) distinguishes complete reads, partial reads, and unavailable material.
