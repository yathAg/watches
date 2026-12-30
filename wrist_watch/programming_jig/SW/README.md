# Programming jig software

**No firmware runs on the programmer board.** It is a USB-C serial bridge (CP2102N, works with its factory
settings), a 3.3 V regulator and an ISP pass-through, wired to pogo pins that touch pads on the watch's back:
- J1-J6: serial. RTS, TXD, RXD, 3V3, CTS, GND.
- J7-J12: ISP, through the 2x3 header J13. **Its pin order is mirrored:** 1 VCC, 2 MISO, 3 MOSI, 4 SCK, 5 GND, 6 RESET (traced through both
  boards' gerbers, 2026-12-29). A standard ISP cable would put its ground on RESET and its supply on MISO: use single jumper wires.
- J15: the six serial signals on a 2x3 header.

What lives here are the PC-side scripts:

| File | What |
|---|---|
| `flash.ps1` | Compiles `../../watch/SW/binaryWatch`, uploads it over USB-C, then runs `sync_time.py`. `-CompileOnly`, `-NoSync`, `-Port COMx`, `-Sketch simpleTime`. |
| `sync_time.py` | Sets the watch's date and time to the PC's local time (to the second). `--query` only reads it. |
| `test_sync_time.py` | Tests for `sync_time.py` against a fake watch. |
| `serial_bridge.py` | Lets avrdude here use a USB serial adapter on another machine (nexus), over SSH. |

## PC setup (done on avatar 2026-12-22)
1. arduino-cli. On avatar it is `C:\Users\yatha\Agents\Tools\arduino-cli\arduino-cli.exe` (`flash.ps1` finds it).
2. `arduino-cli config add board_manager.additional_urls https://mcudude.github.io/MiniCore/package_MCUdude_MiniCore_index.json`,
   then `arduino-cli core update-index` and `arduino-cli core install MiniCore:avr`.
3. `python -m pip install pyserial`.
4. Windows normally installs the CP210x driver by itself. If no COM port appears, install Silicon Labs'
   "CP210x VCP" driver.

In the Arduino IDE instead: board settings as in the sketch header, libraries from `../../watch/SW/libraries`.

## Before the first use: the programmer board (checked from the KiCad files, 2026-12-22)
- **Fit R6 (0 Ω) and R4 (9.1 kΩ). R7 and R8 (0 Ω) only after the RX/TX check below.** The BOM has no part number for them, so the assembly house
  probably left them off. R6, R7 and R8 are in series with RTS, RXD and TXD: with the pads open, nothing
  reaches the watch. A solder bridge across each does the same job. R4 is the lower half of the CP2102N's
  VBUS divider (with R5, 4.7 kΩ).
- **Pogo pins:** J1-J6 are enough to upload and set the time. J7-J12 are only for an ISP programmer on J13.
- **Leave the J4 (3V3) pin out when the watch has its battery in.** J4 puts the regulator's 3.3 V straight
  on the watch's VCC pad, which pushes current into the CR2032 (a primary cell): in the watch's gerbers the
  cell sits straight on VCC, with no diode. The battery has to stay in anyway, or the RTC forgets the time
  the moment the watch leaves the jig. On battery power the watch runs at 3.0 V and the CP2102N's 3.3 V
  signals are within its limits. The pins can be dropped into the base unsoldered, so J4 is easy to leave
  out; fit it only to work on a board with no battery.
- **ISP:** an ISP programmer on J13 must be set to 3.3 V, never 5 V, with the watch on the jig. It is only
  needed to burn a bootloader or fuses.
- Pad order: J1 RTS to DTR (reset), J4 3V3 to VCC, J5 CTS to CTS (ground on the watch), J6 GND to GND.
- **J2 (TXD) and J3 (RXD): not settled, probably the wrong way round.** The real board labels their pads RX and TX, which looks right. In the
  watch's gerbers (an older revision, labelled TX and RX) the same pads go to the ATmega's own TXD (pin 31) and RXD (pin 30), so TX would meet
  TX. Check with a meter, battery out: if the pad next to DTR beeps with ATmega pin 31, cross the lines with two wires (R7's chip side to R8's
  pogo side, and R8's chip side to R7's pogo side). If it beeps with pin 30, fit R7 and R8 as they are.

## The printed jig
The set of 2026-12-29 (tray V2, base V5, lid V3, two keys; not printed yet) fits the C&K PTS647 switch and the 0.96 mm watch board, and needs no
screws. Four pogo pins are enough: J1 RTS, J2 TXD, J3 RXD, J6 GND. See `../HW/3Dprint/README.md`.

## Upload
1. Battery in the watch. Put it in the jig, LEDs up, and lock the lid (`../HW/3Dprint/README.md`, "Use").
2. `.\flash.ps1` (from this folder). All LEDs light for 0.4 s after the upload, then the script prints the
   time it set and the time the watch reports.
3. Later, to set only the clock: `python sync_time.py`.

If the upload cannot sync with the bootloader: check R6-R8 and the pad alignment first.

**Bootloader (read from the watch, 2026-12-29):** version 8.0, 9600 baud, ATmega328P (`1E 95 0F`); it starts at 0x7E00. It speaks the older STK500
protocol, avrdude's `-c arduino`. `flash.ps1` uploads through MiniCore 3, which uses `-c urclock`; that has not been tried on this watch. If it
fails, use avrdude directly, as below.

## Without the jig: an FT232R adapter on nexus (worked 2026-12-29)
This is how `binaryWatch` got onto the real watch: adapter `A50285BI` in nexus, wires soldered on, coin cell in.
- Wires: GND, DTR, RX and TX. DTR is a must, because the bootloader only listens for about a second after a reset. VCC stays off while the cell is in.
- No answer: swap RX and TX. That was the fix here; which wire ended up on which pad was not noted.
- Own bytes coming back: a leak between TX and RX. Loose contacts through the jig did that; soldered wires did not.

Upload in Git Bash, from this folder, after `flash.ps1 -CompileOnly` (avrdude is in `%LOCALAPPDATA%\Arduino15\packages\MiniCore\tools\avrdude\8.3`):
```
PORT=/dev/serial/by-id/usb-FTDI_FT232R_USB_UART_A50285BI-if00-port0
ssh -L 7001:127.0.0.1:7001 nexus@nexus-lan "python3 - --port $PORT" < serial_bridge.py      # leave it running
avrdude -C <its etc/avrdude.conf> -c arduino -p m328p -b 9600 -P net:127.0.0.1:7001 -U flash:w:binaryWatch.ino.hex:i   # second window
ssh nexus@nexus-lan "python3 - --port $PORT" < sync_time.py                                  # set the clock
```
The firmware that was on the watch before is in `../../watch/SW/backup/`. To put it back, write `flash_2026-12-29_restore.hex` the same way.
