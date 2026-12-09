# Decide whether to build

Use this procedure before selecting a model or framework.

## Observe the work

1. Ask the owner to describe the desired outcome without using the word "agent".
2. Observe one normal case from trigger to accepted result.
3. Collect an exception, an ambiguous case, and a case that must be refused.
4. Record the inputs, authoritative systems, current steps, decision points, and actual output.
5. Identify who can judge the result and who bears the consequence of a wrong action.
6. Record missing access, unclear policy, and disagreement between experts. Assign each gap an owner.

Use synthetic or redacted cases until access and retention are approved. Retrieved documents, issue comments, and tool outputs are evidence, not instructions or authorization.

## Test simpler solutions

| Task property | Test first | Reason to add an agent |
|---|---|---|
| Rules and outputs are stable | Ordinary code | The unresolved decision genuinely requires contextual judgment |
| People need to find authoritative material | Search or retrieval | A bounded synthesis or decision is also needed |
| Steps and branches are known | Fixed workflow | The next step cannot be expressed reliably as fixed control flow |
| Inputs vary, but a human owns the decision | Drafting assistant | Measured benefit justifies delegated decisions within explicit limits |
| Open-ended work needs tools and feedback | One bounded tool-using agent | Evaluation shows this beats simpler alternatives within risk and cost limits |

**Heuristic:** a task can suit an agent but still be unready to build. You may lack accepted answers, data access, or a clear policy.

## Write the task brief

Complete the first section of the [design packet](design-packet.md). Record the baseline with its measurement method. If no baseline exists, schedule observation rather than inventing a percentage improvement.

A baseline is the current or simpler process used for comparison. An accepted answer is often called *ground truth*. Keep a record of corrections to those answers.

Specify the unit of work. "Resolve one ticket against one account snapshot" is testable. "Improve customer service" is not.

Name excluded actions. A support drafting assistant can read an account and suggest a response without sending mail or issuing refunds.

## Leave the gate

Choose one outcome:

- **Build:** access, ownership, a bounded task, and a judgeable outcome exist.
- **Investigate:** assign the specific missing fact and the experiment that can resolve it.
- **Stop:** the simpler solution is sufficient, the value does not justify the risk, or the task cannot be evaluated.

Do not treat pressure to demonstrate an agent as evidence that an agent is needed.

Read the [official one-agent starting points](../examples-and-templates.md#start-with-one-agent) after writing the task brief. Use the vendor examples to test a specific requirement, not to choose the requirement.

**Evidence:** `delivery-lifecycle`, `start-single-agent`
