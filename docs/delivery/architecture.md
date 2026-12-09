# Design the smallest controllable system

Start with the task brief and representative cases from [discovery](discovery.md).

A contract states what a component accepts, returns, and may change. See the [glossary](../glossary.md) for identity, state, and recovery terms.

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

Do not let the model both request and grant permission. Access to a tool does not authorize every use. An MCP server still needs identity checks, permission checks, explicit errors, and a named operator.

## Describe two designs

Sketch a simpler baseline and one proposed design. For each design, name who owns the state, tools, permissions, and recovery. Record its cost and the failure it addresses.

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

Give each tool a clear task. Avoid many tools that differ only slightly. Test descriptions and error messages with representative calls.

## Specify state and recovery

| State | Required decision |
|---|---|
| Conversation context | What is retained, summarized, or discarded? |
| Task evidence | Which immutable snapshot produced the proposal? |
| Workflow checkpoint | Which step can resume, and who owns the checkpoint store? |
| Approval | Which actor approved which exact payload and snapshot, until when? |
| Side-effect ledger | Which operation is pending, completed, denied, or awaiting reconciliation? |

Saving conversation messages does not make external writes safe to retry. Resuming a checkpoint can repeat a tool call. Use a provider-supported idempotency key and a persistent operation record. When success is uncertain, check the external system before retrying.

If evidence, policy, account identity, or the action changes, invalidate the old approval. Do not allow the same idempotency key to represent a different payload.

## Separate task design from platform design

The task design defines inputs, decisions, success criteria, tools, and excluded actions. Shared platform design covers identity, secrets, process separation, scheduling, storage, traces, customer separation, and deployment.

Reuse shared infrastructure where it already exists. Do not create a platform solely to prove one task. Assign an owner to every shared dependency and test what happens when it fails.

## Draw the actual boundary

Use editable draw.io diagrams when authority, state, or recovery is hard to explain. Follow the [diagram workflow](diagrams.md). Show the system that is implemented.

Compare frameworks only after these requirements are explicit. See the [framework guide](../frameworks.md).

Use the [tool, protocol, and workflow examples](../examples-and-templates.md#tools-and-protocols) to inspect an implementation. The [dated vendor guidance](../vendor-research.md) separates SDK behavior from hosted-service features.

**Evidence:** `delivery-lifecycle`, `tool-contracts`, `skill-v-workflow`, `headless-adapter-controls`
