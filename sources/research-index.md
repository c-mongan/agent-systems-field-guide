# Delivery upgrade research index

Reviewed on 2026-12-09. This index covers the delivery extension and the same-day diagram and vendor refresh. Earlier source reviews retain their original dates.

## What was read

| Corpus | Audit record | Scope |
|---|---|---|
| Abby Sticha's December 7 article | [Article inventory](article-research.md) | Entire primary article, including additional resources and related cards |
| Direct substantive links | [Per-source read scopes](article-research.md#3-per-source-coverage-and-what-each-supports) | Eleven distinct linked documents, with repeated URL aliases deduplicated |
| Related cards | [Related inventory](article-research.md#2b-related-article-cards-at-the-foot-of-the-page-read-because-they-match-verification-security-operations) | Four relevant verification, migration, security, and chaos-testing articles |
| Original five frameworks | [Framework source audit](framework-research.md) | Official docs and revision-linked examples. Google ADK is added in the refresh below. Targeted partial reads, not whole documentation sites |
| Four-vendor refresh | [Dated primary-source audit](vendor-refresh-2026-12-09.md) | Google ADK and managed runtime, Anthropic research and SDK, Microsoft Agent Framework and Foundry, OpenAI SDK and Responses, MCP and A2A. Exact read limits recorded. |
| Single-loop refactoring | [Pinned read-scope audit](single-loop-research-2026-12-09.md) | Full kit procedure, steps, scripts, reference loop, and support app. Full companion article. Selected cookbook and SDK examples. Both support entry points exercised offline, not evaluated on a provider. |
| Official example repositories | [Practical catalogue](../docs/examples-and-templates.md) | Pinned examples, setup needs, stale APIs, missing controls, and licensing cautions. Read, not executed except the explicitly recorded single-loop offline smoke runs. |
| Aymen Furter's skills | [Workflow and source provenance](../docs/examples-and-templates.md#skills-and-references) | Complete local pitch, assets, iterate skill files at local-only revision. Public revision differs. No global installation. |
| Ten diagram sheets | [Render and review record](../diagrams/delivery-notes.md), [asset credits](../diagrams/ASSETS.md) | Ten pitches, four rendered review passes each, an extra support correction, and host review of all final PNGs. Editable source and PNG/SVG renders are committed. |
| Reference links | [HTTP check report](reference-link-checks.json) | Public GET status and redirects for URLs outside fenced code in the guide and source audits. No fragment or claim-support verification. |

The eleven linked documents and four related cards are fifteen documents **in addition to the primary article**. Linked prose was followed to the end. The long develop-tests page has repeated language examples that were not all read line by line; its row records the exact limit. Figures and images were not inspected. A deeper sandboxing page was only partially read.

Do not interpret this as an exhaustive recursive crawl. Managed Agents sub-pages, linked vendor studies, and unrelated navigation were not followed. The source audits name these boundaries.

## Same-day refresh

The [dated vendor guide](../docs/vendor-research.md) applies the new findings. It distinguishes model APIs, SDKs, hosted services, protocols, skills, and channel integration.

Important version warnings include ADK confirmation/backend limits, repeated execution during recovery, Agent Builder retirement, Claude V2 session removal, and MCP revision changes. Preview and experimental features are labeled beside the claim.

The source audit includes official visual references. Those research reads inspected SVG or Mermaid source, or page descriptions, not rendered screenshots. The separate diagram review record identifies actual rendered-image inspections.

## What changed because of the sources

| Decision or insight | Applied artifact | Evidence |
|---|---|---|
| Separate agent fit from readiness and start with gaps | [Discovery procedure](../docs/delivery/discovery.md), [design packet](../docs/delivery/design-packet.md) | `delivery-lifecycle` |
| Separate task architecture from platform ownership | [Architecture procedure](../docs/delivery/architecture.md) | `delivery-lifecycle` |
| Lock acceptance before production testing | [Evaluation procedure](../docs/delivery/evaluation.md), release record | `delivery-lifecycle` |
| Keep deterministic work outside model judgment | [Support example](../examples/support-resolution/README.md), existing labs | `tool-contracts`, `scripts-for-determinism` |
| Treat approval, idempotency, budgets, and unknown writes as control logic | [Typed offline dispatcher](../src/agent_field_guide/delivery.py) | Local heuristic design, tested on synthetic fixtures |
| Preserve held-out cases and rescore corrected labels on both sides | [Evaluation procedure](../docs/delivery/evaluation.md) | `agent-eval-design` |
| Make shadow read-only and name release/rollback owners | [Operations procedure](../docs/delivery/operations.md) | `delivery-lifecycle` |
| Distinguish history, durable execution, pause, authority, trace, and eval | [Framework comparison](../docs/frameworks.md) | Page-local evidence IDs with official URLs and revisions |
| Keep verifier integrity separate from passing tests | Evaluation guard below and review process | `verification-integrity` |
| Inspect editable diagram renders through repeated passes | [Diagram workflow](../docs/delivery/diagrams.md), [render notes](../diagrams/delivery-notes.md) | Third-party skill procedure, not research evidence |
| Replace ownership-based agent boundaries with measured benefits and enforced authority | [Single-loop refactoring](../docs/decomposition/single-loop.md), subagent and specialist pages, architecture-review skill | `single-loop-refactoring` |
| Compare outcome cases, writes, neighbors, routes, and missing runs before accepting a fold | [Comparison record](../docs/decomposition/single-loop-record.md) | `single-loop-evaluation` |

## Evidence discipline

Anthropic's lifecycle is official vendor experience, not a controlled study proving the process. Its reported performance figures and linked customer anecdotes are not benchmarks for this repository.

The guide does not adopt proprietary hosting, MCP, or a particular framework as mandatory. Direct functions and APIs remain valid. The support dispatcher is original demonstration code, not copied SDK or payment code.

For autonomous improvement, keep a protected evaluator revision outside the candidate's write scope. Review changes to tests and labels separately, preserve the old evaluation, and rerun both sides when the judging contract changes. Do not prohibit legitimate test maintenance, but do not let an agent raise its score by weakening its judge.

## Reproduce the local evidence

Run the repository verification commands documented in [README](../README.md). Generated diagram source has its own drift check. Framework code is linked upstream, not installed or executed locally. The added single-loop audit records the separate, dependency-free upstream smoke runs.

No live provider benchmark, deployment, production shadow, or real payment run was performed for this upgrade.
