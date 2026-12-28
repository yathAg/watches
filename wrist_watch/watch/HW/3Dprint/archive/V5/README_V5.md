# Watch case MK III V5 (one shape: PLA prototype, then SLM aluminum)

This redesigns the MK II case (`Watch_*_MK_II.stl` in `wrist_watch/instructibles_archive/`, by Sverd Industries). It is one top-loading case with a screw-on bezel, a crown on a side push switch, and no screws.

**The final case, bezel and crown cap will be ordered from JLC3DP in SLM Aluminum 6061, matte anodized** (user, 2026-12-22), once the PLA fits are right. V5 is one shape for both: `watch_case.py` makes the PLA set, `watch_case.py --process slm` the metal set. Only clearances and surface fineness differ.

**V5 has not been printed, in PLA or metal, and its switch dimensions are estimates.** Read "Measure before printing" first.

![Full assembly](renders/assembly_full_V5.png)

## What V5 changes

V4 was drawn for PLA only and was never printed. It would not have worked in metal.

| | V4 | V5 | Why |
|---|---|---|---|
| Crystal | 38 × 1.5 | **36 × 1.0** (user) | Makes room for metal walls and a coarser thread without a bigger watch. |
| Size | Ø42 × 11.4 | Ø42 × 11.4 | |
| Floor | 1.0 | 1.5 (1.2 under the switch) | JLC3DP: walls over 1.5. |
| Bezel's thinnest spot | 0.4 | 1.0 | Between the crystal recess and the flange underside. |
| Thread | P1.0, 0.45 deep, 1 start | P1.5, 0.65 deep, 2 starts | A ±0.3 mm joint could have lost all of V4's 0.2 overlap. Two starts pull on opposite sides. |
| Spring-bar holes | Ø1.1, drill them | Ø1.5, used as printed | User: hand tools only. The bar sits 0.4 further in, so 1.1 of metal is left at the lug tip. |
| Crown | one piece, Ø6.0 | Ø7.2 cap + glued-in PLA sleeve | SLM holes are ±0.5, no good for a press fit. The sleeve keeps the fit in cheap PLA. |
| Bezel on the PCB | direct | on a 0.28 PLA ring | The PCB has copper under solder mask out to r 17.35 on both faces. |
| Case shoulder | 0.25 | 0.5 | Rounder, in the room the narrower bezel leaves. |

Unchanged: flat lugs, bowl-shaped flank, no supports in PLA, the 45° bezel seat, the PCB tilting in. Older versions are in `archive/V1/` … `archive/V4/`, each with its script and exports.

## Measure before printing

These constants in `watch_case.py` are marked ESTIMATED. Measure them with calipers, set them, and run both processes again before ordering.

| What to measure | Constant | Estimate | Why it matters |
|---|---|---|---|
| Button diameter | `SW_STEM_D` | 2.3 | Picks the crown sleeve. The ladder covers Ø1.9–2.4. |
| How far the button tip passes the PCB edge | `SW_TIP_R` (tip radius = 17.6 + overhang) | 21.2 (3.6 past the edge) | Crown position. The socket has 0.8 mm spare depth. A photo gave 21.2, the datasheet 20.35. |
| How far the switch body hangs below the PCB | `SW_H` | 4.5 | Floor clearance is 0.3, plus a 0.3 pocket under the switch. |
| Button axis below the PCB | `SW_STEM_Z` | 2.25 | Height of the crown hole (0.55 around the sleeve). |
| How far the battery holder hangs below the PCB | `PCB_BOT` | 4.8 available | Same room as MK II (4.7). In a metal case it must not touch the floor. |
| Tallest part on the LED side | `GAP_ABOVE_PCB` | 2.5 available | If it is under about 1.5, this can shrink and the watch gets thinner, but the thread loses the same height. |
| Play of the V3 carrier in the V3 case | `CARRIER_CLR` | 0.05 | A guess at "no play". |
| The 36 × 1.0 crystal, once bought | `CRYSTAL_D`, `CRYSTAL_T` | 36.0, 1.0 | The recess has 0.15 (PLA) or 0.25 (metal) per side. |

## Parts

`print/` holds the PLA files (already oriented), `print/jlc/` the metal files, `cad/` STEP files, `renders/` the PNGs, `ref/` the fit photos.

| Part | PLA file | Metal file | What it does |
|---|---|---|---|
| Case | `case_V5` | `case_metal_V5` | Round body, flat lugs, female thread, 45° seat, crown hole and recess at 3 o'clock, carrier key slot at 9. |
| Bezel | `bezel_V5` | `bezel_c0p05_metal_V5`, `bezel_c0p28_metal_V5`, `bezel_c0p52_metal_V5` | Screws on clockwise, about half a turn, and stops on the seat. Holds the crystal and clamps the PCB. |
| Crown cap | `crown_cap_V5` | `crown_cap_metal_V5` | Ø7.2 × 2.95 with 9 flutes and a pocket for the sleeve. |
| Crown sleeves | `crown_sleeves_V5` | always PLA | Six Ø3.7 tubes on one 0.2 mm sheet (cut them off with a knife). Sockets Ø2.4, 2.3, 2.2, 2.1, 2.0, 1.9, marked by 1 to 6 notches in the end. |
| Insulating ring | `ring_t0p28_V5`, `ring_t0p44_V5`, `ring_t0p60_V5` | always PLA | Lies on the PCB rim under the bezel lip. Use 0.28; go thicker if the PCB is loose. Print it in black: its edge shows. |
| Carrier | `carrier_V5` | always PLA | Holds, centres and insulates the PCB. Split ring with 4 leaf springs, keyed at 9 o'clock. |
| Thread coupon | `thread_coupon_V5` | | The top of the case, to test a bezel without printing a case. Not on a plate. |
| Interface coupon | `interface_coupon_V5.3mf` | | PLA + PETG release-layer test (see below). |
| Crystal dummy | `crystal_dummy_V5` | | 36 × 1.0 disc for fit tests. Not on a plate. |

STEP files: the bezel's is without the thread, and there is none of the case (its outer form is a stack of thin slabs, which exists only as a mesh). JLC3DP takes STL.

## PLA prototype

Bambu Studio projects at 0.08 mm layers, 3 walls, Arachne, no supports. Figures come from a Bambu Studio CLI slice; neither plate gives a warning. Nothing has been ordered. `python watch_case.py --plates` re-plates from the exported STLs.

| Order | Plate | Parts | Sliced |
|---|---|---|---|
| PLA, black | `watch_case_black_V5.3mf` | case, bezel, carrier, crown cap, 6 sleeves, 3 rings | 9.3 g, about 60 min |
| PLA + PETG | `interface_coupon_V5.3mf` | bar and block (PLA), sheet (PETG) | 3.5 g PLA + 2.6 g PETG, about 47 min |

What to check on it, because it decides the metal order:
- **Thread and seat:** the bezel turns freely and stops firmly, its joint edge 0.1 mm below the case rim.
- **PCB tilt-in:** checked in the model only (7° is enough), and without the battery holder.
- **Crown:** which sleeve is snug, and that a press clicks.
- **PCB held:** no rattle with the 0.28 ring.
- **Spring bars** in the Ø1.5 holes, and which strap end fits: 12 o'clock is set for 4.0 mm leather, 6 o'clock for 3.5 (`STRAP_T`).
- **Look and feel** of the wider bezel ring (1.9 mm around the glass, V4: 1.3) and the Ø7.2 crown, which stands 2.6 mm proud.

## Metal order (JLC3DP)

Only after the PLA version is final. Run `python watch_case.py --process slm`, then upload the five files in `print/jlc/`, quantity 1 each.

| Setting | Value |
|---|---|
| 3D technology / material | SLM (Metal), Aluminum 6061 |
| Surface finish | Yes: Anodizing, Matte, Natural (colour is free to change; the shape does not depend on it) |
| Remark | "Print with the thread axis vertical if possible. Supports only on the back face or inside. Outer surfaces and the bezel top are cosmetic. Hang from inside the bore for anodizing." |

- **Quote the crown cap first.** It is 7.2 × 7.2 × 2.95 mm and JLC3DP lists a minimum part size of 5 × 5 × 5 (or 10 × 2 × 2). If it is refused: two caps joined by a thin bar, sawn apart.
- **Three bezels, use one.** SLM is ±0.3 mm per diameter, and openings shrink by up to 0.5, so the thread clearance can come out 0.4 smaller to 0.3 larger than drawn. The three bezels are drawn with 0.05, 0.28 and 0.52 mm of clearance (1, 2 and 3 grooves under the lip), so one of them always lands between 0.12 and 0.36.
- **The remark is a request.** JLC3DP's pages do not promise a print orientation.
- **Expect** a slightly pitted surface, and small bare spots where the parts hung during anodizing.

When the parts arrive:
1. Try the three bezels, without the crystal. Take the tightest one that turns freely down to the seat.
2. Measure the bore (drawn Ø37.7). Set `CARRIER_CLR` so the carrier's Ø (`2 * SLEEVE_OUT`) is 0.1 under it, then print the carrier.
3. Cover the case floor under the battery holder and the switch with Kapton tape. Anodizing insulates, but one scratch ends that.
4. Before fitting the battery, check with a multimeter that no PCB contact is connected to the case.

JLC3DP limits used (help pages read 2026-12-22): walls over 1.5 mm (2.0 recommended), thinnest spot 0.8, holes at least 1.5, detail at least 1.0, thread pitch at least 1.0, anodizing 8–25 µm. The pages disagree in places; the [6061 page](https://jlc3dp.com/help/article/aluminium6061) and the [design guideline](https://jlc3dp.com/help/article/3D-Printing-Design-Guideline) were followed. One page advises against as-printed threads, so the thread is the feature to watch.

Local spots under 1.5 mm in V5: bezel neck 1.0, around the spring-bar holes 1.0–1.1, switch pocket floor 1.2, the wall at the top thread groove 1.35, and the edges around the crown hole and the case rim.

## Hardware
- **Side switch: C&K PTS647SM70SMTR2 LFS** (DigiKey 9649864), fitted on 2026-12-22: 4.5 × 4.5 × 2.9 mm body, 7.0 mm from the base to the button tip, 180 gf, 0.25 mm travel. It stands on edge under the PCB (the battery side), button pointing out at 3 o'clock.
- 2× 20 mm spring bars.
- A Ø36 × 1.0 flat mineral crystal. **To buy.** Check that exactly 36.0 is offered; some sets start at 36.1.
- CA or UV glue (crystal, crown sleeve). Kapton tape for the metal case.

![Assembly steps](renders/assembly_V5.png)

## Assembly
1. **Crystal into the bezel.** Run a thin bead of glue on the seat ring, drop the crystal in, press it flat, and let it cure.
2. **Carrier into the case**, key at 9 o'clock in the slot opposite the crown hole, leaf springs up. Squeeze it slightly. In a metal case the Kapton tape goes on the floor first.
3. **PCB in, LEDs up.** Tilt it with the 9 o'clock side up, feed the switch button into the wall hole at 3 o'clock, then lower the board into the carrier.
4. **Ring, then bezel.** Lay the insulating ring on the PCB rim. Screw the bezel on clockwise, about half a turn, until it stops on the 45° seat. Hand tight: press a palm or a rubber pad on its top to turn it.
5. **Pick the sleeve.** Before fitting the PCB, try the sleeves on the switch button by hand, from the largest socket (1 notch) down. Keep the first one that needs firm thumb pressure and doesn't fall off when shaken. Glue its plain end into the cap and let it cure away from the switch.
6. **Push the crown on** until the cap stops in the recess, then let go. The switch bottoms first (it clicks), then the socket slides further onto the button. The switch spring then pushes the crown back out by about 0.25 mm, so a full press always ends at the switch's own stop.
7. **Straps** on the spring bars.

To open: pull the crown off, unscrew the bezel anticlockwise, and tilt the PCB out, 9 o'clock side first.

## Checks the script runs
- **Both processes:** no clashes, the bezel unscrews without touching, the PCB tilts in, the crown stops in its recess.
- **Metal thread:** over the whole tolerance range one of the three bezels turns freely and keeps 23–51 mm² of thread contact (V3's thread, which held in PLA, had about 31).
- **Metal walls:** sections all round the case and bezel, and through the lugs. Anything under 1.5 mm outside the local spots listed above stops the script.
- **PLA overhangs** (each layer against the one below): case 0.7 mm³ past 45° (the round spring-bar holes and the crown-hole bridge), all other parts 0.0.
- **PLA thin features** (under 0.4 mm): carrier 1.1 mm³, case 0.6, sleeves 0.3, cap 0.1, bezel and rings 0.0.

`render_V5.png` shows the exploded view and the sections; `render_parts_V5.png` every part as printed and from below.

## PETG interface coupon
This answers "can we print PETG + PLA?" cheaply. PETG and PLA do not weld to each other, so a PETG sheet between a support and the part lets the part print on a solid surface and still peel off clean. The coupon is a PLA bar whose underside curves up 1.64 mm, on a PLA block, with a 0.16 mm PETG sheet between them. The lab must load PETG in slot 2; ask first whether they will run a two-material job. If the underside comes off smooth, a later PLA case can have MK II's curved-down lugs again.
