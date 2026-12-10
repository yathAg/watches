# Watch case MK III V3 (screw-on bezel, push-switch crown)

This redesigns the MK II case (`Watch_*_MK_II.stl` in `watches/wrist_watch/instructibles_archive/`, by Sverd Industries). It is one top-loading case:
- A **screw-on bezel** seats flush on the case. It has a bevelled top edge and a smooth flank.
- The lugs follow **MK II's curves**: a convex top, undersides that curve down to the wrist, and R3 blends into the round body.
- A **Same Sky TS11 push switch** sits under the PCB, with a **printed crown** press-fit on its stem. There are no screws anywhere.
- The strap sits flush against a shoulder between the lugs.

**V3 (2026-12-10)** fixes what the V2 prints (black and silver, 2026-12-08) showed:
- **Supports welded on.** The rib grid could not be removed, and the back tore when it was pried.
  - V2 carried the back on about 360 solid 0.8 × 0.8 mm posts (around 230 mm², 11 % of the back) across a 0.2 mm gap. At 0.08 mm layers that gap is only 2.5 layers.
  - V3 ribs never touch the case. They stop 0.24 mm short (3 layers), and their top 0.24 mm narrows to a single 0.4 mm line. The case rests on **64 tapered tips** (Ø0.8 → Ø0.7, about 25 mm² in all), which snap at the tip.
  - The Bambu G-code was checked layer by layer. Every tip prints up to the layer under the back, while a Ø0.5 or Ø0.6 tip top is dropped by the slicer.
  - Because this is the last lab print of the semester, the plate hedges with **two cases**:
    - `case_V3`: the supports above.
    - `case_b_V3`: 0.32 mm gap and Ø0.6 tips. Only about 10 tips reach the back, so it releases even if case A sticks, at the cost of a rougher back.
- **Stringing inside the bezel.** It came from the 12 tick slots that split the inner cone. The V3 cone is smooth.
- **The crown was very loose** on the switch stem. The V2 Ø3.8 socket printed true to size at 0.08 mm layers, and the stem is thinner than the Ø3.5 we assumed; its real size is unknown because the datasheet drawing could not be read. V3 prints a **ladder of 7 crowns** (sockets Ø2.4–3.5). Use the snug one.
- **Thickness** stays at 13.3 mm, because the 6 mm tall TS11 body sets it (user, 2026-12-10).

V1 (back-loading case A with a bayonet caseback, and case B with a twist-lock bezel) is in `archive/V1/`. Its prints showed a proud twist-lock ring, a hard crease where the slab lugs met the body, and a side switch that didn't fit its holes. V2 is in `archive/V2/`.

![Full assembly](renders/assembly_full_V3.png)

The parametric source is `watch_case.py` (build123d + manifold3d); `render.py` makes the two assembly images. Folders:
- `print/` holds the print-ready STLs and the 3MF plate, already oriented;
- `cad/` holds the STEP files;
- `renders/` holds the PNGs;
- `ref/` holds the fit photos.

The master copy, with older versions in `archive/`, is in `Agents/3Dprints/watch_case/` (private repo `yathAg/3Dprints`); the `watches` repo has a copy in `wrist_watch/watch/HW/3Dprint/`.

| Part | File | What it does |
|---|---|---|
| Case | `case_V3`, `case_b_V3` | Body with curved MK II lugs and a female thread (P1.0, 2 turns) in the top of the bore. The crown boss is at 3 o'clock and the carrier key slot at 9. It prints on **built-in break-away supports** in the same STL. The two files differ only in the supports (see above). |
| Bezel | `bezel_V3` | Screws on clockwise and seats hard on the case top. Same Ø42 as the case, so the joint is flush (0.2 mm chamfer on both edges). 1.0 mm 45° bevel on the top edge, smooth flank. The crystal is glued into its top recess. Inside, a smooth 45° cone runs from the crystal seat down to the lip that clamps the PCB rim. |
| Carrier | `carrier_V3` | Same part as `carrier_V2`, not on the V3 plate: reuse a V2 carrier. It holds and centres the PCB and is keyed so it cannot turn. Its ledge follows MK II's proven component keep-out, and 4 leaf springs push the PCB up against the bezel lip. PLA; if the PCB rattles after weeks of wear (the leaves crept), reprint it in PETG. |
| Crowns | `crown_s2p4_V3` … `crown_s3p5_V3` | Ø7.6 cap with 14 flutes. Its sleeve goes through the wall and press-fits on the switch stem. One crown per socket Ø, marked by notches in the sleeve end (hidden inside the case): see the table below. |
| Support coupon | `support_coupon_V3` | Three 14 × 14 slabs on the V3 supports (gap/tip 0.24/0.6, 0.24/0.7 and 0.32/0.6; 1, 2 and 3 notches). STL only: on its own, Bambu warns "floating regions". |
| Thread coupon | `thread_coupon_V3` | The top 2.8 mm of the case. STL only, for re-testing the thread fit after changing the clearance. |
| Crystal dummy | `crystal_dummy_V3` | 38 × 1.5 disc for fit tests until the real crystal arrives. Not on any plate. |

| Crown | Socket Ø | Notches |
|---|---|---|
| `crown_s2p4` | 2.4 | 1 |
| `crown_s2p6` | 2.6 | 2 |
| `crown_s2p8` | 2.8 | 3 |
| `crown_s3p0` | 3.0 | 4 |
| `crown_s3p2` | 3.2 | 5 |
| `crown_s3p35` | 3.35 | 6 |
| `crown_s3p5` | 3.5 | 7 |

The plate is a Bambu Studio project at 0.08 mm layers (finest), 3 walls and the Arachne wall generator. The weight comes from a Bambu Studio CLI slice, and the plate gives no slicer warning.

| Order | Plate | Parts | Sliced |
|---|---|---|---|
| PLA, black | `watch_case_black_V3.3mf` | case, case_b, bezel, 7 crowns | 17.0 g, ~100 min |

`python watch_case.py --plates` re-plates from the exported STLs; the lists are in `PLATES`. STEP files of every part are in `cad/` for other CAD or a resin/metal vendor. The case and bezel STEPs are **without the thread**: it is modelled as a mesh, so the STLs have it. Thread spec: single-start right-hand, P1.0, 45° flanks, depth 0.45; the female minor Ø is 38.3 and the male root Ø 37.8 (0.25 radial clearance).

Technical renders: `render_V3.png` shows the exploded view, the crown-axis section, the thread/bezel section, a lug section against the MK II outline (dashed), and the top view with the supports. `render_parts_V3.png` shows every part as printed and from below.

## Hardware
- **Side switch: Same Sky TS11-674-55-BK-160-RA-D** (DigiKey 2223-TS11-674-55-BK-160-RA-D-ND): right-angle tactile, 160 gf, 5.5 mm actuator.
  - Fitting it to the watch PCB:
    - Clip off the two mounting pegs (pins 3 and 4).
    - Bend the two switching pins (1 and 2) in from 4.5 mm to 2.54 mm pitch so they go into the PCB's switch holes.
  - Solder it on the **back** of the PCB (the battery side), body against the board, stem pointing out at 3 o'clock.
  - The body sits 1.15 mm inboard of the pins; the stem axis is 4.0 mm below the board. The stem diameter is unconfirmed (thinner than 3.5).
- 2× 20 mm spring bars.
- A Ø38 × 1.5 flat mineral crystal, plus CA or UV glue for it (and optionally one drop for the crown).

![Assembly steps](renders/assembly_V3.png)

## Assembly
1. **Crystal into the bezel.** Run a thin bead of glue on the 0.7 mm seat ring, drop the crystal into the top recess, press it flat, and let it cure.
2. **Carrier into the case**, with its key at 9 o'clock in the slot opposite the crown hole. The leaf springs face up.
3. **PCB in, LEDs up**, with the switch toward the crown hole. It drops straight down: the stem tip (r 18.65) stays inside the bore (r 19.15).
4. **Screw the bezel on** clockwise, about 2 turns, until it seats on the case. Hand tight. The lip presses the PCB down 0.35 mm onto the carrier springs.
5. **Pick the crown.** Before fitting the PCB, try the crowns on the switch stem by hand, from the smallest socket (`s2p4`, 1 notch) up.
   - Keep the first one that pushes on with firm thumb pressure and doesn't fall off when shaken.
   - If one splits, take the next size up.
6. **Push the crown on** from outside until the cap stops on the boss, then let go.
   - While you push, the switch bottoms first (it clicks), then the socket slides further onto the stem.
   - When you let go, the switch spring pushes the crown back out by exactly the switch's travel (about 0.25 mm). A full press therefore always ends at the switch's own hard stop, and the boss protects it.
   - A drop of CA in the socket first makes it permanent.
7. **Straps.** Drill the bar holes to Ø1.0 (they go through the lugs), then fit the straps on the spring bars.

To open: pull the crown off (unless glued), then unscrew the bezel anticlockwise.

## Printing (files are already oriented)
- **Case:** back down, on its built-in supports.
  - The lowest points are the lug tips, which end in flat 1.5 mm feet, 1.6 mm below the back.
  - A rib grid fills the space under the back, the curved lug undersides and the crown boss: 0.8 mm ribs at a 2.4 mm pitch plus cross ribs every 6 mm, with the top 0.24 mm narrowed to 0.4.
  - The ribs stop 0.24 mm short of the case (0.32 on case B). The case rests only on 64 tapered tips, every 4.8 mm on every other rib, staggered.
  - It is part of the same STL, so the lab prints it as is. **Do not add slicer supports.**
  - To remove: start at a lug end and peel the grid off with pliers (the tips snap one row at a time), then sand the back (it is the wrist side).
  - The crown hole is a teardrop (point up), so it needs no support.
- **Bezel:** top face down, bevel on the bed. The male thread and the inner cone are 45°, so it prints without supports.
- **Carrier:** bottom down.
- **Crowns:** end face down. The socket opens upward.
- **Coupons:** back down.

Printability check: every part was sliced every layer, and anything a 0.4 mm nozzle line cannot fill was flagged.
- On the case, all of it is on the supports: the single-line rib tops and the tips.
- On the bezel and crowns it is 0.04–0.3 mm³ of chamfer corners and notch edges.

## Fits worth checking
- **Thread.** 0.25 mm radial clearance on 45° flanks. It held well on the V2 prints (2026-12-10).
- **Crown socket.** Pick from the ladder (Assembly step 5). Then set `SW_STEM_D_MEASURED` (stem Ø, or the snug socket + 0.05) and regenerate: the ladder collapses to one crown.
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
