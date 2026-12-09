# Portable delivery gates

Use this fallback when the full field guide is not present.

| Gate | Questions | Required artifact |
|---|---|---|
| Select | What outcome matters? Why not code or a fixed workflow? Who owns the result? | Task brief and simpler-solution decision |
| Discover | What happens in normal, ambiguous, denied, and failed cases? What is missing? | Cases, authoritative sources, and gap owners |
| Design | Who owns judgment, state, permissions, and exact work? What can act? | Architecture decision and tool/data/authority contracts |
| Prototype | Does one bounded path work? What do the mocks omit? | Runnable example and traces |
| Evaluate | What was frozen? Who grades? What blocks release? | Versioned evaluation, held-out results, and keep-or-revert decision |
| Prepare | Can real access, recovery, and read-only shadow work? Who approves? | Deployment evidence and scoped sign-off |
| Operate | Who sees failures? Who stops dispatch? What happens to pending writes? | Monitors, rollback, reconciliation, and human fallback |

Every tool contract names input and output types, units, identity, tenant scope, snapshot freshness, effect, timeout, retries, idempotency, errors, retention, and owner.

Every approval binds an authenticated actor to the exact action and evidence version. Changed inputs invalidate approval. A completed operation can return its stored receipt. An uncertain operation requires reconciliation.

Every evaluation records case IDs, data snapshot, model and settings, instructions, tool policy, grader version, time and cost budgets, retries, and raw evidence location. Corrected labels require rescoring both sides.

These are heuristic review gates. They do not certify a deployment. Require local evidence and a named accountable owner.
