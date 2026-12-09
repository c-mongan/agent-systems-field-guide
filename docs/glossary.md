# Terms used in this guide

Read this page when a term is unfamiliar. These are working definitions for this guide, not new standards.

| Term | Meaning |
|---|---|
| Agent | A system in which a model chooses actions or tools to complete a task. |
| Workflow | Code that controls steps, state, and allowed transitions. A step can use a model. |
| Primitive | A basic building block, such as a tool, a skill, or a workflow. |
| Skill | A reusable procedure that the model reads when the task needs it. |
| Reference | Detailed knowledge that the model reads only under a stated condition. |
| Tool | A function or service the agent can call. |
| MCP | Model Context Protocol. A shared way for clients to access tools and context. |
| A2A | Agent2Agent. A protocol for communication between separate agent services. |
| SDK | Software development kit. A library for building an application. |
| Runtime | The software that runs an agent or workflow. |
| Harness | The application around a model, including its tools, settings, and execution rules. |
| Context | The instructions and data available to the model for its next decision. |
| Token | A unit of model input or output. A token is not always a word. |
| Progressive disclosure | Load a short description first. Load the procedure and detailed references only when needed. |
| Routing | Choose the tool, skill, or agent that should handle a request. |
| Negative boundary | A statement of which nearby tasks a tool, skill, or agent does not own. |
| Subagent | A worker with a separate model context and a bounded task. |
| Specialist agent | A recurring role with its own tools, access, or operating rules. |
| Contract | The agreed inputs, outputs, errors, permissions, and behavior of a component. |
| Schema | A machine-readable definition of a data structure. |
| Deterministic | The same inputs and configuration produce the same result. |
| Fixture | Saved test data. |
| Baseline | The current or simpler system used for comparison. |
| Candidate | The changed system being tested. |
| Frozen evaluation | A comparison with fixed cases, data, settings, and scoring rules. |
| Grader | Code, a model, or a person that scores a result against stated criteria. |
| Rubric | Written criteria for judging a result. |
| Ground truth | The accepted answer or outcome for a case. It can contain errors and needs a correction history. |
| Held-out cases | Cases not used to tune the system. Use them to check whether changes work beyond the development cases. |
| Calibration | Check a grader's scores against reviewed human labels. |
| Trace | A record of a run, including model calls, tools, results, errors, and timing. |
| Provenance | Where information came from and which version was used. |
| Snapshot | A saved version of data used for one decision or test. |
| Checkpoint | Saved workflow state from which execution can resume. |
| Durable execution | Recovery after a process stops. The recovery rules must state which steps can repeat. |
| Side effect | A change outside the current calculation, such as sending mail or issuing a refund. |
| Idempotency key | An operation identifier used to prevent a repeated request from creating a second effect. Its scope depends on the provider. |
| Replay | Run a saved request or step again. Replay can repeat effects unless the system prevents them. |
| Reconciliation | Check the external system to resolve an uncertain outcome before retrying or closing the operation. |
| Compensation | A new action that reduces or reverses a previous effect. It may not restore the original state. |
| Shadow mode | Use real inputs without allowing production writes. Compare proposals with the authorized workflow. |
| Cohort | A selected group of users or requests included in a rollout. |
| Rollback | Restore an earlier configuration. Rollback does not undo a payment or a sent message. |
| Tenant | A customer or organization whose data and permissions must remain separate. |
| Authentication | Prove who the caller is. |
| Authorization | Check what that caller may do to a specific target. |
| Entitlement | A permission granted to an identified caller or role. |
| Least privilege | Grant only the access needed for the task. |
| Fail closed | Block an action when the required check cannot complete. |
| Fail open | Allow progress after a failed check under an explicit risk decision. |
| Prompt injection | Untrusted content that tries to change the agent's instructions or permissions. |
| Drift | A change from the recorded data, behavior, source, or generated output. |
| Observability | Records and measurements that help an operator understand a running system. |
| OpenTelemetry | A set of standards and tools for traces, metrics, and logs. |
| Preview | A vendor feature that is not yet a stable release commitment. Recheck its current terms and limits. |

For official definitions and version-specific behavior, follow the [dated vendor sources](../sources/research-index.md) and [framework guide](frameworks.md).
