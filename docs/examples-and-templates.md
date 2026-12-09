# Official examples and templates

Choose one example for a stated requirement. Do not copy a whole multi-agent application to learn one tool call.

All links and revisions in this catalogue were checked on **2026-12-09**. Researchers read the named files or directories. They did not install or run the applications. A pinned link preserves the inspected source. It does not guarantee that the current package or service still accepts it.

The [source audit](../sources/vendor-refresh-2026-12-09.md) records related documentation and limits. Read each repository's license and setup instructions before reuse. Official ownership is not a production security review.

## Start with one agent

| Official repository | Inspected starting point | What you learn | What you must add or check |
|---|---|---|---|
| [Google Agents CLI](https://github.com/google/agents-cli/tree/75e3caa3ef729da3bcde6bf3cb8f572f2bd47f4d/src/google/agents/cli/scaffold/agents/adk_python) | ADK Python application, integration tests, and evaluation templates | Start a bounded agent project with tests | Generated smoke tests check events and text, not domain correctness. `setup` installs integrations. Do not run it without deciding which integrations you want. |
| [OpenAI Agents Python](https://github.com/openai/openai-agents-python/tree/d26483a82ca86d470f46c90f2a2631f1543c12dc/examples/agent_patterns) | Tool use, routing, and approval patterns | Keep the agent loop inside your application | Python 3.10 or later in inspected source 0.26.2. Most model examples need credentials. Check trace export before using private inputs. |
| [OpenAI Agents JavaScript](https://github.com/openai/openai-agents-js/tree/f45a86364826d900910b859f7c2c489741190ecf/examples/agent-patterns) | Deterministic flows, routing, and agents as tools | Compare a fixed flow with model-selected transfer | Check supported Node versions and package versions. Approval examples are not authenticated hosted services. |

Google's former `adk-samples` repository now resolves to [ADK Recipes](https://github.com/google/adk-recipes). The former [Agent Starter Pack](https://github.com/GoogleCloudPlatform/agent-starter-pack/tree/0db0669e17a61c4581075fd0a258b8b8153ac812) says its final release is unmaintained. Use [Google Agents CLI](https://github.com/google/agents-cli) for a new scaffold after reviewing its current setup.

## Workflows and handoffs

A handoff transfers work or context. It does not grant business permission.

| Official source | Inspected example | Important limit |
|---|---|---|
| [OpenAI server-owned approval](https://github.com/openai/openai-agents-python/blob/d26483a82ca86d470f46c90f2a2631f1543c12dc/examples/agent_patterns/human_in_the_loop_server.py) | Save an owner-bound pending call, validate a decision, then consume the request | Single-process CLI simulation. Add authentication, atomic shared storage, retention, and uncertain-write recovery. |
| [Microsoft checkpoint with human review](https://github.com/microsoft/agent-framework/blob/8e27f0fbd203362b30e97ebfd3d332758d6aa736/python/samples/03-workflows/checkpoint/checkpoint_with_human_in_the_loop.py) | Pause for input, save file checkpoints, and restart | Requires a Foundry endpoint, model configuration, and Azure CLI credentials. Protect checkpoint access and stable executor IDs. |
| [A2A hello-world agent](https://github.com/a2aproject/a2a-samples/tree/81e5f1bec7f6e47ff3e48ad4c3d405479337e002/samples/python/agents/helloworld) | Agent Card, request handler, executor, and task store | Uses memory-only task storage. Cancellation is not implemented in the inspected executor. It is not a production gateway. |
| [OpenAI support-agent demo](https://github.com/openai/openai-cs-agents-demo/tree/bd7bfca0f5abf50529370814c3e7c88542011925) | `python-backend/` and `ui/` show support conversations and transfer | Uses in-memory storage. Add tenant separation and restart recovery. |

Compare these with this repository's [offline support example](../examples/support-resolution/README.md). That example tests approval binding, duplicate requests, and unknown write outcomes without a model or payment service.

## Tools and protocols

| Official source | Read or inspect | Use it for | Limit |
|---|---|---|---|
| [Claude SDK hook example](https://github.com/anthropics/claude-agent-sdk-python/blob/57b4e4bec917aa2f040e0c4d904b121759abe55e/examples/hooks.py) | `PreToolUse` path check | Learn how a hook can reject a tool request | Substring matching is not a complete file policy. Test symlinks, path normalization, and permission order for your environment. |
| [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) | Current SDK examples and server quickstart | Implement a protocol-compatible tool server | Repository link checked by date, not implementation-audited in this refresh. Select a release that supports your protocol revision. |
| [MCP reference servers](https://github.com/modelcontextprotocol/servers) | Select one server relevant to your data | Inspect tool schemas and server packaging | Link checked by date. This is not a blanket recommendation to install servers or run them with broad access. |
| [ADK confirmation guide](https://adk.dev/tools-custom/confirmation/) | Confirmation requests and responses | Pause a tool for human input | Current docs exclude database and Vertex session services. Confirmation is not authentication. |
| [Gemini API function calling](https://ai.google.dev/gemini-api/docs/function-calling) | Official API entry point | Start below the agent-SDK layer | Link checked by date. This refresh did not audit the entire page or execute its examples. |

Pin the MCP protocol revision as well as the SDK version. The current reviewed specification is [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). Use the [security guidance](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices) for identity and token handling.

## Skills and references

| Source | Inspected files | Use it for | Limit |
|---|---|---|---|
| [Agent Skills specification](https://agentskills.io/specification) | Directory structure and progressive disclosure | Portable skill packaging | The optional `allowed-tools` field is experimental. It does not create a sandbox. |
| [Anthropic skill template](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/template/SKILL.md) | Minimal name, description, and procedure | Start a small skill | Review the license and any scripts in the selected skill. Do not install the whole repository by default. |
| [Anthropic skill creator](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator) | Procedure and license | Test activation and improve a skill against cases | The skill's process does not replace your acceptance criteria. |
| [Aymen Furter skills repository](https://github.com/aymenfurter/skills) | Local `drawio-pitch`, `drawio-assets`, `drawio-iterate` | Research, resolve licensed assets, and review rendered diagrams | Community workflow, not vendor research. Local skill changes are ahead of the public revision. See provenance below. |

This repository's portable skills live in [`.agents/skills/`](../.agents/skills). Keep product-only options in adapter documentation.

The Aymen workflow used the local checkout at revision `471398bdcfe32bb277489755356bd9d5405bb878`. That revision is not publicly available. Public HEAD was `05d3a379d68c0cb4e03eb59e314752f20a7c476c` when checked. Do not expect the public checkout to contain every local asset-resolver change. The workflow's XML-growth rule is a heuristic, not evidence of diagram quality.

## Evaluation and observation

| Official source | Inspected material | Use it for | Limit |
|---|---|---|---|
| [ADK evaluation](https://adk.dev/evaluate/) | Dataset structure, tool trajectory, and response metrics | Score tool use separately from answers | Choose task-specific criteria. A text-similarity score is not a business-safety check. |
| [OpenAI scripted testing](https://github.com/openai/openai-agents-python/blob/d26483a82ca86d470f46c90f2a2631f1543c12dc/docs/testing.md) | `ScriptedModel` and approval tests | Test control flow without model calls | Disable tracing to avoid uploads. Scripted output does not test model judgment. |
| [OpenAI trace redaction](https://github.com/openai/openai-agents-python/blob/d26483a82ca86d470f46c90f2a2631f1543c12dc/examples/basic/trace_redaction.py) | Application-owned redaction and export | Keep private data out of trace exports | Replace default processors. Drop a batch if redaction fails. Do not log the secret in the exception. |
| [Copilot Studio functional tests](https://github.com/microsoft/CopilotStudioSamples/tree/92254aa1cfa7c885732cbe4e1b424cad05a77e81/testing/functional/PytestAgentsSDK) | CSV cases, multi-turn tests, model grader, report | Test a published Copilot Studio agent | Requires authenticated access and a judge model. One inspected sample answer incorrectly says water is `H3O`. Correct labels and calibrate the sample threshold before use. |
| [Pydantic Evals quickstart](https://github.com/pydantic/pydantic-ai/blob/42505813425d11cb590a73ab7ceb65d47b35f071/docs/evals/quick-start.md) | Cases, datasets, and graders | Add typed evaluation in Python | It is a separate package from PydanticAI. Model judges need credentials and human calibration. |

## Deployment and recovery

Do not run provisioning commands without approval. Samples can create billable resources or expose credentials.

| Official source | Inspected material | What remains your responsibility |
|---|---|---|
| [Google cross-session memory recipe](https://github.com/google/adk-recipes/tree/07efa977fbb342aff4393c474bfebc737ed091c5/core/python/cross-session-memory) | Callback-based memory generation, local setup, managed Memory Bank setup | Local default memory does not survive restart. The recipe is a demonstration, not production code. |
| [Foundry hosted-agent sample](https://github.com/microsoft-foundry/foundry-samples/tree/34a6cdbc803d7da90596064baec149593669a427/samples/python/hosted-agents/agent-framework/responses/01-basic) | Agent application, Responses host, deployment manifest | Cloud cost, runtime identity, permissions, and retention. README and manifest name different tooling extensions. Verify current supported versions. |
| [Microsoft 365 Agents quickstart](https://github.com/microsoft/Agents/tree/0ad4a2a142d9fe5fe2d4a2a4955386a55d5429ae/samples/python/quickstart) | Message loop, authentication, authorization, channel adapter | Memory-only storage, production logging, credential management, and secure hosting. Development tunnels are not production access policy. |
| [Anthropic self-hosted sandbox](https://github.com/anthropics/claude-quickstarts/tree/4a4224bdf0e9cfb3332167b69c90457403813625/managed-agents/self-hosted-sandboxes/docker) | Per-work container and per-session workspace volume | Beta commands and runtime credentials. The sample passes a key into the container. Host isolation does not isolate other sessions that share that key. |

Historical examples can still explain architecture. They need a warning. The inspected [autonomous-coding example](https://github.com/anthropics/claude-quickstarts/tree/4a4224bdf0e9cfb3332167b69c90457403813625/autonomous-coding) imports the older `claude_code_sdk`. The inspected [realtime-agent demo](https://github.com/openai/openai-realtime-agents/tree/94c9e9116b581052655cff7b756cc5e02771cda1) names a historical preview model and lacks route-level authentication and rate limits. Neither is a current copy-and-deploy template.

## Check the links again

```bash
python scripts/check_reference_links.py --refresh --report sources/reference-link-checks.json
```

This command makes public HTTP GET requests. It follows redirects and records failures. It does not validate URL fragments, execute code, or confirm that a page supports a claim.

The [saved report](../sources/reference-link-checks.json) records the observed status, final URL, check time, and referring pages. The inventory includes bare URLs and Markdown links outside fenced code, plus the diagram asset manifest. Without `--refresh`, the command checks saved results against the current inventory without using the network.

The audit includes older source-ledger links and diagram asset URLs. An inherited OWASP page returned HTTP 403 on earlier attempts, then HTTP 200 on the final check. The saved report records that final observation. All 149 inventoried URLs resolved. Availability can change without a source edit.
