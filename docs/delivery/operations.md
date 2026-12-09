# Prepare and operate a bounded rollout

Use this procedure after evaluation meets the task's acceptance criteria. These are review requirements, not proof that a system is production-ready.

## Prepare the real environment

1. Assign a task owner, platform owner, security reviewer, and incident responder.
2. Separate development, evaluation, shadow, and production credentials and data.
3. Verify tenant scope, network access, secret handling, sandboxing, audit retention, and data deletion.
4. Test rate limits, timeouts, worker termination, queue redelivery, and partial dependency failure.
5. Rehearse recovery from a pending write without issuing the action twice.
6. Verify that rollback can disable new actions while preserving audit and reconciliation state.

Do not make "roll back the prompt" the recovery plan for money already transferred or a message already sent.

## Run shadow without side effects

Shadow uses real inputs under an approved privacy policy. It must not issue production writes, send messages, reserve inventory, or trigger downstream jobs.

Enforce this with read-only credentials or a tool gateway that denies writes. A prompt saying "do not write" is not an enforcement mechanism.

Compare proposed results with the actual authorized workflow. Record disagreement, stale data, intervention rate, unsupported claims, projected cost, and unsafe proposed actions. Reconcile results with the owner rather than treating historical human decisions as automatically correct.

If shadow cannot reproduce production timing or dependencies, record that gap. Do not call a mock replay production shadow.

## Require named go-live approval

Complete the [release record](design-packet.md) with:

- the exact code, model, prompt, tool-policy, and evaluation revisions;
- accepted residual risks and evidence gaps;
- the allowed users, tenants, actions, amounts, and traffic fraction;
- the operator who can stop the system and the tested stop mechanism;
- monitors, alert destinations, and intervention coverage;
- a rollback procedure with its rehearsal result;
- the owner, approval date, and next review date.

Approval authorizes only this scope. Framework interrupts and model guardrails do not replace authenticated authorization.

## Roll out within a stopping rule

Start with a bounded cohort and reversible actions. Choose cohort size and observation duration from task risk and volume. This guide does not prescribe universal percentages.

Stop new writes on an unauthorized action, unresolved uncertain outcome, breached task-specific quality threshold, or exhausted budget. Page the owner. Preserve the evidence and ledger before changing the system.

For a queue-backed system, pause dispatch separately from intake. Know whether already-running workers can still commit effects.

## Maintain the operating procedure

Record incidents and expert corrections as candidate regression cases. Review sensitive-data retention, dependency updates, prompt and model changes, tool schemas, entitlement drift, and cost.

Re-evaluate changes to the task, data, model, permissions, or grader. Keep the written operating procedure synchronized with the implementation and the human fallback.

Retire the agent when ordinary code becomes sufficient or the operating cost exceeds its benefit.

**Evidence:** `delivery-lifecycle`, `tool-contracts`, `headless-adapter-controls`
