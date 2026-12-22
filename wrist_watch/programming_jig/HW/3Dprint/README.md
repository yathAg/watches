# Programming jig (3D printed, 3 pieces)

These parts hold the watch PCB ("dial") on the programmer's pogo pins.

**Base V4 (2026-12-22) is not printed.** It is for the watch's new side switch, a C&K PTS647 standing on edge under the dial. The printed set is tray V1, base V3 and lid V2; base V3 was cut for the old TS11 switch (see "Using the printed base V3 with the new switch"). The tray and lid are unchanged and work with either base.

Folders: `print/` holds the print-ready STLs and the one-plate 3MF `jig_plate_V4.3mf` (already oriented; tray V1, base V4, lid V2; Bambu-sliced 18.8 g, about 50 min, no slicer warnings), `cad/` the STEP files, `renders/` the PNGs. To order only the base, send `jig_base_V4.stl`.

| Part | File | What it does |
|---|---|---|
| Tray | `jig_tray_V1.stl` / `.step` | The programmer board sits in it. Two pegs come up through H2/H4 (9 and 3 o'clock). There are hex-nut pockets under H1/H3, a USB-C cut-out, and clearance under the board for through-hole pins. |
| Base | `jig_base_V4.stl` / `.step` | Sits on the pegs and is held by 2 screws from the top through H1/H3, which clamp base, board and tray together. Holds the 12 pogo pins upright (Ø2.0 guide holes, Ø2.8 × 0.9 flange pockets) and centres the Ø35.2 dial. A slot at 3 o'clock takes the switch button, which reaches 3.6 mm past the dial's edge; the slot is open to the top, so the dial drops straight in, and it keys the dial's rotation (within 0.7°). |
| Lid | `jig_lid_V2.stl` / `.step` | Twist-lock clamp ring. Turn it 28° clockwise and its lip presses the dial's rim down, compressing the pins 0.89 mm (64 % of stroke). The window leaves the LEDs visible. The lugs are unevenly spaced, so it only fits one way. |

The base has flats facing the J13 and J15 headers, and the lid's lug tabs never pass over them, so a
2x3 IDC cable plug on either header clears the jig.

Renders: `render_unlocked.png`, `render_locked.png`, `render_exploded.png`, `render_cutaway.png`
(a cut through both screws) and `render_assembly_V4.png` (assembled, cut through the switch, below). `preview.png` shows the parts, a top-view overlay and sections.
`watch_programmer_jig.py` is the parametric source (build123d) and `render.py` makes the renders.
Older versions are in `archive/`: the 2-piece V1, base V2 and base V3, each with its script. The programmer PCB is next door in `../PCB/`, and the flashing scripts and soldering notes are in `../../SW/`.

![Assembled, cut through the side switch](renders/render_assembly_V4.png)

## Hardware
- 2× M3 × 10 socket cap screws (DIN 912).
- 2× M3 hex nuts. The pockets are a snug 5.75 mm across flats, so the nuts press in from below and stay put.
- 6 or 12 Mill-Max 0907-2-15-20-75-14-11-0 pins on J1–J6 (serial: RTS TXD RXD 3V3 CTS GND) and/or
  J7–J12 (ISP, J13). Solder them to the pads, or just drop them into the base: the flange is trapped in a
  pocket under the base and the spring keeps it pressed on the pad.

## Assembly
1. Press the 2 nuts into the pockets on the underside of the tray.
2. Drop the programmer board into the tray, over the pegs.
3. Put the base on top of the pegs.
4. Fit the 2 M3 × 10 screws from the top, through the base ears into the nuts.
   The screw heads sit in counterbores below the dial.

## Printing
Use PLA, 0.2 mm layers and 3–4 walls, with **no supports**. The files are already oriented:
- **Tray:** floor down. The nut pockets open on the bed face with a 6 mm bridge over each.
- **Base:** programmer face down.
- **Lid:** top face down.

Expected weight is about 10.5 g for the tray, 7.4 g for the base and 1.7 g for the lid.

## Use
1. Drop the dial in LED side up, with the switch button (under the board at 3 o'clock) in the base slot. It only fits one way.
2. Line up the ticks on the lid tabs with the ticks under the base slots, then lower the lid.
3. Turn the lid **clockwise** 28° (the engraved arrow) until it clicks into the end pocket.
4. Upload over USB-C (CP2102N), or use ISP through J13. Turn it back anticlockwise to release.

## Using the printed base V3 with the new switch
Base V3's slot ends at r 19.05, and the new button reaches about r 21.2, so the dial will not seat. Cut the slot about 2.5 mm further out with a knife or a file, at the width of the button, down to where the top of the tray peg appears (the H4 peg sits right under the button). Leave the outer wall standing. The V3 body pocket is wider than the new switch, so it no longer sets the rotation: line the pads up over the pins by eye before locking the lid.

## Dimensions worth checking
- **The switch dimensions are estimates** (datasheet body 4.5 × 4.5 × 2.9 hanging 4.5 below the dial; button Ø2.3 on an axis 2.25 below the dial, tip at r 21.2). Measure them before printing base V4 and set `SW_*`; the watch case README lists what to measure.
- **The button passes 0.2 mm above the H4 tray peg** (peg top at 3.0, button underside at 3.2 with the lid locked). If the button sits lower than estimated it rests on the peg: file 0.5 mm off that peg.
- The slot is 0.25 mm wider than the button on each side. Between the slot and the lid's nearest entry slot there is a 0.6 mm neck of plastic above z 7.2; it carries no load.
- Pin guide holes: base V2 had Ø1.9 for the Ø1.5 barrel, and the pins went in only with pressure (2026-12-08).
  V3 and V4 have Ø2.0 holes and Ø2.8 × 0.9 flange pockets, leaving room for a solder fillet.
- The pegs are Ø3.0 for the 3.2 mm board holes. If they print fat, sand them lightly.
- The tray leaves 3.6 mm under the board for through-hole pins, which are assumed to stick out about
  3 mm. Trim longer header pins.
