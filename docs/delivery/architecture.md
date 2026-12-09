# Design the smallest controllable system

Start with the task brief and representative cases from [discovery](discovery.md).

## Separate responsibilities

| Responsibility | Default owner | Example |
|---|---|---|
| Interpret uncertain evidence | Model, with evidence references | Propose a support resolution |
| Calculate and validate | Deterministic code | Check currency, amount, and account eligibility |
| Supply current facts | Authorized data service | Read a versioned account snapshot |
| Control order and stopping | Workflow runtime | Bound attempts and require approval before dispatch |
| Grant authority | Authenticated policy or human decision | Approve the exact refund for the current snapshot |
| Commit an external effect | Restricted tool | Submit one idempotent refund operation |
| Judge quality | Independent grader and accountable reviewer | Compare resolution against the case rubric |

Do not make the model both request and grant authority. Tool availability is not permission. An MCP server exposes capability but still needs authentication, authorization, error semantics, and operational ownership.

## Describe two designs

Sketch a simpler baseline and one candidate. For each, record state ownership, tool set, permissions, recovery behavior, cost, and the failure it addresses.

Use a single agent unless the [decomposition method](../decomposition/index.md) identifies an actual need for independent context or a separate permission boundary.

For example, compare a fixed support workflow with an agent that drafts a proposal inside it. Do not compare a working multi-agent system with an artificially weak baseline.

## Define contracts before tool code

Complete one row per tool in the [design packet](design-packet.md). Each contract needs:

- typed inputs and outputs, including units and schema versions;
- evidence provenance, snapshot identity, and freshness rules;
- caller identity, tenant scope, and least-privilege permissions;
- read-only or side-effect classification;
- timeout, cancellation, retry, and rate-limit behavior;
- idempotency scope, replay behavior, and uncertain-result reconciliation;
- observable errors that distinguish denied, invalid, unavailable, and unknown outcomes;
- retention and redaction rules for arguments, results, and traces.

Prefer task-shaped tools over a large collection of near-duplicates. Test tool descriptions and error messages using representative calls.

## Specify state and recovery

| State | Required decision |
|---|---|
| Conversation context | What is retained, summarized, or discarded? |
| Task evidence | Which immutable snapshot produced the proposal? |
| Workflow checkpoint | Which step can resume, and who owns the checkpoint store? |
| Approval | Which actor approved which exact payload and snapshot, until when? |
| Side-effect ledger | Which operation is pending, completed, denied, or awaiting reconciliation? |

Persisting conversation messages does not make tool side effects transactional. Checkpoint replay can repeat a tool call. Use a provider-supported idempotency key and a durable ledger, or stop for reconciliation when success is uncertain.

If evidence, policy, account identity, or the action changes, invalidate the old approval. Do not allow the same idempotency key to represent a different payload.

## Separate task design from platform design

The task design owns inputs, decisions, success criteria, tools, and exclusions. Shared platform design owns identity, secrets, isolation, scheduling, persistence, tracing, tenancy, and deployment.

Reuse shared infrastructure where it already exists. Do not create a platform solely to prove one task. Assign an owner to every shared dependency and test what happens when it fails.

## Draw the actual boundary

Use editable draw.io diagrams when authority, state, or recovery is hard to explain. Follow the [diagram workflow](diagrams.md). Show the system that is implemented.

Compare frameworks only after these requirements are explicit. See the [framework guide](../frameworks.md).

**Evidence:** `delivery-lifecycle`, `tool-contracts`, `skill-v-workflow`, `headless-adapter-controls`
