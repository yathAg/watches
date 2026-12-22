# Watch case MK III V4 (screw-on bezel, push-switch crown, no supports)

This redesigns the MK II case (`Watch_*_MK_II.stl` in `wrist_watch/instructibles_archive/`, by Sverd Industries). It is one top-loading case with a screw-on bezel, a printed crown on a side push switch, and no screws.

**V4 has not been printed, and its switch dimensions are estimates.** Read "Measure before printing" first.

![Full assembly](renders/assembly_full_V4.png)

## V3 print results (2026-12-22) and what V4 changes

| V3 result (user) | V4 change |
|---|---|
| The side switch was replaced by a C&K PTS647 standing on edge under the PCB. | The switch pocket, crown axis and wall hole are redrawn for it. The button reaches past the bore, so the PCB goes in tilted, button first. |
| Too thick. | 11.4 mm at the centre (V3: 13.3, MK II body: 11.6). The PTS647 hangs 4.5 mm under the PCB, the TS11 hung 6.0. The floor is 1.0 mm (V3: 1.2). |
| Not curvy or elegant next to a Seiko. | Lower flank is a bowl, the top of the flank is a rounded shoulder, the bezel is narrower than the case with a sloped top, and the lug tops sweep down to thin tips with a facet along the outer edge. |
| The break-away supports released, but left a terrible finish on the back. | No supports. The lug undersides are flat and level with the back, so the whole underside prints on the bed. The bowl leaves the bed at 45° or steeper. |
| The bezel still strings. | Cause found: V3 printed top-face down, so its flat 0.7 mm crystal seat was a whole layer (88 mm²) laid over air. V4 prints the right way up; every outward step is a 45° cone. |
| The carrier has a lot of play. | 0.05 mm per side in the bore (V3: 0.2) and 0.15 around the PCB (V3: 0.2). It is still a split ring, so squeeze it in. The window is narrower (4.8 mm, V3: 6.2). Its design is otherwise unchanged (low priority). |
| The 1-notch crown (socket Ø2.4) is slightly loose on the new switch. The sleeve and its hole can be thinner. | Ladder of 6 crowns from Ø2.4 down to Ø1.9. Sleeve Ø3.8 in a Ø4.4 hole (V3: 5.2 in 5.7). Cap Ø6.0 (V3: 7.6), sitting in a dished recess, 2.05 mm proud of the flank (V3: 3.25). |
| "PETG + PLA print?" for the supports. | A small two-material coupon tests it (see below). The case itself does not need it. |

Older versions are in `archive/V1/` … `archive/V3/`, each with its script and exports.

## Measure before printing

The user asked (2026-12-22) to design on best estimates and measure later. These constants in `watch_case.py` are marked ESTIMATED. Measure them with calipers, set them, and run the script again before ordering.

| What to measure | Constant | Estimate | Why it matters |
|---|---|---|---|
| Button diameter | `SW_STEM_D` | 2.3 | Picks the crown socket. The ladder covers Ø1.9–2.4. |
| How far the button tip passes the PCB edge | `SW_TIP_R` (tip radius = 17.6 + overhang) | 21.2 (3.6 past the edge) | Crown position. The socket has 0.8 mm spare depth; a shorter button only loses grip length. A photo gave 21.2, the datasheet 20.35. |
| How far the switch body hangs below the PCB | `SW_H` | 4.5 | Floor clearance is 0.3, plus a 0.4 pocket in the floor under the switch. |
| Button axis below the PCB | `SW_STEM_Z` | 2.25 | Height of the crown hole. The Ø4.4 hole gives ±0.3 around the Ø3.8 sleeve. |
| How far the battery holder hangs below the PCB | `PCB_BOT` | 4.8 available | Same room as MK II (4.7), which is proven. |
| Tallest part on the LED side | `GAP_ABOVE_PCB` | 2.5 available | Same as MK II. If the tallest part is under about 1.5, this can drop to 2.0. |
| Play of the V3 carrier in the V3 case, and of the PCB in the carrier | `CARRIER_CLR`, `SLEEVE_IN` | 0.05, PCB_R + 0.15 | V4 tightens both by guess. |

## Parts

The parametric source is `watch_case.py` (build123d + manifold3d); `render.py` makes the two assembly images. `print/` holds the print-ready files (already oriented), `cad/` the STEP files, `renders/` the PNGs, `ref/` the fit photos.

| Part | File | What it does |
|---|---|---|
| Case | `case_V4` | Round body with a bowl-shaped lower flank and a rounded shoulder. Flat lugs with swept, faceted tops and R3 blends into the body at every height. Female thread (P1.0) and a 45° conical seat in the top of the bore. Crown hole and dished recess at 3 o'clock, carrier key slot at 9. |
| Bezel | `bezel_V4` | Screws on clockwise and stops on the 45° seat. Flank r 20.3 against the case's 21.0; the case rim stands 0.1 mm above the joint. Top slopes up 0.5 mm to a 0.4 mm land around the crystal. The crystal is glued into the top recess. Inside, a 45° cone runs from the crystal seat down to the lip that clamps the PCB rim. |
| Carrier | `carrier_V4` | Holds and centres the PCB, keyed so it cannot turn. Its ledge follows MK II's proven component keep-out, and 4 leaf springs push the PCB up against the bezel lip. Split ring. PLA; if the PCB rattles after weeks of wear (the leaves crept), reprint it in PETG. |
| Crowns | `crown_s2p4_V4` … `crown_s1p9_V4` | Ø6.0 cap with 12 flutes. Its Ø3.8 sleeve goes through the wall and press-fits on the switch button. One crown per socket size, marked by notches in the sleeve end (hidden inside the case). |
| Thread coupon | `thread_coupon_V4` | The top 3.8 mm of the case: thread and seat. STL only. Print it with a bezel to test the screw fit without printing a case. |
| Interface coupon | `interface_coupon_V4.3mf` | PLA + PETG release-layer test (see below). |
| Crystal dummy | `crystal_dummy_V4` | 38 × 1.5 disc for fit tests. Not on any plate. |

| Crown | Socket Ø | Notches |
|---|---|---|
| `crown_s2p4` | 2.4 (the V3 crown that was slightly loose) | 1 |
| `crown_s2p3` | 2.3 | 2 |
| `crown_s2p2` | 2.2 | 3 |
| `crown_s2p1` | 2.1 | 4 |
| `crown_s2p0` | 2.0 | 5 |
| `crown_s1p9` | 1.9 | 6 |

The plates are Bambu Studio projects at 0.08 mm layers (finest), 3 walls and the Arachne wall generator. Weights and times come from a Bambu Studio CLI slice. Neither plate gives a slicer warning.

| Order | Plate | Parts | Sliced |
|---|---|---|---|
| PLA, black | `watch_case_black_V4.3mf` | case, bezel, carrier, 6 crowns | 8.5 g, about 61 min |
| PLA + PETG | `interface_coupon_V4.3mf` | bar and block (slot 1, PLA), sheet (slot 2, PETG) | 3.5 g PLA + 2.6 g PETG (mostly purge), about 47 min, 20 filament changes |

Nothing has been ordered. `python watch_case.py --plates` re-plates from the exported STLs; the lists are in `PLATES`.

STEP files of the bezel, carrier, crowns and crystal are in `cad/`. The bezel STEP is **without the thread** (the thread is a mesh, so the STL has it). **There is no STEP of the case:** its curved outer form is built as a stack of 0.078 mm slabs, which exists only as a mesh. Thread spec: single-start right-hand, P1.0, 45° flanks, depth 0.45, 1.95 turns; female minor Ø 38.3, male root Ø 37.8 (0.25 radial clearance).

Technical renders: `render_V4.png` shows the exploded view, the crown-axis section, the thread and seat section, a lug section against the MK II outline (dashed) and the top view. `render_parts_V4.png` shows every part as printed and from below.

### PETG interface coupon

This answers "can we print PETG + PLA?" cheaply, before designing a case that depends on it. PETG and PLA do not weld to each other, so a PETG sheet between a support and the part lets the part print on a solid surface at zero gap and still peel off clean.

- The coupon is a 26 × 12 mm PLA bar. One end stands on a 4 mm foot; the underside curves up 1.64 mm, as V3's lug undersides did.
- Under the bar is a PLA block, and between block and bar a PETG sheet two layers (0.16 mm) thick.
- Slot 2 in the project is set to "Generic PETG @BBL A1" (255 °C). The lab must load PETG in that slot; ask them first whether they will run a two-material job.
- If the bar's underside comes off smooth, a later case can have MK II's curved-down lugs again, printed on a PETG interface. The cost is a filament change on every layer of the curved zone (20 changes on this coupon).

## Hardware
- **Side switch: C&K PTS647SM70SMTR2 LFS** (DigiKey 9649864), fitted on 2026-12-22: 4.5 × 4.5 × 2.9 mm body, 7.0 mm from the base to the button tip, 180 gf, 0.25 mm travel. It stands on edge under the PCB (the battery side), two leads in the old switch holes, button pointing out at 3 o'clock.
- 2× 20 mm spring bars.
- A Ø38 × 1.5 flat mineral crystal, plus CA or UV glue for it (and optionally one drop for the crown).

![Assembly steps](renders/assembly_V4.png)

## Assembly
1. **Crystal into the bezel.** Run a thin bead of glue on the 0.7 mm seat ring, drop the crystal into the top recess, press it flat, and let it cure.
2. **Carrier into the case**, with its key at 9 o'clock in the slot opposite the crown hole. The leaf springs face up. It is a snug split ring: squeeze it slightly.
3. **PCB in, LEDs up.** Tilt it with the 9 o'clock side up and feed the switch button into the wall hole at 3 o'clock, then lower the board into the carrier. In the model a tilt of 6° is enough.
4. **Screw the bezel on** clockwise, about 2 turns, until it stops on the 45° seat. Hand tight. The lip presses the PCB down 0.35 mm onto the carrier springs. The bezel is low and smooth: press a palm or a rubber pad on its top to turn it.
5. **Pick the crown.** Before fitting the PCB, try the crowns on the switch button by hand, from the largest socket (`s2p4`, 1 notch) down.
   - Keep the first one that needs firm thumb pressure and doesn't fall off when shaken.
   - If one splits, take the next size up.
6. **Push the crown on** from outside until the cap stops in the recess, then let go.
   - While you push, the switch bottoms first (it clicks), then the socket slides further onto the button.
   - When you let go, the switch spring pushes the crown back out by the switch's travel (about 0.25 mm). A full press therefore always ends at the switch's own hard stop, and the recess protects it.
   - A drop of CA in the socket first makes it permanent.
7. **Straps.** Drill the bar holes to Ø1.0 (they go through the lugs), then fit the straps on the spring bars.

To open: pull the crown off (unless glued), unscrew the bezel anticlockwise, and tilt the PCB out, 9 o'clock side first.

## Printing (files are already oriented, no supports)
- **Case:** back down. The round back and all four lug undersides are on the bed. The bowl rises at 45° or steeper. The crown hole is a flat-topped teardrop (a 1.2 mm bridge).
- **Bezel:** the right way up, PCB lip on the bed, crystal recess open upward. The thread flanks and the flange underside are 45°.
- **Carrier:** bottom down.
- **Crowns:** end face down. The socket opens upward.
- **Thread coupon:** cut face down.
- **Interface coupon:** foot down, two filaments.

Printability checks, run by the script on every exported part:
- **Overhang scan** (each layer against the one below): the case has 0.3 mm³ past 45° (the spring-bar hole roofs and the crown-hole bridge), the bezel 0.3 mm³ (thread start), each crown 0.1 mm³. The V3 bezel scores 7.0 mm³ with one 88 mm² layer over air, and the V3 case 112.6 mm³ (it needed its supports).
- **Thin-feature scan** (anything a 0.4 mm line cannot fill): case 0.65 mm³, bezel 0.03, carrier 1.2, crowns 0.14–0.21.
- **Bambu Studio CLI slice:** no warnings on either plate.

## Fits worth checking on the first print
- **Thread and seat.** The thread is V3's (0.25 mm radial clearance, held well). The 45° seat is new: the bezel should stop firmly with its joint edge 0.1 mm below the case rim. Print `thread_coupon_V4` with a bezel first if in doubt.
- **PCB tilt-in.** Checked in the model only, and without the battery holder. If the button will not go in, open the hole upward with a file.
- **Crown socket.** Pick from the ladder (Assembly step 5), then set `SOCKET_LADDER` to that one size.
- **Carrier.** 0.05 mm per side is a guess at "no play". If it will not go in, sand the outside or set `CARRIER_CLR` to 0.1.
- **Bezel grip.** With no flutes and a 0.4 mm flank it may be hard to unscrew. `BEZ_FLUTES = 60` adds grip notches.
- **Strap end thickness.** 12 o'clock is set for a 4.0 mm leather end and 6 o'clock for 3.5 mm. Keep the one that fits and set both ends to it (`STRAP_T`).
- **Lugs.** Flat lugs sit the watch higher on a small wrist than MK II's curved-down ones. If that bothers, the PETG interface is the way back to curved lugs.

## After the prototype
Tune the fits, then make the premium case. Set `PROCESS = "sla" / "cnc" / "slm"` to change the fits. The carrier stays printed in every version (PLA now, PETG if the leaves creep); for a metal case it is the insulating liner. A resin or metal vendor needs a STEP of the case, which V4 does not have yet: the outer form would have to be rebuilt as surfaces first.

**On campus:**
- BIDC Form 3B+: Rigid 10K / High Temp resin, by reservation.
- Purdue 3D Printing Club: resin at about $0.30/mL.
- BIDC Fuse 1: SLS nylon.

**Online:**
- JLC3DP: black resin, or SLM 316L. 316L needs walls of at least 1.5 mm; the case wall behind the thread is 1.4.
- PCBWay: CNC aluminium with bead blast + anodize. A CNC shop cuts the thread from the drawing.
