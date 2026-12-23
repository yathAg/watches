# watches

Binary watch projects: a wrist watch (ATmega328P + DS3231 RTC, 13 LEDs showing the time in binary), its
programming jig, and a table clock. `CLAUDE.md` holds the working rules for firmware and for the 3D-print designs.

```
wrist_watch/
  watch/
    HW/PCB/          watch PCB gerbers (from the original Instructables files)
    HW/3Dprint/      case MK III V5: watch_case.py, render.py, print/ (PLA STL + Bambu plates), print/jlc/ (the
                     same shape for SLM aluminum), cad/ (STEP), renders/, ref/ (fit photos), archive/V1..V4/
    SW/              firmware: binaryWatch/ (current), simpleTime/ (old, known good), tests/ (PC logic tests
                     and an emulator run), libraries/ (RTClib, Adafruit BusIO, LowPower). See SW/README.md
  programming_jig/
    HW/PCB/          programmer board (KiCad: CP2102N USB-serial + ISP, pogo pins), production/ for fab
    HW/3Dprint/      3-piece jig that holds the watch PCB on the pogo pins: watch_programmer_jig.py, render.py,
                     print/, cad/, renders/, archive/V1..V3/
    SW/              flash.ps1 (compile, upload, set the time), sync_time.py (set the time from the PC),
                     and the soldering notes. No firmware runs on the programmer itself
  instructibles_archive/   original Instructables download: MK II case STLs + watch PCB gerbers (zip)
table_clock/         table_clock.ino
_shared/             bambu3mf.py + template: writes the Bambu Studio plate files
.claude/skills/      multicolor-print (two-colour and two-material plates)
```

The `HW/3Dprint/` folders are the masters (moved here from the 3Dprints workspace on 2026-12-22). Lab print
orders are still logged in `Agents/3Dprints/PRINT_LOG.md`, because the weekly filament budget is shared.

State on 2026-12-22:
- `binaryWatch` firmware is written and tested on the PC and in an emulator, **not yet on the watch**.
- Case V4 and jig base V4 are designed on estimated switch dimensions and **not printed**
  (`wrist_watch/watch/HW/3Dprint/README.md`, "Measure before printing").
