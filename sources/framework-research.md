# Framework research index

Audit trail for [docs/frameworks.md](../docs/frameworks.md). Access date: 2026-12-09. Evidence IDs match that page. Classification: official, heuristic, measure. Scope: full, partial, or inaccessible.

This records the original five-SDK review. The later same-day [vendor refresh](vendor-refresh-2026-12-09.md) adds Google ADK, hosting platforms, protocol revisions, and new version warnings. It does not retroactively broaden the read scopes below.

## Pinned revisions

Heads were read with `git ls-remote` on 2026-12-09.

| Repo | Revision cited | Version | Note |
|---|---|---|---|
| anthropics/claude-agent-sdk-python | `57b4e4bec917aa2f040e0c4d904b121759abe55e` | 0.2.190 in `pyproject.toml` and `_version.py` | HEAD is after tag `v0.2.190`, which points elsewhere. |
| openai/openai-agents-python | `d26483a82ca86d470f46c90f2a2631f1543c12dc` | 0.26.2 in `pyproject.toml` | Tag list was unclear, so version comes from pyproject. |
| langchain-ai/langgraph | `bc56b63c56c1138c2e0c27620737eb2cc645306e` | 1.3.0 (`libs/langgraph/pyproject.toml`) | Tag `1.3.0` is an older commit. |
| microsoft/agent-framework | `8e27f0fbd203362b30e97ebfd3d332758d6aa736` | `python/packages/core` 1.27.0 | Docs cite Python 1.13.0 for entry checkpoints. Tags are per package. |
| pydantic/pydantic-ai | `42505813425d11cb590a73ab7ceb65d47b35f071` | Version is dynamic; latest tag seen v2.80.0 | Doc files confirmed with HTTP 200 at this SHA. |

Docs sites (Claude, LangGraph, Microsoft Learn) are unversioned. Treat them as read on 2026-12-09 only.

## Source table

| ID | Class | URL | Scope | What was read |
|---|---|---|---|---|
| CL-1 | official | https://code.claude.com/docs/en/agent-sdk/sessions.md | partial | Session storage location, resume, fork, persist flags. |
| CL-2 | official | https://code.claude.com/docs/en/agent-sdk/hosting.md | partial | Subprocess model, `SessionStore`, mirror, OTel section. |
| CL-3 | official | https://code.claude.com/docs/en/agent-sdk/session-storage.md | partial | Store interface and mirror behavior. |
| CL-4 | official | https://code.claude.com/docs/en/agent-sdk/permissions.md | full | Evaluation order, modes, `allowed_tools`, shadow warning. |
| CL-5 | official | https://code.claude.com/docs/en/agent-sdk/user-input.md | partial | `canUseTool`, indefinite wait, `defer`. |
| CL-6 | official | claude-agent-sdk-python `src/claude_agent_sdk/types.py` @57b4e4b | partial | Hook output, permission result types, shadow warning. |
| CL-7 | official | https://code.claude.com/docs/en/agent-sdk/observability.md | partial | OTel signals, beta traces flag, content opt-in, silent export failure. |
| CL-8 | official | claude-agent-sdk-python `examples/hooks.py` @57b4e4b | partial | `strict_approval_hook`, about lines 104-130. Not run. |
| OA-1 | official | openai-agents-python `docs/sessions/index.md` @d26483a | partial | Backends and combination limits. |
| OA-2 | official | openai-agents-python `docs/human_in_the_loop.md` @d26483a | full | `needs_approval`, interruptions, sticky approvals, handoff leakage warning. |
| OA-3 | official | openai-agents-python `examples/agent_patterns/human_in_the_loop.py` @d26483a | partial | Resume loop near lines 116-139. Not run. |
| OA-4 | official | openai-agents-python `docs/running_agents.md` @d26483a | partial | Durable integrations list near lines 621-643. |
| OA-5 | official | openai-agents-python `docs/guardrails.md` @d26483a | partial | Where guardrails run. |
| OA-6 | official | openai-agents-python `docs/tracing.md` @d26483a | partial | Defaults, ZDR, sensitive data, processors. |
| OA-7 | official | openai-agents-python `docs/testing.md` @d26483a | partial | Scripted model testing. |
| LG-1 | official | https://docs.langchain.com/oss/python/langgraph/persistence.md | partial | Checkpointer, store, `thread_id`. |
| LG-2 | official | https://docs.langchain.com/oss/python/langgraph/checkpointers.md | partial | Durability modes near line 292. |
| LG-3 | official | https://docs.langchain.com/oss/python/langgraph/interrupts.md | full | Interrupt rules and resume. |
| LG-4 | official | https://docs.langchain.com/langsmith/trace-with-langgraph.md | partial | Fetched with curl on 2026-12-09: intro, agent-ID note, LangChain setup and env vars (`LANGSMITH_TRACING`, API key). Later sections (non-LangChain, selective tracing) only grepped for redaction terms; none found in the parts read. |
| LG-5 | official | https://docs.langchain.com/langsmith/evaluation.md | partial | Overview and workflow start: offline vs online evaluation, datasets from traces, evaluators. Linked concept and quickstart pages not read. |
| LG-6 | official | langgraph `libs/langgraph/tests/test_pregel.py` @bc56b63 | partial | `test_interrupt_functional`, about lines 5051-5079. |
| MF-1 | official | https://learn.microsoft.com/en-us/agent-framework/workflows/checkpoints | full | Checkpoint timing, stores, trust, restore rules. |
| MF-2 | official | https://learn.microsoft.com/en-us/agent-framework/overview/ | partial | Lineage, agent vs workflow table. |
| MF-3 | official | https://learn.microsoft.com/en-us/agent-framework/agents/conversations/session | partial | `AgentSession` fields, serialize. |
| MF-4 | official | https://learn.microsoft.com/en-us/agent-framework/agents/tools/tool-approval | partial | `approval_mode`, standing approvals warning. |
| MF-5 | official | https://learn.microsoft.com/en-us/agent-framework/workflows/human-in-the-loop and microsoft/agent-framework `python/samples/03-workflows/checkpoint/checkpoint_with_human_in_the_loop.py` @8e27f0f | partial | Request/response, checkpoint re-emit; sample header and run loop (about lines 130-260). Not run. |
| MF-6 | official | https://learn.microsoft.com/en-us/agent-framework/agents/observability | partial | OTel GenAI, sensitive data warning. |
| MF-7 | official | https://learn.microsoft.com/en-us/agent-framework/agents/evaluation | partial | First ~7,000 of 19,193 extracted characters: core types, `LocalEvaluator`, built-in checks, `@evaluator`, `FoundryEvals` and its requirements. Agent/workflow evaluation sections after that not read. Linked Foundry evaluation page not read. |
| MF-8 | official | https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-autogen/ ; .../from-semantic-kernel/ ; microsoft/agent-framework `python/samples/autogen-migration/README.md` and `semantic-kernel-migration/README.md` @8e27f0f | partial | Both Learn pages now fetched (58,535 and 28,188 characters extracted) and keyword-read: stateless `Agent`, `AgentSession`, workflow checkpoint and request/response, single-process runtime sentence. Not read line by line. Repo READMEs read for the first ~25 lines; migration scripts not read. |
| PY-1 | official | pydantic-ai `docs/deferred-tools.md` @4250581 | partial | Opening, handler, approval section, warning. Later sections not read. |
| PY-3 | official | pydantic-ai `docs/durable_execution/overview.md` @4250581 | partial | Engines, "Durability is not storage", one engine rule. |
| PY-4 | official | pydantic-ai `docs/persistence.md` @4250581 | partial | Opening table, composition notes and start of "Storing a conversation yourself". Conversation-store, memory and fork sections not read. `StepPersistence` and `ConversationStore` are Harness (separate package) pages, not read. |
| PY-5 | official | pydantic-ai `docs/output.md` @4250581 | partial | Validators and model-reported confidence section. |
| PY-6 | official | pydantic-ai `docs/logfire.md` @4250581 | partial | Setup, `instrument_pydantic_ai`, optional-ness, OTel-only path, `include_content=False` section (lines ~470-479). Backend sections after line ~168 not read. |
| PY-7 | official | pydantic-ai `docs/evals/quick-start.md` @4250581 | full | Headings, key concepts, deterministic, LLM-judge and performance use cases. Linked evaluator, custom-evaluator and dataset pages not read. |

PY-2 is unused.

## Heuristic and measure claims

| Claim in guide | Class | Basis |
|---|---|---|
| Claude: no step-level replay described; no Agent SDK eval harness found | measure | Absence in pages read. Not proof of absence. |
| OpenAI: no dataset eval runner found | measure | Absence in pages read. |
| LangGraph: resume values not authenticated by framework | heuristic | Interrupt docs describe no auth. Check yourself. |
| "When unnecessary" cells except Microsoft | heuristic | Local review advice. |
| "How to choose" list, kill-test advice | heuristic | Local review advice. |

## Known gaps and conflicts

- Claude docs and `types.py` differ on whether a hook `allow` skips the `canUseTool` callback. The guide says to test it.
- `anthropics/claude-agent-sdk-demos` returned 404; not used.
- No example was run. No live provider behavior is claimed.
- LangGraph Agent Server, LangSmith internals, Go and .NET Microsoft APIs were not verified.
- The AutoGen migration guide says Agent Framework "focuses on single-process composition today; distributed execution is planned". Read in the page, but it may be stale next to checkpoint docs; the guide flags it rather than relying on it.
- Hosted evaluation products (LangSmith, Foundry, Logfire) were read as docs only. No account, trace or eval was created or run, and nothing was installed.
- Pass 2 (2026-12-09 14:10 UTC) closed the earlier snippet-only gaps for MF-8 and LG-4 and extended MF-7, PY-4, PY-6, PY-7, LG-5.
- `gh`, `web_fetch` and the GitHub MCP tool were denied in this run. `curl` and `git ls-remote` were used instead.
- Revisions for the OpenAI, Claude, LangGraph and PydanticAI source files were checked at the cited SHAs. MAF sample was confirmed at `8e27f0f`.
