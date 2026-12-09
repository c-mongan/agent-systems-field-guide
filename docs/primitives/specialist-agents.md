# Specialist agents

A specialist agent has a recurring job and its own prompt, tools, permissions, model policy, and skills.

It is more than a persona. It owns a distinct part of the system.

## Use a specialist agent when

Require an enforced authority boundary or a measured benefit from separate context, independent work, a model policy, or tool selection.

Different data access can justify a separately scoped process or service. A tool can also enforce user permissions without another model loop. Test the cheaper option first.

Recurring responsibility, a stable contract, or a separate team owner does not alone require an agent. A team can own a skill, a tool, and its evaluation cases.

Example:

A security-review agent may have read-only repository access, vulnerability scanners, security references, and no deployment tools. A release agent may have package registry access and approval-gated publish tools. Those are real authority boundaries.

## Do not create agents for tone

Weak boundaries:

- “friendly agent”;
- “careful agent”;
- “senior engineer agent”;
- one agent per small skill;
- a worker with the same prompt, tools, data, and output as the parent.

Tone and quality rules belong in instructions. Procedures belong in skills.

## Scope skills per agent

Do not attach every skill to every specialist. Give each agent the smallest catalogue needed for its role.

Agent applications load skills differently. Some load a skill when needed. Others load selected skills in full at startup. Measure the context actually loaded by your chosen application.

## Design the routing boundary

A specialist description should state:

- the user intent it owns;
- the evidence it can access;
- the actions it may take;
- the result it returns;
- the neighbouring domain it does not own.

Example:

> Review authentication and session-management changes. Use read-only code access and security scanners. Return ranked findings and missing controls. Do not approve deployment or modify production configuration.

## Governance

Document:

- owner;
- model and version policy;
- tools and permissions;
- data access;
- skill set;
- audit logs;
- escalation path;
- evaluation suite;
- retirement conditions.

## Measure before multiplying agents

Start with one capable agent and scoped tools. Add a specialist when the shared evaluation shows a failure that the separate boundary fixes.

Track task success, routing accuracy, context, cost, delegation failures, permission violations, and maintenance burden.

Use the [coordination examples](../examples-and-templates.md#workflows-and-handoffs) only after defining separate responsibilities. Check vendor-specific settings in the [vendor matrix](../vendor-matrix.md).

For an existing system, use [Refactor toward one loop](../decomposition/single-loop.md). Anthropic's fold guidance rejects domain ownership as a reason for another loop. It retains separate contexts for demonstrated benefits and preserves externally controlled handoffs. Do not remove actual access controls to simplify the diagram.

**Evidence:** `start-single-agent`, `subagent-isolation`, `copilot-eager-skills`, `single-loop-refactoring`
