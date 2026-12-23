# Watches (binary wrist watch, programming jig, table clock)

Repo `yathAg/watches`. `README.md` has the folder map. This file holds the working rules: firmware first, then
the 3D-print design rules and lessons copied from the 3Dprints workspace on 2026-12-22, when the two watch
designs moved here (they no longer exist in `Agents/3Dprints`).

## Firmware (`wrist_watch/watch/SW/`)
- `binaryWatch/` is the current firmware, `simpleTime/` the old known-good one. `watch/SW/README.md` explains the
  button, the review of the old code, the tests and the bench checklist.
- Board: MiniCore, ATmega328 variant 328P / 328PA, internal 1 MHz, BOD 1.8 V, bootloader UART0, EEPROM retained,
  LTO disabled. Upload at 9600 baud through the jig: `wrist_watch/programming_jig/SW/flash.ps1`.
- arduino-cli on avatar: `C:\Users\yatha\Agents\Tools\arduino-cli\arduino-cli.exe` (winget failed), with the
  MiniCore board package. No watch hardware is attached to avatar unless the user plugs the jig in.
- There is no schematic of the watch PCB, only gerbers. Do not change the state of pins the old firmware left
  alone (for example pull-ups on unused pins) without a measurement: a pin tied low on the board would drain
  the cell.
- At 1 MHz: `millis()` steps 16 ms; the core's default I2C clock underflows to 1.9 kHz (set
  `Wire.setClock(25000)`); MiniCore's I2C timeout exists only with the build flag `-DWIRE_TIMEOUT`.
- Test without hardware before handing over: `watch/SW/tests/test_logic.cpp` (logic on the PC; a C++ compiler
  comes with `pip install ziglang`, run as `python -m ziglang c++`) and `watch/SW/tests/emulate.mjs` (the
  compiled hex in avr8js with a mock DS3231). avr8js treats SLEEP as a no-op: the harness models idle and
  power-down itself, otherwise a held button "wakes" the watch at once.
- Say plainly in the report when firmware has not run on the real watch.

## 3D-print designs
Two designs, each in an `HW/3Dprint/` folder:
- `wrist_watch/watch/HW/3Dprint/`: the watch case (`watch_case.py`).
- `wrist_watch/programming_jig/HW/3Dprint/`: the programming jig (`watch_programmer_jig.py`).

The parametric source `<name>.py` (plus `render.py`) sits at the folder root and writes into subfolders:
- `print/`: print-ready files, already in print orientation: `.3mf` (preferred) or `.stl`. Upload from here.
- `cad/`: `.step` exports for other CAD tools. `renders/`: preview and render PNGs.
- `ref/`: inputs that aren't ours (downloaded models, reference and fit photos).
- `archive/V<n>/`: superseded versions, with the old script and its exports. Never delete these.

`_shared/` at the repo root holds `bambu3mf.py` (the Bambu Studio project writer) and its `bambu_template.3mf`.
Scripts import it with `sys.path.insert(0, str(HERE.parents[3] / "_shared"))`.
The MK II reference STLs are in `wrist_watch/instructibles_archive/`.
Each design's `README.md` describes the current version; update it when the design is revised. Commit after
each design change.

Designs are printed on FDM printers at Purdue BoilerMAKER Labs (order form details are in memory:
material, colour and copies are always asked of the user). Assume a 0.4 mm nozzle; the watch case is ordered
at 0.08 mm layers, the jig at 0.2 mm. PLA unless told otherwise.
**Final watch case, bezel and crown cap: JLC3DP, SLM Aluminum 6061, matte anodized** (user, 2026-12-22), after the PLA
version is final. Every change to those parts must also pass `watch_case.py --process slm` (walls, tolerance ladder).
**File cleanup:** when a part exists as both `.3mf` and `.stl`, the 3MF is the one to keep (it holds the
slicer plate/settings); the STL is the duplicate. Never delete a 3MF in favour of an STL.
**Versions:** every exported file is named `<part>_V<n>.<ext>`. When a part is revised, bump `n` in the
script and move that part's old files (and the old script, if it is replaced) into `archive/V<old n>/`.
**Print log:** every order submitted to the lab gets a row in `Agents/3Dprints/PRINT_LOG.md` (date, order
name, file, material/colour, copies, Bambu-sliced grams) right after submission, and the weekly total there is
updated. The lab's 300 g weekly budget is shared with the 3Dprints designs, so that file stays the one log;
check the remaining budget there before suggesting what to order.
**Multi-colour or two-material plates:** load the `multicolor-print` skill (`.claude/skills/`) first.

## Toolchain (what is actually installed)
- Python 3.13 (miniforge) + `build123d` 0.13 (OCP 8.0 B-rep kernel) + `manifold3d` 3.5 +
  `numpy` + `matplotlib`.
- **build123d** — default for mechanical parts: true 3D `fillet`/`chamfer` on selected edges,
  `CounterBoreHole`/`CounterSinkHole`, sketches, lofts/sweeps, `export_stl` + `export_step`
  (send STEP too when someone may edit it in other CAD). Select edges by position, e.g.
  `p.edges().group_by(Axis.Z)[0]` = bottom edges (chamfer these). Check `part.is_valid`.
- **manifold3d** — fine for 2D-profile/extrude parts and fast CSG on meshes (see
  `Agents/3Dprints/esl_pcb_holder/esl_pcb_holder.py`, which writes STL with numpy). Don't rewrite existing designs between kernels.
- Not installed: CadQuery, trimesh, OpenSCAD.

## Script conventions
- Module docstring: what the part is, where the dimensions came from (datasheet, measured, KiCad
  file…), coordinate frame, **print orientation, supports yes/no**, hardware needed, and the run command.
- All dimensions are named UPPER_CASE constants at the top, grouped by `# --- section ---`,
  with a short trailing comment for anything non-obvious. Units are mm.
- Small helpers (`rrect`, `circle`, `slab`, `rounded`) rather than deep abstractions.
- `SEG = 96` (or more) circular segments so curved surfaces print smooth.
- End with a validity check (`part.is_valid` for build123d, `body.status().name == "NoError"`
  for manifold3d), then print triangle count, genus, volume
  (cm³ → rough grams: PLA ≈ 1.24 g/cm³ × volume × fill factor) and bounding box size.

## Design workflow
1. **Pin down requirements before modeling**: what it holds/attaches to, mating hardware
   (screw size, nails, magnets, inserts), critical dimensions and where they came from, max
   build size, material. Ask for measurements rather than guessing; flag any dimension you estimated.
2. **Choose print orientation first.** It decides overhangs, supports, and strength. Put the
   largest flat face on the bed; load paths should run along layers, never pulling layers apart.
   **The exported STL/3MF must already sit in that orientation (min Z = 0 on the bed face).** The lab
   technician prints files exactly as received and never reorients or adds supports; orientation is
   our responsibility. Model in whatever frame is convenient, then rotate/translate before export.
   Put counterbores, pockets and stepped holes so they open **upward** (no unsupported ledge/bridge).
3. Build base shape → features → finishing (chamfers, fillets, text).
4. **Verify** (see checklist) — run the script, check numbers, render a preview image and look at it.
5. Report to the user: size, est. mass/print time ballpark, orientation, supports, hardware list,
   and which dimensions are worth a test print.

## FDM design rules (starting points — calibrate with test coupons)
**Walls & features**
- Walls ≥ 1.2 mm (3 perimeters at 0.4 mm); ≥ 2 mm for anything structural. Make wall thickness a
  multiple of the 0.4 mm line width so the slicer doesn't leave gaps.
- Minimum standalone pin/column Ø 2–3 mm; minimum embossed detail 0.6 mm wide, 0.4 mm+ tall;
  engraved text ≥ 5 mm tall, 0.6–1 mm deep, bold sans font.
- Floors/roofs ≥ 0.8–1.0 mm (4–5 layers). Heights that matter should be multiples of 0.2 mm.

**Overhangs, bridges, supports**
- Overhangs ≤ 45° from vertical print without support; design for zero supports whenever possible
  (split the part, reorient, or add chamfers/gussets instead).
- Bridges ≤ ~10 mm are fine; keep critical bridges ≤ 5 mm.
- Horizontal holes (axis parallel to bed): use **teardrop** or flat-topped profile (45° roof), or
  accept a slight sag if Ø ≤ ~6 mm.
- Bottom (bed-side) edges: **0.4–0.6 mm 45° chamfer**, not a fillet, to hide elephant's foot and
  ease assembly. Fillets are good on vertical edges and inside corners (reduce stress concentration);
  avoid fillets on downward-facing edges (they become flat overhangs) — use chamfers there.

**Fits & tolerances** (desktop FDM is ±0.2–0.5 mm)
- Holes print undersized: add +0.2–0.3 mm to vertical holes. Where exact matters, design
  slightly small and drill/ream.
- Clearance per side: press fit 0.05–0.15 mm, snug/slide 0.2 mm, free/moving 0.3–0.5 mm,
  print-in-place hinges/joints ≥ 0.4–0.5 mm gap.
- Screw clearance: M2 2.4, M2.5 2.9, M3 3.4, M4 4.5, M5 5.5 mm. M3 head counterbore Ø 6.5 × 3 mm.
- Self-tapping into plastic (M3): pilot Ø 2.5–2.8 mm, ≥ 2 mm wall around it.
- **Heat-set inserts** (preferred over nut traps for repeated assembly): hole ≈ insert OD − 0.4 mm
  (M3 standard insert → Ø 4.0 mm), depth = insert length + 0.5–1 mm, boss wall ≥ 1.5–2 mm,
  add a 0.3 mm lead-in chamfer. Tell the user to print that region at ≥ 50% infill or 4+ walls.
- Hex nut traps: M3 nut 5.5 mm across flats → pocket 5.8–6.0 AF, depth nut + 0.2 mm.
- Magnets: hole Ø + 0.1–0.2 mm for press fit; glue otherwise.
- When a fit is uncertain, offer a small **test coupon** (a slice of just the fit feature) first —
  it costs grams, not hours.

**Strength**
- Layers are the weak axis (~50–70% of in-plane strength). Orient so bending/tension runs
  along the layers; clips, hooks and hangers especially.
- Strength comes from perimeters more than infill: suggest 3–4 walls for mechanical parts.
- Add fillets/ribs/gussets at inside corners of loaded brackets; avoid sharp notches.
- Snap fits: prefer PETG over PLA (PLA ~5–8% elongation, PETG ~20%+). Cantilever length ≈ 8–10×
  thickness for PLA, 5–8× for PETG; taper the beam; print with the beam lying in the layer plane.

**Size & efficiency**
- Keep within a typical bed (assume ≤ 220 × 220 × 250 mm unless the lab printer is specified);
  split larger parts with alignment pins/dovetails and a flat glue face.
- Hollow or window non-structural regions to save filament (lab limit is 300 g/week); report mass.
- Avoid huge flat thin plates in ABS/ASA (warping); add mouse ears or rounded corners.

## Verification checklist (do before calling a design done)
- [ ] Script runs cleanly; manifold status `NoError`; genus is what you expect (= number of
      through-holes/handles) — an unexpected genus means a missed or extra boolean.
- [ ] Bounding box matches intent; part fits the bed; min Z = 0 (sitting on the bed) **in the exported
      file**, which is in final print orientation (technician prints as-is).
- [ ] Every mating dimension traced to a source; clearance applied in the right direction
      (holes bigger, pegs smaller).
- [ ] No unsupported overhang > 45° or bridge > 10 mm in the stated orientation (or supports declared).
- [ ] Render a preview PNG with matplotlib (`mpl_toolkits.mplot3d` `Poly3DCollection`, 2–3
      views incl. one from below) into `$CLAUDE_JOB_DIR/tmp` or the design folder, and **look at it**
      with the Read tool. For 2D-heavy parts, also plot the key `CrossSection` outlines.
- [ ] Spot-check thin walls: offset the cross-section inward by half the min wall
      (`cs.offset(-0.6)`) — features that vanish are too thin.

## Lessons log
Append one line per design when something non-obvious is learned (a fit that was too tight,
a print failure, a slicer quirk), so future designs build on it.
- esl_pcb_holder: wall-hanging plate with keyholes (Ø9 entry, 4.5 slot, 2 mm skin) and
  counterbored M3 standoff holes. V1 STL was exported back-face down → counterbore ledges and keyhole
  skin printed over air (no supports) → stringing. Fixed: export front face down so they open upward.
- bottle_cap: V1 bottle shoulder (curving to ~70° from vertical, 0.8 mm wall) collapsed in print;
  V2 uses an R10 arc into a 45° cone with a 1.2 mm wall. Thread fit 0.35 mm radial clearance on a
  1.2 mm-tall triangular tooth (2.0 mm root) screwed on well in PLA.
- tambola: downloaded board had stencil-cut numbers (95 loose counters) and 0 mm coin/pocket clearance;
  V2 adds a 0.6 mm backing and 19.4 mm coins (0.3/side).
- watch_holder: V2 fluted walls = ~146 cone-ended cylinder cutters (45° ends, no roof overhang) subtracted
  as ONE `Compound` (~30 s in build123d); thicken the wall so the groove leaves ≥ 2 mm.
  Coupon results (PLA lid / TPU 95A pillow): lift-off lip at 0.2 mm/side fitted with slight wobble → V4 uses
  0.15; strap pillow girth 170 mm (stadium 67.9 × 30) fit a small wrist + bracelet best (150/160 too tight).
  Skirted lid: join an inset lip to a thicker skirt wall with a 45° lofted ledge so it still prints top-down.
- watch_case (binary watch MK III):
  - **Proven keep-out from a downloaded STL:** intersect `Manifold.slice(z)` at several heights to get a
    downloaded STL's proven internal clearance footprint (the MK II PCB ledge), and reuse it as a keep-out.
  - **Plate writer speed:** `bambu3mf._filament_keys()` reads ~1900 profile JSONs. It took ~11 min per plate,
    so `lru_cache` it.
  - **Slicer warnings:** the Bambu CLI warning "floating cantilever" caught a flexure tongue that started
    0.6 mm above the bed. Start in-plane flexures on the bed.
  - **Lugs:** curved-down watch lugs can't print support-free in FDM in any orientation. V1 used flat lug
    bottoms; V2 keeps the MK II curve on modelled break-away supports (next item).
  - **Modelled supports vs Bambu's checks (V2):** a 0.2 mm air gap under the whole back warns
    "floating cantilever", and 0.4 mm contact posts are ignored by the check. Lug undersides that curve down
    to a knife-edge tip touch the bed along a line, slice into sub-line slivers, and warn "floating regions".
    Fix: give each lug tip a flat 1.5 mm foot (smoothstep curve, tangent at both ends), and put 0.8 × 0.8
    contact posts every 2.4 mm along the ribs. Bisect such warnings by fusing the supports region by region.
  - **Threads as meshes:** a manifold `extrude(cs, h, twist_degrees=360*h/P)` of a one-tooth r(θ) cam
    section gives a right-hand thread (check that the crest angle rises with z). The female thread is the
    case minus the same solid grown by the clearance, with the phase taken from absolute z so the two mesh.
    Check the fit by unscrewing in the model: rotate +φ and lift Pφ/360, then intersect. Prove it on a
    coupon. V2's screw-on bezel replaced V1's twist-lock, whose 0.35 mm click gap showed as a proud ring.
  - **Thin-feature scan before ordering small parts:** slice the STL every layer, take
    `cs - cs.offset(-0.2).offset(0.2)` (material a 0.4 nozzle can't fill), split it into pieces and group
    them by (r, angle). It caught three problems:
    - crown flutes too fine (18 on Ø5.4; 12 on Ø6 works);
    - hairline slivers where tick notches met a chamfer (cut notches through the edge);
    - MK II ledge slivers by the switch notch.
    Remove slivers in 2D (opening), and keep the 2D cut ≥ 0.05 clear of later 3D cuts. Never leave a 2D
    edge on a B-rep cylinder: it gives a non-manifold mesh.
  - **V2 supports welded on (2026-12-10):** about 360 solid 0.8 mm posts across a 0.2 mm gap (2.5 layers at 0.08 mm)
    could not be removed, and the back tore. V3: ribs never touch (0.24 gap, top narrowed to 0.4) and tapered tips carry
    the part. **Check tips in the G-code:** Bambu drops a tip top under about 0.65 mm, so a 0.5 / 0.6 tip printed no contact
    layer; a 0.7 tip sunk 0.12 into the part prints. A part carried by tips alone warns "floating regions"; the
    case doesn't, because its lug feet stand on the bed.
  - **Hole size vs layer height:** a D3.8 crown socket printed true at 0.08 mm layers (loose), while the jig's D1.9
    holes at 0.2 mm were 0.4 under. Don't carry undersize allowances across layer heights; print a ladder.
  - **Stringing:** 12 tick slots through a 45 deg cone split every layer into islands and strung. Keep inner cones whole.
  - **Chrome `file_upload`:** it only accepts files in folders shared with the session.
  - **V3 print results (2026-12-22) -> V4 (designed, not printed):** the tip supports released but left a bad back, so
    V4 has no supports: flat lug undersides, everything on the bed. The bezel "strings" were its flat crystal seat,
    one whole layer laid over air because it printed top-face down; V4 prints it the right way up, with the flange
    underside as a 45 deg cone that is also the seat.
  - **Overhang scan before ordering:** per layer, `cs - below.offset(layer + 0.03)` is what prints over air (past
    45 deg). The V3 bezel scores 88 mm2 in one layer, V4 parts under 0.4 mm3 in all. Run it next to the thin-feature
    scan (`overhang_scan` in `watch_case.py`).
  - **Curved forms as a slab stack:** make one 2D outline per layer (flank-radius circle + lug plans, a closing
    offset for the blends) and union the extruded slabs. Use a binary-fraction thickness (5/64 mm) so the faces
    meet exactly: 130 slabs union to one clean solid in about a second. There is no STEP of such a part, and a
    flat-shaded render shows the steps: shade it from normals of the smoothed depth buffer (`render.py`).
  - **PLA + PETG interface coupon:** its two lessons (faces between filaments on layer boundaries; a PETG profile
    in slot 2) are in the `multicolor-print` skill.
  - **A part that must tilt in:** search for the path in the model (best-first over tilt and two offsets, coarse
    obstacle meshes) instead of assuming it (`tilt_in_check`). Unmodelled parts (the battery holder) stay a risk.
  - **Dimensions taken from a photo or a datasheet are marked ESTIMATED** in the script and listed in the README
    under "Measure before printing"; nothing is ordered until they are measured.
  - **V5, one shape for PLA and SLM 6061 (2026-12-23, not printed):** JLC3DP's limits (walls 1.5, local 0.8, +-0.3 per
    diameter, openings up to -0.5, holes >= 1.5, detail >= 1.0) decide the shape, not only the clearances. A
    `PROCESS` switch that changes clearances alone would have shipped V4's 0.4 mm bezel neck and a thread whose
    whole overlap (0.2) was smaller than the tolerance.
  - **Thread for +-0.3 mm:** one clearance cannot cover it. Order a ladder of the small part (three bezels) and check in
    the model that one of them both turns and holds at every error. Quote thread contact in mm2 (overlap x
    circumference x share of the ring at full depth): the 45 deg run-in eats most of a short thread.
  - **Bezel budget:** with a thread below the crystal and a 45 deg flange, height left for the thread = case r - crystal r
    - 2.25 + gap above the PCB - 1.41 x neck. A 36 crystal instead of 38 bought it without a bigger watch.
  - **Wall check on sections:** cut round parts radially and lugs squarely (a radial cut grazes a lug and reads as thin),
    leave out what a plain corner loses, and list the accepted local spots so anything new fails.
  - **Metal next to a PCB:** check the copper layers, not only the pads. The pour reaches r 17.35 of 17.6 on both faces.
  - **Slab-stack surfaces for metal:** 0.08 steps show on anodized parts; use 5/256 slabs (21 MB STL). Give the metal files
    other names than the PLA ones: they look the same.
- watch_programmer_jig: Ø1.9 vertical guide holes took Ø1.5 pogo-pin barrels only with pressure (small
  vertical holes print ~0.4 undersize at 0.2 mm layers); base V3 uses Ø2.0 plus a Ø2.8 flange pocket
  that leaves room for solder.
  Base V4 (new side switch, not printed): before lengthening a slot, check what lies under it. The H4 tray peg
  sits right under the new button, so the slot floor stays above the peg socket.
- so101_setup: official add-on mounts that REPLACE a stock part (the D405 mount is a whole fixed jaw) clash with
  other replacements (TPU gripper); a collar between the servo horn and the part kept both. Check sweep clearance
  of anything that rotates with a joint against the URDF meshes (`so101_setup/so101_model.py` in 3Dprints). Hollow poles: a
  "house" section (flat side on the bed, 45° roof) prints hollow with no supports; tube walls are all perimeter,
  so mass = wall x perimeter x length: Bambu-slice early (first stand draft was 500 g). The Bambu CLI may hang
  after writing result.json: poll for it and kill the process.
- **Multi-colour parts:** the lab prints a generic 3MF in ONE colour — load the `multicolor-print` skill
  (Bambu project 3MF, colour-by-Z, inlays, raster art) before modeling; its lessons from tambola and
  watch_holder live there.
