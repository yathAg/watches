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
- **The watch case V6 is PLA only** (worn since 2026-12-30), with a PETG cradle under its curved back.
- **The aluminum watch is V9** (`watch_metal.py`, user 2026-12-30): metal shell, bezel ring and crown cap; PLA core and thread ring inside. It takes V6's shape
  and sizes from `watch_case.py`, so a change there changes V9 too. `archive/V5/` (metal thread) is no longer the start.
- The MK II reference STLs are in `wrist_watch/instructibles_archive/`.
- Each design's `README.md` describes the current version; update it when the design is revised. Commit after each design change, then publish:
  `prints.py publish wrist_watch/watch/HW/3Dprint` and `prints.py publish wrist_watch/programming_jig/HW/3Dprint`.
- **Final shell, bezel ring and crown cap: JLC3DP, SLM Aluminum 6061, matte anodized** (user, 2026-12-22); black shell, natural ring and cap, no Y
  (2026-12-30). Changes to those parts must pass `watch_metal.py --metal` (walls) and `watch_metal.py` (fits, also with the metal off by its tolerance).
- Lessons for the board, the PLA watch, the metal parts and the watch shape: `wrist_watch/watch/HW/3Dprint/CLAUDE.md`. Read it before changing the case or its fit to the board.
