# Guide diagrams: sources and render review

All ten sheets have editable Draw.io source, an A5 PNG, and an SVG with
native text. The arrows, shapes, and labels remain editable in Draw.io.
Only the licensed icons are embedded image cells.

| Sheet | Editable and rendered files | What the picture shows |
| --- | --- | --- |
| Hero | [Draw.io](hero.drawio) · [PNG](hero.png) · [SVG](hero.svg) | An agent's workbench and the separate boundaries it can add. |
| Decision tree | [Draw.io](decision-tree.drawio) · [PNG](decision-tree.png) · [SVG](decision-tree.svg) | A No trunk and Yes exits to the smallest fitting primitive. |
| Primitive map | [Draw.io](primitive-map.drawio) · [PNG](primitive-map.png) · [SVG](primitive-map.svg) | A need, an owner, and a concrete responsibility on each row. |
| Decomposition | [Draw.io](decomposition-flow.drawio) · [PNG](decomposition-flow.png) · [SVG](decomposition-flow.svg) | Trace signals aligned with small changes and ways to measure them. |
| Evaluation | [Draw.io](evaluation-loop.drawio) · [PNG](evaluation-loop.png) · [SVG](evaluation-loop.svg) | A comparison bench with a keep exit and a revert feedback loop. |
| Context budget | [Draw.io](context-budget.drawio) · [PNG](context-budget.png) · [SVG](context-budget.svg) | Equal-width windows with the same needed layers, plus what eager loading adds. Widths are illustrative. |
| Progressive disclosure | [Draw.io](progressive-disclosure.drawio) · [PNG](progressive-disclosure.png) · [SVG](progressive-disclosure.svg) | Stepped file tabs and an illustrative trace of what was read or left closed. |
| Routing proof | [Draw.io](routing-proof.drawio) · [PNG](routing-proof.png) · [SVG](routing-proof.svg) | Common-scale before/after bars for the same 24 frozen prompts. |
| Delivery lifecycle | [Draw.io](delivery-lifecycle.drawio) · [PNG](delivery-lifecycle.png) · [SVG](delivery-lifecycle.svg) | Three evidence lanes with different routes for rework and rollback. |
| Support authority | [Draw.io](support-authority.drawio) · [PNG](support-authority.png) · [SVG](support-authority.svg) | A model proposal followed by validation, a shadow exit, replay, and gated writes. |

## Sources and visual credits

| Sheets | Evidence class and source |
| --- | --- |
| Hero, decision tree, primitive map | Guide heuristic. [Mental model](../docs/mental-model.md) and [primitive catalogue](../docs/primitives/index.md). |
| Decomposition and evaluation | Guide method. [Decomposition method](../docs/decomposition/index.md) and its frozen comparison rules. |
| Context budget | Guide heuristic. [Context budgeting](../docs/decomposition/context.md), including loaded versus useful context. |
| Progressive disclosure | Specification `progressive-disclosure`. [Agent Skills specification](https://agentskills.io/specification#progressive-disclosure) and the [guide source catalogue](../sources/README.md). The incident example is illustrative. |
| Routing proof | Deterministic measure. [Lab 04](../labs/04-overlapping-skills/README.md) and its [frozen output](../labs/04-overlapping-skills/results/comparison.json). Correct routes: 9/24 and 23/24. Ambiguous routes: 17/24 and 3/24. Not a live model benchmark. |
| Delivery lifecycle | Official practice report `delivery-lifecycle`: Abby Sticha, Anthropic, [How Anthropic's engineers turn ideas into AI agents](https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents), 7 December 2026. Starting small also follows `start-single-agent`, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents). The guide adds the explicit keep/revert and rollback paths. |
| Support authority | Local heuristic design and tested code: [refund dispatcher](../src/agent_field_guide/delivery.py). The diagram does not describe a deployed system. |

The refund dispatcher rejects operation-key conflicts and validates tenant,
account, snapshot and policy versions, currency, amount limits, and evidence
before it can return a shadow result. The proposal itself requires a positive
integer number of cents and evidence IDs. Shadow never calls the provider. In
write mode, an identical existing operation returns its saved outcome before
new approval or the call-budget check. A new write requires current approval
for the exact digest from a trusted reviewer and available budget. The
dispatcher records the pending operation before calling. Pending or unknown
outcomes require reconciliation, not a second write. The example is offline,
uses an in-memory ledger and a simulated provider, and is not crash-safe.

The initial pitch drew on two GPT-6 Astra research reports and direct
inspection of rendered reference images. The [Claude Agent SDK permission
diagram](https://code.claude.com/docs/en/agent-sdk/permissions) suggested
separate stop and execute paths. [Foundry's hosted agent
architecture](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)
and the [Copilot Studio overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/architecture-overview)
showed how to group ownership and outside dependencies. Anthropic's
effective-agents diagrams showed where to make a workflow branch or loop
explicit. Only the visual approaches were borrowed, not the vendor
illustrations, product facts, or logos. See [asset credits](ASSETS.md).

## Reproduce and check

From the repository root:

```sh
agent-guide diagrams build --root .
agent-guide diagrams check --root .
python3 scripts/build_delivery_diagrams.py --check
```

Edit the [layout registry](../src/agent_field_guide/diagram_layouts.py),
not the published derivatives. The build command and the delivery script
with `--render` export all ten sheets with pinned Draw.io Desktop 31.5.3 on
`PATH`. Both SVG and PNG come from the `.drawio` file. The SVG uses native
text and a readable title and description; it does not need HTML
`foreignObject` labels. The build stages all outputs before replacing files.
The delivery script without flags rewrites only its two editable sources.

Neither check command invokes Draw.io. Each compares published XML to
regenerated XML and checks the PNG and SVG bytes against the
[render manifest](renders.json), which also records the source hash.
This catches changed or missing renditions; it does not itself rerender the
images or establish visual equivalence with a new renderer. To check that,
rerun the pinned renderer on the same platform with Helvetica installed and
compare the rendered files. A platform or font change can change the bytes.

## Render review

Draw.io Desktop 31.5.3 rendered each 794 × 559 logical pixel page at 2×
on 9 December 2026. This is approximately A5 landscape. The pitch and each
of four review passes have their own editable file and PNG per diagram.
Each pass was inspected at 794 × 559 preview size and in an enlarged crop.
No physical prints were checked. The separate review folders are `pitch`,
`pass-1`, `pass-2`, `pass-3`, and `pass-4` under
`field-guide-diagram-revision-20261209` on the artifact volume. The refund
diagram has an additional correction-only pair in `pass-5`.

| Diagram | Pitch XML | Pass 1 XML | Growth | Change during corrections |
| --- | ---: | ---: | ---: | --- |
| Hero | 1,438 | 12,993 | 9.04× | None. Checked grouping and label fit. |
| Decision tree | 2,359 | 21,262 | 9.01× | None. Followed each Yes and No arrow. |
| Primitive map | 1,767 | 16,183 | 9.16× | None. Checked alignment and label fit. |
| Decomposition | 2,396 | 21,747 | 9.08× | None. Checked left-to-right triage routes. |
| Evaluation | 2,094 | 19,036 | 9.09× | Pass 2 shortened the Keep card's clipped label. |
| Context budget | 1,461 | 13,209 | 9.04× | None. Checked equal capacity and aligned segment edges. |
| Progressive disclosure | 1,748 | 16,223 | 9.28× | None. Checked both arrows and file-tab overlaps. |
| Routing proof | 1,762 | 16,460 | 9.34× | None. Checked values, comparison direction, and scope label. |
| Delivery lifecycle | 2,323 | 21,165 | 9.11× | Pass 2 split the prototype entry arrows. Pass 3 removed a misleading inline arrow. |
| Support authority | 2,301 | 20,732 | 9.01× | Passes 2 and 3 reflowed labels and clarified exact approval. Pass 5 restored the whole-cent requirement and moved approval copy clear of its border. |

Growth counts non-whitespace characters in uncompressed XML after removing
comments and embedded image payloads. Pass 1 expanded the proposals into
the visual structures listed above. Passes 2 and 3 corrected overlaps,
arrow endpoints, or labels only. Pass 4 traced all 53 arrows and re-exported
without design changes. The extra refund pass kept all 12 of that sheet's
routes unchanged.

The host inspected all ten published PNGs after integration. A final
correction marked the Operate-to-Roll-back arrow as a recovery path and
changed the legend to identify recovery by red color. The short gap does
not visibly distinguish dashes at A5 size. Rollback is not a normal next
step. This did not change the twelve stages or their routes.
