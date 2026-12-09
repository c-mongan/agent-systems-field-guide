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

If installed, use `drawio-pitch`, then `drawio-assets`, then `drawio-iterate`. Preserve the asset resolver's licenses, source URLs, and checksums. Record a native-shape fallback if resolution fails. Complete at least four rendered review passes for a substantial revision. Do not install these skills globally without authorization.

In the complete field guide, `agent-guide diagrams build --root .` rebuilds all ten sheets. It needs the pinned Draw.io renderer. `agent-guide diagrams check --root .` checks regenerated XML and saved render hashes without launching Draw.io. These hashes do not replace visual inspection. See `docs/delivery/diagrams.md` for the maintained procedure.
