# Single-loop comparison record

Copy this record into the system you own. Replace blanks with evidence or `unknown`. Do not fill in expected improvements as observed results.

## Scope and authority

- System and owner:
- Baseline commit and configuration:
- Safe test entry point and data snapshot:
- Authorized actions and excluded systems:
- Main evaluation, grader revision, and held-out cases:
- Required task quality and safety:
- Maximum acceptable cost and latency:
- Person who approves the inventory and keep decision:
- Authorized model-run budget:

## Agent inventory

| Agent and owner | Prompt and tools | Context and callers | Enforced permissions | Candidate | Source or trace evidence | Confidence |
|---|---|---|---|---|---|---|
| | | | | Fold, merge, tool, or keep | | |

## Failure coverage

| Failure | Baseline case IDs | Expected outcome and prohibited writes | Missing coverage |
|---|---|---|---|
| Lost fact at the end of a chain | | | |
| Lost rule or wrong record owner | | | |
| Partial lookup in a neighboring domain | | | |
| Wrong skill or tool | | | |
| Unwanted or repeated write | | | |
| Multi-turn context lost | | | |
| Missing identifier or tool error | | | |

List every affected chain separately. A list of agent names does not show that the evaluation checks the transferred facts.

## One change

- Candidate variant and commit:
- Last kept variant and commit:
- Agent removed, merged, or retained:
- Exact changes to the main prompt, catalogue, tools, and dispatch:
- Rules moved into code and direct refusal tests:
- Rollback revision:

## Paired observations

| Observation | Last kept version | Candidate | Evidence and limits |
|---|---|---|---|
| Exact model ID and settings | | | |
| Expected cases and repetitions | | | |
| Completed, failed, missing, and unscored runs | | | |
| Task completion per case and domain | | | |
| Actual writes and policy violations | | | |
| Input and output tokens, including workers | | | |
| Model calls, retries, and duplicate lookups | | | |
| End-to-end latency and variation | | | |
| Changed routes on unrelated tasks | | | |
| Skill present versus absent | | | |

Save raw traces, run dates, source revisions, settings, and grader results. Keep sensitive data in approved storage. If you publish a provider result in this guide, commit the required sanitized evidence. See [evidence levels](../start-here.md#know-what-has-been-proved).

## Decision

- Per-case regressions and causes from traces:
- Extra paired runs needed and authorized spend:
- Skipped checks and uncovered cases:
- Decision, owner, and date:
- Keep, fix as a new variant, revert, or inconclusive:
- Unused paths removed after acceptance:
- Prompt, skill, tool, and evaluation maintenance owners:
- Recheck condition, such as a model upgrade:
