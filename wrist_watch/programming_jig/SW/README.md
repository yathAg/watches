# Programming jig software

**No firmware runs on the programmer board.** It is a USB-C serial bridge (CP2102N, works with its factory
settings), a 3.3 V regulator and an ISP pass-through, wired to pogo pins that touch pads on the watch's back:
- J1-J6: serial. RTS, TXD, RXD, 3V3, CTS, GND.
- J7-J12: ISP, through the 2x3 header J13 (pin 1 MISO, 2 VCC, 3 SCK, 4 MOSI, 5 RESET, 6 GND).
- J15: the six serial signals on a 2x3 header.

What lives here are the PC-side scripts:

| File | What |
|---|---|
| `flash.ps1` | Compiles `../../watch/SW/binaryWatch`, uploads it over USB-C, then runs `sync_time.py`. `-CompileOnly`, `-NoSync`, `-Port COMx`, `-Sketch simpleTime`. |
| `sync_time.py` | Sets the watch's date and time to the PC's local time (to the second). `--query` only reads it. |
| `test_sync_time.py` | Tests for `sync_time.py` against a fake watch. |

## PC setup (done on avatar 2026-12-22)
1. arduino-cli. On avatar it is `C:\Users\yatha\Agents\Tools\arduino-cli\arduino-cli.exe` (`flash.ps1` finds it).
2. `arduino-cli config add board_manager.additional_urls https://mcudude.github.io/MiniCore/package_MCUdude_MiniCore_index.json`,
   then `arduino-cli core update-index` and `arduino-cli core install MiniCore:avr`.
3. `python -m pip install pyserial`.
4. Windows normally installs the CP210x driver by itself. If no COM port appears, install Silicon Labs'
   "CP210x VCP" driver.

In the Arduino IDE instead: board settings as in the sketch header, libraries from `../../watch/SW/libraries`.

## Before the first use: the programmer board (checked from the KiCad files, 2026-12-22)
- **Fit R6, R7, R8 (0 Ω) and R4 (9.1 kΩ).** The BOM has no part number for them, so the assembly house
  probably left them off. R6, R7 and R8 are in series with RTS, RXD and TXD: with the pads open, nothing
  reaches the watch. A solder bridge across each does the same job. R4 is the lower half of the CP2102N's
  VBUS divider (with R5, 4.7 kΩ).
- **Pogo pins:** J1-J6 are enough to upload and set the time. J7-J12 are only for an ISP programmer on J13.
- **Leave the J4 (3V3) pin out when the watch has its battery in.** J4 puts the regulator's 3.3 V straight
  on the watch's VCC pad, which pushes current into the CR2032 (a primary cell) unless the watch has a series
  diode, and there is no schematic to tell. The battery has to stay in anyway, or the RTC forgets the time
  the moment the watch leaves the jig. On battery power the watch runs at 3.0 V and the CP2102N's 3.3 V
  signals are within its limits. The pins can be dropped into the base unsoldered, so J4 is easy to leave
  out; fit it only to work on a board with no battery.
- **ISP:** an ISP programmer on J13 must be set to 3.3 V, never 5 V, with the watch on the jig. It is only
  needed to burn a bootloader or fuses.
- Pad order, checked against the silkscreen on the watch's back: J1 RTS to DTR (reset), J2 TXD to RX,
  J3 RXD to TX, J4 3V3 to VCC, J5 CTS to CTS, J6 GND to GND.

## The printed jig and the new side switch
Jig base V3 was cut for the old TS11 switch. With the C&K PTS647 now on the watch:
- its button reaches about r 21.2 mm (estimate), and the slot in base V3 ends at r 19.05. **Cut the slot
  about 2.5 mm further out** (knife or file; it is open at the top) or the board will not sit down. One of
  the tray's two pegs is right under the button: cut down until its top shows, and leave the outer wall;
- the pocket is 8.2 mm wide for a 4.5 mm switch, so it no longer fixes the rotation: turn the board until the
  six serial pads sit over the pins before locking the lid.

Base V4 (`../HW/3Dprint/`, not printed yet, switch dimensions estimated) has the longer slot.

## Upload
1. Battery in the watch. Put it in the jig, LEDs up, and lock the lid (`../HW/3Dprint/README.md`, "Use").
2. `.\flash.ps1` (from this folder). All LEDs light for 0.4 s after the upload, then the script prints the
   time it set and the time the watch reports.
3. Later, to set only the clock: `python sync_time.py`.

If the upload cannot sync with the bootloader: check R6-R8 and the pad alignment first. The watch's chip
carries the bootloader burned years ago (MiniCore's Optiboot, 9600 baud at 1 MHz); MiniCore 3 uploads to it
with the same settings.
