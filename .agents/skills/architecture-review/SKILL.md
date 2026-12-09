---
name: architecture-review
description: Reviews an AI agent system and decides whether behaviour belongs in instructions, a skill, a reference, a script or tool, MCP, a hook, a workflow, a subagent, or a specialist agent. Use when designing, simplifying, or evaluating an agent architecture.
license: Apache-2.0
compatibility: Requires repository read access and Python 3.11+ to run the bundled validation commands.
---
# Architecture review

## Goal

Recommend the smallest architecture change that fixes a measured failure.

## Process

1. State the task, evidence inputs, output, side effects, and acceptance check.
2. Inspect one representative trace before proposing decomposition.
3. Classify each responsibility:
   - always-needed rule → instructions;
   - reusable judgment → skill;
   - optional specialist knowledge → reference;
   - exact operation → script or tool;
   - reusable external capability → MCP;
   - exact event reaction → hook;
   - required order or side effect → workflow;
   - independent isolated reasoning → subagent;
   - durable role, tools, or permissions → specialist agent.
4. Identify the measured failure: wrong routing, context waste, repeated mechanics, control risk, polluted reasoning, or missing isolation.
5. Read [the decision matrix](references/decision-matrix.md) when two primitives appear valid.
6. Read [the evaluation gate](references/evaluation-gate.md) before accepting added complexity.
7. Return:
   - current boundary;
   - observed failure and evidence;
   - smallest proposed change;
   - expected benefit;
   - new cost or risk;
   - frozen eval needed;
   - keep/revert rule.

## Refactor an existing multi-agent system

When a router delegates to domain agents, audit the existing boundaries before adding another agent. In the field-guide repository, use `docs/decomposition/single-loop.md` and `docs/decomposition/single-loop-record.md` for the full procedure and record.

1. Inventory agents, owners, tools, enforced permissions, contexts, and observed chains.
2. Propose fold, merge, bounded tool call, or keep. Cite code or trace evidence for each result.
3. Preserve actual authority and independent verification boundaries. Ownership alone does not require another loop.
4. Freeze the shared outcome evaluation. Cover affected chains, neighboring domains, and forbidden writes before editing.
5. Change one boundary. Make the old route unreachable in the scored candidate.
6. Run direct control tests, then authorized paired evaluations. Record missing cases, errors, changed writes, and route changes.
7. Test a new skill with and without its body. Keep, fix, revert, or record an inconclusive result.
8. Record the decision owner, rollback revision, and upkeep owners. Do not spend on models or touch production without authorization.

The field guide's `sources/single-loop-research-2026-12-09.md` pins the Anthropic reference kit. This procedure is vendor-neutral and does not require its Claude Code commands.

## Rules

- Do not split only because a file is long.
- Treat 500 lines and 5,000 tokens as Agent Skills guidance, not a universal quality law.
- Prefer code for deterministic work.
- Do not create a subagent for a trivial function.
- Do not claim improvement without a paired evaluation.
- Mark unknowns instead of inventing traces or metrics.
