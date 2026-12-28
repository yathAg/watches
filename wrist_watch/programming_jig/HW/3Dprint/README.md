# Programming jig (3D printed, 3 pieces)

These parts hold the watch PCB ("dial") on the programmer's pogo pins.

**Lid V3 (2026-12-28) is for the real dial, which is 0.96 mm thick** (calipers), not 1.57 as in the gerbers. Lid V2 compresses the pins only about 0.28 mm on it, too little for a sure contact; lid V3 gives the intended 0.89 mm. It fits the printed base V3 and base V4 alike.

**Printed so far:** tray V1, base V3 and lid V2. Lid V3 goes on the same bed as the watch's bezel and crowns. Base V4 (for the watch's new side switch, a C&K PTS647 standing on edge under the dial) is not printed; base V3 was cut for the old TS11 switch (see "Using the printed base V3 with the new switch").

Folders: `print/` holds the print-ready STLs and the one-plate 3MF `jig_plate_V5.3mf` (already oriented; tray V1, base V4, lid V3), `cad/` the STEP files, `renders/` the PNGs. To print only one part, take its STL.

| Part | File | What it does |
|---|---|---|
| Tray | `jig_tray_V1.stl` / `.step` | The programmer board sits in it. Two pegs come up through H2/H4 (9 and 3 o'clock). There are hex-nut pockets under H1/H3, a USB-C cut-out, and clearance under the board for through-hole pins. |
| Base | `jig_base_V4.stl` / `.step` | Sits on the pegs and is held by 2 screws from the top through H1/H3, which clamp base, board and tray together. Holds the 12 pogo pins upright (Ø2.0 guide holes, Ø2.8 × 0.9 flange pockets) and centres the Ø35.2 dial. A slot at 3 o'clock takes the switch button, which reaches 3.0 mm past the dial's edge; the slot is open to the top, so the dial drops straight in, and it keys the dial's rotation (within 0.8°). |
| Lid | `jig_lid_V3.stl` / `.step` | Twist-lock clamp ring. Turn it 28° clockwise and its lip presses the dial's rim down, compressing the pins 0.89 mm (64 % of stroke). The window leaves the LEDs visible. The lugs are unevenly spaced, so it only fits one way. The lip's tip (r 16.9 to 17.5) goes down inside the base's centring band. |

The base has flats facing the J13 and J15 headers, and the lid's lug tabs never pass over them, so a
2x3 IDC cable plug on either header clears the jig.

Renders: `render_unlocked.png`, `render_locked.png`, `render_exploded.png`, `render_cutaway.png`
(a cut through both screws) and `render_assembly_V5.png` (assembled, cut through the switch, below). `preview.png` shows the parts, a top-view overlay and sections.
`watch_programmer_jig.py` is the parametric source (build123d) and `render.py` makes the renders.
Older versions are in `archive/`: the 2-piece V1, base V2, base V3 and lid V2 (in `archive/V4/`), each with its script. The programmer PCB is next door in `../PCB/`, and the flashing scripts and soldering notes are in `../../SW/`.

![Assembled, cut through the side switch](renders/render_assembly_V5.png)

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

Expected weight is about 10.5 g for the tray, 7.4 g for the base and 1.8 g for the lid.

## Use
1. Drop the dial in LED side up, with the switch button (under the board at 3 o'clock) in the base slot. It only fits one way.
2. Line up the ticks on the lid tabs with the ticks under the base slots, then lower the lid.
3. Turn the lid **clockwise** 28° (the engraved arrow) until it clicks into the end pocket.
4. Upload over USB-C (CP2102N), or use ISP through J13. Turn it back anticlockwise to release.

## Using the printed base V3 with the new switch
Base V3's slot ends at r 19.05, and the new button reaches r 20.6, so the dial will not seat. Cut the slot about 2 mm further out with a knife or a file, at the width of the button, down to where the top of the tray peg appears (the H4 peg sits right under the button). Leave the outer wall standing. The V3 body pocket is wider than the new switch, so it no longer sets the rotation: line the pads up over the pins by eye before locking the lid.

## Dimensions worth checking
- **The switch was measured on 2026-12-28** (hangs 4.66 below the dial, 4.5 wide, button Ø2.22, tip at r 20.6). It fits base V4 as drawn. Only the height of its axis (2.33 below the dial) is still an estimate, ± 0.08.
- **File 0.5 mm off the H4 tray peg** (3 o'clock, under the button). With the lid locked the button passes only 0.16 mm above the peg, and while the lid turns over the click it goes 0.3 mm lower and would touch it.
- The slot is 0.29 mm wider than the button on each side. Between the slot and the lid's nearest entry slot there is a 0.6 mm neck of plastic above z 7.2; it carries no load.
- Pin guide holes: base V2 had Ø1.9 for the Ø1.5 barrel, and the pins went in only with pressure (2026-12-08).
  V3 and V4 have Ø2.0 holes and Ø2.8 × 0.9 flange pockets, leaving room for a solder fillet.
- The pegs are Ø3.0 for the 3.2 mm board holes. If they print fat, sand them lightly.
- The tray leaves 3.6 mm under the board for through-hole pins, which are assumed to stick out about
  3 mm. Trim longer header pins.
