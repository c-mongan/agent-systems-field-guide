# Choose a framework

Reviewed on 2026-12-09. Use this page after you define the task, state, permissions, and recovery rules. An SDK is a software development kit. It does not make an application production-ready.

All feature claims on this page are dated 2026-12-09 and are version-sensitive. Sources for the original five SDKs are in the [framework audit](../sources/framework-research.md). The [vendor refresh](../sources/vendor-refresh-2026-12-09.md) adds Google and hosted-service guidance. Recheck the upstream source before copying an API call.

**Read scope is partial.** The audits name the sections read, revisions, and limits. No upstream framework example was executed. Use the [glossary](glossary.md) for unfamiliar terms.

## Evidence labels

Each claim carries an evidence ID. IDs are local to this page and defined at the bottom.

| Label | Meaning |
|---|---|
| **official** | A first-party doc or source states it. |
| **heuristic** | Local review advice. Not a vendor claim. |
| **measure** | Depends on your workload. Test it. |

## Four distinctions to keep

| Do not equate | Why | What to test instead |
|---|---|---|
| Session memory and durable execution | Memory stores history. Durable execution recovers a run that stopped mid-step. | Kill the process during a tool call, restart, and count side effects. |
| Interruption and authorization | A pause hands a decision to a caller. It does not prove who may approve or what they saw. | Check who can resume, what arguments they saw, and what happens if the resume is forged. |
| Tracing and evaluation | A trace records what happened. An eval scores outcomes against an expectation. | Keep a dataset with expected results and score it separately. |
| Structured output and correctness | A schema proves shape, not truth or safety. | Add semantic checks and task evals. |

Upstream docs support each distinction: Claude says sessions persist the conversation, not the filesystem [CL-1]. PydanticAI says "Durability is not storage" [PY-3], and says approval is not an authorization boundary against an untrusted client [PY-1]. Pydantic also says not to gate actions on model-reported confidence [PY-5].

## Start with the requirement

These are heuristic starting points, not rankings. Prove the required behavior in your deployment.

| Requirement | Candidate to investigate | Cost you still own |
|---|---|---|
| An existing coding environment with file and shell tools | Claude Agent SDK | Process isolation, permission precedence, and transcript storage |
| Tool calls and handoffs with application-owned state | OpenAI Agents SDK | Approval UI, sensitive trace policy, and a durability integration if needed |
| Explicit branching state with pause and replay | LangGraph | Checkpointer operations, resume authorization, and replay-safe nodes |
| Agent and workflow integration with Microsoft services | Microsoft Agent Framework | Stable workflow identities, trusted checkpoints, and release/migration discipline |
| Typed Python dependencies, deferred tools, and separate evals | PydanticAI | Backend authorization, persistence choices, and evaluation data |
| An ADK application with separate session, tool, and evaluation services | Google ADK | Session-backend compatibility, repeated tool execution, identity, and hosting decisions |
| A deterministic task or one bounded model call | Ordinary code or direct API | A small validation and operational contract |

## Runtime details

Read the section for your candidate. You do not need all of these frameworks.

### Claude Agent SDK

**Official, version-sensitive.** Sessions save conversation history as local JSONL files [CL-1][CL-2]. `SessionStore` copies transcripts across hosts on a best-effort basis. A failed copy emits `mirror_error` and execution continues [CL-2][CL-3]. It does not save the working files.

Permission checks have an order. Hooks run before deny rules, ask rules, permission mode, allow rules, and `canUseTool` [CL-4]. Automatically approved calls do not reach that callback. `allowed_tools` does not restrict `bypassPermissions`. The docs and source disagree about whether a hook's `allow` skips the callback. Test the exact version [CL-4][CL-6].

The callback can wait without a fixed limit. The docs describe a `PreToolUse` `defer` decision for long waits [CL-5][CL-6]. Metrics and logs use OpenTelemetry. Traces require a beta flag in the reviewed docs. Prompt and tool content capture is off by default [CL-7].

You operate the CLI subprocess, working directory, transcript store, permissions, sandbox, and telemetry collector [CL-2]. Inspect the [hook example](https://github.com/anthropics/claude-agent-sdk-python/blob/57b4e4bec917aa2f040e0c4d904b121759abe55e/examples/hooks.py). Its path substring check is a demonstration, not a complete file-access policy.

### OpenAI Agents SDK

**Official, version-sensitive.** Sessions store conversation history. In-memory SQLite is lost when the process exits. File-backed and other session stores can persist history [OA-1]. `RunState` can save a run paused for approval [OA-2][OA-3]. The docs use integrations such as Temporal, Restate, DBOS, or Dapr for recovery of in-flight runs [OA-4].

`needs_approval` pauses a tool call and returns `interruptions`. Callable approval rules reject malformed arguments. Repeated `always_approve` decisions persist in `RunState`. Shell and apply-patch approvals match tool type and name, not the agent [OA-2]. Protect saved state and authenticate the caller that resumes it [OA-3]. Input guardrails run on the first agent by default, not every handoff [OA-5].

Tracing is on by default. `trace_include_sensitive_data` defaults to `True`. The reviewed docs say tracing is unavailable under Zero Data Retention [OA-6]. `ScriptedModel` supports offline tests of agent coordination [OA-7]. Use the separate [evaluation references](examples-and-templates.md#evaluation-and-observation) for scored datasets.

You own storage, approval UI, trace privacy, and recovery integration. Start with the [approval example](https://github.com/openai/openai-agents-python/blob/d26483a82ca86d470f46c90f2a2631f1543c12dc/examples/agent_patterns/human_in_the_loop.py). The Responses API is a lower-level API, not the same package as Agents SDK. See the [dated vendor guide](vendor-research.md).

### LangGraph

**Official, version-sensitive.** A checkpointer saves state under a `thread_id`. `InMemorySaver` does not survive process exit [LG-1]. The `exit`, `async`, and `sync` durability modes set when checkpoints are saved. `exit` cannot recover from a mid-run crash. `async` can lose the latest checkpoint [LG-2].

`interrupt()` pauses execution. `Command(resume=...)` resumes it. The node starts again from its beginning. Code before the interrupt runs again [LG-3]. Put repeatable work there or protect effects against duplicates. A resume value is not proof of the caller's authority [heuristic].

The reviewed docs use LangSmith for traces and dataset evaluations [LG-4][LG-5]. LangSmith is separate from the open-source runtime. You can choose another tracing or evaluation system. You still own the checkpoint database, resume permissions, and safe retries.

The [interrupt tests](https://github.com/langchain-ai/langgraph/blob/bc56b63c56c1138c2e0c27620737eb2cc645306e/libs/langgraph/tests/test_pregel.py) show exact pause behavior. They are tests, not a deployment tutorial.

### Microsoft Agent Framework

**Official, version-sensitive.** Workflow checkpoints are saved at the end of coordinated execution rounds, called supersteps. Python 1.13.0 and later also record entry checkpoints [MF-1]. Stores include memory, files, and Cosmos DB. Resume needs the same workflow structure and executor IDs. `AgentSession` stores conversation state separately [MF-3].

`approval_mode="always_require"` requests approval for a tool [MF-4]. Standing approvals remain in `AgentSession`. They can match a replacement tool with the same name. Scope sessions and approvals carefully. Workflow requests use `request_info` and `response_handler`. Pending requests are saved and emitted again after restore [MF-5].

Telemetry uses OpenTelemetry GenAI conventions. Sensitive content capture is opt-in and marked for development in the reviewed docs [MF-6]. `LocalEvaluator` supports exact local checks. `FoundryEvals` needs a Foundry project and judge model [MF-7]. Calibrate model scores against reviewed human labels [measure].

You own checkpoint access, stable executor IDs, approval UI, and business permissions. Inspect the [checkpoint and human-review sample](https://github.com/microsoft/agent-framework/blob/8e27f0fbd203362b30e97ebfd3d332758d6aa736/python/samples/03-workflows/checkpoint/checkpoint_with_human_in_the_loop.py). Agent Framework is an SDK. Foundry Agent Service is a hosted service with its own limits. See the [dated vendor guide](vendor-research.md).

### PydanticAI

**Official, version-sensitive.** Durable execution uses an external engine such as Temporal, DBOS, Prefect, or Restate [PY-3]. Saving conversation history alone does not require that engine. `StepPersistence` saves completed steps but cannot recover a crash inside a step. Some persistence features live in the separate Harness package [PY-4].

`requires_approval=True` or `ApprovalRequired` defers a call. The app can handle approval inline or resume with `DeferredToolResults` [PY-1]. The docs warn that an untrusted UI client can approve its own request. Check authorization inside the tool.

Tracing uses OpenTelemetry. Logfire receives data only after it is installed, configured, and instrumented. `include_content=False` omits prompts, completions, and tool arguments [PY-6]. Pydantic Evals is a separate package with cases, datasets, and graders [PY-7]. Output validation checks shape and rules you write. It does not prove task success or make model confidence trustworthy [PY-5].

You own the recovery engine, conversation store, permissions, and evaluation data. Inspect the [deferred-tool examples](https://github.com/pydantic/pydantic-ai/blob/42505813425d11cb590a73ab7ceb65d47b35f071/docs/deferred-tools.md).

### Google ADK

**Official, checked 2026-12-09, version-sensitive.** Session services store events and state. Opt-in resumability reconstructs completed workflow progress. Interrupted tools can execute again. Custom agents need explicit support for resumable state. Sources G1 and G3 in the [vendor audit](../sources/vendor-refresh-2026-12-09.md).

`FunctionTool(..., require_confirmation=True)` requests confirmation. The current docs exclude `DatabaseSessionService` and `VertexAiSessionService` from that feature. Confirmation support is experimental in TypeScript, Go, and Kotlin. Do not assume approval and persistent sessions work together on every backend. Source G2.

ADK evaluation scores tool trajectory and final responses. Managed runtime tracing is a separate setup. Message-content capture includes private data and needs its own decision. Sources G5 and G8.

You own durable storage, safe write retries, user identity, and confirmation compatibility. Google's managed runtime is a separate hosting choice. Start with the [ADK project template and recipes](examples-and-templates.md#start-with-one-agent). Ordinary code or a direct model call is sufficient when no measured need justifies an agent runtime [heuristic].

## Microsoft lineage

Microsoft describes Agent Framework as the successor to AutoGen and Semantic Kernel [MF-2]. Migration guides and samples exist for both [MF-8].

The AutoGen migration guide says an Agent Framework `Agent` keeps no history between calls. Use `AgentSession` for history. `Workflow` adds pauses and checkpoints [MF-8].

Treat Semantic Kernel and AutoGen APIs as legacy in an Agent Framework design. Do not mix their types or cite their docs as evidence for Agent Framework behavior. The migration guide calls distributed execution "planned". Confirm current support before relying on that statement [MF-8].

## How to choose

1. Locate recovery state. Separate conversation history from resumable workflow state and the external action record. Force a process stop during a write.
2. Locate permission checks. Put them in the trusted tool or backend. Authenticate the approver. Use a pause to carry the request, not to prove authority.
3. Set approval lifetime. LangGraph reruns code before an interrupt [LG-3]. OpenAI and Microsoft can retain approval rules beyond one call [OA-2][MF-4].
4. Choose the evaluation method before the runtime. Traces record actions. Graders score results.
5. Use a function or one model call when that meets the task's requirements.

Select one [official example](examples-and-templates.md). Check its version warnings and missing production controls before you adopt it.

## Evidence

All entries are **official** unless marked. Full links, revisions and read scope are in [sources/framework-research.md](../sources/framework-research.md).

| ID | Source | Supports |
|---|---|---|
| CL-1 | [Claude: Work with sessions](https://code.claude.com/docs/en/agent-sdk/sessions.md) | session scope |
| CL-2 | [Claude: Hosting](https://code.claude.com/docs/en/agent-sdk/hosting.md) | subprocess, SessionStore, OTel env |
| CL-3 | [Claude: Session storage](https://code.claude.com/docs/en/agent-sdk/session-storage.md) | mirror semantics |
| CL-4 | [Claude: Configure permissions](https://code.claude.com/docs/en/agent-sdk/permissions.md) | evaluation order |
| CL-5 | [Claude: Handle approvals and user input](https://code.claude.com/docs/en/agent-sdk/user-input.md) | callback, defer |
| CL-6 | [claude-agent-sdk-python `types.py` @57b4e4b](https://github.com/anthropics/claude-agent-sdk-python/blob/57b4e4bec917aa2f040e0c4d904b121759abe55e/src/claude_agent_sdk/types.py) | `defer`, shadow warning |
| CL-7 | [Claude: Observability](https://code.claude.com/docs/en/agent-sdk/observability.md) | OTel signals |
| CL-8 | [claude-agent-sdk-python `examples/hooks.py` @57b4e4b](https://github.com/anthropics/claude-agent-sdk-python/blob/57b4e4bec917aa2f040e0c4d904b121759abe55e/examples/hooks.py) | example |
| OA-1 | [openai-agents-python `docs/sessions/index.md` @d26483a](https://github.com/openai/openai-agents-python/blob/d26483a82ca86d470f46c90f2a2631f1543c12dc/docs/sessions/index.md) | session backends |
| OA-2 | [openai-agents-python `docs/human_in_the_loop.md` @d26483a](https://github.com/openai/openai-agents-python/blob/d26483a82ca86d470f46c90f2a2631f1543c12dc/docs/human_in_the_loop.md) | approvals |
| OA-3 | [openai-agents-python `examples/agent_patterns/human_in_the_loop.py` @d26483a](https://github.com/openai/openai-agents-python/blob/d26483a82ca86d470f46c90f2a2631f1543c12dc/examples/agent_patterns/human_in_the_loop.py) | example |
| OA-4 | [openai-agents-python `docs/running_agents.md` @d26483a](https://github.com/openai/openai-agents-python/blob/d26483a82ca86d470f46c90f2a2631f1543c12dc/docs/running_agents.md) | durability integrations |
| OA-5 | [openai-agents-python `docs/guardrails.md` @d26483a](https://github.com/openai/openai-agents-python/blob/d26483a82ca86d470f46c90f2a2631f1543c12dc/docs/guardrails.md) | guardrail scope |
| OA-6 | [openai-agents-python `docs/tracing.md` @d26483a](https://github.com/openai/openai-agents-python/blob/d26483a82ca86d470f46c90f2a2631f1543c12dc/docs/tracing.md) | tracing |
| OA-7 | [openai-agents-python `docs/testing.md` @d26483a](https://github.com/openai/openai-agents-python/blob/d26483a82ca86d470f46c90f2a2631f1543c12dc/docs/testing.md) | offline tests |
| LG-1 | [LangGraph: Persistence](https://docs.langchain.com/oss/python/langgraph/persistence.md) | checkpointer |
| LG-2 | [LangGraph: Checkpointers](https://docs.langchain.com/oss/python/langgraph/checkpointers.md) | durability modes |
| LG-3 | [LangGraph: Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts.md) | resume rules |
| LG-4 | [LangSmith: Trace LangGraph](https://docs.langchain.com/langsmith/trace-with-langgraph.md) | tracing setup |
| LG-5 | [LangSmith: Evaluation](https://docs.langchain.com/langsmith/evaluation.md) | evals |
| LG-6 | [langgraph `libs/langgraph/tests/test_pregel.py` @bc56b63](https://github.com/langchain-ai/langgraph/blob/bc56b63c56c1138c2e0c27620737eb2cc645306e/libs/langgraph/tests/test_pregel.py) | example |
| MF-1 | [MAF: Workflow checkpoints](https://learn.microsoft.com/en-us/agent-framework/workflows/checkpoints) | checkpoints |
| MF-2 | [MAF: Overview](https://learn.microsoft.com/en-us/agent-framework/overview/) | lineage, when to use |
| MF-3 | [MAF: Session](https://learn.microsoft.com/en-us/agent-framework/agents/conversations/session) | AgentSession |
| MF-4 | [MAF: Tool approval](https://learn.microsoft.com/en-us/agent-framework/agents/tools/tool-approval) | approvals |
| MF-5 | [MAF workflow HITL](https://learn.microsoft.com/en-us/agent-framework/workflows/human-in-the-loop) and [sample @8e27f0f](https://github.com/microsoft/agent-framework/blob/8e27f0fbd203362b30e97ebfd3d332758d6aa736/python/samples/03-workflows/checkpoint/checkpoint_with_human_in_the_loop.py) | requests, example |
| MF-6 | [MAF: Observability](https://learn.microsoft.com/en-us/agent-framework/agents/observability) | telemetry |
| MF-7 | [MAF: Evaluation](https://learn.microsoft.com/en-us/agent-framework/agents/evaluation) | local and Foundry evals |
| MF-8 | [MAF: from AutoGen](https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-autogen/), [from Semantic Kernel](https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-semantic-kernel/), [migration samples @8e27f0f](https://github.com/microsoft/agent-framework/tree/8e27f0fbd203362b30e97ebfd3d332758d6aa736/python/samples/autogen-migration) | legacy |
| PY-1 | [pydantic-ai `docs/deferred-tools.md` @4250581](https://github.com/pydantic/pydantic-ai/blob/42505813425d11cb590a73ab7ceb65d47b35f071/docs/deferred-tools.md) | approvals, example |
| PY-3 | [pydantic-ai `docs/durable_execution/overview.md` @4250581](https://github.com/pydantic/pydantic-ai/blob/42505813425d11cb590a73ab7ceb65d47b35f071/docs/durable_execution/overview.md) | durable engines |
| PY-4 | [pydantic-ai `docs/persistence.md` @4250581](https://github.com/pydantic/pydantic-ai/blob/42505813425d11cb590a73ab7ceb65d47b35f071/docs/persistence.md) | conversation storage, StepPersistence |
| PY-5 | [pydantic-ai `docs/output.md` @4250581](https://github.com/pydantic/pydantic-ai/blob/42505813425d11cb590a73ab7ceb65d47b35f071/docs/output.md) | validators, confidence |
| PY-6 | [pydantic-ai `docs/logfire.md` @4250581](https://github.com/pydantic/pydantic-ai/blob/42505813425d11cb590a73ab7ceb65d47b35f071/docs/logfire.md) | OTel tracing, content exclusion |
| PY-7 | [pydantic-ai `docs/evals/quick-start.md` @4250581](https://github.com/pydantic/pydantic-ai/blob/42505813425d11cb590a73ab7ceb65d47b35f071/docs/evals/quick-start.md) | evals |
