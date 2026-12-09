# Anthropic single-loop research audit

Access date: **2026-12-09**. This audit supports the [refactoring procedure](../docs/decomposition/single-loop.md), [comparison record](../docs/decomposition/single-loop-record.md), and updated agent boundaries.

## Primary sources and revisions

| Evidence source | Pinned source or dated page | Read scope |
|---|---|---|
| `anthropic-single-loop-kit` | [Release revision c43796287b83bec847db923f07131d1cc8de750d](https://github.com/anthropics/single-agent-loop-kit/tree/c43796287b83bec847db923f07131d1cc8de750d) | README, complete `skill/SKILL.md`, all six `skill/steps/00-audit.md` through `05-upkeep.md`, all four `skill/scripts/` files, all seven templates, and complete `reference_loop/loop.py` |
| `anthropic-fold-subagents` | [Building agents: When to fold subagents into your main agent loop](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop), Diane Sarkis, 2026-10-22 | Entire article text through its conclusion and related-resource footer. Two consecutive fetch chunks. Figures and animations were not inspected |
| `anthropic-unhobbling` | [Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/), 2026-12-08 | Entire article body through its final recommendation. Figure captions read, images not inspected. Linked prompting pages and benchmark implementation not audited |
| `anthropic-workflow-cookbooks` | [Cookbook revision 8ad5de647d4f0f50c95d74aabc8aa20a3f70cdd3](https://github.com/anthropics/claude-cookbooks/tree/8ad5de647d4f0f50c95d74aabc8aa20a3f70cdd3/patterns/agents) | Complete agent-pattern README and `util.py`. All Markdown and code cells of `basic_workflows.ipynb`, `orchestrator_workers.ipynb`, and `evaluator_optimizer.ipynb`. Saved notebook outputs and other notebooks not reviewed |
| `anthropic-minimal-loop` | [Quickstarts revision 4a4224bdf0e9cfb3332167b69c90457403813625](https://github.com/anthropics/claude-quickstarts/tree/4a4224bdf0e9cfb3332167b69c90457403813625/agents) | Complete `agents/README.md` and `agents/agent.py`. Imported history, connection, and tool helpers were not audited in this revision |
| `anthropic-research-sdk-demo` | [SDK demos revision 826b268506a5f3707623c9e6140b200befcbebae](https://github.com/anthropics/claude-agent-sdk-demos/tree/826b268506a5f3707623c9e6140b200befcbebae) | Complete root README, research README, research `agent.py`, and `hello-world-v2/README.md`. Imported trackers, research prompts, and other apps not audited |

Repository metadata, the release commit, and selected files were retrieved from GitHub. These were public, unauthenticated source reads. No logins, paid model calls, cloud provisioning, or integration installs were needed.

## Support-desk coverage

At the pinned kit revision, the complete working example read included:

- `README.md`, `RUNBOOK.md`, and `ANSWER-KEY.md`;
- both package entry points;
- `app/backend.py`, `fake_model.py`, `llm.py`, `orchestrator.py`, `subagents.py`, and `tools.py`;
- all seven `app/prompts/` files;
- `single_loop/agent.py`, `customer.py`, `system.md`, `diagnostics_agent.md`, and the returns skill;
- all nineteen `evals/golden.jsonl` cases, the older routing set, and `evals/run_eval.py`;
- both `example-run/` explanations, their complete `PLAN.md` files, and both recorded implementation diffs.

The archived result rows and available `run.json` files were retrieved to run all three documented historical comparison commands. The comparison output was read. The per-task archived raw traces were **not** read or independently regraded. The synthetic traffic generator and full trace export were not audited. The inventories were retrieved, but not separately reviewed line by line. Upstream tests were not run.

The existing guide's earlier source research remains valid within its recorded scope. This is a focused addition, not a reread of every Anthropic repository.

## What ran

Both unmodified example entry points ran with `KIT_MODEL=fake`, one repetition of each of the nineteen cases. Each reported **zero harness errors**. They used the downloaded pinned source and the local Python interpreter. No dependency installation was needed.

These are offline plumbing checks. The stand-in follows fixed keyword rules and estimates tokens from text length. Its grades, token totals, and timings are not provider observations and were not used to recommend an architecture.

All three `compare.py` commands in the guide also ran against the upstream archived rows. This reproduced report generation, not the historical provider calls. No new provider evaluation was performed.

The upstream records describe two historical runs on `claude-opus-5`, dated October 8 and 9. They cover one returns fold and one diagnostics tool conversion. They do not cover the finished `single_loop/` app, the merge or upkeep procedures, or the latest wording of the kit.

The first record documents edits to the fictional retailer's name after recording. Its original twelve-case evaluation omitted the account-to-returns chain and did not finish the with-skill test. The second started with seventeen cases and left two diagnostics gaps open. Its extra repetitions covered only two cases.

Those limits make the records useful failure examples, not evidence that one loop universally wins. This guide does not publish a new live benchmark or import their numeric savings as its own.

## Findings applied to the guide

| Finding | Application | Evidence |
|---|---|---|
| Thin domain agents often need skills and tools rather than separate contexts | Four-way decision table and portable architecture-review procedure | Kit audit and companion article |
| Team ownership, persona, prompt length, and catalogue count alone are weak boundaries | Tightened subagent, specialist, and scorecard advice | Kit `00-audit.md` |
| Filtering a large tool result can remove the need for a worker | Diagnostics alternative in the worked path | Kit answer key and audit |
| New main-agent tools can affect neighboring domains | Inspect passing chain cases, changed routes, and shared-tool tasks | Kit fold step, historical reports, and companion article |
| Outcomes must remain comparable when routes disappear | Frozen task completion, write checks, explicit per-case regressions | Kit baseline and comparison script |
| Repeated execution, authority, and verification remain code responsibilities | Preserve write controls, explicit failures, and independent verification | Reference loop and boundary controls in the example |
| Model improvements can make old instructions redundant | Rerun skill comparisons and evaluate removal after model changes | Upkeep step and unhobbling article |

These official recommendations are not controlled evidence for every model or workload. The guide's keep-or-revert gate remains necessary.

## Limits worth checking before reuse

The reference loop serializes writes after parallel reads. It cannot infer dependencies between calls in one batch. Its token budget is observed after usage, not reserved before the provider call. Nested tools must report usage themselves.

The write callback does not implement reviewer authentication, durable approval, atomic consumption, or idempotency. The example's convenience entry point permits every write for evaluation. Do not copy that default into a service.

`chain_coverage.py` groups agents as sets and unions agents across a task's repetitions. It does not prove execution order or that one repetition preserved each handoff. Its default minimum of two production traces can omit a rare chain. The guide recommends a minimum of one plus manual outcome inspection.

`compare.py` compares common scored IDs and reports omitted rows separately. It can report an overall hold despite a per-case regression. Its exit status is not a complete safety or release gate. The guide requires explicit expected counts, model/configuration matching, and review of errors and writes.

The minimal quickstart and evaluator-optimizer notebook have unbounded loops in the inspected code. The orchestrator-workers notebook runs workers sequentially despite its class description. Their educational intent is not a performance result.

The SDK research demo uses `permission_mode="bypassPermissions"` and model aliases. Its README and Python entry point use different hook syntax. The root README limits the demos to local development.

The SDK demo's V2 README still describes `unstable_v2_*`. The earlier [dated SDK audit](vendor-refresh-2026-12-09.md) records removal of that API. The V2 directory is not recommended as a current setup path.

The kit is Apache-2.0. The cookbook and quickstarts report MIT licensing. The SDK demos README states MIT, while GitHub repository metadata did not identify a license file. Confirm the applicable license before copying that demo. This guide links to the sources and uses original synthesis. It does not vendor their code.

## Deliberate scope decisions

No eleventh diagram was added. The four-row decision table expresses the new decision without changing the existing diagram suite.

No provider, framework, or duplicate evaluation runner was added. The kit supplies a bounded upstream practice exercise. This repository's frozen labs remain deterministic structural evidence, not measurements of the migration's effect on a model.

Anthropic's article often describes MCP tools. This guide retains direct functions and APIs where a protocol is unnecessary. The relevant requirement is a checked capability boundary, not MCP adoption.
