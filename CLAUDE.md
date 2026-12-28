# Watches (binary wrist watch, programming jig, table clock)

Repo `yathAg/watches`. `README.md` has the folder map. This file holds the working rules: firmware first, then
what is special about the watch's 3D-printed and metal parts. The general 3D-print rules are in the `3d-print` skill.

## Firmware (`wrist_watch/watch/SW/`)
- `binaryWatch/` is the current firmware, `simpleTime/` the old known-good one. `watch/SW/README.md` explains the
  button, the review of the old code, the tests and the bench checklist.
- Board: MiniCore, ATmega328 variant 328P / 328PA, internal 1 MHz, BOD 1.8 V, bootloader UART0, EEPROM retained,
  LTO disabled. Upload at 9600 baud through the jig: `wrist_watch/programming_jig/SW/flash.ps1`.
- arduino-cli on avatar: `C:\Users\yatha\Agents\Tools\arduino-cli\arduino-cli.exe` (winget failed), with the
  MiniCore board package. No watch hardware is attached to avatar unless the user plugs the jig in.
- There is no schematic of the watch PCB, only gerbers. Do not change the state of pins the old firmware left
  alone (for example pull-ups on unused pins) without a measurement: a pin tied low on the board would drain
  the cell.
- At 1 MHz: `millis()` steps 16 ms; the core's default I2C clock underflows to 1.9 kHz (set
  `Wire.setClock(25000)`); MiniCore's I2C timeout exists only with the build flag `-DWIRE_TIMEOUT`.
- Test without hardware before handing over: `watch/SW/tests/test_logic.cpp` (logic on the PC; a C++ compiler
  comes with `pip install ziglang`, run as `python -m ziglang c++`) and `watch/SW/tests/emulate.mjs` (the
  compiled hex in avr8js with a mock DS3231). avr8js treats SLEEP as a no-op: the harness models idle and
  power-down itself, otherwise a held button "wakes" the watch at once.
- Say plainly in the report when firmware has not run on the real watch.

## 3D-print designs
Two designs, each in an `HW/3Dprint/` folder:
- `wrist_watch/watch/HW/3Dprint/`: the watch case (`watch_case.py`).
- `wrist_watch/programming_jig/HW/3Dprint/`: the programming jig (`watch_programmer_jig.py`).

**Load the `3d-print` skill first** (source: `Agents/3Dprints/_shared`): folder layout, versions, design rules, lessons from the watch prints, multi-colour
plates, slicing, publishing to `S:\3Dprints`, and the print log all live there. Don't copy them back here (until 2026-12-23 this file had a copy, and it drifted).

- Scripts import the helpers from the skill folder: `Path.home() / ".claude/skills/3d-print"`.
- Layers: the watch case prints at 0.08 mm, the jig at 0.2 mm. PLA unless told otherwise.
- **The watch case V6 is PLA only** (a watch to wear until the aluminum one, 2026-12-28), with a PETG cradle under its curved back. The metal
  version starts again from `archive/V5/`; its README has the list of what must change.
- The MK II reference STLs are in `wrist_watch/instructibles_archive/`.
- Each design's `README.md` describes the current version; update it when the design is revised. Commit after each design change, then publish:
  `prints.py publish wrist_watch/watch/HW/3Dprint` and `prints.py publish wrist_watch/programming_jig/HW/3Dprint`.
- **Final watch case, bezel and crown cap: JLC3DP, SLM Aluminum 6061, matte anodized** (user, 2026-12-22), after the PLA
  version is final. Changes to those parts are made in the metal version and must pass V5's metal checks (`--process slm`: walls, tolerance ladder).

## Lessons for the board and the PLA watch
- **The board is a later revision than the gerbers** (R2 has pads, texts differ) and 0.96 thick, not 1.57. For what sits under it, register a
  photo to the gerber pads (homography on the solder pads and SMDs, 0.25 mm) instead of trusting either alone.
- **No springs under the PCB** (user, 2026-12-28: "useless and break"). A solid ledge cut only around the SMDs, and a bezel lip that reaches the
  PCB 0.1 before the bezel's own stop.

## Lessons for the metal parts and the watch shape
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
