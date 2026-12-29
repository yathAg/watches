# Watch case MK III V6 (thin PLA watch)

A PLA watch to wear until the aluminum one: black case, light gray bezel and crown, 38 x 1.0 mm crystal. It is 42 mm wide and **10.1 mm thick** at the centre (V5 11.4, V3 13.3). Three parts, no carrier, no springs, no screws. The design started as a redesign of Sverd Industries' MK II case (`wrist_watch/instructibles_archive/`).

**The case is printed and came out perfect** (user, 2026-12-29), our first part on a PETG support. The bezel is perfect too. **Crown V8 is not printed yet.** V6's sockets (2.10 to 2.25) didn't go on the 2.22 rod. Of V7's six (2.30 to 2.50) the 2.50 fitted best, but its cap almost touched the case, so the click was weak. V8 has that socket, a 0.5 mm longer sleeve and a red Y.

![Full assembly](renders/assembly_full_V6.png)

## What sets the size

Measured by the user with calipers on 2026-12-28. Each value is a constant at the top of `watch_case.py`.

| Measured | Value | What it gives |
|---|---|---|
| PCB | 0.96 | `PCB_T` (the gerbers' job file says 1.57) |
| PCB + switch | 5.62 | the switch hangs 4.66 below the PCB |
| PCB + cell holder | 4.70 | it hangs 3.74 |
| PCB + RTC | 3.50 | it stands 2.54 above the PCB |
| Switch width | 4.5 | switch pocket |
| Switch rod | Ø2.22 at the base, Ø2.15 at the tip | crown sockets |
| Rod tip past the PCB edge | 3.0 | rod tip at radius 20.6 |

Thickness, bottom to top: floor under the switch 0.56, gap 0.22, switch 4.66, PCB 0.96, RTC 2.54, gap 0.14, crystal 1.0, bezel edge 0.04. Only a lower switch or RTC would make it thinner.

Still estimated: the height of the rod below the PCB (2.33 ± 0.08; the sleeve has 0.35 around it) and the heights of the SMDs (their pockets are 2.4 deep).

## Parts

| Part | File (`print/`) | What it does |
|---|---|---|
| Case | `case_V6` | One piece. The flank rounds under to a Ø35 back and the lugs curve 1.64 mm down toward the wrist. The PCB lies on a ledge inside. |
| Cradle | `cradle_V6` | PETG, thrown away. Fills the space between the bed and the curved underside. Tab at 9 o'clock. |
| Bezel | `bezel_V6` | Screws on clockwise, about two turns. Holds the crystal and clamps the PCB. |
| Crown | `crown_V8` (3MF, two colours) | One piece, press-fit on the switch rod: straight Ø2.50 socket with a short lead-in. The rod ends on the socket's bottom, so the crown can't creep toward the case: 0.75 mm free at rest, 0.5 at full press. A red Y, 0.44 deep, lies flush in the face. |

STEP files are in `cad/`: the bezel's is without the thread, and the case and cradle have none (they are stacks of 0.08 mm slabs).

**PCB ledge:** 251 mm² under the board (MK II had 150), cut only around the parts under the PCB with 0.4 mm clearance. The PCB's rim is carried all round except at the switch. Pad positions come from the gerbers. The board in the watch is a later revision than the gerbers: R2 and the cell holder's tabs were added from `ref/post_switch/2.jpeg`, so a part neither source shows would be missed.

**Play:** 0.1 mm per side around the PCB. The bezel's lip lands on the PCB 0.1 mm before the bezel reaches the case, so the PCB is always clamped and a hairline gap under the bezel is normal. The switch body in its pocket stops the board from turning.

## Printing on genesis

0.08 mm layers, 3 walls, Arachne, 100 % infill. All jobs slice without warnings.

| Job | Main nozzle (AMS) | Auxiliary nozzle (external spool) | Sliced |
|---|---|---|---|
| `watch_case_black_V6.3mf` | black PLA | PETG, black if possible | 10.5 g PLA + 5.1 g PETG with the prime tower, 98 min |
| `bezel_V6.stl` | light gray PLA | not used | printed on 2026-12-29 with the V6 crowns |
| `crown_V8.3mf`, 4 copies on one bed | light gray PLA and red PLA, both in the AMS | not used | see `PRINT_LOG.md` |

- `interface_shells=1` and an infill pattern that allows 100 % (`zig-zag`) are needed. `prints.py` must be given the first one with `--set`.
- **Keep the prime tower on.** Without it the case had stringing and layer separation (user, 2026-12-29): the nozzles change on nearly every layer.
- The bed runs at 70 °C in the first job because of the PETG.
- Only the four lug feet touch the bed in PLA. Everything else sits on the PETG at zero gap, on layer boundaries.

![Assembly steps](renders/assembly_V6.png)

## Assembly
1. **Cradle off.** Hold the case, take the tab at 9 o'clock and pull straight down.
2. **Crystal into the bezel** with a thin bead of CA or UV glue on the seat. Press it flat and let it cure.
3. **PCB in, LEDs up.** Raise the 9 o'clock side a few degrees, feed the switch rod into the hole at 3 o'clock, then press the board flat. If it doesn't sit flat, look at the two cut leads of the switch: they must not stand out more than about 0.2 mm below its body. If the rim is tight, sand the pocket's edge.
4. **Bezel on**, clockwise, hand tight.
5. **Crown.** Push it on until the rod reaches the bottom of the socket. The cap then stays 0.75 mm clear of the case, and a press always ends at the switch's own stop. Turn the Y upright.
6. **Straps**, 20 mm, on spring bars. The Ø1.3 holes are used as printed. 12 o'clock has room for a 4.0 mm thick strap end, 6 o'clock for 3.5.

To open: pull the crown off, unscrew the bezel, lift the PCB out with its 9 o'clock side first.

## Hardware
- Switch C&K PTS647SM70SMTR2 LFS (DigiKey 9649864), fitted.
- Flat crystal 38 x 1.0 mm.
- 2x 20 mm spring bars.

## Checks the script runs
- No clash between the case, bezel, crystal, crown and the board with its switch, cell holder, RTC and underside parts.
- The bezel unscrews without touching; pulled straight up it holds. Thread P1.0 with 39 mm² of contact (V3's, which held, about 31).
- The PCB tilts in with everything on it (3° is enough).
- The cradle doesn't overlap the case and pulls straight down without catching.
- Overhangs past 45° (each layer against the one below): case on its cradle 0.4 mm³, bezel 0.5 mm³.
- Every face over PETG lies on a layer boundary.

`renders/render_V6.png` has the sections and the ledge map, `render_parts_V6.png` every part as printed.

## Aluminum version
V6 is PLA only: its walls are too thin for SLM. The metal version starts again from `archive/V5/` (`watch_case_V5.py`, `README_V5.md` with the JLC3DP limits and order steps) and needs:
- the measured values above;
- the 38 mm crystal. V5 was drawn for 36, and it is not checked that metal walls fit around 38 at Ø42;
- something that insulates the PCB from the metal. V5's carrier did that, but its leaf springs are out: they were useless and broke (user, 2026-12-28).

Older versions are in `archive/V1/` to `archive/V5/`.
