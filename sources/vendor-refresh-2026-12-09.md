# Vendor source audit for 9 December 2026

All sources below were accessed on **2026-12-09**. This is a bounded primary-source review. It does not identify every release or claim global completeness.

Two research agents, both using `gpt-6-astra`, read official pages and pinned source. The host integrated their findings. Publication dates below come from page content or metadata. Unknown means the date was not established. A repository commit date is not a document publication date.

The [guide](../docs/vendor-research.md), [framework comparison](../docs/frameworks.md), and [example catalogue](../docs/examples-and-templates.md) apply these findings. Upstream code and tests were read, not executed.

## Google

ADK documentation source was checked at `google/adk-docs` revision `4d6c4cb59b5f602a50d5c61ea6eb103567dbc6b3`. Old `google.github.io/adk-docs` links redirected to `adk.dev`.

| ID | Official source | Observed document date | Actual read scope | Applied finding |
|---|---|---|---|---|
| G1 | [ADK resumability](https://adk.dev/runtime/resume/) | Unknown | Configuration, invocation IDs, recovery, custom-agent requirements. Custom example partial. | Interrupted tools can execute again. Python support shown from 1.16.0. |
| G2 | [Tool confirmation](https://adk.dev/tools-custom/confirmation/) | Unknown | Boolean and structured confirmation, remote response, known limits. | Database and Vertex session services are unsupported by this feature. TypeScript, Go, Kotlin support experimental. |
| G3 | [Sessions](https://adk.dev/sessions/session/) | Unknown | Lifecycle and selected storage-backend sections. | Session history is not resumable execution. Database connections need compatible drivers. |
| G4 | [Authentication](https://adk.dev/tools-custom/authentication/) | Unknown | Credential guidance, components, selected resume warning. | Protect refresh tokens and bind credentials to authenticated users. Credential service experimental. |
| G5 | [Evaluation](https://adk.dev/evaluate/) | Unknown | Test structure, objectives, selected metrics, defaults, CI advice. | Tool trajectory and response quality need separate checks. |
| G6 | [Managed platform overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale) | Unknown | Entire returned overview. Former Vertex Agent Engine overview redirects here. | Runtime, Sessions, Memory Bank, evaluation, and sandbox services have separate security-support entries. |
| G7 | [Deploy an agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent) | Updated 2026-12-09 | Methods, prerequisites, secrets, identity. Walkthrough partial. | Pin packages. A2A framework deployment is Preview. Source deployment and container deployment have different language contracts. |
| G8 | [Runtime tracing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing) | Updated 2026-12-09 | Concepts, prerequisites, ADK setup. Other frameworks partial. | Content capture includes prompts, responses, and user identifiers. GenAI conventions shown are experimental. |

## Anthropic and Agent Skills

| ID | Official source | Observed document date | Actual read scope | Applied finding |
|---|---|---|---|---|
| A1 | [Harness design for long-running apps](https://www.anthropic.com/research/harness-design-long-running-apps) | Published 2026-03-24. Modified metadata 2026-10-18. | Entire extracted article and appendix. | Test each component's contribution. Later experiments removed resets and sprint structure. Task-specific research, not a portable performance guarantee. |
| A2 | [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) | Published 2025-11-26. Modified metadata 2026-10-18. | Entire extracted article. | Persist explicit requirements and progress. Verify the baseline after restart. Read with A1, not as a permanent requirement for two agents. |
| A3 | [SDK permissions](https://code.claude.com/docs/en/agent-sdk/permissions) | Unknown | First 18,000 extracted characters and complete linked permission SVG source. | `allowed_tools` is not an exclusive capability allowlist. Earlier permission decisions can bypass callbacks. |
| A4 | [SDK sessions](https://code.claude.com/docs/en/agent-sdk/sessions) | Unknown | First 16,000 characters, including continue, resume, fork, and working-directory rules. | Conversation history does not preserve files. TypeScript V2 session API removed in 0.3.142. |
| S1 | [Agent Skills specification](https://agentskills.io/specification) | Unknown | Entire extracted specification. | Progressive loading. Optional scripts, references, assets. `allowed-tools` experimental. |

The original [article audit](article-research.md) remains the record for Abby Sticha's complete article and its fifteen linked or related documents. Those pages were not all fetched again in this refresh.

## Microsoft

| ID | Official source | Observed document date | Actual read scope | Applied finding |
|---|---|---|---|---|
| M1 | [Agent Framework checkpoints](https://learn.microsoft.com/en-us/agent-framework/workflows/checkpoints) | Updated 2026-12-02 | Overview, supersteps, Python entry checkpoints, store choices. | Python 1.13.0 adds entry checkpoints. In-memory, file, and Cosmos stores have different durability. Cosmos install example uses `--pre`. |
| M2 | [Tool approval](https://learn.microsoft.com/en-us/agent-framework/agents/tools/tool-approval) | Updated 2026-12-04 | Python and .NET basic flows, standing approvals, MCP name collisions. | Saved approvals are not bound to a tool instance. Scope sessions and new-tool policy. |
| M3 | [Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) | Updated 2026-12-08 | Agent types and hosted comparison. Later sections partial. | Hosting and SDKs are separate. Copilot-based prompt-agent selection is Preview. |
| M4 | [Hosted agents](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents) | Updated 2026-12-08 | Architecture, identity, isolation, protocol comparison. Later state sections partial. | Runtime identity differs from project identity. Native incoming A2A passthrough is Preview. |
| M5 | [Long-running agent resilience](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/long-running-agent-resilience) | Updated 2026-11-30 | Entire returned page. | Recovery reenters the handler. Stream replay is not deterministic workflow replay. Stored background responses and resilient execution require explicit configuration. |
| M6 | [Copilot Studio architecture](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/architecture-overview) | Updated 2026-11-24 | Lifecycle, component architecture, runtime differences, throughput. | Channels, integration, identity, release process, and downstream limits need separate decisions. |

## OpenAI

SDK source was checked at `openai/openai-agents-python` revision `d26483a82ca86d470f46c90f2a2631f1543c12dc`, source version 0.26.2.

| ID | Official source | Observed document date | Actual read scope | Applied finding |
|---|---|---|---|---|
| O1 | [Human review](https://openai.github.io/openai-agents-python/human_in_the_loop/) | Unknown | Entire extracted page and server-owned example tests. | Authenticate reviewers. Keep approval state on the server. Consume requests atomically. Version pending state. |
| O2 | [Sessions](https://openai.github.io/openai-agents-python/sessions/) | Unknown | First 16,000 characters and source cancellation warning. | Cancellation can leave a completed side effect absent from history. Tool-call IDs are not business operation IDs. |
| O3 | [Tracing](https://openai.github.io/openai-agents-python/tracing/) | Unknown | First 16,000 characters, pinned redaction example and tests. | Tracing/content capture defaults are on. Adding a processor does not remove other exporters. Tracing unavailable under ZDR in reviewed docs. |
| O4 | [Responses background mode](https://developers.openai.com/api/docs/guides/background) and [data controls](https://developers.openai.com/api/docs/guides/your-data) | Unknown | First 16,000 characters of background page and Responses data-controls section. | Persist IDs, verify and deduplicate webhooks, retrieve results. `2h`/`8h` windows public beta. Temporary state rules differ from SDK tracing. |
| O5 | [Guardrails and approvals](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals) | Unknown | Entire extracted page. | Bind approval to actual arguments. Use blocking checks if speculative execution is unacceptable. Automatic-approval snippets are not production policy. |
| O6 | [Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) and [agent evaluations](https://developers.openai.com/api/docs/guides/agent-evals) | Unknown | First 20,000 characters of best practices. Entire short agent-evals page. | Score intermediate choices and final answers. Calibrate graders. Add agents only when evaluations support the change. |
| O7 | [SDK testing at pinned revision](https://github.com/openai/openai-agents-python/blob/d26483a82ca86d470f46c90f2a2631f1543c12dc/docs/testing.md) | Unknown | Test boundaries, `ScriptedModel`, approval testing, live-model distinction. | Scripted tests make no provider calls. Disable tracing to prevent uploads. |
| O8 | [Agent runtimes](https://developers.openai.com/api/docs/guides/agents) and [Agent Builder migration](https://developers.openai.com/api/docs/guides/agent-builder/migrate-from-agent-builder) | Unknown. Shutdown date explicitly 2026-11-30. | Both complete extracted pages. | Separate Agents SDK, Responses API, managed Agents API, and Workspace Agents. Do not recommend retired Agent Builder. |

## Protocols

| ID | Official source | Revision and read scope | Applied finding |
|---|---|---|---|
| P1 | [A2A specification](https://a2a-protocol.org/latest/specification/) and [A2A with MCP](https://a2a-protocol.org/latest/topics/a2a-and-mcp/) | Landing page release 1.0.0. Source `bf2568816656c17ae37eea51fc58699f6c02072b`. Introduction, layered model, operations excerpt, security sections, protocol comparison. Partial. | Agent-to-agent communication and tool access can compose. Neither replaces authorization or durable workflow state. |
| P2 | [MCP 2026-07-28 architecture](https://modelcontextprotocol.io/specification/2026-07-28/architecture) and [specification](https://modelcontextprotocol.io/specification/2026-07-28) | Both extracted pages complete. Source `8ac6f19d8ba53dde4860021ab9e7f3e1187f120f`. Landing modified metadata 2026-11-24. | Self-contained requests. Roots, sampling, logging, dynamic registration deprecated, not removed. Host retains policy and consent. |
| P3 | [MCP security practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices) | First 18,000 characters. Consent, audience and token passthrough, start of SSRF section. Date unknown. | Check token audience. Do not pass client tokens downstream unchanged. Protect redirects and consent. |

## Visual reference research

The research agents inspected the following source structures, not rendered screenshots. The diagram review record separately identifies which actual images the diagram author and host viewed.

| Reference | Source-level lesson | Limit |
|---|---|---|
| [Claude permission flow](https://code.claude.com/docs/en/agent-sdk/permissions) | Numbered checks with shared allow and block paths | The SVG abbreviates bypass behavior. Use surrounding text for semantics. |
| [Foundry hosted-agent architecture](https://learn.microsoft.com/en-us/azure/foundry/agents/media/hosted-agents/hosted-agent-architecture.svg) | Nested service and application ownership, separate storage and identity paths | SVG XML read. Do not copy service lifecycle timings into portable guidance. |
| [MCP architecture](https://modelcontextprotocol.io/specification/2026-07-28/architecture) | Host, client, server, process, and network groups | Mermaid source read. Keep protocol revisions separate. |
| [OpenAI realtime sequence at pinned revision](https://github.com/openai/openai-realtime-agents/blob/94c9e9116b581052655cff7b756cc5e02771cda1/README.md#schematic) | Show the direct path before delegated work | Mermaid source read. Historical model labels are not recommendations. |
| [Copilot Studio architecture](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/architecture-overview) | Separate channels, runtime, and external services | Alt text and explanatory text read, not PNG pixels. |

## Limits

Microsoft organization-authenticated source reads met SAML restrictions. Public pages and public repository files supplied the evidence. No authentication restriction was bypassed.

Some Anthropic direct HTTP reads returned 403. The research tool successfully read the relevant pages through its supported page fetcher. A successful content read is separate from the reproducible HTTP link-check result.

Main-branch source can differ from a released package. Check the installed version, service region, tenant entitlements, and release status before implementation.

No sample was installed or run. No deployment, live model evaluation, tenant entitlement, or production correctness was established. The review does not validate every deeper link or image in the source documents.

Earlier checks of OWASP's `agentic-ai-threats-and-mitigations` page returned HTTP 403 to both the link checker and the page fetcher. The final HTTP check returned 200. All 149 inventoried URLs, including diagram asset URLs, resolved in that final check. The source retains its old content-review date because a successful HTTP request does not mean its contents were reread. The new vendor findings do not rely on that historical page.
