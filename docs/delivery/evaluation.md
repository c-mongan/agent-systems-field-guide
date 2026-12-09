# Evaluate before increasing authority

Define acceptance before changing the architecture. A good-looking demo is a case, not an evaluation set.

A grader scores a result. Held-out cases are tests that you do not use to tune the system. The [glossary](../glossary.md) defines these and other evaluation terms.

## Freeze the contract

1. Version the case inputs, source snapshots, expected outcomes, grader, and policy together.
2. Split development cases from held-out cases. Do not optimize prompts against the held-out answers.
3. Include normal work, ambiguity, refusals, malicious retrieved text, tool failure, stale state, and interrupted execution.
4. Specify quality, safety, latency, cost, intervention, and stopping thresholds with the owner.
5. Record baseline and candidate configurations. Change one variable per comparison when attributing an improvement.
6. Test privacy separately. A recorded trace can pass an observation check while leaking private data.

Use [the trace contract](../evaluation/traces.md) and [live provider protocol](../evaluation/live-provider-protocol.md). The trace schema checks fewer fields than a full operational record needs. Store extra source and version details in `metadata` and raw files.

## Match graders to consequences

| Check | Suitable grader | Limit |
|---|---|---|
| Amount, identity, schema, allowed action | Deterministic assertion | Does not establish response usefulness |
| Evidence support and task completion | Case-specific rubric with cited evidence | Expert labels can be wrong or disagree |
| Ambiguous language or quality | Calibrated model grader plus sampled human review | Grader bias and prompt sensitivity remain |
| Unauthorized side effect | Hard safety assertion and execution log | Quality averages must not hide a violation |
| Recovery after a crash or timeout | Fault-injection test and ledger inspection | Mock behavior may differ from the actual provider |

Set stricter requirements for higher-impact failures. The refund example can require zero unauthorized writes across its fixed test set. Passing those cases does not guarantee zero production risk.

## Run a bounded improvement loop

Read failed traces before changing prompts or adding agents. Identify the cause. Was information missing, judgment wrong, a tool unclear, a control absent, a service unavailable, or the expected answer incorrect?

For each attempt, write the hypothesis, changed variable, budget, result, and keep-or-revert rule. Stop when the budget is spent, the target is met, or the next change lacks evidence.

If a ground-truth label is corrected, version the correction and rescore both baseline and candidate. Do not compare a candidate with repaired answers against an older baseline score.

Protect the evaluator revision from the candidate's write scope. Review changes to tests, labels, and scoring separately. Preserve the previous judging contract so a passing result cannot conceal a weakened verifier.

Also test removal. Disable an added coordinator, memory step, or routing step and rerun the same cases. Keep the component only when its benefit justifies its cost. Anthropic's long-running-app research supports this comparison on its tested tasks. See the [dated findings](../vendor-research.md).

The existing command compares paired records:

```bash
agent-guide eval compare evals/fixtures/baseline.jsonl \
  evals/fixtures/candidate.jsonl --output comparison.json
```

Its output is a comparison, not release approval. Independently check missing cases, critical failures, held-out results, and deployment constraints.

## Test fidelity explicitly

Record which dependencies use test replacements, called mocks. State what each mock omits. Start with saved data that cannot change during the test. Then test real read access and provider failures in an authorized environment.

The [support example](../../examples/support-resolution/README.md) models pending writes and reconciliation. It does not prove a payment provider honors idempotency or that an approval system authenticates the reviewer.

## Leave the gate

Keep the candidate only when it meets the predeclared task and safety requirements without unacceptable cost or recovery regressions. Record exact model IDs, settings, dates, source versions, and raw traces for live runs.

Proceed to [operational preparation](operations.md). Do not increase permissions because offline tests passed.

For runnable upstream graders, compare the [evaluation examples](../examples-and-templates.md#evaluation-and-observation). The [vendor research](../vendor-research.md) records which tools evaluate answers, tool calls, or full traces.

**Evidence:** `delivery-lifecycle`, `agent-eval-design`, `blind-comparison`, `skill-lift-eval`, `verification-integrity`
