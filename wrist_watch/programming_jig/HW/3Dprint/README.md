# Programming jig (all printed, no screws)

These parts hold the watch PCB ("dial") on the programmer's pogo pins.

**Set of 2026-12-29: tray V2, base V5, lid V3, two keys V1. Not printed yet.** The two M3 x 10 screws and nuts of the older sets are gone: two printed wedge keys hold the jig together. All parts belong together. Only lid V3 also fits the older bases.

It is drawn for the real watch: PCB 0.96 mm thick and the C&K PTS647 side switch, both measured on 2026-12-28.

| Part | File (`print/`, `cad/`) | What it does |
|---|---|---|
| Tray | `jig_tray_V2` | The programmer board sits in it on 4 pegs (H1 to H4). Two posts with a window stand at 12 and at 6 o'clock. USB-C cut-out, and clearance under the board for through-hole pins. |
| Base | `jig_base_V5` | Goes over the pegs; its two tabs drop in between the posts. Holds the pogo pins upright (Ø2.0 guide holes, Ø2.8 x 0.9 flange pockets) and centres the Ø35.2 dial. The slot at 3 o'clock takes the switch button and stops the dial from turning (within 0.8°). |
| Key, 2x | `jig_key_V1` | A flat wedge. Pushed sideways through the posts, it presses the base's tab onto the board. 4 mm more or less travel makes up 0.4 mm of height, and friction holds it. |
| Lid | `jig_lid_V3` | Twist-lock clamp ring. Turn it 28° clockwise and its lip presses the dial's rim down, compressing the pins 0.89 mm (64 % of stroke). The window leaves the LEDs visible. The lugs are unevenly spaced, so it only fits one way. |

The base has flats facing the J13 and J15 headers, and neither the lid's tabs nor the posts and keys come near them, so a 2x3 IDC plug fits on either header.

![Exploded](renders/render_exploded.png)

More pictures in `renders/`: `render_unlocked`, `render_locked`, `render_cutaway` (through both keys), `render_assembly_V6` (through the switch) and `preview` (parts, top view, sections). `watch_programmer_jig.py` is the parametric source (build123d) and `render.py` makes the renders. Older versions are in `archive/`, each with its script; `archive/V5/` has the last set with screws.

## What you need besides the prints
**Only pogo pins: Mill-Max 0907-2-15-20-75-14-11-0. Four are enough** to upload and to set the time: J1 RTS, J2 TXD, J3 RXD, J6 GND.

- J5 (CTS) isn't used. Leave J4 (3V3) out while the watch has its battery in (`../../SW/README.md` says why). J7 to J12 are only for an ISP programmer on J13.
- No soldering: each pin stands on its pad and its own spring presses it down.
- **Without pogo pins** the jig can't make contact. For a single upload you can solder four wires from header J15 (2 TXD, 3 RTS, 4 RXD, 5 GND) to the same pads on the watch's back instead; then you don't need the jig at all.

## Assembly
1. Lay the programmer board into the tray, over the 4 pegs.
2. Put the base on the pegs, with its tabs between the posts. It only lines up with the pads one way: the row of six holes over J1 to J6.
3. Push a key into each pair of posts, flat edge up, from the left at 12 o'clock and from the right at 6 o'clock. Stop when it is snug; don't hammer it. To open, push the thin end back.
4. Drop the pins into J1, J2, J3 and J6 from above, flange down. If the flange (Ø1.83) doesn't pass the hole, take the base off and put the pins in from below.

![Cut through both keys](renders/render_cutaway.png)

## Use
1. Drop the dial in LED side up, with the switch button (under the board at 3 o'clock) in the base slot. It only fits one way.
2. Line up the ticks on the lid tabs with the ticks under the base slots, then lower the lid.
3. Turn the lid **clockwise** 28° (the engraved arrow) until it clicks into the end pocket.
4. Upload over USB-C (CP2102N), or use ISP through J13. Turn it back anticlockwise to release.

![Assembled, cut through the side switch](renders/render_assembly_V6.png)

## Printing
PLA, 3 to 4 walls, **no supports**; the files are already oriented. One print at 0.2 mm layers and 4 walls: 24 g, 64 min, the key twice. The watch's bezel and crowns need 0.08 mm, so they are a print of their own (user, 2026-12-29).

- **Tray:** floor down, posts up. **Base:** programmer face down. **Key:** on its side. **Lid:** top face down.

About 12.8 g for the tray, 8.0 g for the base, 1.8 g for the lid and 0.3 g per key.

## Dimensions worth knowing
- **The height of the button's axis** (2.33 below the dial, ± 0.08) is the one estimate left. The peg under it (H4) ends 0.76 below the button, so it clears even while the lid turns over the click, 0.3 mm lower.
- Pin guide holes: base V2 had Ø1.9 for the Ø1.5 barrel, and the pins went in only with pressure (2026-12-08). Ø2.0 since V3.
- The pegs are Ø3.0 for the 3.2 mm board holes. If they print fat, sand them lightly.
- The tray leaves 3.6 mm under the board for through-hole pins, which are assumed to stick out about 3 mm. Trim longer header pins.
- The keys see little force: about 0.9 N per pin, so 4 N with four pins and 11 N with twelve.
