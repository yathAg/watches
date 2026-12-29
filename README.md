# watches

Binary watch projects: a wrist watch (ATmega328P + DS3231 RTC, 13 LEDs showing the time in binary), its
programming jig, and a table clock. `CLAUDE.md` holds the working rules for firmware and for the 3D-print designs.

```
wrist_watch/
  watch/
    HW/PCB/          watch PCB gerbers (from the original Instructables files)
    HW/3Dprint/      case MK III V6 (thin PLA watch): watch_case.py, render.py, print/ (STL + Bambu plates), cad/ (STEP),
                     renders/, ref/ (fit photos), archive/V1..V5/ (V5 is the start of the SLM aluminum version)
    SW/              firmware: binaryWatch/ (current), simpleTime/ (old, known good), tests/ (PC logic tests
                     and an emulator run), libraries/ (RTClib, Adafruit BusIO, LowPower). See SW/README.md
  programming_jig/
    HW/PCB/          programmer board (KiCad: CP2102N USB-serial + ISP, pogo pins), production/ for fab
    HW/3Dprint/      screw-free jig that holds the watch PCB on the pogo pins: watch_programmer_jig.py, render.py,
                     print/, cad/, renders/, archive/V1..V4/
    SW/              flash.ps1 (compile, upload, set the time), sync_time.py (set the time from the PC),
                     and the soldering notes. No firmware runs on the programmer itself
  instructibles_archive/   original Instructables download: MK II case STLs + watch PCB gerbers (zip)
table_clock/         table_clock.ino
```

The `HW/3Dprint/` folders are the masters (moved here from the 3Dprints workspace on 2026-12-22). Lab print
orders are still logged in `Agents/3Dprints/PRINT_LOG.md`, because the weekly filament budget is shared.

State on 2026-12-29:
- `binaryWatch` firmware is written and tested on the PC and in an emulator, **not yet on the watch**.
- Case V6 (black, on its PETG cradle) and its gray bezel are printed and came out perfect. None of the four V6 crowns fit
  (sockets too small); six crowns V7 with larger sockets are **not printed yet**.
- The programming jig is redrawn without screws, for the real 0.96 mm board and the new switch (tray V2, base V5, lid V3, two keys). It prints on
  its own at 0.2 mm layers; no print result heard yet.
