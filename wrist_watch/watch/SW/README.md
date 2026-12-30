# Watch firmware

| Folder | What |
|---|---|
| `binaryWatch/` | Current firmware (2026-12-22). Time is set with the button or from the PC. **On the real watch since 2026-12-29**: uploaded and verified, starts, talks to the RTC, clock set from the PC. Buttons, display and sleep current still to be checked (below). |
| `simpleTime/` | The firmware the watch has run for years. Known good; keep it as the fallback. |
| `backup/` | What was on the watch until 2026-12-29: `..._full.hex` is all 32 KB as read, `..._restore.hex` the same without the bootloader, for writing back. It contains texts that `simpleTime` does not have, so it is not simply that sketch. |
| `libraries/` | RTClib 2.1.1 and Adafruit BusIO (both sketches), LowPower (simpleTime only). |
| `tests/` | PC tests for `binaryWatch` (below). |

Board settings (MiniCore): ATmega328, variant 328P / 328PA, internal 1 MHz, BOD 1.8 V, bootloader Yes (UART0),
EEPROM retained, LTO disabled. Upload with `..\..\programming_jig\SW\flash.ps1` (see that folder's README).

## Using the watch (binaryWatch)

The four LED columns are BCD digits: hour tens, hour units, minute tens, minute units (bottom LED = 1).

| Button | Result |
|---|---|
| Tap | Wake and show the time. Off 8 s after the last press. |
| Tap again | Date (day, month). Tap again: back to the time. |
| **Hold 5 s** | **Set the hour.** The hour stays lit and the bottom LEDs of the two minute columns take turns. Each tap adds one hour (23 goes to 0). Leave it 8 s: saved, all LEDs flash once. |
| Hold 1.5 s while setting the hour | Set the minute the same way (bottom LEDs of the hour columns take turns). Hold 1.5 s again, or leave it 8 s: saved. |

- For the US time change: hold 5 s, tap once (spring) or 23 times (autumn), let go. An hour change writes only
  the RTC's hour register, so the seconds keep running and no accuracy is lost.
- A minute change also sets the seconds to zero at the moment it is saved, so save on the minute.
- Entering set mode and changing nothing writes nothing.
- The date cannot be set with the button (user, 2026-12-22). It is set from the PC, with the time:
  `..\..\programming_jig\SW\sync_time.py`.
- At reset (battery in, or an upload) all LEDs light for 0.4 s, then the watch listens to the PC for 3 s and
  ignores the button meanwhile.
- If the RTC lost power (battery swap), all LEDs flash three times each time the watch wakes, until the time
  is set by button or PC. Setting by button clears the warning but leaves the date at 2000-01-01.
- A button held for 30 s (pressed by a strap or in a bag) turns the display off and discards any unsaved
  change. Releasing it does not wake the watch.

Constants are at the top of `binaryWatch/watch_logic.h` (hold times, on time) and `binaryWatch.ino` (LED slot
time). `MIN_SLOTS = 8` sets brightness: each lit LED is on 1/8 of the time when up to 8 are lit.

## What was wrong with the old sketches (review, 2026-12-22)

`simpleTime`:
- A tap shorter than 100 ms is ignored: the code waits 100 ms and then needs the button still down.
- Brightness changes with the number of lit LEDs. Most of each frame is `digitalWrite` overhead at 1 MHz.
- The time is read once per press, so the display is frozen for its 10 s.
- The time is set by editing `rtc.adjust(...)` and uploading twice. If the line is left in, every reset
  rewinds the clock.
- After a battery swap it shows 2000-01-01 with no warning.
- It wakes on a falling edge of INT0, which the ATmega datasheet does not promise in power-down (it works).
- The I2C clock setting underflows at 1 MHz, so the RTC is read at 1.9 kHz (about 50 ms per read).
- Dead code: `else if (k = 0)`, `delay(0.5)`, three unused names.

`timeUpdate` (deleted 2026-12-22; it is in git history) never ran on a watch and could not have:
- No wake interrupt was attached, so it slept forever after 10 s.
- The display loop switched a column off again for every 0 bit, so digits below 8 showed blank.
- It read the RTC over I2C on every pass of the loop, and its set mode never timed out.

Not changed in `binaryWatch`, on purpose: unused processor pins are left as inputs, as before. Pulling them up
saves a little current only if nothing on the board ties them low, and there is no schematic to check (a pin
tied low would cost about 85 µA). A CR2032 already lasts over 6 months.

## Tests

```
# 1. logic on the PC (any C++11 compiler): button, modes, digits, time command
c++ -std=c++11 -Wall -Wextra -o test_logic tests/test_logic.cpp && ./test_logic

# 2. the compiled firmware in an emulated ATmega328P with a mock DS3231 (Node; npm i avr8js next to the script)
..\..\programming_jig\SW\flash.ps1 -CompileOnly
node tests/emulate.mjs %TEMP%\watch_build_binaryWatch\binaryWatch.ino.hex
```
On 2026-12-22: 47 of 47 logic checks and 46 of 46 emulator checks passed. The emulator run covers the lamp
test, the PC window, tap / date / off, both set modes and exactly which RTC registers they write, a stuck
button, 8 ms and bouncy presses, the lost-power warning and an RTC that does not answer.

## Bench checklist for the first real upload

1. Upload. All LEDs light for 0.4 s; the script prints the watch's time. **Done 2026-12-29**, the clock was right to the second (LEDs not yet seen).
   How: "Without the jig" in `..\..\programming_jig\SW\README.md`.
2. Tap: time. Tap: date. Tap: time. Dark after 8 s.
3. Hold 5 s, tap twice, wait 8 s: the hour is 2 later. Set it back with 22 taps.
4. Hold 5 s, hold 1.5 s, tap: the minute moves; wait 8 s.
5. Brightness and flicker against the old firmware. Brighter: lower `MIN_SLOTS`.
6. Sleep current with a µA meter in series with the cell (display off). Compare with `simpleTime` if it is
   more than a few µA.
7. If anything misbehaves: `flash.ps1 -Sketch simpleTime` puts `simpleTime` on, or write `backup\flash_2026-12-29_restore.hex`.
