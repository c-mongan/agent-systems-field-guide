# Maintain the guide diagrams

Use the [diagram catalogue](../../diagrams/delivery-notes.md) to choose a sheet. All ten sheets have editable `.drawio` source and matching PNG and SVG renders. The [lifecycle](../../diagrams/delivery-lifecycle.drawio) shows delivery gates. The [support diagram](../../diagrams/support-authority.drawio) shows approval and write control.

Do not edit a PNG to conceal a source defect. Change the layout registry and regenerate the source and renders.

## Design or revise a diagram

Use Aymen Furter's `pitch → assets → iterate` workflow for a new design or substantial revision.

1. Research official architecture examples. Read the relevant system code and state the diagram's audience and question.
2. Use `drawio-pitch` to create the first editable diagram and PNG. Keep each sheet near A5 landscape with short labels.
3. Use `drawio-assets` to resolve licensed SVGs. Preserve upstream URLs, checksums, and licenses. Record a native-shape fallback if asset resolution fails.
4. Use `drawio-iterate` for at least four rendered review passes. Inspect each PNG at its intended reading size and enlarged detail.
5. Trace every arrow against the code. Check approval, shadow, repeated requests, and uncertain write outcomes.
6. Record changes and inspection limits in the [review notes](../../diagrams/delivery-notes.md). Keep raw review pairs outside the source tree.

The local skill requires a large first-revision XML increase. This is a workflow heuristic, not evidence of quality. Do not add padding or extra system components to satisfy it.

The [asset credits](../../diagrams/ASSETS.md) and [example catalogue](../examples-and-templates.md#skills-and-references) record the local skill revision. That revision is ahead of the observed public repository. This guide does not install or modify user-wide skills.

## Regenerate and check

Edit [`src/agent_field_guide/diagram_layouts.py`](../../src/agent_field_guide/diagram_layouts.py). All ten diagrams use that registry.

```bash
agent-guide diagrams build --root .
agent-guide diagrams check --root .
python scripts/build_delivery_diagrams.py --check
```

The build requires Draw.io Desktop **31.5.3** on `PATH`. It exports the PNG and SVG from the editable source. The delivery script with `--render` also rebuilds all ten sheets. Without flags, that script writes only its two editable delivery sources.

The installed package includes the licensed icons. A target directory can override them with its own `diagrams/assets` folder.

Checks do not launch Draw.io. They regenerate XML and compare the source and render hashes in [`diagrams/renders.json`](../../diagrams/renders.json). These checks detect missing or changed artifacts. They do not prove that a new render would look the same.

After a build, inspect the actual PNGs. Check label fit, arrow direction, grouping, and consistency with the implementation. A font or renderer change can alter the output.

Do not use a polished diagram as evidence that the depicted system is deployed.
