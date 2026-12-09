# Diagram assets

The guide uses [Tabler Icons](https://github.com/tabler/tabler-icons) by
Paweł Kuna and contributors under the [MIT licence](../src/agent_field_guide/diagram_assets/LICENSE-Tabler.txt).
The [manifest](assets-manifest.json) lists every icon by diagram, with its
upstream URL and checksum. The checked-in files are the resolver's sanitized
SVG copies, embedded as vector image cells. No vendor logos are used. An
icon identifies a generic component, actor, state, or action; it is not a
claim that a specific product implements the diagram.

The canonical icons live in `src/agent_field_guide/diagram_assets`. Wheels include these files and the license, so non-editable installs can build diagrams outside the checkout.

| Diagram | What the icons identify |
| --- | --- |
| Hero | Rules, files to open, exact work, and boundaries around the agent. |
| Decision tree | The answer on each Yes branch and the three special boundaries. |
| Primitive map | Each primitive's responsibility; for example, an event bell denotes the hook. |
| Decomposition | The trace, change to test, and evidence that would confirm it. |
| Evaluation | Evidence, comparison inputs, scoring, and keep or revert states. |
| Context budget | Material to open, material to measure, and evidence to preserve. |
| Progressive disclosure | Catalogue, active procedure, optional folder, and load status. |
| Routing proof | The two metrics and the controls held fixed. |
| Delivery lifecycle | Evidence gathering, evaluation, sign-off, rollout, and recovery. |
| Support authority | Untrusted model, validation, trusted reviewer, ledger, and provider boundary. |

All ten sheets resolved their icons through the Aymen Furter asset resolver.
No native fallback was needed. The [public skill repository](https://github.com/aymenfurter/skills)
was observed on 9 December 2026. The skill and resolver used here came from
the **local-only** revision `471398bdcfe32bb277489755356bd9d5405bb878`.
The observed public HEAD was `05d3a379d68c0cb4e03eb59e314752f20a7c476c`.
They are not the same revision.
