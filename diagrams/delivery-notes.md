# Delivery diagrams: sources and render review

- [Agent delivery lifecycle](delivery-lifecycle.drawio) ([PNG](delivery-lifecycle.png)): the evidence gates from selecting a use case through operating it, with separate paths for revising a candidate and rolling back a rollout.
- [Support refund authority](support-authority.drawio) ([PNG](support-authority.png)): the model proposes a refund. Deterministic controls authorize it. An uncertain provider outcome goes to reconciliation, not another write.

## Sources and visual credits

| Evidence ID | Class | What the diagram uses |
| --- | --- | --- |
| `delivery-fde` | Official practice report | Abby Sticha, Anthropic, [How Anthropic's engineers turn ideas into AI agents](https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents), 7 December 2026. Source for the progression from selection and discovery through design, acceptance, evaluation, production shadow, sign-off, and sustain. The diagram groups phases and adds explicit keep/revert and rollback paths as field-guide recommendations. |
| `delivery-effective-agents` | Official guide | Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents). Source for starting with the simplest candidate and distinguishing code-defined workflows from model-directed agents. It is not a source for the refund approval or ledger contract. |
| `delivery-refund-contract` | Field-guide design | The support example's proposed authority boundary: authenticated approval binds the proposal digest and expiry; the ledger distinguishes pending, completed, and unknown attempts. Durable state is a production requirement. The offline demo uses an in-memory ledger and a simulated provider; it is **not crash-safe**. |

Both diagrams use original editable draw.io shapes, with the blue, teal, amber,
and violet palette from [`diagrams.py`](../src/agent_field_guide/diagrams.py).
The source article's illustrations and logos were not reused.
These are design diagrams, not live provider or production evidence.

The refund diagram summarizes the controls, not their exact execution order.
After validation, read-only shadow returns without requiring approval.
On the write path, an identical replay with a completed or unknown outcome
returns that outcome before approval or the budget check. The tool budget
blocks new provider calls only. An unknown outcome is never resent.

## Reproduce and check

From the repository root:

```sh
python3 scripts/build_delivery_diagrams.py --check
python3 scripts/build_delivery_diagrams.py --render
```

Run without flags to regenerate only the editable XML. `--check` compares
the XML bytes. `--render` also requires `drawio` on `PATH` and fails explicitly
if the exporter is missing or produces no PNG. PNG bytes are not expected
to match across renderer versions.

## Render review

Rendered in draw.io Desktop 31.5.3 on 9 December 2026. Each sheet uses a
794 × 559 logical pixel page, approximately A5 landscape at 96 dpi.
The final full-page PNG exports are 1,590 × 1,120 pixels. I inspected the
actual rasters at a 794 × 559 print-scale preview and in enlarged crops
from the 2× export. I did not verify a physical print.

| Stage | What changed or was checked |
| --- | --- |
| Pitch | Viewed the two-node PNG of each concept: selection to ownership, and proposal to authority. The editable sources and their exports were saved before the redesign. |
| Pass 1 | Expanded each concept to 12 nodes across three lanes. The images exposed crossed lifecycle loops, an incoming arrow over a lane heading, intersecting refund rejection paths, and overflow in refund labels. |
| Pass 2 | Separated the continue, revert, and rollback routes and moved the obstructed lane headings. Separated invalid and denied routes, connected completed replay directly to its saved result, and resized clipped cards. The enlarged refund view still showed the ledger's last word brushing its border. |
| Pass 3 | Reflowed the ledger text so all lines fit. Made the snapshot version, integer amount limit, and proposal digest explicit without changing the routes. No lifecycle changes were needed. Viewed both sheets again at print scale and in detail. |
| Pass 4 | Re-exported both sheets with no source changes. Traced all 14 arrows on each sheet; verified that denied and shadow paths cannot reach the provider, completed replays bypass the provider, and uncertain outcomes stop at reconciliation. Inspected both PNGs at print scale and in detail. |
| Authority correction | Moved the shadow branch from approval to validation and rearranged the stop and shadow cards to avoid crossing arrows. Inspected the new support PNG at print scale and in an enlarged crop. The shadow path now ends before approval, while the write path still passes through approval. The lifecycle sheet was unchanged. |

The pitch, four review pairs, and their preview images were saved separately
outside the repository. Growth was measured as non-whitespace characters in
uncompressed XML. None of the measured sources contained comments or embedded
images.

| Sheet | Pitch | Pass 1 | Final | Final / pitch |
| --- | ---: | ---: | ---: | ---: |
| Lifecycle | 625 | 14,147 | 14,145 | 22.63× |
| Support authority | 623 | 15,750 | 16,186 | 25.98× |

XML checks confirmed that all process nodes fit on the page, no process cards
overlap, all arrow endpoints reference process cards, and routes stay within
page bounds without crossing unrelated cards.
