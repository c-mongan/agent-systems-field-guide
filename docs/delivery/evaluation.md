# Evaluate before increasing authority

Define acceptance before changing the architecture. A good-looking demo is a case, not an evaluation set.

## Freeze the contract

1. Version the case inputs, source snapshots, expected outcomes, grader, and policy together.
2. Split development cases from held-out cases. Do not optimize prompts against the held-out answers.
3. Include normal work, ambiguity, refusals, malicious retrieved text, tool failure, stale state, and interrupted execution.
4. Specify quality, safety, latency, cost, intervention, and stopping thresholds with the owner.
5. Record baseline and candidate configurations. Change one variable per comparison when attributing an improvement.

Use [the trace contract](../evaluation/traces.md) and [live provider protocol](../evaluation/live-provider-protocol.md). The machine-readable trace schema is smaller than the recommended operational trace. Store richer provenance in `metadata` and raw artifacts. Do not claim the schema enforces every operational field.

## Match graders to consequences

| Check | Suitable grader | Limit |
|---|---|---|
| Amount, identity, schema, allowed action | Deterministic assertion | Does not establish response usefulness |
| Evidence support and task completion | Case-specific rubric with cited evidence | Expert labels can be wrong or disagree |
| Ambiguous language or quality | Calibrated model grader plus sampled human review | Grader bias and prompt sensitivity remain |
| Unauthorized side effect | Hard safety assertion and execution log | Quality averages must not hide a violation |
| Recovery after a crash or timeout | Fault-injection test and ledger inspection | Mock behavior may differ from the actual provider |

Set risk-weighted requirements. A locally chosen refund example can require zero unauthorized writes across its frozen set. That is a gate for those cases, not a guarantee of zero production risk.

## Run a bounded improvement loop

Inspect failed traces before changing prompts or adding agents. Classify each failure as missing information, wrong judgment, tool design, workflow control, platform failure, or incorrect ground truth.

For each attempt, write the hypothesis, changed variable, budget, result, and keep-or-revert rule. Stop when the budget is spent, the target is met, or the next change lacks evidence.

If a ground-truth label is corrected, version the correction and rescore both baseline and candidate. Do not compare a candidate with repaired answers against an older baseline score.

Protect the evaluator revision from the candidate's write scope. Review changes to tests, labels, and scoring separately. Preserve the previous judging contract so a passing result cannot conceal a weakened verifier.

The existing command compares paired records:

```bash
agent-guide eval compare evals/fixtures/baseline.jsonl \
  evals/fixtures/candidate.jsonl --output comparison.json
```

Its output is a comparison, not release approval. Independently check missing cases, critical failures, held-out results, and deployment constraints.

## Test fidelity explicitly

Record which dependencies are mocked and what each mock omits. Start with immutable snapshots. Then test the real read boundary and provider failure semantics in an authorized environment.

The [support example](../../examples/support-resolution/README.md) models pending writes and reconciliation. It does not prove a payment provider honors idempotency or that an approval system authenticates the reviewer.

## Leave the gate

Keep the candidate only when it meets the predeclared task and safety requirements without unacceptable cost or recovery regressions. Record exact model IDs, settings, dates, source versions, and raw traces for live runs.

Proceed to [operational preparation](operations.md). Do not increase permissions because offline tests passed.

**Evidence:** `delivery-lifecycle`, `agent-eval-design`, `blind-comparison`, `skill-lift-eval`, `verification-integrity`
