# Agent system design packet

Copy this template into your project. Replace each `UNKNOWN` with evidence or keep it as an explicit gap with an owner. Checkboxes record decisions, not certification.

## Task brief

| Field | Your answer |
|---|---|
| Outcome and unit of work | UNKNOWN |
| Task owner and users | UNKNOWN |
| Current manual or code baseline and measurement method | UNKNOWN |
| Why ordinary code, search, or a fixed workflow is insufficient | UNKNOWN |
| Inputs, authoritative sources, and data-access basis | UNKNOWN |
| Allowed output and excluded actions | UNKNOWN |
| Benefit, cost ceiling, and stopping rule | UNKNOWN |
| Representative normal, exceptional, ambiguous, and refused cases | UNKNOWN |
| Discovery gaps, owner, and next evidence check | UNKNOWN |

## Architecture decision record

- **Status and date:** UNKNOWN.
- **Evidence inspected:** UNKNOWN. Include trace and case IDs.
- **Baseline design:** UNKNOWN.
- **Candidate design:** UNKNOWN.
- **Chosen boundaries:** UNKNOWN. Map judgment, code, references, tools, control flow, and permissions separately.
- **State owners:** UNKNOWN. Identify the conversation, evidence, checkpoint, approval, and side-effect stores.
- **Tradeoff and rejected alternatives:** UNKNOWN.
- **Change hypothesis and frozen comparison:** UNKNOWN.
- **Keep-or-revert rule:** UNKNOWN.

## Tool and data contracts

Repeat this table for each tool, including read tools.

| Contract field | Your answer |
|---|---|
| Name, purpose, schema version, and owner | UNKNOWN |
| Input and output types, units, maximum sizes | UNKNOWN |
| Evidence provenance, snapshot identity, and freshness | UNKNOWN |
| Authentication, tenant binding, and allowed caller | UNKNOWN |
| Read-only or write, exact effect, and downstream effects | UNKNOWN |
| Approval source, payload binding, expiry, and revocation | UNKNOWN |
| Timeout, cancellation, retry, and rate-limit policy | UNKNOWN |
| Idempotency scope and conflicting-key behavior | UNKNOWN |
| Pending, completed, failed, and uncertain-result handling | UNKNOWN |
| Redaction, retention, access, and deletion | UNKNOWN |
| Fault tests and acceptance assertions | UNKNOWN |

## Shared platform responsibilities

Record a named owner and evidence for identity, secret storage, isolation, tenancy, persistence, dispatch, tracing, deployment, and incident handling. Mark a dependency as not applicable with a reason rather than inventing infrastructure.

## Evaluation contract

| Field | Your answer |
|---|---|
| Versioned cases and immutable data snapshot | UNKNOWN |
| Development and held-out split | UNKNOWN |
| Ground-truth authority and correction history | UNKNOWN |
| Deterministic graders and rubric-based graders | UNKNOWN |
| Human calibration and disagreement resolution | UNKNOWN |
| Task-quality threshold and measurement method | UNKNOWN |
| Critical safety conditions that block release | UNKNOWN |
| Latency, cost, retries, tool-call, and intervention budgets | UNKNOWN |
| Exact model, settings, instructions, tools, and grader revisions | UNKNOWN |
| Raw trace location, redaction, and retention | UNKNOWN |
| Mock fidelity and missing deployment evidence | UNKNOWN |
| Improvement budget and keep-or-revert decision | UNKNOWN |

## Release and operations record

- [ ] Code, prompt, model, policy, and evaluation revisions are recorded.
- [ ] Real permissions and dependency failure modes have been tested.
- [ ] Read-only shadow is enforced outside model instructions.
- [ ] Shadow disagreements and residual risks have named dispositions.
- [ ] Allowed cohort, actions, amounts, and observation period are written.
- [ ] Monitors have thresholds, destinations, and an on-call owner.
- [ ] Stop-new-work, stop-dispatch, and in-flight behavior are understood.
- [ ] Rollback and uncertain-write reconciliation have been rehearsed.
- [ ] The human fallback and operating procedure match current behavior.
- [ ] A named owner has signed off on this exact scope and date.

**Decision:** UNKNOWN. Record approve, reject, or investigate, with approver identity and evidence. Do not have a model manufacture the human sign-off.

## Change log

Record the date, changed requirement or evidence, owner, affected artifacts, invalidated approvals, and required re-evaluation. A new model or policy is a new evaluated configuration.
