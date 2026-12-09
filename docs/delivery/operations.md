# Prepare and operate a bounded rollout

Use this procedure after evaluation meets the task's acceptance criteria. These are review requirements, not proof that a system is production-ready.

A rollout gives selected users or requests access to the system. Shadow mode runs on real inputs but blocks production writes.

## Prepare the real environment

1. Assign a task owner, platform owner, security reviewer, and incident responder.
2. Separate development, evaluation, shadow, and production credentials and data.
3. Verify tenant scope, network access, secret handling, sandboxing, audit retention, and data deletion.
4. Test rate limits, timeouts, worker termination, queue redelivery, and partial dependency failure.
5. Rehearse recovery from a pending write without issuing the action twice.
6. Verify that rollback can disable new actions while preserving audit and reconciliation state.
7. Test a crash after the external write succeeds but before its receipt is saved.

Do not make "roll back the prompt" the recovery plan for money already transferred or a message already sent.

## Run shadow without side effects

Shadow uses real inputs under an approved privacy policy. It must not issue production writes, send messages, reserve inventory, or trigger downstream jobs.

Enforce this with read-only credentials or a tool gateway that denies writes. A prompt saying "do not write" is not an enforcement mechanism.

Compare proposals with the actual authorized workflow. Record disagreement, stale data, human interventions, unsupported claims, projected cost, and unsafe actions. Ask the owner to resolve differences. Historical human decisions can also be wrong.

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

Approval authorizes only the recorded scope. A framework pause or model safety check does not prove who approved an action. Check the approver's identity and permission in trusted code.

## Roll out within a stopping rule

Start with a selected group of users or requests and actions that you can reverse. Choose group size and observation time from task risk and volume. This guide does not prescribe universal percentages.

Stop new writes on an unauthorized action, unresolved uncertain outcome, breached task-specific quality threshold, or exhausted budget. Page the owner. Preserve the evidence and ledger before changing the system.

For a queue-backed system, pause dispatch separately from intake. Know whether already-running workers can still commit effects.

A background request, a replayed output stream, and a recovered workflow are different mechanisms. Test each failure separately. The [vendor recovery findings](../vendor-research.md) explain the documented boundaries.

## Maintain the operating procedure

Turn incidents and expert corrections into proposed regression tests. Review data retention, dependency updates, prompt changes, model changes, tool schemas, permissions, and cost.

Re-evaluate changes to the task, data, model, permissions, or grader. Keep the written operating procedure synchronized with the implementation and the human fallback.

Retire the agent when ordinary code becomes sufficient or the operating cost exceeds its benefit.

Use the [hosting and recovery references](../examples-and-templates.md#deployment-and-recovery) to check your chosen platform. Hosted infrastructure does not transfer ownership of task accuracy or business permissions.

**Evidence:** `delivery-lifecycle`, `tool-contracts`, `headless-adapter-controls`
