# Apply the delivery gates to incident response

Use the existing [incident-response example](../../examples/incident-response/README.md) to design a read-only investigator. This walkthrough adds a delivery contract without pretending a deterministic correlation script is an autonomous operator.

## Select and discover

The unit of work is one incident packet. An on-call engineer wants a supported leading failure boundary and a safe next diagnostic action.

The baseline is a timestamped event filter plus human investigation. Ask the owner whether that is already sufficient. Add model synthesis only if a frozen comparison improves evidence use or explanation.

Collect a normal incident, an empty packet, a database failure, conflicting signals, and an incident where the upstream provider is unknown. Use redacted snapshots with event and request IDs.

## Design and prototype

The existing script joins events and selects a leading boundary. It does not call production systems or establish an upstream root cause.

| Contract | Decision |
|---|---|
| Input | Versioned incident packet with event IDs and timestamps |
| Exact work | Correlation and deterministic boundary selection |
| Optional model judgment | Explain alternatives and propose the next diagnostic check |
| Authority | Read-only. No restart, rollback, traffic change, or customer notification |
| State | Input snapshot and trace retained under incident access policy |
| Escalation | On-call engineer owns ambiguous or insufficient evidence |

Run the existing script:

```bash
python examples/incident-response/run.py \
  examples/incident-response/fixtures/input.json
```

Compare its output with the committed expected file. The result is structural evidence under supplied inputs, not a live incident diagnosis.

## Evaluate

Require each factual sentence in a future model report to cite packet evidence. A provider timeout does not establish a provider outage. Require "unknown" when evidence cannot identify the upstream cause.

The existing tests cover the frozen output, an empty packet, and a database boundary. They do not establish all proposed deployment criteria. Add conflicting-event, stale-log, malicious-log-text, missing-component, and source-outage cases before live use.

Choose task-specific thresholds with the incident owner. Safety acceptance includes zero remediation tool calls because the investigator has no remediation capability.

## Prepare and operate

Shadow against approved incident packets using read-only log access. Compare with the actual on-call investigation and reconcile disagreements. Measure evidence support, intervention rate, time to useful next check, and retrieval cost.

Before release, name the on-call owner, retention policy, stale-data warning, failure alert, and disable mechanism. Missing evidence should create an escalation, not a confident conclusion.

If automated remediation is later requested, treat it as a new authority boundary. Add an exact action contract, approval, idempotency, fault tests, rollback, and a separate release decision. A successful read-only investigator does not authorize remediation.

**Evidence:** `delivery-lifecycle`, `start-single-agent`, `skill-v-workflow`
