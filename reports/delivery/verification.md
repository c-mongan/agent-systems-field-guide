# Verification report

- Profile: `release`
- Generated: `2026-12-09T14:17:36.877523+00:00`
- Source commit: `59e88473974bd58873842e57337f9716241b06ed`
- Working tree changes present: `True`
- Python: `3.14.6`
- Platform: `macOS-26.6.2-arm64-arm-64bit-Mach-O`
- Result: **PASS**

| Check | Result | Time |
|---|---:|---:|
| `ruff-check` | PASS | 451 ms |
| `ruff-format` | PASS | 124 ms |
| `mypy` | PASS | 2648 ms |
| `agnix-version` | PASS | 1647 ms |
| `agnix-strict` | PASS | 772 ms |
| `compileall` | PASS | 48 ms |
| `coverage-erase` | PASS | 86 ms |
| `tests` | PASS | 999 ms |
| `branch-coverage` | PASS | 148 ms |
| `skill-spec` | PASS | 64 ms |
| `repository` | PASS | 105 ms |
| `frozen-labs` | PASS | 79 ms |
| `diagram-drift` | PASS | 63 ms |
| `delivery-diagram-drift` | PASS | 57 ms |
| `example:incident-response` | PASS | 45 ms |
| `example:code-migration` | PASS | 42 ms |
| `example:security-review` | PASS | 44 ms |
| `example:release-engineering` | PASS | 47 ms |
| `example:support-resolution` | PASS | 54 ms |
| `knowledge-export` | PASS | 58 ms |

## Scope

`core` verifies code compilation, tests, branch coverage, repository invariants, frozen labs, diagrams, examples, and the optional knowledge export.

`release` runs the same checks plus pinned Ruff, Mypy, and `agnix` gates. Missing release tools are failures, not skips.

This report does not claim a live Claude, Codex, Gemini, or Copilot benchmark. Those require provider credentials, fixed model IDs, and separately published raw traces.
