# Maintain the delivery diagrams

Use the [lifecycle overview](../../diagrams/delivery-lifecycle.drawio) to discuss delivery gates. Use the [support authority diagram](../../diagrams/support-authority.drawio) to discuss the write boundary.

The matching PNGs are embedded in the entry guide and worked example. Editable source is the maintenance artifact. Do not edit a PNG to conceal a source defect.

## Regenerate and review

1. Change the deterministic generator, `scripts/build_delivery_diagrams.py`, when the maintained architecture changes.
2. Run its build mode and optional render mode as documented by `--help`.
3. Run `python scripts/build_delivery_diagrams.py --check` to detect source drift.
4. Inspect the actual PNGs at the intended reading size and enlarged detail.
5. Trace every arrow against the code, especially approval, shadow, replay, and uncertain-result paths.
6. Record the renderer version, changes, and inspection limits in [the diagram notes](../../diagrams/delivery-notes.md).

Use the installed `drawio-pitch` and `drawio-iterate` skills for a fresh design or substantial refinement. The user's spoken reference to "aymen further skills" is interpreted as `aymenfurter/skills`. The [research index](../../sources/article-research.md) records the inspected upstream guidance and uncertainty. This repository does not install or modify user-wide skills.

Do not use a polished diagram as evidence that the depicted system is deployed.
