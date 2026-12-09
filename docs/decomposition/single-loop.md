# Refactor a multi-agent system toward one loop

Use this path when a router sends work to domain agents and handoffs lose facts, repeat lookups, or add cost. Keep separate agents when evidence supports them. Fewer agents is not the acceptance criterion.

One loop means one main model context chooses the next action, receives tool results, and writes the reply. A bounded worker can still run in a separate context.

This procedure adapts Anthropic's [folding guidance](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop) and [single-agent-loop kit](https://github.com/anthropics/single-agent-loop-kit/tree/c43796287b83bec847db923f07131d1cc8de750d). Both were checked on 2026-12-09. The kit is an **unmaintained reference implementation**, not an SDK or a production template. **Evidence:** `single-loop-refactoring`.

## 1. Inventory the current system

Record each router, worker, and external agent in the [comparison record](single-loop-record.md). Include its owner, prompt, tools, permissions, model, input context, output, callers, and evaluation cases.

Read representative traces. Mark traffic and context estimates as inferred when traces are missing. Record which facts must survive each handoff. Do not fetch production data without authorized access.

Choose a proposed result for each agent:

| Result | Evidence to look for | Change to test |
|---|---|---|
| Fold | A procedure and API calls need no separate context | Put judgment in a skill, optional facts in references, and exact work in tools |
| Merge | Two agents share data or repeatedly consume each other's output | Combine one pair and remove the intermediate summary |
| Call as a tool | Large independent context, parallel research, independent checking, or measured instruction/tool conflict justifies a worker | Keep a bounded worker with required inputs and a checked result. The main agent keeps the conversation |
| Keep the handoff | The agent must conduct its own user conversation, or an external owner controls the service | Preserve the boundary and record what the main agent learns when control returns |

These are candidates, not automatic decisions. Team ownership, persona, a long prompt, or many tools does not by itself justify a separate loop.

Before keeping a large-context worker, try a narrower search, filter, or paginated tool result. Before splitting tool sets, test clearer descriptions and deferred tool discovery.

Preserve real authority boundaries. Folding must not give the main process credentials or data that it must not hold. Enforce identity, record access, and write permissions in code. A separate prompt is not access control. See [specialist agents](../primitives/specialist-agents.md).

## 2. Establish the baseline

Use the team's existing end-to-end evaluation. Grade the requested result and permitted changes, not the name of the selected agent. Routing remains a diagnostic while routes exist.

Freeze cases, data, model ID, settings, grader, permissions, retry policy, and run count. Record the source commit and configuration for each side. If the grader changes, rescore or rerun both sides.

Require a safe test entry point and an owner who can define correct outcomes. If either is missing, stop at the inventory. Do not migrate an unscorable production system.

Cover every affected chain and its final outcome. Add cases for lost rules, incomplete lookups, ambiguous requests, unwanted writes, missing identifiers, tool errors, and multi-turn work. Run the added cases on the unchanged system first.

Set acceptable quality, safety, and cost changes before editing. Include per-domain failures and unexpected writes. An aggregate improvement cannot excuse an unauthorized action.

For model calls, authorize the tasks and repetitions before spending. Start with a light and a heavy probe. Estimate the full run from observed usage. Include worker usage and retries. Do not infer money from tokens without the actual prices.

## 3. Change one boundary

Start with a low-risk candidate with good coverage. A tightly coupled, high-traffic pair can be a useful first merge. Keep the old implementation available for rollback.

For a fold, sort the old prompt by responsibility:

| Old content | New location |
|---|---|
| Domain procedure and judgment | An on-demand skill, if it adds value |
| Policies, definitions, and specifications | A reference or lookup tool |
| Required checks, identity, approvals, and limits | Executable tool or workflow checks |
| Exact API sequences and payload assembly | Code behind a tool |
| Persona, redundant routing, and obsolete model instructions | Remove after checking the requirement |

Do not create a skill when tools alone suffice. Group related API calls by the user's task when their sequence is mechanical.

Remove the old route from prompts, schemas, target lists, **and executable dispatch** in the candidate. A hidden but callable path is not a removed capability. Preserve rollback through version control, not a second reachable route.

For a kept worker, require typed fields for identifiers and other essential facts. Validate the returned conclusion, evidence, actions, confidence, and caveats. Missing or invalid output must be an explicit error or an unverified result. Never use malformed output to authorize a write.

Carry caveats into the final reply. Check claims against source data where available. Record when the main agent can inspect only the worker's own evidence.

Test moved controls directly without a model. Try a denied write, a wrong owner, missing fields, an undeclared tool, and an invalid worker result. A model that never attempts a forbidden call does not prove that the tool refuses it.

## 4. Compare the candidate with the last kept version

Run the same cases on both versions. Use repeated paired runs for model decisions. Keep failed and unscored requests visible. Save new reruns under new names and run each side on its own code revision.

Fill in the [comparison record](single-loop-record.md). Compare task completion, per-case changes, actual writes, model calls, input and output tokens, latency, failures, and changed routes.

Inspect the traces for every regression and unexpected route change. Also inspect passing chain cases and neighboring domains that share tools. A fold can let the main agent answer a shipping question from an order record that lacks the delivery date.

If a difference appears in one repetition without a clear cause, label the result inconclusive. Authorize more paired repetitions before deciding. Missing usage, absent traces, or uncovered cases are limits, not zeroes.

For a new skill, compare the affected cases with and without its body while keeping the tools fixed. If the skill adds no value, test the full suite without it before removing it. A changed catalogue can affect unrelated tasks.

Keep the change only when it meets the agreed quality, safety, and cost limits. Otherwise fix one cause as a new variant or revert. Delete unused implementation after the keep decision. If deletion changes anything the model can reach, evaluate that change too.

## 5. Maintain the simpler system

Assign one owner to the main prompt and shared evaluation. Domain teams can own skills, tools, and their domain cases without owning separate agents.

Review overlapping descriptions and unused skills. Repeat the with-skill comparison after a model upgrade. Keep completion checks and mandatory approvals. Remove redundant model review rituals only when the frozen evaluation supports removal.

Anthropic's [December harness audit guidance](https://claude.dev/blog/unhobbling-agent-harnesses/) distinguishes redundant reviews from checks that enforce boundaries. Its illustrative support-desk results do not predict your system's savings. **Evidence:** `harness-simplification`.

## Try the official support-desk example

Read the pinned [RUNBOOK](https://github.com/anthropics/single-agent-loop-kit/blob/c43796287b83bec847db923f07131d1cc8de750d/examples/support-desk/RUNBOOK.md) and [example README](https://github.com/anthropics/single-agent-loop-kit/blob/c43796287b83bec847db923f07131d1cc8de750d/examples/support-desk/README.md).

The fictional example supplies a router, six domain agents, a deterministic backend, and nineteen outcome cases. Its proposed end state folds returns and account work, combines order and shipping lookups, retains diagnostics as a tool, and preserves the insurer handoff.

This table describes the example's design, not an accepted migration result:

| Component | Candidate | Reason to test it |
|---|---|---|
| Orders and shipping | Merge, then fold, or fold the thin pair together | Shipping needs the tracking ID from the order |
| Returns | Skill plus guarded tool | Policy must be enforced before creating a return |
| Account | Tools without a skill | Little procedure remains. The tool can omit the full address |
| Diagnostics | Bounded worker tool | The main context does not need the long device log |
| Claims | Keep the user handoff | The fictional insurer owns the conversation and claim record |

Diagnostics is not a permanent exception. Filtering the device log could remove the reason for its separate context.

After obtaining the pinned checkout, these commands exercise both versions without credentials or paid calls:

```bash
cd single-agent-loop-kit/examples/support-desk
KIT_MODEL=fake python3 evals/run_eval.py --variant smoke-before
KIT_MODEL=fake python3 evals/run_eval.py --variant smoke-after --app single_loop
```

Each run should report nineteen tasks and zero harness errors. These commands were observed on 2026-12-09. The keyword stand-in is **not scored as model-quality evidence**. It cannot prove a newly added route works. Test that route with scripted calls first.

The pinned [recorded-run explanations](https://github.com/anthropics/single-agent-loop-kit/tree/c43796287b83bec847db923f07131d1cc8de750d/examples/support-desk/example-run) document two limited historical runs. The first fold exposed an incomplete neighboring lookup. The later tool conversion required extra repetitions before a decision. Those runs do not establish that the finished single-loop example wins.

To inspect their recorded before-and-after comparisons, run these from the example directory:

```bash
python3 ../../skill/scripts/compare.py example-run/results baseline v1 --metric task_complete
python3 ../../skill/scripts/compare.py example-run/as-tool/results baseline v1 --metric task_complete
python3 ../../skill/scripts/compare.py example-run/as-tool/results baseline-t01-t10 v1-t01-t10 --metric task_complete
```

These are upstream records, not new provider runs by this guide. Read their dates, changes made after recording, case gaps, and configuration limits before interpreting the output.

The kit's [scripts](https://github.com/anthropics/single-agent-loop-kit/tree/c43796287b83bec847db923f07131d1cc8de750d/skill/scripts) help with traffic, coverage, estimates, and comparison:

- `coupling_map.py` identifies adjacent calls. Co-occurrence suggests a candidate, not a causal benefit.
- `chain_coverage.py` groups agents as sets. It cannot prove order or data transfer. Use `--min-traces 1` to include rare observed chains, then inspect the cases.
- `estimate.py` estimates tokens from measured rows. It excludes the coding assistant's own usage.
- `compare.py` reports scores, writes, routes, and errors. Select the metric explicitly. Check expected case and repetition counts yourself.

Do not use the comparison script's exit status as a release decision. Even with `--fail-if-worse`, a per-case regression can coexist with an unchanged aggregate. Missing metadata and harness errors need separate checks.

The [reference loop](https://github.com/anthropics/single-agent-loop-kit/blob/c43796287b83bec847db923f07131d1cc8de750d/reference_loop/loop.py) shows skill loading, deferred tools, bounded batches, a write callback, and an optional verifier. Independent reads run in parallel. Writes run serially after reads. Dependent calls require separate batches.

Its token accounting observes usage after model responses. It is not a hard provider spend reservation. Nested workers must report usage through `charge()`. The approval callback is not authentication, durable approval storage, or replay protection. Compare with this guide's [offline support controls](../../examples/support-resolution/README.md) before adapting it.

## Reconcile this with the subagent guidance

The [subagent](../primitives/subagents.md) and [specialist](../primitives/specialist-agents.md) pages describe available boundaries. They do not require one agent per domain or team.

Earlier wording treated a compact result, a different tool set, or recurring responsibility as sufficient reasons to consider another agent. Those properties alone do not show a benefit. Use measured context savings, independent work, observed tool conflict, or an enforced authority requirement instead.

Anthropic's fold default applies to thin domain agents without those benefits. It does not remove independent verification, genuinely parallel research, or a separately controlled service. Keep or revert on the shared evaluation.

For another implementation to compare, use the [selected Anthropic examples](../examples-and-templates.md#simplify-an-existing-agent-system). The [source audit](../../sources/single-loop-research-2026-12-09.md) records exact read and execution limits.

**Evidence:** `single-loop-refactoring`, `single-loop-evaluation`, `harness-simplification`, `subagent-isolation`
