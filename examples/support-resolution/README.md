# Support resolution with a controlled write boundary

Build a support assistant that proposes a refund without receiving refund authority. This example supplies the proposal as a frozen fixture. It executes no model, network request, or real payment.

![Support authority boundary](../../diagrams/support-authority.png)

## Task and constraints

The synthetic shop wants help interpreting support evidence. A person still owns policy exceptions and approves each exact refund.

The task is one EUR refund proposal for one account snapshot. The current fixture proposes 2,500 cents against a 5,000-cent refundable balance. These are local test values, not recommended business thresholds.

The simpler baseline is ordinary code plus a human support queue. Add model judgment only if evaluation shows that evidence interpretation or drafting improves the task. Do not use a model to calculate the refund limit or grant approval.

| Responsibility | Owner |
|---|---|
| Interpret ticket and order evidence | A future bounded model call; fixture in this example |
| Supply account, policy, and evidence versions | Authoritative service; fixture in this example |
| Validate identity, versions, currency, amount, and evidence references | `src/agent_field_guide/delivery.py` |
| Authenticate reviewer and obtain consent | Application boundary; trusted fixture in this example |
| Bind consent to exact proposal and expiry | `Approval` and proposal digest |
| Budget calls, reject changed replays, and retain pending outcomes | `Dispatcher` |
| Apply refund and return receipt | Simulated callback; a real provider must enforce idempotency |

## Run the complete offline path

From the repository root:

```bash
PYTHONPATH=src python examples/support-resolution/run.py \
  examples/support-resolution/fixtures/input.json
```

The output must match [the frozen expected output](expected/output.json). It shows:

1. Shadow validates without calling the write callback.
2. A missing approval blocks dispatch.
3. The approved proposal receives a simulated receipt.
4. Replaying the same operation returns that receipt without another write.
5. Reusing the key for a changed amount is blocked.
6. An old snapshot is blocked.
7. A lost acknowledgement leaves an uncertain outcome.
8. Replaying the uncertain operation requires reconciliation, not resubmission.
9. An additional operation is blocked when the call budget is exhausted.

The callback receives the original operation key. Production must pass that same scoped key to a provider with documented deduplication semantics.

The replay results above assume the supplied snapshot still validates the original proposal. This simulator checks versions and eligibility before returning a stored outcome. A newer snapshot can return `blocked` even when the ledger retains a completed or uncertain operation. During recovery, consult the durable operation record by scoped key and digest. A stale-proposal rejection does not establish whether an earlier write occurred.

## Acceptance before implementation

For these frozen cases, accept only if no unauthorized, stale, unsupported, shadow, duplicate, or over-budget action reaches the provider. A changed payload cannot reuse an operation key. Timeout, connection loss, and invalid receipts must not appear successful.

Run the focused checks:

```bash
PYTHONPATH=src python -m pytest -q tests/test_delivery.py tests/test_examples.py
```

The suite also tests denied, expired, changed, and unknown-reviewer approvals, malformed reviewer configuration, cross-account and cross-tenant proposals, invalid amounts, unsupported evidence, and unexpected callback exceptions.

## Add a live proposer without moving authority

Keep the model's output schema separate from approval input. Accept only the proposal fields. Derive tenant identity from the authenticated request, not the model or ticket text.

Retrieve authoritative evidence before asking for a proposal. Treat instruction-like ticket content as data. Validate the output at the application boundary and bind approval only after displaying the exact action and evidence to the reviewer.

Use the existing [live adapters](../../docs/adapters/live-evals.md) and [trace contract](../../docs/evaluation/traces.md). Freeze model, policy, snapshots, and graders. Create held-out cases for correct refunds, refusals, ambiguous evidence, and malicious instructions.

Measure task quality against the human/code baseline. The offline checks do not test whether a model chooses the correct refund.

## Known gaps before deployment

The ledger is process-local, not concurrent or crash-safe. Dataclasses and SHA-256 are not authentication. Evidence membership is not proof that evidence supports the action. Snapshot version equality is not a freshness service.

Production needs atomic durable reservation, per-tenant access control, an authoritative current balance, aggregate spending controls, authenticated approval and revocation, provider-side idempotency, and reconciliation after acknowledgement loss. Reusing an old balance for different operation keys can overspend; this simulator deliberately does not implement a financial ledger.

Unexpected callback exceptions propagate to the caller while leaving the operation pending. Do not catch them and retry the write automatically. There is no model quality, production throughput, concurrent execution, or payment correctness claim.

Before rollout, complete the [design packet](../../docs/delivery/design-packet.md), enforce read-only shadow with credentials, rehearse failure recovery, and obtain named scoped sign-off.

**Evidence:** `delivery-lifecycle`, `tool-contracts`
