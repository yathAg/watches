# Watch case MK III V2 (screw-on bezel, push-switch crown)

This redesigns the MK II case (`Watch_*_MK_II.stl` in `watches/wrist_watch/instructibles_archive/`, by Sverd Industries). V2 is one top-loading case:
- A **screw-on bezel** seats flush on the case. It has a bevelled top edge and a smooth flank.
- The lugs follow **MK II's curves**: a convex top, undersides that curve down to the wrist, and R3 blends into the round body.
- A **Same Sky TS11 push switch** sits under the PCB, with a **printed crown** press-fit on its stem. There are no screws anywhere.
- The strap sits flush against a shoulder between the lugs.

V1 (back-loading case A with a bayonet caseback, and case B with a twist-lock bezel) is in `archive/V1/`. Its prints showed:
- The twist-lock ring sat proud, by the 0.35 mm left for its click.
- The flat slab lugs met the round body at a hard crease.
- The side switch didn't fit its holes.

![Full assembly](renders/assembly_full_V2.png)

The parametric source is `watch_case.py` (build123d + manifold3d); `render.py` makes the two assembly images. Folders: `print/` holds the print-ready STLs and 3MF plates (already oriented), `cad/` the STEP files, `renders/` the PNGs. The master copy, with older versions in `archive/`, is in `Agents/3Dprints/watch_case/` (private repo `yathAg/3Dprints`); the `watches` repo has a copy in `wrist_watch/watch/HW/3Dprint/`.

| Part | File | What it does |
|---|---|---|
| Case | `case_V2` | Body with curved MK II lugs and a female thread (P1.0, 2 turns) in the top of the bore. The crown boss is at 3 o'clock and the carrier key slot at 9. It prints on **built-in break-away supports** in the same STL. |
| Bezel | `bezel_V2` | Screws on clockwise and seats hard on the case top. Same Ø42 as the case, so the joint is flush (0.2 mm chamfer on both edges). 1.0 mm 45° bevel on the top edge, smooth flank. The crystal is glued into its top recess. Inside, a 45° cone runs from the crystal seat down to the lip that clamps the PCB rim, with 12 tick slots cut into it. |
| Carrier | `carrier_V2` | Holds and centres the PCB, keyed so it cannot turn. Its ledge follows MK II's proven component keep-out. 4 leaf springs push the PCB up against the bezel lip and take up the stack tolerance. A window at 3 o'clock passes the crown sleeve. PLA: V1 needed PETG for its crown return tongue, which V2 dropped, and the leaves only bend about 0.7 % once, at assembly. If the PCB rattles after weeks of wear (the leaves crept), reprint it in PETG. |
| Crown | `crown_V2` | Ø7.6 cap with 14 flutes. Its sleeve goes through the wall and press-fits on the switch's Ø3.5 stem. |
| Thread coupon | `thread_coupon_V2` | The top 2.8 mm of the case, STL only (not on a plate): for re-testing the thread fit after changing the clearance. |
| Crystal dummy | `crystal_dummy_V2` | 38 × 1.5 disc for fit tests until the real crystal arrives. Not on any plate. |

Each plate holds a full set of parts (case with its supports, bezel, crown, carrier), so one order gives one complete watch case. There are two colours; the parts swap between sets for a two-tone look. Plates are Bambu Studio projects at 0.08 mm layers (finest), 3 walls, Arachne wall generator. Weights come from a Bambu Studio CLI slice, and no plate gives a slicer warning.

| Order | Plate | Sliced |
|---|---|---|
| PLA, black (own filament) | `watch_case_black_V2.3mf` | 11.0 g, ~76 min |
| PLA, silver | `watch_case_silver_V2.3mf` | 11.0 g, ~76 min |

`python watch_case.py --plates` re-plates from the exported STLs; the lists are in `PLATES`. STEP files of every part are in `cad/` for other CAD or a resin/metal vendor. The case and bezel STEPs are **without the thread**: it is modelled as a mesh, so the STLs have it. Thread spec: single-start right-hand, P1.0, 45° flanks, depth 0.45; the female minor Ø is 38.3 and the male root Ø 37.8 (0.25 radial clearance).

Technical renders: `render_V2.png` shows the exploded view, the crown-axis section, the thread/bezel section, a lug section against the MK II outline (dashed), and the top view with the supports. `render_parts_V2.png` shows every part as printed and from below.

## Hardware
- **Side switch: Same Sky TS11-674-55-BK-160-RA-D** (DigiKey 2223-TS11-674-55-BK-160-RA-D-ND): right-angle tactile, 160 gf, 5.5 mm actuator.
  - Fitting it to the watch PCB:
    - Clip off the two mounting pegs (pins 3 and 4).
    - Bend the two switching pins (1 and 2) in from 4.5 mm to 2.54 mm pitch so they go into the PCB's switch holes.
  - Solder it on the **back** of the PCB (the battery side), body against the board, stem pointing out at 3 o'clock.
  - The body sits 1.15 mm inboard of the pins; the stem axis is 4.0 mm below the board.
- 2× 20 mm spring bars.
- A Ø38 × 1.5 flat mineral crystal, plus CA or UV glue for it (and optionally one drop for the crown).

![Assembly steps](renders/assembly_V2.png)

## Assembly
1. **Crystal into the bezel.** Run a thin bead of glue on the 0.7 mm seat ring, drop the crystal into the top recess, press it flat, and let it cure.
2. **Carrier into the case**, with its key at 9 o'clock in the slot opposite the crown hole. The leaf springs face up.
3. **PCB in, LEDs up**, with the switch toward the crown hole. It drops straight down: the stem tip (r 18.65) stays inside the bore (r 19.15).
4. **Screw the bezel on** clockwise, about 2 turns, until it seats on the case. Hand tight. The lip presses the PCB down 0.35 mm onto the carrier springs.
5. **Push the crown on** from outside until the cap stops on the boss, then let go.
   - While you push, the switch bottoms first (it clicks), then the socket slides further onto the stem.
   - When you let go, the switch spring pushes the crown back out by exactly the switch's travel (about 0.25 mm). A full press therefore always ends at the switch's own hard stop, and the boss protects it.
   - A drop of CA in the socket first makes it permanent.
6. **Straps.** Drill the bar holes to Ø1.0 (they go through the lugs), then fit the straps on the spring bars.

To open: pull the crown off (unless glued), then unscrew the bezel anticlockwise.

## Printing (files are already oriented)
- **Case:** back down, on its built-in supports.
  - The lowest points are the lug tips, which end in flat 1.5 mm feet, 1.6 mm below the back.
  - A rib grid (0.8 mm ribs, 2.4 mm pitch, plus cross ribs) fills the space under the back, the curved lug undersides and the crown boss. It stops 0.2 mm short of the case and touches it only through 0.8 × 0.8 mm posts every 2.4 mm along each rib. The posts are there so the slicer sees the back as supported: Bambu gives no warning.
  - It is part of the same STL, so the lab prints it as is. **Do not add slicer supports.**
  - Snap the ribs off with pliers (the posts break at the neck), then sand the back (it is the wrist side).
  - The crown hole is a teardrop (point up), so it needs no support.
- **Bezel:** top face down, bevel on the bed. The male thread and the inner cone are 45°, so it prints without supports.
- **Carrier:** bottom down.
- **Crown:** end face down. The socket opens upward.
- **Thread coupon:** back down.

Printability check: every part was sliced every layer, and anything a 0.4 mm nozzle line cannot fill was flagged.
- On the case, all of it is on the break-away ribs, where their tops meet the sloped lug undersides.
- On the bezel, carrier and crown it is 0.2–1.2 mm³ of chamfer corners, tick-slot and leaf edges.

## Fits worth checking
- **Thread.** 0.25 mm radial clearance on 45° flanks. Both sets print the full case, so check the fit on the first one.
  - Too tight: raise `PROFILES["fdm"]["thread"]` to 0.3 and regenerate.
  - Sloppy: lower it to 0.2.
- **Crown socket.** It is Ø3.8 in the model. Small vertical holes print about 0.3–0.4 mm undersize (the jig's Ø1.9 pin holes were press-tight on Ø1.5), so it should grip the Ø3.5 stem.
  - Loose: add a drop of CA.
  - Too tight to push on: drill 3.5.
- **Strap end thickness.** 12 o'clock is set for a 4.0 mm leather end and 6 o'clock for 3.5 mm. Keep the one that fits and set both ends to it (`STRAP_T`).
- **Thickness.** 13.3 mm at the centre (MK II body: 11.6). The TS11 body is 6.0 mm tall and hangs under the PCB, which sets the height. If the LED side's tallest part is under about 1.5 mm, `GAP_ABOVE_PCB` can drop from 2.5 to 2.0.

## After the prototype
Tune the fits, then make the premium case. Set `PROCESS = "sla" / "cnc" / "slm"`: the fits change and the built-in supports drop out (the lugs keep the MK II curve). The carrier stays printed in every version (PLA now, PETG if the leaves creep); for a metal case it is the insulating liner.

**On campus:**
- BIDC Form 3B+: Rigid 10K / High Temp resin, by reservation.
- Purdue 3D Printing Club: resin at about $0.30/mL.
- BIDC Fuse 1: SLS nylon.

**Online:**
- JLC3DP: black resin, or SLM 316L. 316L needs walls of at least 1.5 mm; the case wall behind the thread is 1.4.
- PCBWay: CNC aluminium with bead blast + anodize. A CNC shop cuts the thread from the drawing; the STEP has none.
