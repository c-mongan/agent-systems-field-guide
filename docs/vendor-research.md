# Official workflow guidance checked on 9 December 2026

This page records a dated review, not a claim that every vendor page was found. All capability claims below were checked on **2026-12-09**. APIs and service limits are version-sensitive.

The [source audit](../sources/vendor-refresh-2026-12-09.md) records URLs, document dates, read scope, and source revisions. No provider example was run. Use the [glossary](glossary.md) for unfamiliar terms.

## Separate the layers

| Layer | Job | Examples |
|---|---|---|
| Model API | Generate a response or request a tool call | Gemini API, OpenAI Responses API |
| Agent SDK | Run the agent loop inside your application | Google ADK, Claude Agent SDK, Microsoft Agent Framework, OpenAI Agents SDK |
| Hosted service | Run or manage an application under a service contract | Google's managed agent runtime, Foundry Agent Service |
| Protocol | Define how separate components communicate | MCP, A2A |
| Skill | Package a procedure and supporting files | Agent Skills |
| Channel integration | Connect users and messages to an application | Microsoft 365 Agents SDK, Copilot Studio channels |

These are different responsibilities. A hosted runtime can run an SDK application. A skill can use tools exposed through MCP. Neither combination removes your permission checks. These distinctions follow the official sources in the audit. They are not a requirement to adopt all six layers.

## Google

**Official, checked 2026-12-09.** ADK separates session storage from resumability. Resumability restores completed progress, but an interrupted tool can run again. The docs describe at-least-once tool execution, not exactly-once business effects. Add duplicate protection to write tools. Sources G1 and G3.

Tool confirmation pauses a call for a response. The reviewed documentation explicitly excludes `DatabaseSessionService` and `VertexAiSessionService` from this confirmation feature. Do not design a persistent approval process by assuming every session backend supports it. Confirmation is experimental in TypeScript, Go, and Kotlin. Source G2.

ADK evaluation can score tool use and the final response separately. Exact trajectory checks and model-based scores answer different questions. Source G5.

The old Vertex Agent Engine overview redirects to Google's Gemini Enterprise Agent Platform scale documentation. Runtime, Sessions, Memory Bank, evaluation, and sandbox services have separate limits. The deployment page marks A2A framework deployment as **Preview**. Message-content tracing is separate from basic telemetry and needs a privacy decision. Sources G6 to G8.

Start with the [Google examples](examples-and-templates.md#start-with-one-agent). The old Agent Starter Pack is unmaintained and points to Google Agents CLI. Do not start a new project from it without an explicit maintenance decision.

## Anthropic

**Official research, checked 2026-12-09.** The long-running-app experiments support testing each added coordination component. Later experiments removed context resets and sprint structure when those components no longer helped. Their reported gains belong to those tasks and models. They are not benchmarks for this guide. Sources A1 and A2.

**Official SDK guidance, checked 2026-12-09.** Saving a session preserves conversation history, not working files or an external action ledger. Forking a session does not isolate a shared working directory. The experimental TypeScript V2 session API was removed in SDK `0.3.142`. Use current session documentation, not the old V2 demo. Source A4.

Tool permission checks run in an order. An earlier approval can bypass `canUseTool`. `allowed_tools` pre-approves tools. It is not an exclusive list of every tool the process can use. Test the exact permission mode and hooks in your SDK version. Source A3.

Agent Skills package instructions and resources. The specification's `allowed-tools` field is **experimental**. The host still needs to enforce permissions. Source S1.

**Official migration guidance, checked 2026-12-09.** Anthropic's single-loop kit tests fold, merge, bounded worker tools, and retained handoffs against one outcome evaluation. It does not claim that every system should use one loop. Use [the refactoring procedure](decomposition/single-loop.md) and its [pinned source audit](../sources/single-loop-research-2026-12-09.md). The kit is an unmaintained reference.

The December 8 [harness-simplification article](https://claude.dev/blog/unhobbling-agent-harnesses/) recommends testing removal of obsolete prompts and mandatory delegation. It retains completion checks, approvals, and boundary-enforcing tools. Do not turn its illustrative cost results into expected savings for your application. **Evidence:** `single-loop-refactoring`, `harness-simplification`.

Use the [skill templates](examples-and-templates.md#skills-and-references) and [tool examples](examples-and-templates.md#tools-and-protocols). Review the beta commands and credential exposure in self-hosted sandbox samples before deployment.

## Microsoft

**Official, checked 2026-12-09.** Agent Framework is an SDK. Foundry Agent Service is a hosted platform. Microsoft 365 Agents SDK connects channels and messages. Copilot Studio is a separate application-building environment. Choose each layer for a stated requirement. Sources M1 to M6.

Agent Framework workflow checkpoints save execution state. Resume requires stable workflow and executor identities. Standing tool approvals can match a replacement tool with the same name. Scope saved approvals to a stable session and tool policy. Sources M1 and M2.

Foundry separates background work, handler recovery, and output-stream replay. Recovery enters the handler from its beginning. It does not restore the Python call stack or establish that a payment already completed. Write recovery-safe handlers and check uncertain actions. Source M5.

The reviewed Foundry docs mark native incoming A2A passthrough and Copilot-based prompt-agent selection as **Preview**. Runtime identity, infrastructure identity, and end-user delegation are separate. Check each permission path. Sources M3 and M4.

Copilot Studio guidance includes channels, integration, identity, release management, and analytics. Capacity limits also apply to connectors and downstream systems, not only model calls. Source M6.

Use the [workflow samples](examples-and-templates.md#workflows-and-handoffs) and [hosting samples](examples-and-templates.md#deployment-and-recovery). Do not treat a sample's judge threshold as validated acceptance criteria.

## OpenAI

**Official, checked 2026-12-09.** Agents SDK runs inside your application. Responses API supplies response and tool-call integration. The current agent guide also describes a separate managed Agents API. These are not interchangeable packages. Agent Builder shut down on **2026-11-30**. The migration guide describes SDK and Workspace Agent paths. Source O8.

Keep pending approval state on the server. Authenticate the reviewer, check ownership, and consume the approval request atomically. Bind approval to the actual arguments. Changed arguments require a new decision. An approval does not prevent duplicate business effects by itself. Sources O1 and O5.

SDK tracing and sensitive-content capture are on by default in the reviewed version. Adding a redaction processor does not replace the default exporter. Use an application-owned exporter that drops data when redaction fails. Do not log the secret in the error. Source O3.

Responses background mode needs saved response IDs, verified webhook signatures, duplicate-delivery handling, and result retrieval. It does not run your whole business workflow durably. The reviewed `2h` and `8h` scheduling windows are **public beta** on listed models. Their data-retention terms differ from SDK tracing. Do not apply one product's Zero Data Retention rule to another. Source O4.

Evaluate intermediate tool choices and final outcomes. Include adversarial cases and compare automatic graders with reviewed human labels. The SDK's scripted-model tests make no model calls. Those tests prove control behavior, not model judgment. Sources O6 and O7.

Use the [server-owned approval example](examples-and-templates.md#workflows-and-handoffs) and [redaction example](examples-and-templates.md#evaluation-and-observation).

## Protocol revisions

**Specification, checked 2026-12-09.** The MCP `latest` link resolved to revision **2026-07-28**. That revision describes self-contained requests and lists roots, sampling, logging, and dynamic client registration as deprecated. Deprecated does not mean removed. Do not mix the 2025 session sequence with the 2026 architecture. Source P2.

The A2A specification page identifies release **1.0.0**. A2A connects independently operated agent services. MCP exposes tools and context. Neither protocol implements your business permissions or durable action ledger. The specifications can be used together. Sources P1 and P2.

## Apply the findings

1. Record the SDK, protocol, checkpoint schema, model, and skill revisions in the [design packet](delivery/design-packet.md).
2. Test a crash after a write commits but before its receipt is saved.
3. Test a wrong reviewer, stale approval, changed payload, and reused operation key.
4. Test trace privacy separately from trace presence.
5. Keep an added component only when the same evaluation cases show enough benefit.

These are local acceptance recommendations. They do not claim that this repository has deployed any vendor service.

**Evidence:** `vendor-recovery-2026`, `vendor-approval-2026`, `vendor-evaluation-2026`, `protocol-revisions-2026`
