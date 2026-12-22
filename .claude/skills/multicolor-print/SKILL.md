---
name: multicolor-print
description: Multi-colour / two-colour prints for the BoilerMAKER lab — colour-by-Z splits, flush lid inlays, raster-art-to-inlay, and building the Bambu Studio project 3MF (_shared/bambu3mf.py) the lab needs. Load before modeling or exporting any part with more than one colour.
---

# Multi-colour prints (lessons from tambola and watch_holder)

## How the lab handles colour
- Lab reply: they do NOT assign colours — a generic 3MF (basematerials colours) arrives one colour. Multi-colour
  orders must be a Bambu Studio project with each part on a filament slot: `_shared/bambu3mf.py` writes one
  (template settings from `_shared/bambu_template.3mf`, a copy of hollow_cube). Test with `bambu-studio.exe --slice 0 --outputdir <dir> file.3mf` →
  result.json return_code 0; a large plate needs the purge tower moved off the part (else "G-code conflicts").
- Multi-colour for an unknown lab printer = colour by Z height (swap heights in order comments + coloured
  parts in the 3MF).

## Splitting a part into colour bodies (tambola)
- Don't split colour parts with `trim_by_plane` at a height where V1 faces are coplanar (leaves zero-thickness
  sheets); re-extrude a `slice()` instead when the part is prismatic.

## Flush inlays (watch_holder lid)
- Flush 2-colour lid inlay = 0.6 mm (3 layers) on the bed face → `_shared/bambu3mf.py` project, sliced OK in
  Bambu CLI.
- Cut inlays AFTER edge chamfers (top-edge `group_by` would grab inlay edges); check the inlay piece count —
  a hand tip touching a marker silently merged them.

## Raster art → inlay (watch_holder V3 lid)
- Raster art → inlay works well: PIL grey → `gaussian_filter` σ1.5 px → `contourpy` lines at 0.5 →
  `CrossSection(loops, FillRule.EvenOdd)` → scale/simplify → open/close at 0.4 mm (0.8 mm min line). A 3k-px
  clip-art image at 145 mm (0.047 mm/px) lost only 0.02 % / 0.22 %; do the inlay boolean in manifold (7k-vert
  outline is too dense for build123d), keep a plain-lid STEP. 7.5 g gold, 1 h 52 m on Bambu.

- Inlay on a skirted lid (watch_holder V4): place the inlay at the lid TOP face z (`LID_TOP_Z − INLAY_D`), not
  the plate thickness; 10 mm fluted skirt + gear inlay sliced at 2 h 29 m, 69.5 g black + 7.5 g gold.

## Two materials in one part (watch_case V4 interface coupon, sliced only, not printed)
- A PETG sheet at zero gap between a PLA support block and a PLA part is a release layer (PETG and PLA do not
  weld). Model it as three bodies that tile the space: part and block on slot 1, sheet on slot 2.
- **Faces between two filaments go on layer boundaries.** With a 0.2 mm first layer and 0.08 mm layers the
  boundaries are at 0.2 + 0.08 n. An interface at 1.44 / 1.60 sat at mid-layer, the slice came out empty there, and
  the Bambu CLI warned "floating cantilever". At 1.48 / 1.64 it slices clean.
- **A second material in the project:** `bambu3mf.write` copies the template's PLA into every slot. For a real
  PETG slot, copy the system profile's per-filament values (follow `inherits` in
  `Bambu Studio/resources/profiles/BBL/filament/*.json`) into that slot of `project_settings.config` and set
  `filament_settings_id`; the G-code then has both temperatures (PLA 220, PETG 255). See `write_coupon_project` in
  `wrist_watch/watch/HW/3Dprint/watch_case.py`.
- A curved interface costs a filament change on every layer it crosses (20 changes for a 1.64 mm rise), and the
  purge is most of the filament (3.5 g PLA + 2.6 g PETG for a 0.5 cm3 coupon).

Add new multi-colour lessons here rather than in the CLAUDE.md lessons log.
