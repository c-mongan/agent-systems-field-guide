# Diagram checklist

Use diagrams for a disputed boundary, state ownership, an approval path, or recovery after a partial effect. Do not draw an agent for every function.

1. Inspect the implementation, task contracts, and existing visual style.
2. Choose a lifecycle overview or a focused authority/state diagram.
3. Keep each diagram near 12 to 15 short-labeled nodes. Split detail instead of shrinking text.
4. Label untrusted inputs, authenticated decisions, read-only paths, side effects, and state stores.
5. Save editable `.drawio` source and a rendered PNG. Use a deterministic generator when maintained by this repository.
6. Inspect the actual render at its intended reading size and enlarged detail. Trace every arrow and check labels, overlaps, and endpoints.
7. Change the source, regenerate, and inspect again. Keep source credits and an honest review record.
8. Check diagram drift after implementation changes.

If installed, use `drawio-pitch` for an initial proposal and `drawio-iterate` for refinement. Their review requirements apply when invoked. Do not install them globally or infer installation authorization from this checklist.

In the complete field guide, `scripts/build_delivery_diagrams.py` regenerates the delivery diagrams. Its check mode verifies editable source drift. PNG appearance also depends on the draw.io renderer version.
