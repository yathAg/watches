# Watch case: lessons

The working rules are in `CLAUDE.md` at the top of the repo.

## Lessons for the board and the PLA watch
- **The board is a later revision than the gerbers** (R2 has pads, texts differ) and 0.96 thick, not 1.57. For what sits under it, register a
  photo to the gerber pads (homography on the solder pads and SMDs, 0.25 mm) instead of trusting either alone.
- **No springs under the PCB** (user, 2026-12-28: "useless and break"). A solid ledge cut only around the SMDs, and a bezel lip that reaches the
  PCB 0.1 before the bezel's own stop.

## Lessons for the metal parts and the watch shape
- **Metal outside, precision in PLA (V9):** SLM's ±0.3 mm doesn't have to be solved in metal. A thread between two PLA parts, printed to the measured metal, replaced
  V5's three bezels, and it fits the 38 mm glass at Ø42, where a metal thread would have needed about Ø43.5.
- **SLM needs supports** (metal, welded to the plate, removed by JLC3DP); only nylon powder carries a part. With the back down, surfaces steeper than 45° stay clean.
- **Glue-free core:** a C ring with a bead in a groove; the PCB in its pocket blocks the C from closing.
- **V5, one shape for PLA and SLM 6061 (2026-12-23, not printed):** JLC3DP's limits (walls 1.5, local 0.8, +-0.3 per
  diameter, openings up to -0.5, holes >= 1.5, detail >= 1.0) decide the shape, not only the clearances. A
  `PROCESS` switch that changes clearances alone would have shipped V4's 0.4 mm bezel neck and a thread whose
  whole overlap (0.2) was smaller than the tolerance.
- **Thread for +-0.3 mm:** one clearance cannot cover it. Order a ladder of the small part (three bezels) and check in
  the model that one of them both turns and holds at every error. Quote thread contact in mm2 (overlap x
  circumference x share of the ring at full depth): the 45 deg run-in eats most of a short thread.
- **Bezel budget:** with a thread below the crystal and a 45 deg flange, height left for the thread = case r - crystal r
  - 2.25 + gap above the PCB - 1.41 x neck. A 36 crystal instead of 38 bought it without a bigger watch.
- **Wall check on sections:** cut round parts radially and lugs squarely (a radial cut grazes a lug and reads as thin),
  leave out what a plain corner loses, and list the accepted local spots so anything new fails.
- **Metal next to a PCB:** check the copper layers, not only the pads. The pour reaches r 17.35 of 17.6 on both faces.
- **Slab-stack surfaces for metal:** 0.08 steps show on anodized parts; use 5/256 slabs (21 MB STL). Give the metal files
  other names than the PLA ones: they look the same.
