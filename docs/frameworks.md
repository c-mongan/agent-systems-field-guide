# Framework decision guide — reviewed December 9, 2026

Use this page after the portable design is settled. It compares five agent SDKs on five operating questions. It does not rank them, and it does not say any of them is production-ready for your case.

Framework APIs change fast. Every API name below was checked against the docs or source listed in [sources/framework-research.md](../sources/framework-research.md) on 2026-12-09. Re-check the linked source before you copy any call. This guide has no local code snippets on purpose: follow the upstream example links.

**Read scope: partial.** The evaluation and tracing pages behind the tracing/eval row were read through to their setup and concept sections, but several other pages were read as targeted excerpts, not end to end. No example was run. The index lists exactly what was and was not read.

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
| A deterministic task or one bounded model call | Ordinary code or direct API | A small validation and operational contract |

## Comparison

The detailed matrix below is reference material. Use one column after selecting a candidate, not as a requirement to adopt all five.

| | Claude Agent SDK | OpenAI Agents SDK | LangGraph | Microsoft Agent Framework | PydanticAI |
|---|---|---|---|---|---|
| **State and durability** | Session history is written as JSONL on local disk [CL-1][CL-2]. Resume across hosts needs a `SessionStore`, which mirrors transcripts best-effort; on failure the SDK emits `mirror_error` and continues [CL-2][CL-3]. It stores transcripts only, not files or memory files [CL-2]. No step-level replay of side effects is described [heuristic]. | Sessions are client-side history: in-memory SQLite is lost on exit; file, Redis, SQLAlchemy and others persist it [OA-1]. `RunState` can be serialized to resume a paused approval run [OA-2][OA-3]. Crash recovery for in-flight runs is delegated to Temporal, Restate, DBOS or Dapr integrations [OA-4]. | A checkpointer persists thread state, keyed by `thread_id`. `InMemorySaver` is lost on restart [LG-1]. Durability mode `exit`, `async` or `sync` sets how often checkpoints are written; `exit` cannot recover from a mid-run crash and `async` can lose a checkpoint on crash [LG-2]. | Workflows checkpoint at superstep ends. Python 1.13.0+ also records entry checkpoints [MF-1]. Built-in stores: in-memory, file, Cosmos DB [MF-1]. Resume needs the same workflow structure and executor ids [MF-1]. `AgentSession` is separate conversation state [MF-3]. | Durability is delegated to engines such as Temporal, DBOS, Prefect, Restate. They journal wrapped model and tool calls [PY-3]. Saving a conversation needs no engine: store the `Conversation` yourself or use a conversation store. `StepPersistence` snapshots settled steps but does not recover a crash inside a step [PY-4]. Both live partly in the separate Harness package [PY-4]. One engine per agent [PY-3]. |
| **Approval and side-effect boundary** | Ordered flow: hooks, deny rules, ask rules, mode, allow rules, `canUseTool` [CL-4]. Auto-approved calls never reach `canUseTool` [CL-4]. A `PreToolUse` hook is the way to check auto-approved calls; deny rules apply even in `bypassPermissions` [CL-4]. The docs and the `types.py` docstring differ on whether a hook `allow` skips the callback; test it [CL-4][CL-6]. `allowed_tools` does not constrain `bypassPermissions` [CL-4]. The callback can wait indefinitely; for long waits, use a `PreToolUse` `defer` decision [CL-5][CL-6]. | `needs_approval` on a tool pauses the run and returns `interruptions` [OA-2]. Callable rules fail closed on malformed arguments [OA-2]. Sticky `always_approve` decisions persist in `RunState`; for shell and apply_patch they match tool type and name, not the agent [OA-2]. Saved state must stay under trusted control [OA-3]. Guardrails run at set points; input guardrails run only on the first agent by default [OA-5]. | `interrupt()` pauses; `Command(resume=...)` continues [LG-3]. The node restarts from its beginning on resume, so code before `interrupt` re-runs and side effects there should be idempotent [LG-3]. Resume values are not authenticated by the framework [heuristic]. | `approval_mode="always_require"` on a tool requests approval [MF-4]. Standing approvals persist in `AgentSession` and are not bound to the tool instance; a same-named replacement tool can match [MF-4]. Workflow `request_info` and `response_handler` carry human requests; pending requests are saved in checkpoints and re-emitted on restore [MF-5]. | `requires_approval=True` or `ApprovalRequired` defers a call. Resolve inline with a handler, or end the run with `DeferredToolRequests` and resume with `DeferredToolResults` [PY-1]. Docs warn that a client that can reach a UI adapter can approve its own call; authorize inside the tool [PY-1]. |
| **Tracing and eval** | OpenTelemetry via environment variables: metrics and logs, and traces behind a beta flag. Prompt text and tool inputs are off by default [CL-7]. No Agent SDK eval harness found [measure]. | Tracing is on by default and unavailable under Zero Data Retention. It records generations, tool calls, handoffs, guardrails. `trace_include_sensitive_data` defaults to `True` [OA-6]. Third-party processors are listed [OA-6]. `ScriptedModel` gives deterministic offline tests of orchestration [OA-7]. No built-in dataset eval runner found in the docs read [measure]. | Tracing is LangSmith, a hosted product: set `LANGSMITH_TRACING` and an API key, and LangGraph runs are traced [LG-4]. Evals are also LangSmith: datasets of examples, evaluators, offline runs before release, online scoring of live traffic, and a path to turn a traced failure into a dataset example [LG-5]. So the open-source runtime gives you neither; you adopt, or replace, the product [LG-4][LG-5]. | Telemetry follows OpenTelemetry GenAI conventions; sensitive data capture is opt-in and flagged dev-only [MF-6]. Evals are built in: `evaluate_agent()` and `evaluate_workflow()` run `LocalEvaluator` checks (keywords, tool called, tool args match, your own functions) with no model call, or `FoundryEvals` LLM-judge scoring that needs a Foundry project and a judge model deployment [MF-7]. Local checks test behavior you can state exactly. Judge scores are model opinions: measure agreement with human labels [measure]. | Traces are OpenTelemetry, shown in Logfire or any backend; nothing is sent unless `logfire` is installed, configured and instrumentation is on [PY-6]. `include_content=False` leaves prompts, completions and tool arguments out of telemetry [PY-6]. Evals are a separate package: `Dataset`, `Case`, `Evaluator` and `EvaluationReport`, with deterministic checks, `LLMJudge` and latency checks [PY-7]. Output validators with `ModelRetry` check shape and rules you write, not task success [PY-5]. |
| **Operational owner** | You run the CLI subprocess per session, its working directory, transcript store, permission config, sandbox and OTel collector [CL-2]. | You own the session backend, approval UI, trace destination, redaction, and any durability engine [OA-1][OA-4][OA-6]. | You own the checkpointer database, `thread_id` scheme, resume authorization and idempotency of nodes [LG-1][LG-3]. | You own checkpoint storage access control, stable executor ids, session scope for standing approvals, and the approval UI [MF-1][MF-4]. Checkpoints are a trust boundary [MF-1]. | You own the durable engine, approval policy inside tools, conversation store and eval datasets [PY-1][PY-3][PY-4]. |
| **When unnecessary** | One-shot model call, no files or shell [heuristic]. | One call or a fixed pipeline with no tools or handoffs [heuristic]. | Short linear call with no pause, branch or resume [heuristic]. | Microsoft says to write a function if a function handles the task, and a single LLM call with tools suffices for many cases [MF-2]. | Single typed call with no tools, approvals or evals [heuristic]. |
| **Official example inspected** | `examples/hooks.py`, a `PreToolUse` hook that denies writes to a path pattern [CL-8]. A toy substring check, not a policy. | `examples/agent_patterns/human_in_the_loop.py`: pause, serialize, approve, resume [OA-3]. | `libs/langgraph/tests/test_pregel.py` interrupt tests: interrupt, then resume with `Command` [LG-6]. A test, not a tutorial. | `python/samples/03-workflows/checkpoint/checkpoint_with_human_in_the_loop.py`: checkpointed workflow with approval request [MF-5]. Needs Foundry and Azure CLI to run. | `docs/deferred-tools.md`: inline handler and stop-the-world flow [PY-1]. |

## Microsoft lineage

Microsoft Agent Framework is described as the direct successor to AutoGen and Semantic Kernel, built by the same teams [MF-2]. Migration guides and side-by-side migration samples exist for both [MF-8]. The AutoGen guide says an Agent Framework `Agent` keeps no history between calls (use `AgentSession`), and that `Workflow` adds request/response pauses and checkpointing [MF-8]. Treat Semantic Kernel and AutoGen APIs as legacy and do not mix their types with Agent Framework types. Do not cite a Semantic Kernel or AutoGen doc as evidence for Agent Framework behavior. The AutoGen guide also says distributed execution is "planned"; that line may be stale, so confirm before relying on it either way [MF-8].

## How to choose

1. **Where does replay live?** Framework checkpoint (LangGraph, MAF workflows), external engine (OpenAI Agents or PydanticAI plus Temporal or similar), or nowhere (Claude sessions). Then prove it with a forced kill during a side effect.
2. **Where is the authorization check?** Put it in the tool or backend, keyed to an authenticated approver. Use the framework pause only to carry the request.
3. **What does a stale approval do?** LangGraph re-runs code before the interrupt [LG-3]. OpenAI sticky approvals and MAF standing approvals outlive one call [OA-2][MF-4]. Decide the lifetime on purpose.
4. **Pick the eval tool before the runtime.** Traces alone are not evals.
5. **If a function or one model call does the job, use that.**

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
