"""Binary wrist watch case MK III, V5: a parametric redesign of Sverd Industries' MK II case.
V5 (2026-12-23): one shape for the PLA prototype and the final metal parts. Case, bezel and crown cap will be ordered
from JLC3DP in SLM Aluminum 6061, anodized matte (user), once the PLA fits are right. PROCESS "fdm" / "slm" changes
only clearances, the bezel ladder and the fineness of the outer surface. Against V4 (never printed, archive/V4/):
walls that suit SLM (1.5 floor and thread wall; the bezel's thinnest spot 1.0, V4: 0.4), a coarser two-start thread, a
36 x 1.0 crystal (keeps the watch at D42 x 11.4), a crown made of a cap and a glued-in PLA sleeve, spring-bar holes used
as printed, and a PLA ring that insulates the bezel from the PCB.
SWITCH AND STACK DIMENSIONS ARE ESTIMATES (see "Estimates" below): measure before ordering a print.

One top-loading body with a screw-on bezel. Carrier first, then the PCB, tilted, switch stem first into the wall
hole (the stem reaches past the bore), then the insulating ring; the bezel, with the crystal glued in, screws down and
clamps the stack; the crown is pushed onto the switch stem last.

  CASE     Round body, lower flank a bowl that leaves the bed at 45 deg and turns vertical at z 4.0, rounded
           shoulder into the rim. Lugs: flat undersides level with the back (on the bed), tops falling in a
           convex arc to thin tips, a 45 deg facet along the outer top edge, R3 blends into the body at every
           height. Female thread and a 45 deg conical seat in the top of the bore. The outer form is built as a
           stack of thin slabs (a mesh), so there is no STEP of the case (JLC3DP takes STL). Metal.
  BEZEL    Screws on (right-hand, pitch 1.5, two starts = lead 3.0, 45 deg flanks) and stops on the 45 deg seat.
           The crystal is glued into its top recess. Inside, one 45 deg cone runs from the crystal seat down to the
           lip that clamps the PCB rim. Metal: a ladder of three thread clearances (BEZEL_LADDER), because one bezel
           cannot cover SLM's +-0.3 mm; marked by 1-3 grooves in the lip's underside.
  RING     0.28 mm PLA ring between the bezel lip and the PCB: the PCB has copper under solder mask out to r 17.35 on
           both faces, so a metal bezel must not sit on it. Thicker rings (RING_LADDER) take up height errors.
  CARRIER  Printed PCB carrier / insulating liner: MK II ledge footprint (proven component keep-out), 4 leaf
           springs that push the PCB up against the bezel lip, anti-rotation key at 9 o'clock, a window for the
           crown sleeve and the switch stem. A split ring: squeeze it in. Always PLA; for a metal case print it last
           and set CARRIER_CLR from the measured bore.
  CROWN    Fluted cap D7.2 (metal) with a D3.7 PLA sleeve glued into its pocket. The sleeve passes through the wall and
           press-fits onto the switch stem. Sleeves come as a ladder of socket sizes (SOCKET_LADDER) on one 0.2 mm
           sheet, marked by 1-6 notches in the end; 1 notch is D2.4, the V3 crown that was slightly loose.
           Push the crown on until it stops in the recess (the switch bottoms, then the socket slides on), let go: the
           switch spring sets the gap, so the press always ends exactly at the switch's own travel.
  CRYSTAL  Dummy disc for fit tests. The real part is a 36 x 1.0 flat mineral crystal.
  COUPONS  Thread coupon (the top of the case: thread + seat), STL only. Interface coupon: a bar whose underside
           curves up 1.64 mm from a foot on the bed (as V3's lug undersides did), on a PLA block with a 2-layer PETG sheet
           at zero gap between them: a two-filament Bambu project (slot 1 PLA, slot 2 PETG) that tests whether
           the lab can print a PETG release layer, for a later case with MK II's curved-down lugs.

Sources
  MK II STLs   watches/wrist_watch/instructibles_archive/Watch_Body_-_MK_II.stl (measured 2026-11-11, 2026-12-08,
               2026-12-22): case D42.0, lug gap 20.0, lug-to-lug 51.0, spring-bar holes D1.0 at y +-24.07 (V5: 23.67),
               PCB ledge r 15.5-17.7 (footprint reused), ledge top 4.7 above the floor (PCB_BOT 4.8 keeps MK II's
               room for the CR2032 holder).
  Watch PCB    gerbers (FLVZX1QJUSNBBNV.zip): D35.2 x 1.57; side-switch holes D1.016 at (14.30, +1.143 / -1.397);
               top-side pads reach r 16.65; copper pour to r 17.35 on both faces. CR2032 holder underneath.
  Side switch  C&K PTS647SM70SMTR2 LFS (datasheet Nov 2018): body 4.5 x 4.5 x 2.9, 7.0 from the base to the
               button tip, 180 gf, travel 0.25. Soldered standing on edge under the PCB (2026-12-22), two leads in
               the old holes. V3 and earlier used a Same Sky TS11.
  JLC3DP       help pages read 2026-12-22 (aluminium6061, 3D-Printing-Design-Guideline, selective-laser-melting):
               walls > 1.5 (2.0 recommended), thinnest spot 0.8, +-0.3 up to 100 mm, holes +-0.5 and they shrink, holes
               >= 1.5, detail >= 1.0, printed thread pitch >= 1.0, part >= 5 x 5 x 5 or 10 x 2 x 2, anodizing 8-25 um.
               The pages disagree in places; the 6061 page is used.
  User         2026-12-08: screw-on top, smooth flank, press-fit crown, strap end 3.5-4 mm.
               2026-12-22: V3 too thick and not curvy enough (against a Seiko); supports left a bad finish;
               bezel strings; carrier loose; the 1-notch (D2.4) crown is slightly loose on the new switch; make
               the crown sleeve and its hole thinner. Final case, bezel and crown: SLM 6061 matte anodized; 36 x 1.0
               crystal; metal cap with a printed sleeve; hand tools only (no drilling).
  Estimates    NOT MEASURED (user, 2026-12-22: design on best estimates, measure before printing): button D about
               2.3 (a D2.4 socket is slightly loose), tip at r about 21.2 (photo; 20.35 from the datasheet and the
               hole position), body flush under the PCB and hanging 4.5, button axis 2.25 below the PCB, battery
               holder and the tallest LED-side part within MK II's room (4.7 below, 2.5 above).

Frame: origin on the case axis. +x = 3 o'clock (crown), +y = 12 o'clock, z up (crystal side).
z = 0 is the inner floor. Modelled assembled.

Print (exported files are already oriented, min Z = 0). 0.08 mm layers (finest), 3 walls, Arachne. No supports.
  case_V5             back down: the whole underside is on the bed, the bowl rises at 45 deg or steeper.
  bezel_V5            the right way up: the PCB lip on the bed, crystal recess open upward. Nothing over 45 deg.
  ring_*_V5           flat. carrier_V5: bottom down.
  crown_cap_V5        end face down, pocket up. crown_sleeves_V5: sheet down, six sleeves standing on it.
  thread_coupon_V5    cut face down.
  interface_coupon_V5 foot down; two filaments (see COUPONS).
Hardware: PTS647SM70 switch (fitted), 2x 20 mm spring bars, a 36 x 1.0 crystal, CA glue, Kapton tape on a metal floor.

    python watch_case.py               -> PLA set: print/*_V5.stl, cad/*_V5.step, renders/render_V5.png,
                                          render_parts_V5.png, and one Bambu plate per lab order (PLATES) in print/
    python watch_case.py --process slm -> metal set for JLC3DP: print/jlc/*_metal_V5.stl, with wall and tolerance checks
    python watch_case.py --plates      -> only re-plate from the exported STLs
    python watch_case.py --no-plates   -> everything except the plates
    python render.py                   -> renders/assembly_V5.png (steps) and assembly_full_V5.png
"""
import json
import struct
import sys
import zipfile
from math import cos, degrees, radians, sin, sqrt
from pathlib import Path

import numpy as np
from build123d import (Axis, Compound, Plane, Polyline, Pos, Rot, export_step, extrude, make_face, mirror,
                       revolve)
from manifold3d import CrossSection, FillRule, JoinType, Manifold, Mesh, OpType

HERE = Path(__file__).parent
PRINT, CAD, RENDERS = HERE / "print", HERE / "cad", HERE / "renders"
SEG = 128
VER = "V5"

# --- process: the same shape, other clearances (per side, mm) ---
PROCESS = sys.argv[sys.argv.index("--process") + 1] if "--process" in sys.argv else "fdm"     # "fdm" | "slm"
PROFILES = {
    "fdm": dict(slide=0.2, thread=(0.25,), crystal=0.15, pocket=0.15, slab=5 / 64, facet_steps=8),
    # slm: +-0.3 on both diameters moves the thread clearance by +-0.3 (a bore can shrink more: -0.4), so three bezels;
    # slabs finer than its layers
    "slm": dict(slide=0.3, thread=(0.05, 0.28, 0.52), crystal=0.25, pocket=0.25, slab=5 / 256, facet_steps=32)}
PRO = PROFILES[PROCESS]
SLIDE = PRO["slide"]
JOINT_ERR = {"fdm": (-0.05, 0.05), "slm": (-0.4, 0.3)}[PROCESS]   # thread clearance as made, minus as drawn: JLC3DP +-0.3
                                                   # per diameter, and -0.5 on an opening

# --- watch PCB ---
PCB_R, PCB_T = 17.6, 1.57
PCB_BOT = 4.8                                      # MK II's ledge height (4.7: proven room for the CR2032 holder);
                                                   # the switch body hangs 4.5 (ESTIMATED). V3: 6.5 for the TS11
PCB_TOP = PCB_BOT + PCB_T                          # 6.37
TOP_PADS_R = 16.65                                 # top-side pads reach this radius (gerber)

# --- side switch: C&K PTS647SM70 standing on edge under the PCB. ESTIMATED, not measured (see docstring) ---
SW_PIN_X, SW_Y = 14.30, -0.127                     # the two PCB holes (gerber), midway between them
SW_BACK = 14.2                                     # switch base (the face its leads leave from) ESTIMATED
SW_DEPTH, SW_W, SW_H = 2.9, 4.5, 4.5               # base -> body front, width, hang below the PCB (datasheet body)
SW_FRONT = SW_BACK + SW_DEPTH                      # 17.1: inside the PCB edge (17.6)
SW_STEM_D, SW_STEM_Z = 2.3, 2.25                   # button D ESTIMATED (a D2.4 socket is slightly loose); axis below
                                                   # the PCB back face ESTIMATED (body centre, body flush under the PCB)
SW_ACT_H = 7.0                                     # datasheet: base -> button tip
SW_TIP_R = SW_BACK + SW_ACT_H                      # 21.2 ESTIMATED (photo). It is past the bore: the PCB tilts in
SW_TIP_SPARE = 0.8                                 # the crown still seats if the tip is this much further out
SW_TRAVEL = 0.25                                   # datasheet
SW_RELIEF = 0.3                                    # floor pocket under the switch body (its hang is an estimate)
Z_CROWN = PCB_BOT - SW_STEM_Z                      # 2.55: switch / crown axis

# --- crystal + stack above the PCB ---
CRYSTAL_D, CRYSTAL_T = 36.0, 1.0                   # user, 2026-12-22 (V4: 38 x 1.5; no room for metal walls at D42)
GAP_ABOVE_PCB = 2.5                                # MK II (proven)
CRYSTAL_BOT = PCB_TOP + GAP_ABOVE_PCB              # 8.87
CRYSTAL_TOP = CRYSTAL_BOT + CRYSTAL_T              # 9.87

# --- insulating ring on the PCB rim (first layer 0.2, then 0.08 layers) ---
RING_LADDER = (0.28, 0.44, 0.60)                   # nominal first; thicker ones if the PCB is loose under the bezel
RING_T = RING_LADDER[0]
LIP_BOT = PCB_TOP + RING_T                         # 6.65: bezel lip underside

# --- thread (right-hand, 45 deg flanks: prints support-free both ways up) ---
BORE_R = 18.85                                     # female minor; carrier (18.80) and PCB drop through it. V4: 19.15
TH_P, TH_D, TH_STARTS = 1.5, 0.65, 2               # pitch, tooth depth, starts. V4: 1.0, 0.45, 1
TH_LEAD = TH_P * TH_STARTS                         # 3.0 per turn. Two starts pull on opposite sides
TH_MAJOR = BORE_R + TH_D                           # 19.50: female root
BEZEL_LADDER = PRO["thread"]                       # radial clearances (= axial clearance on 45 deg flanks)
TH_CLR = BEZEL_LADDER[len(BEZEL_LADDER) // 2]      # the bezel drawn in the assembly / checks
TH_Z0 = LIP_BOT                                    # male thread runs in from here at 45 deg (6.65)
SKIRT_CH = 0.1                                     # bed edge of the skirt; the run-in continues its 45 deg line
TH_SEG = 360

# --- bezel (printed the right way up: every outward step is a 45 deg cone) ---
BEZ_TOP = CRYSTAL_TOP                              # crystal flush with the top land
BEZ_R = 19.86                                      # flank radius: 1.14 inside the case flank
BEZ_SLOPE_H, BEZ_FLANK_H = 0.5, 0.3                # sloped top drops 0.5 to the flank; flank height
BEZ_LAND = 0.4                                     # flat land around the crystal
REC_R = CRYSTAL_D / 2 + PRO["crystal"]             # glued crystal recess
SEAT_R = REC_R - 1.0                               # crystal seat ring (faces up in the print)
LIP_IN = 16.9                                      # lip on the PCB rim, clear of the pads (16.65)
LIP_CH = 0.3                                       # chamfer on the lip's inner bed edge
LIP_TOP = CRYSTAL_BOT - (SEAT_R - LIP_IN)          # 45 deg cone from the seat down to the lip
CONE_K = BEZ_R - (BEZ_TOP - BEZ_SLOPE_H - BEZ_FLANK_H)   # 10.79: the 45 deg seat cone is r - z = CONE_K. It is the
                                                   # flange underside (prints as a 45 deg overhang) and the hard stop
BEZ_FLUTES = 0                                     # smooth flank (user); e.g. 60 adds grip notches
MARK_W, MARK_H = 1.5, 0.6                          # radial grooves under the lip: which bezel of the ladder


def male_r0(clr):
    """Root radius of the bezel's thread at a radial clearance."""
    return BORE_R - clr


def th_full(clr):
    """Share of the ring where a full-depth tooth is engaged: full depth from the end of the run-in up to the cone."""
    return min(1.0, (th_z1(clr) - (TH_Z0 + SKIRT_CH + TH_D)) / TH_P)


def th_z1(clr):
    """The bezel's thread crest runs into the seat cone here."""
    return male_r0(clr) + TH_D - CONE_K


# --- case ---
CASE_R = 21.0                                      # MK II
CASE_BOT = -1.5                                    # floor 1.5 (SLM minimum). V4: 1.0
FLOOR_CH = 0.5                                     # 45 deg cone in the bore's floor corner: keeps the wall behind the
                                                   # bowl >= 1.5
R_BED = 19.6                                       # footprint radius on the bed
Z_EQ = 4.0                                         # the bowl (quadratic Bezier, leaves the bed at 45 deg, ends vertical)
                                                   # reaches CASE_R here
R_STEP = BEZ_R + 0.1                               # case rim inner radius: the seat cone ends here
Z_RIM = R_STEP - CONE_K                            # 9.17: case top, 0.1 above the bezel's outer joint edge
SH_A, SH_B = 0.5, 1.6                              # shoulder: quarter ellipse, 0.5 in over the top 1.6 (V4: 0.25)
Z_SH = Z_RIM - SH_B                                # 7.57
SLAB = PRO["slab"]                                 # the outer form is a stack of slabs this thick (a binary fraction, so
                                                   # they stack without gaps): one PLA layer, or 0.02 for metal, where
                                                   # 0.08 steps would show

# --- lugs + flush strap shoulder ---
LUG_IN_X = 10.0                                    # 20 mm strap
LUG_TIP_Y, LUG_TIP_X = 25.5, 13.4                  # lug-to-lug 51 (MK II)
LUG_ROOT = (15.6, 14.0)                            # lug outer face runs into the case here
LUG_FILLET = 3.0                                   # plan-view blend into the round body (at every height)
BAR_Y, BAR_Z = 23.67, 0.25                         # MK II: 24.07; 0.4 inward keeps 1.1 of metal at the tip
BAR_HOLE_D = 1.5                                   # used as printed (user: hand tools only); SLM's smallest hole
LUG_TIP_TOP = BAR_Z + BAR_HOLE_D / 2 + 1.05        # 2.05: tips 3.55 thick
LUG_ROOT_Y, LUG_ROOT_TOP = 16.5, 6.6               # top arc starts here
LUG_CURVE_P = 2.0                                  # top = root - drop * s^p (convex)
TIP_ROUND = 0.8
FACET, FACET_STEPS = 0.9, PRO["facet_steps"]                   # 45 deg facet along the outer top edge of each lug
FOOT_CH = 0.4                                      # 45 deg chamfer around the lug and shoulder footprint on the bed
STRAP_T = {12: 4.0, 6: 3.5}                        # leather end thickness tried at each end (user: 3.5-4)
STRAP_GAP = 0.3
SHOULDER_Y = {k: round(BAR_Y - t / 2 - STRAP_GAP, 2) for k, t in STRAP_T.items()}   # 21.37 / 21.62

# --- crown: cap (metal in the end) + PLA sleeve glued into it, press fit on the PTS647 button ---
HOLE_D = 4.8                                       # wall hole (teardrop, flat-topped); SLM holes come out up to 0.5 small
HOLE_FLAT = 1.15                                   # teardrop cut off at 1.15 r above the axis (a short bridge)
SLEEVE_D = 3.7
SOCKET_LADDER = (2.4, 2.3, 2.2, 2.1, 2.0, 1.9)     # 1 notch = D2.4, the V3 crown that was slightly loose on the PTS647
                                                   # (D3.8 and D2.4 sockets printed true at 0.08 mm layers). One sleeve
                                                   # per size, 1-6 notches in its end: use the snug one
SOCKET_D = SOCKET_LADDER[0]                        # drawn in the assembly / checks (clear of the modelled stem)
RECESS_R = 20.4                                    # stop face: flat bottom of the dished recess in the flank
RECESS_D = 8.0                                     # recess at the stop face (cap + 0.4 per side), opening at 45 deg
CAP_R0 = RECESS_R + SW_TRAVEL                      # cap inner face at rest (the switch spring sets it)
SLEEVE_END_R = 17.8                                # sleeve inner end at rest (0.45 off the switch body at full press)
SOCKET_END_R = SW_TIP_R + SW_TIP_SPARE             # 22.0: sleeve outer end
POCKET_GAP = 0.1                                   # glue gap between the sleeve end and the pocket floor
POCKET_D = SLEEVE_D + 2 * PRO["pocket"]            # cap pocket for the sleeve
CAP_ROOF = 1.5
CAP_D = 7.2                                        # 1.5 wall around the metal pocket (4.2). V4: 6.0, one piece
CAP_L = SOCKET_END_R + POCKET_GAP + CAP_ROOF - CAP_R0     # 2.95
CAP_FLUTES, FLUTE_D, FLUTE_CUT = 9, 1.6, 0.45      # flutes 1.4 wide, 1.1 between them (SLM detail >= 1.0)
SHEET_T, SHEET_PITCH = 0.2, 8.0                    # the sleeves print standing on one first-layer sheet; cut them off

# --- carrier (PCB holder / liner / springs) ---
CARRIER_CLR = 0.05                                 # per side in the bore (V3: 0.2, loose). A split ring: squeeze it in
SLEEVE_IN = PCB_R + 0.15                           # 17.75: centres the PCB (V3: 0.2)
SLEEVE_OUT = BORE_R - CARRIER_CLR                  # 18.80
SLEEVE_TOP = PCB_BOT + 1.1                         # 5.9: below the bezel lip
CAR_CH = 0.55                                      # bottom outer chamfer (clears the floor-corner cone)
SEAT_Z = PCB_BOT - 0.35                            # rigid seat; leaves hold the PCB 0.35 above it
LEAF_FREE = 0.7                                    # leaf tip above the seat, free
LEAF_TIP_Z = SEAT_Z + LEAF_FREE
LEAF_T, LEAF_W, LEAF_R = 0.6, 1.2, 16.55
LEAF_ROOT_Z = LEAF_TIP_Z - 4.15                    # same leaf as V1
LEAF_ANGLES_TRY = (50.0, 135.0, 180.0, 225.0)
LEDGE_R0 = 15.4
LEDGE_OPEN = 0.25                                  # drop ledge slivers < 0.5 mm (do not print)
KEY_ANG, KEY_W = 180.0, 2.0                        # anti-rotation key at 9 o'clock
GROOVE_R = BORE_R + 0.6                            # key slot root (19.45: 1.5 of wall left)
KEY_Z0 = 2.0                                       # the slot starts above the bowl's narrow part
KEY_R_OUT = GROOVE_R - 0.25
WINDOW_HW_MM = SLEEVE_D / 2 + 0.5                  # carrier window half-width at 3 o'clock (crown sleeve, stem)
SW_CLR = 0.4                                       # carrier ledge clearance around the switch body

# --- PETG interface coupon ---
IF_T = 0.16                                        # PETG sheet: 2 layers at 0.08, zero gap to the part above
IF_DROP = 0.2 + 18 * 0.08                          # 1.64: the bar's underside rises this far from its foot (V3's lug
                                                   # drop was 1.6). On a layer boundary (first layer 0.2, then 0.08):
                                                   # a face at mid-layer height slices to an empty layer

RINGS = [f"ring_t{t:.2f}".replace(".", "p") for t in RING_LADDER]                 # ring_t0p28 ...
BEZELS = [f"bezel_c{c:.2f}".replace(".", "p") for c in BEZEL_LADDER] if PROCESS == "slm" else ["bezel"]
JLC = PRINT / "jlc"                                # metal STLs; JLC3DP takes one part per file
OUTDIR = JLC if PROCESS == "slm" else PRINT
OUT = {k: OUTDIR / (f"{k}_metal_{VER}" if PROCESS == "slm" else f"{k}_{VER}") for k in ["case", "carrier", "crystal_dummy", "thread_coupon", "crown_cap",
                                          "crown_sleeves"] + BEZELS + RINGS}
PLATES = {   # one lab order (colour and material are asked at order time)
    "black": ("#1A1A1C", "PLA, black", ["case", "bezel", "carrier", "crown_cap", "crown_sleeves"] + RINGS)}
COUPON_3MF = PRINT / f"interface_coupon_{VER}.3mf"  # two-filament project: slot 1 PLA, slot 2 PETG
LAYER_H = "0.08"                                  # finest Bambu profile for a 0.4 nozzle
WALLS = "3"


# ---------- helpers ----------
def ang(mm, r):
    return degrees(mm / r)


def face_from_xy(pts):
    return make_face(Polyline(*[(x, y, 0) for x, y in pts], close=True))


def prism(pts, z0, z1):
    return Pos(0, 0, (z0 + z1) / 2) * extrude(face_from_xy(pts), (z1 - z0) / 2, both=True)


def prism_yz(pts, x0, x1):
    """(y, z) outline extruded along x from x0 to x1."""
    face = make_face(Polyline(*[(0, y, z) for y, z in pts], close=True))
    return Pos((x0 + x1) / 2, 0, 0) * extrude(face, (x1 - x0) / 2, both=True)


def sector(r0, r1, a0, a1, z0, z1):
    """Annular sector, angles in degrees (a0 < a1)."""
    n = max(3, int(abs(a1 - a0) / 1.5) + 2)
    a = np.radians(np.linspace(a0, a1, n))
    pts = [(r1 * cos(t), r1 * sin(t)) for t in a] + [(r0 * cos(t), r0 * sin(t)) for t in a[::-1]]
    return prism(pts, z0, z1)


def disc(x, y, d, z0, z1, n=48):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return prism([(x + d / 2 * cos(a), y + d / 2 * sin(a)) for a in t], z0, z1)


def revolve_rz(profile):
    return revolve(make_face(Polyline(*[(r, 0, z) for r, z in profile], close=True)), Axis.Z)


def revolve_x(profile, y=0.0, z=0.0):
    """Solid of revolution about an axis parallel to x (at y, z) from an (x, rho) outline."""
    return Pos(0, y, z) * revolve(make_face(Polyline(*[(x, rho, 0) for x, rho in profile], close=True)), Axis.X)


def rod_x(d, x0, x1, y=0.0, z=0.0):
    return revolve_x([(x0, 0), (x1, 0), (x1, d / 2), (x0, d / 2)], y, z)


def teardrop_x(d, x0, x1, y, z, flat=None):
    """Horizontal hole along x with a 45 deg roof: prints without a sagging top. flat: the point is cut off at
    flat * r above the axis (a short bridge instead of a sharp notch)."""
    r = d / 2
    pts = [(y + r * cos(t), z + r * sin(t)) for t in np.linspace(radians(-225), radians(45), 40)]
    if flat is None:
        pts.append((y, z + r * sqrt(2)))
    else:
        w = r * (sqrt(2) - flat)                        # half-width of the flat (the roof lines run at 45 deg)
        pts += [(y + w, z + flat * r), (y - w, z + flat * r)]
    return prism_yz(pts, x0, x1)


def cs_to_parts(cs, z0, z1):
    """manifold CrossSection -> list of build123d prisms (outer loop minus holes per component)."""
    out = []
    for comp in cs.decompose():
        polys = sorted(comp.to_polygons(), key=lambda p: -ncs([p]).area())
        solid = prism([tuple(p) for p in polys[0]], z0, z1)
        for hole in polys[1:]:
            solid = solid - prism([tuple(p) for p in hole], z0 - 1, z1 + 1)
        out.append(solid)
    return out


def ncs(polys):
    """CrossSection from loops of any winding."""
    return CrossSection([[tuple(p) for p in poly] for poly in polys], FillRule.NonZero)


def annulus_cs(r0, r1):
    return CrossSection.circle(r1, 360) - CrossSection.circle(r0, 360)


def sector_cs(r0, r1, a0, a1, n=48):
    a = np.radians(np.linspace(a0, a1, n))
    pts = [(r1 * cos(t), r1 * sin(t)) for t in a] + [(r0 * cos(t), r0 * sin(t)) for t in a[::-1]]
    return ncs([pts])


def rect_cs(x0, y0, x1, y1):
    return ncs([[(x0, y0), (x1, y0), (x1, y1), (x0, y1)]])


def valid(part):
    iv = part.is_valid
    return iv() if callable(iv) else iv


def to_manifold(part, tol=0.02):
    """B-rep -> watertight Manifold (tessellation duplicates seam vertices: weld them)."""
    v, t = part.tessellate(tol, 0.2)
    v = np.array([[p.X, p.Y, p.Z] for p in v])
    uniq, inv = np.unique(np.round(v, 5), axis=0, return_inverse=True)
    tri = inv.reshape(-1)[np.asarray(t)]
    tri = tri[(tri[:, 0] != tri[:, 1]) & (tri[:, 1] != tri[:, 2]) & (tri[:, 0] != tri[:, 2])]
    man = Manifold(Mesh(vert_properties=uniq.astype(np.float32), tri_verts=tri.astype(np.uint32)))
    assert man.status().name == "NoError", man.status()
    return man


def load_stl(path, offset):
    b = open(path, "rb").read()
    n = struct.unpack("<I", b[80:84])[0]
    dt = np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
    v = np.frombuffer(b[84:84 + n * 50], dtype=dt)["v"].reshape(-1, 3).astype(float) + offset
    uniq, inv = np.unique(np.round(v, 4), axis=0, return_inverse=True)
    tri = inv.reshape(-1, 3)
    tri = tri[(tri[:, 0] != tri[:, 1]) & (tri[:, 1] != tri[:, 2]) & (tri[:, 0] != tri[:, 2])]
    return Manifold(Mesh(vert_properties=uniq.astype(np.float32), tri_verts=tri.astype(np.uint32)))


def write_stl(man, path):
    m = man.to_mesh()
    v = np.asarray(m.vert_properties)[:, :3].astype(np.float32)
    tri = v[np.asarray(m.tri_verts)]
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    rec = np.zeros(len(tri), dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]))
    rec["n"], rec["v"] = n, tri
    with open(path, "wb") as f:
        f.write(f"watch_case {VER}".encode().ljust(80, b" ") + struct.pack("<I", len(tri)) + rec.tobytes())


def mk2_file(name):
    c = HERE.parents[2] / "instructibles_archive" / name     # wrist_watch/instructibles_archive
    if c.exists():
        return c
    raise FileNotFoundError(name)


MK2_BODY = load_stl(mk2_file("Watch_Body_-_MK_II.stl"), np.array([-100.0, -125.5, -2.8]))   # MK II floor -> z 0


# ---------- thread ----------
def tooth(u):
    """Radial height (0..TH_D) of the thread profile at axial position u: 45 deg flanks, flats share the rest."""
    f = (TH_P - 2 * TH_D) / 2
    u = np.mod(u, TH_P)
    return np.select([u < f / 2, u < f / 2 + TH_D, u < f / 2 + TH_D + f, u < f / 2 + 2 * TH_D + f],
                     [0 * u, u - f / 2, TH_D + 0 * u, TH_D - (u - (f / 2 + TH_D + f))], 0 * u)


def thread_solid(r0, z0, z1):
    """Right-hand threaded cylinder r <= r0 + tooth(z - LEAD*theta/2pi), as a twisted extrusion (TH_STARTS teeth around
    the section). The phase is global (independent of z0), so the male and the female void (r0 larger by the
    clearance) mesh."""
    th = np.linspace(0, 2 * np.pi, TH_SEG, endpoint=False)
    r = r0 + tooth(-TH_LEAD * th / (2 * np.pi) + z0)
    cs = CrossSection([np.c_[r * np.cos(th), r * np.sin(th)]])
    h = z1 - z0
    return Manifold.extrude(cs, h, n_divisions=max(2, int(h / 0.04)), twist_degrees=360 * h / TH_LEAD).translate([0, 0, z0])


def cone_m(r_bot, r_top, z0, z1):
    """Solid frustum (manifold)."""
    return Manifold.cylinder(z1 - z0, r_bot, r_top, TH_SEG).translate([0, 0, z0])


# ---------- carrier geometry ----------
def mk2_ledge_cs():
    """MK II PCB-ledge footprint (material present at every height of the cavity), grown 0.25 so it
    fuses with the sleeve, clipped to the carrier band."""
    acc = None
    for z in (0.3, 1.0, 2.0, 3.0, 4.0, 4.6):
        s = MK2_BODY.slice(z) ^ annulus_cs(15.2, 17.85)
        acc = s if acc is None else acc ^ s
    acc = acc.offset(0.25, JoinType.Round, circular_segments=SEG).simplify(0.01)
    return acc ^ annulus_cs(LEDGE_R0, SLEEVE_IN + 0.15)


LEDGE_CS = mk2_ledge_cs()


def leaf_local(phi):
    """Leaf-spring footprints at angle phi: (pocket corner pts, leaf (s, z) outline)."""
    u = np.array([cos(radians(phi)), sin(radians(phi))])
    t = np.array([-sin(radians(phi)), cos(radians(phi))])
    run = LEAF_TIP_Z - LEAF_ROOT_Z
    w = LEAF_T * sqrt(2)                                     # horizontal thickness of a 45 deg leaf
    s0 = -(run + w) / 2
    pocket_s = (s0 - 0.4, s0 + run + w + 0.7)                # room for the tip to move forward
    pocket_r = (LEDGE_R0 - 1.0, LEAF_R + LEAF_W / 2 + 0.25)   # open toward the centre (notch)
    pk = [tuple(rr * u + ss * t) for rr, ss in ((pocket_r[0], pocket_s[0]), (pocket_r[1], pocket_s[0]),
                                                (pocket_r[1], pocket_s[1]), (pocket_r[0], pocket_s[1]))]
    leaf = [(s0, LEAF_ROOT_Z - 0.05), (s0 + w, LEAF_ROOT_Z - 0.05), (s0 + w + run, LEAF_TIP_Z),
            (s0 + run, LEAF_TIP_Z)]
    return pk, leaf


def leaf_angles():
    """Pick 4 leaf positions whose pocket (+0.5 margin) lies inside the MK II ledge footprint."""
    out = []
    for phi0 in LEAF_ANGLES_TRY:
        for d in (0, 4, -4, 8, -8, 12, -12, 16, -16):
            phi = phi0 + d
            u = np.array([cos(radians(phi)), sin(radians(phi))])
            t = np.array([-sin(radians(phi)), cos(radians(phi))])
            pk, _ = leaf_local(phi)
            ss = [float(np.dot(np.array(q), t)) for q in pk]
            foot = [tuple(rr * u + sv * t) for rr, sv in ((LEDGE_R0 + 0.2, min(ss) - 0.6), (17.45, min(ss) - 0.6),
                                                          (17.45, max(ss) + 0.6), (LEDGE_R0 + 0.2, max(ss) + 0.6))]
            if (ncs([foot]) - LEDGE_CS).area() < 0.05:
                out.append(phi0 + d)
                break
        else:
            raise RuntimeError(f"no room for a leaf near {phi0} deg")
    return out


LEAF_ANGLES = leaf_angles()
WINDOW_HW = ang(WINDOW_HW_MM, SLEEVE_IN)


def switch_box_cs(clr):
    return rect_cs(SW_BACK - clr, SW_Y - SW_W / 2 - clr, SW_FRONT + clr, SW_Y + SW_W / 2 + clr)


def carrier_ledge_cs():
    """MK II ledge footprint minus the carrier's full-height cuts (window, switch), opened so no feature thinner
    than 2 * LEDGE_OPEN is left (it would not print), clipped back to the ledge band."""
    cut = sector_cs(SLEEVE_IN - 0.6, SLEEVE_OUT + 0.6, -WINDOW_HW, WINDOW_HW) + switch_box_cs(SW_CLR)
    cs = (LEDGE_CS + annulus_cs(SLEEVE_IN, SLEEVE_OUT)) - cut.offset(0.05, JoinType.Miter)
    cs = cs.offset(-LEDGE_OPEN, JoinType.Round, circular_segments=SEG).offset(
        LEDGE_OPEN, JoinType.Round, circular_segments=SEG)
    return (cs ^ LEDGE_CS).simplify(0.02)


# ---------- parts ----------
def carrier_part():
    body = revolve_rz([(SLEEVE_IN, 0), (SLEEVE_OUT - CAR_CH, 0), (SLEEVE_OUT, CAR_CH), (SLEEVE_OUT, SLEEVE_TOP),
                       (SLEEVE_IN + 0.3, SLEEVE_TOP), (SLEEVE_IN, SLEEVE_TOP - 0.3)])
    body = body + Compound(cs_to_parts(carrier_ledge_cs(), 0, SEAT_Z))
    k0, r0 = KEY_Z0 + 0.2, SLEEVE_OUT - 0.3
    key = sector(r0, KEY_R_OUT, KEY_ANG - ang(KEY_W / 2, SLEEVE_OUT), KEY_ANG + ang(KEY_W / 2, SLEEVE_OUT), k0, SLEEVE_TOP)
    body = body + (key & revolve_rz([(r0 - 1, k0), (r0, k0), (KEY_R_OUT + 1, k0 + KEY_R_OUT + 1 - r0),   # 45 deg underside
                                     (KEY_R_OUT + 1, SLEEVE_TOP + 1), (r0 - 1, SLEEVE_TOP + 1)]))
    cuts = [sector(SLEEVE_IN - 0.6, SLEEVE_OUT + 0.6, -WINDOW_HW, WINDOW_HW, -1, SLEEVE_TOP + 1)]
    for phi in LEAF_ANGLES:
        pk, _ = leaf_local(phi)
        cuts.append(prism(pk, LEAF_ROOT_Z, SEAT_Z + 1))
    body = body - Compound(cuts)
    leaves = []
    for phi in LEAF_ANGLES:                              # leaf springs (45 deg planks in the pockets)
        _, leaf = leaf_local(phi)
        leaves.append(Rot(0, 0, phi) * (Pos(LEAF_R, 0, 0) * prism_yz(leaf, -LEAF_W / 2, LEAF_W / 2)))
    body = body + Compound(leaves)
    solids = sorted(body.solids(), key=lambda x: -x.volume)
    if len(solids) > 1:
        print(f"  carrier: dropped {len(solids) - 1} loose sliver(s), {sum(x.volume for x in solids[1:]):.2f} mm3")
    return solids[0]


# ---------- case outer form: a stack of slabs, one outline per layer ----------
def _bowl():
    """Lower flank (z, r): quadratic Bezier from the bed footprint, leaving at 45 deg, to vertical at Z_EQ. Its
    tangent only turns from 45 deg to vertical, so it prints without support."""
    t = np.linspace(0, 1, 400)
    p = ((R_BED, CASE_BOT), (CASE_R, CASE_BOT + CASE_R - R_BED), (CASE_R, Z_EQ))
    w = ((1 - t) ** 2, 2 * t * (1 - t), t ** 2)
    return sum(wi * pi[1] for wi, pi in zip(w, p)), sum(wi * pi[0] for wi, pi in zip(w, p))


BOWL_Z, BOWL_R = _bowl()


def flank_r(z):
    """Outer radius of the round body at height z: bowl, vertical band, quarter-ellipse shoulder."""
    if z <= Z_EQ:
        return float(np.interp(z, BOWL_Z, BOWL_R))
    if z <= Z_SH:
        return CASE_R
    u = min(1.0, (z - Z_SH) / SH_B)
    return CASE_R - SH_A * (1 - sqrt(1 - u * u))


def lug_top(y):
    """Top height of a lug (and of the strap shoulder) at |y|: flat to the root, a convex arc down to the tip,
    the tip rounded."""
    y = np.asarray(y, float)
    y1 = LUG_TIP_Y - TIP_ROUND
    s = np.clip((y - LUG_ROOT_Y) / (y1 - LUG_ROOT_Y), 0, 1)
    top = LUG_TIP_TOP + (LUG_ROOT_TOP - LUG_TIP_TOP) * (1 - s ** LUG_CURVE_P)
    d = np.clip(y - y1, 0, TIP_ROUND)
    return top - (TIP_ROUND - np.sqrt(TIP_ROUND ** 2 - d ** 2))


_LUG_Y = np.linspace(LUG_ROOT_Y, LUG_TIP_Y, 2000)
_LUG_T = lug_top(_LUG_Y)


def lug_reach(h):
    """Largest |y| where the lug top is still at or above height h (None above the root)."""
    if h > LUG_ROOT_TOP:
        return None
    if h <= _LUG_T[-1]:
        return LUG_TIP_Y
    return float(np.interp(h, _LUG_T[::-1], _LUG_Y[::-1]))


def _lug_plans():
    """[(d, plan of the +x +y lug with its outer edge moved in by d)] for the facet steps; tip corners rounded."""
    lug = ncs([[(LUG_IN_X, 10.0), (LUG_IN_X, LUG_TIP_Y), (LUG_TIP_X, LUG_TIP_Y), LUG_ROOT, (LUG_ROOT[0], 10.0)]])
    lug = lug.offset(-TIP_ROUND, JoinType.Round, circular_segments=48).offset(TIP_ROUND, JoinType.Round,
                                                                              circular_segments=48)
    slope = (LUG_TIP_X - LUG_ROOT[0]) / (LUG_TIP_Y - LUG_ROOT[1])       # outer edge dx/dy
    out = []
    for d in np.linspace(0, FACET, FACET_STEPS):
        keep = ncs([[(0, 5), (LUG_ROOT[0] - d, 5), (LUG_ROOT[0] - d, LUG_ROOT[1]),
                     (LUG_ROOT[0] - d + slope * (40 - LUG_ROOT[1]), 40), (0, 40)]])
        out.append((float(d), lug ^ keep))
    return out


LUG_PLANS = _lug_plans()


def four(cs):
    """Mirror a +x +y outline into all four quadrants."""
    h = cs + cs.mirror([1, 0])
    return h + h.mirror([0, 1])


def lug_cs(z):
    """Section of the four lugs at height z (None above them). The facet: material d inside the outer edge
    (d < FACET) stops FACET - d below the top."""
    acc = []
    for d, plan in LUG_PLANS:
        y = lug_reach(z + FACET - d)
        if y is not None and y > 10.05:
            acc.append(plan ^ rect_cs(0, 9.0, 30, y))
    return four(CrossSection.batch_boolean(acc, OpType.Add)) if acc else None


def shoulder_cs(z):
    """Section of the two flush strap shoulders (between the lugs, up to the strap end) at height z."""
    y = lug_reach(z)
    out = None
    for sign, key in ((1, 12), (-1, 6)):
        if y is None or min(y, SHOULDER_Y[key]) <= 10.05:
            continue
        r = rect_cs(-LUG_IN_X - 0.5, 10.0, LUG_IN_X + 0.5, min(y, SHOULDER_Y[key]))
        r = r if sign > 0 else r.mirror([0, 1])
        out = r if out is None else out + r
    return out


def outline_at(z):
    """(outline of the case at height z, key): round body + lugs blended with R LUG_FILLET + strap shoulders, the
    lug / shoulder footprint chamfered FOOT_CH on the bed. key is the radius where the outline is a plain circle
    (equal neighbours are merged into one slab), else None."""
    r = flank_r(z)
    body = CrossSection.circle(r, 240)
    lugs = lug_cs(z)
    if lugs is None:
        return body, round(r, 6)
    plan = (body + lugs).offset(LUG_FILLET, JoinType.Round, circular_segments=96).offset(
        -LUG_FILLET, JoinType.Round, circular_segments=96)
    sh = shoulder_cs(z)
    if sh is not None:
        plan = plan + sh
    foot = FOOT_CH - (z - CASE_BOT)
    if foot > 0:
        plan = plan.offset(-foot, JoinType.Miter, miter_limit=2.0) + body
    return plan.simplify(0.004), None


def case_outer():
    """Outer form as one solid: slabs SLAB thick from the bed up, each with the outline at its mid-height."""
    n = int(np.ceil((Z_RIM - CASE_BOT) / SLAB))
    edges = [CASE_BOT + k * SLAB for k in range(n)] + [Z_RIM]
    slabs, run = [], None                                    # run = [z0, z1, outline, key]
    for z0, z1 in zip(edges[:-1], edges[1:]):
        cs, key = outline_at((z0 + z1) / 2)
        if run and key is not None and key == run[3]:
            run[1] = z1
            continue
        if run:
            slabs.append(Manifold.extrude(run[2], run[1] - run[0]).translate([0, 0, run[0]]))
        run = [z0, z1, cs, key]
    slabs.append(Manifold.extrude(run[2], run[1] - run[0]).translate([0, 0, run[0]]))
    return Manifold.batch_boolean(slabs, OpType.Add)


def key_slot(z0, z1):
    hw = ang(KEY_W / 2 + SLIDE, BORE_R)
    return sector(BORE_R - 0.4, GROOVE_R, KEY_ANG - hw, KEY_ANG + hw, z0, z1)


def case_cutters():
    """B-rep cutters. Above the insulating ring the bore is left 0.3 small: the thread void cuts it. The 45 deg seat cone
    (r - z = CONE_K) runs from the thread out to the rim."""
    sw = SW_W / 2 + 0.5
    cut = {"bore": revolve_rz([(0, 0), (BORE_R - FLOOR_CH, 0), (BORE_R, FLOOR_CH), (BORE_R, TH_Z0 - 0.05),
                               (BORE_R - 0.3, TH_Z0 - 0.05), (BORE_R - 0.3, BORE_R - 0.3 - CONE_K),
                               (R_STEP, Z_RIM), (R_STEP, Z_RIM + 1), (0, Z_RIM + 1)]),
           "key": key_slot(KEY_Z0, Z_RIM + 1),
           "hole": teardrop_x(HOLE_D, BORE_R - 1.0, CASE_R + 2, SW_Y, Z_CROWN, HOLE_FLAT),
           "recess": revolve_x([(RECESS_R, 0), (RECESS_R, RECESS_D / 2), (RECESS_R + 3, RECESS_D / 2 + 3),
                                (RECESS_R + 3, 0)], SW_Y, Z_CROWN),
           "relief": prism([(SW_BACK - 0.5, SW_Y - sw), (SW_FRONT + 0.5, SW_Y - sw), (SW_FRONT + 0.5, SW_Y + sw),
                            (SW_BACK - 0.5, SW_Y + sw)], -SW_RELIEF, 0.01)}
    k = 0
    for sy in (1, -1):
        for x0, x1 in ((LUG_IN_X - 0.5, LUG_TIP_X + 3), (-LUG_TIP_X - 3, -LUG_IN_X + 0.5)):
            cut[f"bar{k}"] = rod_x(BAR_HOLE_D, x0, x1, sy * BAR_Y, BAR_Z)
            k += 1
    return cut


def case_part():
    """Manifold only (no STEP): slab-stack outer form, minus the B-rep cutters, minus the female thread."""
    cut = Manifold.batch_boolean([to_manifold(c) for c in case_cutters().values()], OpType.Add)
    void = thread_solid(BORE_R, TH_Z0 - 0.15, TH_MAJOR - CONE_K + 0.3)
    return case_outer() - cut - void


def bezel_brep(clr=TH_CLR, marks=0):
    """Bezel without the thread. Profile from the lip (on the bed) outward: skirt, 45 deg flange cone (the seat),
    short flank, sloped top, land, crystal recess, seat, 45 deg inner cone back down to the lip. `marks` grooves under
    the lip tell the bezels of the ladder apart."""
    r0 = male_r0(clr)
    body = revolve_rz([(LIP_IN + LIP_CH, LIP_BOT), (r0 - SKIRT_CH, LIP_BOT), (r0, LIP_BOT + SKIRT_CH),
                       (r0, r0 - CONE_K), (BEZ_R, BEZ_R - CONE_K), (BEZ_R, BEZ_TOP - BEZ_SLOPE_H),
                       (REC_R + BEZ_LAND, BEZ_TOP), (REC_R, BEZ_TOP), (REC_R, CRYSTAL_BOT), (SEAT_R, CRYSTAL_BOT),
                       (LIP_IN, LIP_TOP), (LIP_IN, LIP_BOT + LIP_CH)])
    hw = ang(MARK_W / 2, LIP_IN)
    cuts = [sector(LIP_IN - 0.5, r0 - 0.5, 15 * k - hw, 15 * k + hw, LIP_BOT - 1, LIP_BOT + MARK_H) for k in range(marks)]
    if BEZ_FLUTES:
        cuts += [disc((BEZ_R + 0.15) * cos(2 * np.pi * k / BEZ_FLUTES), (BEZ_R + 0.15) * sin(2 * np.pi * k / BEZ_FLUTES),
                      0.7, BEZ_R - CONE_K + 0.1, BEZ_TOP + 1, 16) for k in range(BEZ_FLUTES)]
    return body - Compound(cuts) if cuts else body


def bezel_part(clr=TH_CLR, marks=0):
    b = bezel_brep(clr, marks)
    r0, z1 = male_r0(clr), th_z1(clr)
    th = thread_solid(r0 - 0.02, TH_Z0, z1) - cone_m(r0 - 0.4, r0 - 0.4, TH_Z0 - 1, z1 + 1)
    th = th ^ cone_m(r0 - SKIRT_CH, r0 - SKIRT_CH + (z1 - TH_Z0) + 0.5, TH_Z0, z1 + 0.5)   # 45 deg run-in
    return b, to_manifold(b) + th


def ring_part(t=RING_T):
    """Insulating ring between the bezel lip and the PCB rim, on z = 0. Centred by the bore (0.2 per side)."""
    return revolve_rz([(LIP_IN, 0), (BORE_R - 0.2, 0), (BORE_R - 0.2, t), (LIP_IN, t)])


def crown_cap():
    """Crown cap in its own frame: z = 0 at the inner face (toward the case), +z outward. The sleeve's pocket opens
    at z = 0."""
    r, d = CAP_D / 2, SOCKET_END_R + POCKET_GAP - CAP_R0
    body = revolve_rz([(0, 0), (r - 0.3, 0), (r, 0.3), (r, CAP_L - 0.5), (r - 0.5, CAP_L), (0, CAP_L)])
    rc = r + FLUTE_D / 2 - FLUTE_CUT
    fl = [disc(rc * cos(2 * np.pi * k / CAP_FLUTES), rc * sin(2 * np.pi * k / CAP_FLUTES), FLUTE_D, -1, CAP_L + 1, 32)
          for k in range(CAP_FLUTES)]
    pocket = revolve_rz([(0, -1), (POCKET_D / 2 + 0.2, -1), (POCKET_D / 2 + 0.2, 0), (POCKET_D / 2, 0.2),
                         (POCKET_D / 2, d), (0, d)])
    return body - Compound(fl) - pocket


def crown_sleeve(socket_d=SOCKET_D, notches=0):
    """PLA sleeve in the crown frame, from its outer end in the cap pocket (z = SOCKET_END_R - CAP_R0) to the inner end
    at the switch. `notches` 0.6 x 0.4 slots in the inner end mark the socket size."""
    z1, z0 = SOCKET_END_R - CAP_R0, SLEEVE_END_R - CAP_R0
    ri, ro = socket_d / 2, SLEEVE_D / 2
    body = revolve_rz([(ri + 0.3, z0), (ro, z0), (ro, z1), (ri, z1), (ri, z0 + 0.3)])      # lead-in chamfer at the switch
    hw = ang(0.3, ro)
    marks = [sector(0.5, ro + 0.2, 40 * k - hw, 40 * k + hw, z0 - 0.1, z0 + 0.4) for k in range(notches)]
    return body - Compound(marks) if marks else body


def sleeve_sheet():
    """All sleeves of the ladder as printed: standing on their outer ends (notches up) on one 0.2 mm sheet, which holds
    the D3.7 tubes to the bed. Cut them off with a knife."""
    out, n = None, len(SOCKET_LADDER)
    for k, d in enumerate(SOCKET_LADDER):
        x, y = (k % 3) * SHEET_PITCH, (k // 3) * SHEET_PITCH
        tube = Pos(x, y, SOCKET_END_R - CAP_R0) * (Rot(180, 0, 0) * crown_sleeve(d, k + 1))
        out = tube if out is None else out + tube
    p, h = SHEET_PITCH / 2, SHEET_PITCH
    sheet = prism([(-p, -p), (2 * h + p, -p), (2 * h + p, (n - 1) // 3 * h + p), (-p, (n - 1) // 3 * h + p)], 0, SHEET_T)
    holes = [disc((k % 3) * h, (k // 3) * h, d, -1, 1) for k, d in enumerate(SOCKET_LADDER)]
    return out + (sheet - Compound(holes))


def crown_assembled(cap, travel=0.0):
    """Crown frame -> case frame (axis along +x at the switch), pushed in by `travel`."""
    return Pos(CAP_R0 - travel, SW_Y, Z_CROWN) * (Rot(0, 90, 0) * cap)


def crystal_part():
    return revolve_rz([(0, 0), (CRYSTAL_D / 2 - 0.05, 0), (CRYSTAL_D / 2 - 0.05, CRYSTAL_T), (0, CRYSTAL_T)])


def interface_coupon():
    """PETG release-layer test, in print pose: (bar, block, sheet). The bar (PLA, the part) stands on a 4 mm foot
    and its underside curves up IF_DROP over 8 mm, as V3's lug undersides did. Under it a PLA block, and between
    block and bar a PETG sheet IF_T thick at zero gap (it fills down to the bed where the gap is under 0.4)."""
    length, width, foot, rise, top = 26.0, 12.0, 4.0, 8.0, IF_DROP + 1.2
    assert abs((IF_DROP - 0.2) / 0.08 - round((IF_DROP - 0.2) / 0.08)) < 1e-6, "underside is not on a layer boundary"
    y = np.linspace(foot, foot + rise, 40)
    s = (y - foot) / rise
    under = [(float(a), float(b)) for a, b in zip(y, IF_DROP * (3 * s ** 2 - 2 * s ** 3))] + [(length, IF_DROP)]
    bar = ncs([[(0, 0)] + under + [(length, top), (0, top)]])
    below = ncs([under + [(length, 0)]])                            # everything under the curved underside
    y_block = next(a for a, b in under if b - IF_T >= 0.24)         # the block starts where it is 3 layers tall
    block = (below.translate([0, -IF_T]) ^ rect_cs(y_block, 0, length, top))
    sheet = below - block
    to3d = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)   # (y, z) outline, extruded along x
    return tuple(Manifold.extrude(c, width).transform(to3d) for c in (bar, block, sheet))


# ---------- context (renders / checks only) ----------
def pcb_context():
    pcb = revolve_rz([(0, PCB_BOT), (PCB_R, PCB_BOT), (PCB_R, PCB_TOP), (0, PCB_TOP)])
    sw = prism([(SW_BACK, SW_Y - SW_W / 2), (SW_FRONT, SW_Y - SW_W / 2), (SW_FRONT, SW_Y + SW_W / 2),
                (SW_BACK, SW_Y + SW_W / 2)], PCB_BOT - SW_H, PCB_BOT)
    stem = rod_x(SW_STEM_D, SW_FRONT - 0.1, SW_TIP_R, SW_Y, Z_CROWN)
    return pcb, sw + stem


def strap_context(z_center=BAR_Z):
    out = []
    for sign, key in ((1, 12), (-1, 6)):
        t = STRAP_T[key]
        pts = [(BAR_Y + t / 2 * cos(a), z_center + t / 2 * sin(a)) for a in np.linspace(np.pi / 2, 3 * np.pi / 2, 16)]
        pts += [(BAR_Y + 18, z_center - t / 2), (BAR_Y + 18, z_center + t / 2)]
        s = prism_yz(pts, -LUG_IN_X + 0.15, LUG_IN_X - 0.15)
        out.append(s if sign > 0 else mirror(s, Plane.XZ))
    return out


# ---------- checks ----------
def report(name, man, part=None):
    lo, hi = np.array(man.bounding_box()[:3]), np.array(man.bounding_box()[3:])
    vol = man.volume() / 1000
    v = f"valid={valid(part)} " if part is not None else "(mesh only) "
    print(f"  {name:14s} {v}status={man.status().name} genus={man.genus():3d} vol={vol:5.2f} cm3 "
          f"(~{vol * 1.24 * 0.85:4.1f} g PLA)  size {hi[0] - lo[0]:5.2f} x {hi[1] - lo[1]:5.2f} x {hi[2] - lo[2]:5.2f}")


def overlap(a, b):
    return (a ^ b).volume()


def bore_wall(r, z):
    """Distance from an inner corner (r, z) to the lower flank."""
    return float(np.hypot(BOWL_R - r, BOWL_Z - z).min())


def static_checks():
    assert LIP_IN > TOP_PADS_R + 0.2, "bezel lip lands on top-side pads"
    assert SLEEVE_TOP < PCB_TOP - 0.3, "carrier sleeve reaches the bezel lip"
    assert LEAF_FREE - (PCB_BOT - SEAT_Z) >= 0.3, "leaf preload too small"
    # metal walls (SLM: 1.5; short local necks 1.0)
    assert CASE_R - TH_MAJOR >= 1.5 and flank_r(TH_MAJOR - CONE_K) - TH_MAJOR >= 1.35, "wall behind the thread"
    assert (CONE_K - (REC_R - CRYSTAL_BOT)) / sqrt(2) >= 0.99, "bezel neck between recess and flange < 1.0"
    assert (CONE_K - (LIP_IN - LIP_TOP)) / sqrt(2) >= 1.5, "bezel wall between its two cones < 1.5"
    assert male_r0(max(BEZEL_LADDER)) - LIP_IN >= 1.4, "bezel skirt < 1.4"
    assert BEZ_R - REC_R >= 1.5, "bezel wall beside the crystal < 1.5"
    assert LIP_TOP - LIP_BOT >= 1.5, "bezel lip thinner than 1.5"
    assert SEAT_R + 0.5 <= CRYSTAL_D / 2 - PRO["crystal"], "crystal seat narrower than 0.5"
    for c in BEZEL_LADDER:
        assert th_full(c) >= 0.5, "full-depth teeth on less than half of the ring"
    wall = min(bore_wall(BORE_R - FLOOR_CH, 0.0), bore_wall(BORE_R, FLOOR_CH))
    assert wall >= 1.5, f"wall behind the bowl {wall:.2f} < 1.5"
    assert flank_r(KEY_Z0) - GROOVE_R >= 1.4, "wall behind the key slot < 1.4"
    assert np.all(np.diff(BOWL_R) >= -1e-9) and np.all(np.diff(BOWL_R) <= np.diff(BOWL_Z) + 1e-9), "bowl over 45 deg"
    assert -CASE_BOT >= 1.5 and -SW_RELIEF - CASE_BOT >= 1.2, "floor < 1.5 or < 1.2 under the switch pocket"
    assert PCB_BOT - SW_H + SW_RELIEF >= 0.5, "switch body closer than 0.5 to the floor"
    assert RECESS_R - BORE_R >= 1.5, "wall at the crown stop face < 1.5"
    # crown
    assert SLEEVE_END_R - SW_TRAVEL > SW_FRONT + 0.15, "crown sleeve hits the switch at full press"
    assert (CAP_D - POCKET_D) / 2 >= 1.5 and (CAP_D - POCKET_D) / 2 - FLUTE_CUT >= 1.0, "crown cap wall"
    assert Z_CROWN - SLEEVE_D / 2 > 0.3, "crown sleeve hits the floor"
    assert Z_CROWN + SLEEVE_D / 2 < PCB_BOT - 0.3, "crown sleeve hits the PCB"
    assert (HOLE_D - SLEEVE_D) / 2 >= 0.5 and HOLE_FLAT * HOLE_D / 2 - SLEEVE_D / 2 >= 0.5, "sleeve tight in the hole"
    assert (SLEEVE_D - max(SOCKET_LADDER)) / 2 >= 0.65, "crown sleeve wall too thin"
    assert Z_CROWN - CAP_D / 2 > CASE_BOT + 0.3, "crown cap reaches the wrist"
    # lugs
    assert BAR_Z - BAR_HOLE_D / 2 - CASE_BOT >= 1.0, "under the spring-bar hole < 1.0"
    assert LUG_TIP_Y - BAR_Y - BAR_HOLE_D / 2 >= 1.0, "spring-bar hole closer than 1.0 to the lug tip"
    over = float(lug_top(BAR_Y)) - FACET - (BAR_Z + BAR_HOLE_D / 2)
    assert over >= 1.0, f"over the spring-bar hole at the facet {over:.2f} < 1.0"
    for k, y in SHOULDER_Y.items():
        print(f"  strap {k:2d} o'clock: shoulder y {y:.2f}, gap to a {STRAP_T[k]} mm strap end {BAR_Y - STRAP_T[k] / 2 - y:.2f}")
    print(f"  stack: floor 0, switch body {PCB_BOT - SW_H:.2f}..{PCB_BOT}, PCB {PCB_BOT}..{PCB_TOP:.2f}, "
          f"crystal {CRYSTAL_BOT:.2f}..{CRYSTAL_TOP:.2f}; case {CASE_BOT}..{Z_RIM:.2f}, bezel to {BEZ_TOP:.2f} "
          f"-> {BEZ_TOP - CASE_BOT:.2f} thick at the centre (MK II 11.6, V3 13.27, V4 11.37); lugs flat on the bed")
    print(f"  thread: P{TH_P} x {TH_STARTS} starts, depth {TH_D}, female r {BORE_R:.2f}..{TH_MAJOR:.2f}, seat cone r - z = "
          f"{CONE_K:.2f}; bezel clearances " + ", ".join(
              f"{c} (overlap {TH_D - c:.2f}, full depth on {100 * th_full(c):.0f} % of the ring)" for c in BEZEL_LADDER))
    print(f"  walls: thread {CASE_R - TH_MAJOR:.2f}, bowl {wall:.2f}, bezel neck "
          f"{(CONE_K - (REC_R - CRYSTAL_BOT)) / sqrt(2):.2f}, beside the crystal {BEZ_R - REC_R:.2f}, crown cap "
          f"{(CAP_D - POCKET_D) / 2:.2f}; crown axis z {Z_CROWN:.2f}, stem tip r {SW_TIP_R:.2f} (est.); leaves {LEAF_ANGLES}")


def tilt_in_check(M):
    """The switch stem reaches past the bore (tip r 21.2 against 19.15), so the PCB cannot drop straight in: it
    goes in tilted, stem first into the wall hole. Search for a collision-free way out, starting from the seated
    pose: tilt about the 12-6 axis (9 o'clock side up) and slide in x / z, in steps, best-first on how far the stem
    tip has come back. Done when the tip is inside the bore and the board lifts straight out. The battery holder
    and the other parts under the PCB are not modelled."""
    cut = case_cutters()
    wall = revolve_rz([(0, CASE_BOT), (CASE_R + 1, CASE_BOT), (CASE_R + 1, Z_RIM), (R_STEP, Z_RIM),
                       (BORE_R, BORE_R - CONE_K), (BORE_R, FLOOR_CH), (BORE_R - FLOOR_CH, 0), (0, 0)])
    wall = wall - cut["hole"] - cut["recess"] - cut["relief"] - cut["key"]
    leaves = Manifold.cylinder(10, SLEEVE_IN - 0.25, SLEEVE_IN - 0.25, 64).translate([0, 0, SEAT_Z + 0.001])
    obst = to_manifold(wall) + (M["carrier"] - leaves)           # the leaf springs give way
    mover = M["pcb"] + M["switch"]
    px, pz = BORE_R + 0.9, Z_CROWN                               # pivot: on the stem axis, mid-wall
    step_a, step = 1.0, 0.15

    def pose(i, j, k):
        return mover.translate([-px, 0, -pz]).rotate([0, i * step_a, 0]).translate([px + j * step, 0, pz + k * step])

    def tip_x(i, j):
        a = radians(i * step_a)
        return px + j * step + (SW_TIP_R - px) * cos(a) + SW_STEM_D / 2 * abs(sin(a))

    def lifts_out(m):
        up = Manifold.batch_boolean([m.translate([0, 0, 0.5 * n]) for n in range(1, 31)], OpType.Add)
        return overlap(up, obst) < 0.01

    seated = overlap(pose(0, 0, 0), obst)
    assert seated < 0.01, f"seated PCB overlaps the case / carrier by {seated:.3f} mm3"
    import heapq
    seen, heap, tested = {(0, 0, 0)}, [(tip_x(0, 0), 0, 0, 0)], 0
    while heap and tested < 6000:
        _, i, j, k = heapq.heappop(heap)
        if tip_x(i, j) < BORE_R - 0.15 and lifts_out(pose(i, j, k)):
            print(f"  PCB tilt-in: free at a tilt of {i * step_a:.0f} deg (PCB moved {j * step:+.2f} in x, "
                  f"{k * step:+.2f} in z), {tested} poses tested; hole D{HOLE_D}, stem D{SW_STEM_D} to r {SW_TIP_R}")
            return
        for di, dj, dk in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
            s = (i + di, j + dj, k + dk)
            if s in seen or not (0 <= s[0] <= 50 and -40 <= s[1] <= 4 and -6 <= s[2] <= 40):
                continue
            seen.add(s)
            tested += 1
            if overlap(pose(*s), obst) < 0.01:
                heapq.heappush(heap, (tip_x(s[0], s[1]) - 0.02 * s[0], *s))
    raise AssertionError(f"no collision-free way to tilt the PCB in ({tested} poses tested)")


def unscrew_overlap(bezel, case):
    """Bezel unscrewed by phi (CCW from above) rises phi / 360 * LEAD: the worst overlap with the case on the way."""
    top = case ^ Manifold.cylinder(20, 30, 30, 32).translate([0, 0, PCB_BOT])
    return max(overlap(bezel.rotate([0, 0, phi]).translate([0, 0, TH_LEAD * phi / 360]), top)
               for phi in np.arange(0, 541, 15))


def thread_tolerance_check(M):
    """Joint made tighter / looser than drawn (radial sum of both parts: JOINT_ERR): one bezel of the ladder
    must still turn freely (0.12 left) and hold: 0.28 of tooth overlap, 20 mm2 of it seen from above (V3's thread, which
    held in PLA: about 31; 500 N on 20 mm2 is 25 MPa), and pulled straight up its teeth do hit the case's."""
    fits = lambda err: [c for c in BEZEL_LADDER if c + err >= 0.119 and TH_D - (c + err) >= 0.279]
    for err in np.linspace(*JOINT_ERR, 71):
        assert fits(err), f"no bezel of the ladder fits a joint off by {err:+.2f}"
    for err in np.linspace(*JOINT_ERR, 8 if PROCESS == "slm" else 3):
        c = min(fits(err))
        b = bezel_part(c + err)[1]
        turn = unscrew_overlap(b, M["case"])
        hold = max(overlap(b.translate([0, 0, dz]), M["case"]) for dz in np.arange(0.3, TH_P, 0.15))
        area = (TH_D - c - err) * 2 * np.pi * (BORE_R + TH_D / 2) * th_full(c + err)
        print(f"    joint off by {err:+.2f}: bezel {c} gives clearance {c + err:.2f}, overlap {TH_D - c - err:.2f} "
              f"({area:.0f} mm2 of thread); turning hits {turn:.3f}, pulling hits {hold:.1f} mm3")
        assert turn < 0.05 and hold > 0.5 and area >= 20


def assembly_checks(M):
    """M: dict of manifolds in assembled pose. Prints overlaps; asserts the ones that must be zero."""
    names = ["case", "bezel", "ring", "carrier", "crystal", "pcb", "switch", "crown", "sleeve"]
    expected = [{"carrier", "pcb"}]                       # leaf preload
    bad = []
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            v = overlap(M[a], M[b])
            if v > 0.02:
                tag = "expected" if {a, b} in expected else "CLASH"
                print(f"    {a:8s} x {b:8s} {v:7.3f} mm3  {tag}")
                if tag == "CLASH":
                    bad.append((a, b))
    assert not bad, f"clashes: {bad}"
    # the bezel must rest on the seat cone: lowered 0.05 it has to bite into the case
    seat = overlap(M["bezel"].translate([0, 0, -0.05]), M["case"])
    print(f"  bezel seat: lowered 0.05 it overlaps the case by {seat:.2f} mm3 (resting on the 45 deg cone)")
    assert seat > 1.0
    worst = unscrew_overlap(M["bezel"], M["case"])
    print(f"  bezel unscrewing 1.5 turns: worst overlap with the case {worst:.3f} mm3")
    assert worst < 0.05
    wrong = overlap(M["bezel"].rotate([0, 0, -45]).translate([0, 0, TH_LEAD * 45 / 360]), M["case"])
    print(f"  (wrong-hand check: turning the other way while rising hits {wrong:.2f} mm3)")
    assert wrong > 1.0
    thread_tolerance_check(M)
    tilt_in_check(M)
    # crown at full press: cap stops in the recess, sleeve clear of the switch
    crown_in = M["crown_in"] + M["sleeve_in"]
    v = overlap(crown_in, M["case"]), overlap(crown_in, M["switch"])
    print(f"  crown pressed {SW_TRAVEL}: vs case {v[0]:.3f}, vs switch {v[1]:.3f} mm3")
    assert max(v) < 0.05
    stop = overlap(M["crown_in"].translate([-0.05, 0, 0]), M["case"])
    assert stop > 0.2, "the crown has no stop face in the recess"
    # interface coupon: three bodies that tile the block under the bar
    bar, block, sheet = interface_coupon()
    v = overlap(bar, block), overlap(bar, sheet), overlap(block, sheet)
    whole = (bar + block + sheet).volume() - bar.volume() - block.volume() - sheet.volume()
    print(f"  interface coupon: bar {bar.volume() / 1000:.2f}, block {block.volume() / 1000:.2f}, PETG sheet "
          f"{sheet.volume():.1f} mm3 ({IF_T} thick); overlaps {max(v):.3f}, union - sum {whole:.3f} mm3")
    assert max(v) < 0.01 and abs(whole) < 0.01


def thin_scan(man, name, layer=0.08, w=0.2):
    """Material a 0.4 nozzle can't fill: per layer, cs minus its opening by w. Reports mm3."""
    lo, hi = man.bounding_box()[2], man.bounding_box()[5]
    vol = 0.0
    for z in np.arange(lo + layer / 2, hi, layer):
        cs = man.slice(z)
        thin = cs - cs.offset(-w, JoinType.Round, circular_segments=24).offset(w, JoinType.Round, circular_segments=24)
        vol += thin.area() * layer
    print(f"    thin-feature scan {name:16s} {vol:6.2f} mm3 narrower than {2 * w:.1f} mm")
    return vol


def overhang_scan(man, name, layer=0.08, tol=0.03):
    """Material printed over air: per layer, the part of the slice further than one layer height (45 deg) plus tol
    outside the slice below. Reports mm3 and the worst layer. Short bridges (hole roofs) count too."""
    lo, hi = man.bounding_box()[2], man.bounding_box()[5]
    prev, vol, worst = None, 0.0, (0.0, 0.0)
    for z in np.arange(lo + layer / 2, hi, layer):
        cs = man.slice(z)
        if prev is not None:
            a = (cs - prev.offset(layer + tol, JoinType.Round, circular_segments=24)).area()
            vol += a * layer
            worst = max(worst, (a, z))
        prev = cs
    print(f"    overhang scan     {name:16s} {vol:6.2f} mm3 past 45 deg, worst layer {worst[0]:.1f} mm2 at z {worst[1]:.2f}")
    return vol


def thin_pieces(cs, t):
    """Pieces of a section that a disc of diameter t cannot reach: (x0, x1, y0, y1, area). What a plain 90 deg corner
    loses is left out."""
    r = t / 2 - 0.01
    lost = cs - cs.offset(-r, JoinType.Round, circular_segments=48).offset(r, JoinType.Round, circular_segments=48)
    corner = 1.1 * (1 - np.pi / 4) * r * r
    return [(b[0], b[2], b[1], b[3], c.area()) for c in lost.decompose() for b in [c.bounds()] if c.area() > corner]


def metal_wall_check(M):
    """Walls against JLC3DP's SLM limits (1.5; local spots 1.0). The round parts are cut radially, the lugs squarely
    (x = const; a radial cut only grazes them). A piece thinner than 1.5 has to lie in one of the known local spots."""
    radial = lambda m, a: m.rotate([0, 0, -a]).rotate([-90, 0, 0]).slice(0.0)
    known = {   # (r0, r1, z0, z1): where under 1.5 is accepted
        "thread and rim edge": (BORE_R - 0.6, CASE_R + 0.1, LIP_BOT - 0.3, Z_RIM + 0.1),   # 1.35 behind the thread is
                                                                                          # asserted in static_checks
        "crown hole and recess": (BORE_R - 0.6, CASE_R + 0.1, CASE_BOT - 0.1, LIP_BOT + 0.9),
        "switch pocket floor": (SW_BACK - 1.5, BORE_R, CASE_BOT - 0.1, 0.1),
        "bezel thread": (LIP_IN + 0.8, TH_MAJOR, LIP_BOT - 0.1, TH_MAJOR - CONE_K),
        "bezel neck and top edge": (SEAT_R - 0.1, BEZ_R + 0.1, LIP_TOP - 1.0, BEZ_TOP + 0.1)}
    for name, m, angles in (("case", M["case"], range(0, 360, 4)), ("bezel", M["bezel"], range(0, 360, 30))):
        found, bad = {}, []
        for a in angles:
            cs = radial(m, a)
            for t in (1.0, 1.5):
                for q in thin_pieces(cs, t):
                    if q[0] < 0.5 or q[1] > CASE_R + 0.15:                # the section's other half; lugs
                        continue
                    zone = next((k for k, z in known.items()
                                 if q[0] >= z[0] and q[1] <= z[1] and q[2] >= z[2] and q[3] <= z[3]), None)
                    if zone is None or (t == 1.0 and zone == "switch pocket floor"):
                        bad.append((a, t) + tuple(round(float(v), 2) for v in q))
                    else:
                        found.setdefault(zone, {1.0: 0.0, 1.5: 0.0})
                        found[zone][t] = max(found[zone][t], q[4])
        print(f"    metal walls, {name}: only local spots under 1.5 mm (section area under 1.5 / under 1.0, mm2): " +
              "; ".join(f"{k} {v[1.5]:.2f} / {v[1.0]:.2f}" for k, v in found.items()))
        assert not bad, f"{name}: thin wall outside the known local spots {bad[:8]}"
    for x in np.arange(LUG_IN_X + 0.4, LUG_TIP_X, 0.6):
        cs = M["case"].translate([-float(x), 0, 0]).rotate([0, 90, 0]).slice(0.0)          # (z, y)
        lug = [q for q in thin_pieces(cs, 1.0) if abs(q[2]) > CASE_R + 0.5 or abs(q[3]) > CASE_R + 0.5]
        assert not lug, f"lug thinner than 1.0 at x {x:.1f}: {lug}"
    print(f"    metal walls, lugs: nothing under 1.0 mm (around the spring-bar holes: "
          f"{BAR_Z - BAR_HOLE_D / 2 - CASE_BOT:.2f} below, {LUG_TIP_Y - BAR_Y - BAR_HOLE_D / 2:.2f} at the tip)")


# ---------- export / plates ----------
def export(man, part, out):
    """STL from the manifold (print orientation), STEP from the B-rep (bezel without the thread; no case STEP)."""
    lo = man.bounding_box()[2]
    assert abs(lo) < 1e-3, f"{out.name} min Z {lo}"
    write_stl(man, out.with_suffix(".stl"))
    if part is not None:
        export_step(part, str(CAD / out.with_suffix(".step").name))


def _bambu():
    """The shared Bambu project writer (watches/_shared), with its slow profile scan cached; None if missing."""
    sys.path[:0] = [str(HERE.parents[3] / "_shared")]
    try:
        import functools
        import bambu3mf
        if not hasattr(bambu3mf._filament_keys, "cache_info"):    # it reads ~1900 profile JSONs per call
            bambu3mf._filament_keys = functools.lru_cache(None)(bambu3mf._filament_keys)
        return bambu3mf
    except ImportError:
        print("  bambu3mf not found: plate skipped")
        return None


def _patch_settings(path, edit):
    """Rewrite Metadata/project_settings.config of a project 3MF through edit(dict)."""
    z = zipfile.ZipFile(path)
    items = {i.filename: z.read(i.filename) for i in z.infolist()}
    z.close()
    ps = json.loads(items["Metadata/project_settings.config"])
    ps["layer_height"] = LAYER_H
    ps["wall_loops"] = WALLS
    ps["wall_generator"] = "arachne"                 # variable-width walls: thin lips and leaves
    edit(ps)
    items["Metadata/project_settings.config"] = json.dumps(ps, indent=4).encode()
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zo:
        for k, v in items.items():
            zo.writestr(k, v)


def write_plate(path, name, parts, colour, width=190.0, gap=6.0):
    """Shelf-pack print-oriented manifolds [(name, Manifold)] into rows <= width, write a Bambu project 3MF
    (one filament, template is PLA: the technician applies the ordered material's profile), then set the
    layer height and wall count."""
    bambu3mf = _bambu()
    if bambu3mf is None:
        return
    ms = list(parts)
    ms.sort(key=lambda t: -(t[1].bounding_box()[4] - t[1].bounding_box()[1]))
    placed, x, y, row_h = [], 0.0, 0.0, 0.0
    for n, m in ms:
        lo, hi = np.array(m.bounding_box()[:3]), np.array(m.bounding_box()[3:])
        w, h = hi[0] - lo[0], hi[1] - lo[1]
        if x > 0 and x + w > width:
            x, y, row_h = 0.0, y + row_h + gap, 0.0
        placed.append((n, m.translate([x - lo[0], y - lo[1], -lo[2]]), 1))
        x += w + gap
        row_h = max(row_h, h)
    bambu3mf.write(path, name, placed, [colour])
    _patch_settings(path, lambda ps: None)
    print(f"  plate {path.name}: {len(parts)} parts, layer {LAYER_H}, {WALLS} walls, arachne")


PETG_PROFILE = "Generic PETG @BBL A1"                 # slot 2 of the coupon project (the template printer is an A1)


def _filament_profile(name):
    """A Bambu system filament profile with its inherited values resolved ({} if it is not installed)."""
    f = Path("C:/Program Files/Bambu Studio/resources/profiles/BBL/filament") / f"{name}.json"
    if not f.exists():
        return {}
    d = json.loads(f.read_text(encoding="utf-8"))
    out = _filament_profile(d["inherits"]) if d.get("inherits") else {}
    out.update(d)
    return out


def write_coupon_project():
    """interface_coupon as a two-filament Bambu project: bar and block on slot 1 (PLA), the sheet on slot 2, whose
    per-filament settings are taken from the PETG system profile."""
    bambu3mf = _bambu()
    if bambu3mf is None:
        return
    bar, block, sheet = interface_coupon()
    bambu3mf.write(COUPON_3MF, "interface_coupon", [("bar_PLA", bar, 1), ("block_PLA", block, 1),
                                                    ("sheet_PETG", sheet, 2)], ["#1A1A1C", "#F2F2F2"])
    petg = _filament_profile(PETG_PROFILE)

    def edit(ps):
        n = 0
        for k, v in petg.items():
            if isinstance(v, list) and v and isinstance(ps.get(k), list) and len(ps[k]) == 2:
                ps[k][1] = v[0]
                n += 1
        if petg:
            ps["filament_settings_id"][1] = PETG_PROFILE
        print(f"  coupon {COUPON_3MF.name}: slot 1 PLA (bar, block), slot 2 "
              f"{PETG_PROFILE + f' ({n} settings)' if petg else 'PLA COPY: set it to PETG by hand'} (sheet)")

    _patch_settings(COUPON_3MF, edit)


def make_plates():
    """One Bambu project per lab order, built from the exported (print-oriented) STLs, plus the coupon project."""
    for key, (colour, label, names) in PLATES.items():
        parts = [(n, load_stl(OUT[n].with_suffix(".stl"), np.zeros(3))) for n in names]
        write_plate(PRINT / f"watch_case_{key}_{VER}.3mf", f"watch_case_{key}", parts, colour)
        print(f"    {key}: {label}: {', '.join(names)}")
    write_coupon_project()


# ---------- technical renders ----------
COL = {"case": (0.20, 0.20, 0.23), "bezel": (0.62, 0.63, 0.67), "carrier": (0.95, 0.55, 0.15),
       "crystal": (0.55, 0.75, 0.95), "pcb": (0.10, 0.42, 0.22), "switch": (0.85, 0.15, 0.15),
       "crown": (0.45, 0.45, 0.50), "sleeve": (0.90, 0.75, 0.20), "ring": (0.90, 0.20, 0.55), "strap": (0.45, 0.28, 0.15), "mk2": (0.6, 0.1, 0.6)}


def renders(M, prints):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection

    def add_mesh(ax, man, c, dz=0.0, alpha=1.0):
        m = man.to_mesh()
        v = np.asarray(m.vert_properties)[:, :3] + [0, 0, dz]
        tri = v[np.asarray(m.tri_verts)]
        n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
        shade = 0.35 + 0.65 * np.clip(n @ np.array([0.3, -0.5, 0.8]), 0, 1)
        fc = np.clip(np.outer(shade, c), 0, 1)
        ax.add_collection3d(Poly3DCollection(tri, facecolors=np.c_[fc, np.full(len(fc), alpha)], edgecolors="none"))

    def section(ax, items, xf, swap=False, lw=1.0, ls="-"):
        for man, c in items:
            for p in xf(man).slice(0.0).to_polygons():
                p = np.vstack([p, p[:1]])
                xy = (p[:, 1], p[:, 0]) if swap else (p[:, 0], p[:, 1])
                if ls == "-":
                    ax.fill(*xy, color=c, alpha=0.35, lw=0)
                ax.plot(*xy, color=c, lw=lw, ls=ls)

    y0 = lambda m: m.translate([0, -SW_Y, 0]).rotate([-90, 0, 0])      # crown plane -> (x, z)
    at = lambda a: (lambda m: m.rotate([0, 0, -a]).rotate([-90, 0, 0]))  # radial plane at angle a -> (r, z)
    x0 = lambda m: m.translate([-11.7, 0, 0]).rotate([0, 90, 0])        # x = 11.7 plane (through a lug) -> (z, y)
    keys = ("case", "bezel", "ring", "carrier", "pcb", "switch", "crystal", "crown", "sleeve")
    stack = [(M[k], COL[k]) for k in keys]
    fig = plt.figure(figsize=(21, 13))
    ax = fig.add_subplot(2, 3, 1, projection="3d")
    off = {"case": 0, "bezel": 25, "ring": 19, "carrier": 6, "pcb": 13, "switch": 13, "crystal": 32, "crown": 0, "sleeve": 0}
    for k, (man, c) in zip(keys, stack):
        add_mesh(ax, man.translate([{"crown": 10, "sleeve": 5}.get(k, 0), 0, 0]), c, off[k])
    ax.set_xlim(-26, 26); ax.set_ylim(-26, 26); ax.set_zlim(-14, 40); ax.set_box_aspect((1, 1, 1))
    ax.view_init(22, -55); ax.set_axis_off(); ax.set_title("exploded (crown pushed on last)")
    ax = fig.add_subplot(2, 3, 2, projection="3d")
    for k in ("case", "bezel", "crown"):
        add_mesh(ax, M[k], COL[k])
    for s in M["straps"]:
        add_mesh(ax, s, COL["strap"], alpha=0.9)
    ax.set_xlim(-28, 28); ax.set_ylim(-36, 36); ax.set_zlim(-20, 20); ax.set_box_aspect((1, 1.3, 0.7))
    ax.view_init(28, -35); ax.set_axis_off(); ax.set_title("assembled, 20 mm leather straps")
    ax = fig.add_subplot(2, 3, 3)
    section(ax, stack, y0)
    ax.set_xlim(12, 25); ax.set_ylim(-2, 12); ax.set_aspect("equal"); ax.grid(alpha=0.3)
    ax.set_title("crown axis: PTS647 (red, estimated), PLA sleeve (yellow)")
    ax = fig.add_subplot(2, 3, 4)
    section(ax, stack, at(60))
    ax.set_xlim(15, 22.5); ax.set_ylim(4, 11.5); ax.set_aspect("equal"); ax.grid(alpha=0.3)
    ax.set_title("1 o'clock: thread, 45 deg seat, insulating ring (pink)")
    ax = fig.add_subplot(2, 3, 5)
    section(ax, stack + [(s, COL["strap"]) for s in M["straps"]], x0, swap=True)
    section(ax, [(M["mk2"], COL["mk2"])], x0, swap=True, lw=0.8, ls="--")
    ax.set_xlim(-30, 30); ax.set_ylim(-4, 13); ax.set_aspect("equal"); ax.grid(alpha=0.3)
    ax.set_title("section x=11.7 through the lugs (12 o'clock right), MK II dashed")
    ax = fig.add_subplot(2, 3, 6)
    for z, c in ((CASE_BOT + 0.04, "0.6"), (1.0, "0.35"), (5.0, "k")):
        for p in M["case"].slice(z).to_polygons():
            p = np.vstack([p, p[:1]])
            ax.plot(p[:, 0], p[:, 1], color=c, lw=0.8)
    for p in M["mk2"].slice(3.0).to_polygons():
        p = np.vstack([p, p[:1]])
        ax.plot(p[:, 0], p[:, 1], color=COL["mk2"], lw=0.8, ls="--")
    for s in M["straps"]:
        for p in s.slice(BAR_Z).to_polygons():
            p = np.vstack([p, p[:1]])
            ax.fill(p[:, 0], p[:, 1], color=COL["strap"], alpha=0.6)
    ax.set_xlim(-28, 30); ax.set_ylim(-40, 40); ax.set_aspect("equal"); ax.grid(alpha=0.3)
    ax.set_title("top: case on the bed (grey), z=1, z=5 (black), MK II (dashed), straps")
    plt.tight_layout()
    plt.savefig(RENDERS / f"render_{VER}.png", dpi=75)
    plt.close(fig)
    cols = 6
    rows = -(-len(prints) // cols)
    fig = plt.figure(figsize=(3.4 * cols, 6.4 * rows))
    for i, (n, m) in enumerate(prints):
        for j, elev in enumerate((30, -30)):
            ax = fig.add_subplot(2 * rows, cols, (2 * (i // cols) + j) * cols + i % cols + 1, projection="3d")
            add_mesh(ax, m, (0.75, 0.75, 0.78))
            lo, hi = np.array(m.bounding_box()[:3]), np.array(m.bounding_box()[3:])
            c, r = (lo + hi) / 2, max(hi - lo) / 2 + 0.5
            ax.set_xlim(c[0] - r, c[0] + r); ax.set_ylim(c[1] - r, c[1] + r); ax.set_zlim(c[2] - r, c[2] + r)
            ax.set_box_aspect((1, 1, 1), zoom=1.45); ax.view_init(elev, -60); ax.set_axis_off()
            ax.set_title(n + (" (as printed)" if j == 0 else " from below"), fontsize=10)
    plt.tight_layout()
    plt.savefig(RENDERS / f"render_parts_{VER}.png", dpi=70)
    plt.close(fig)


def build():
    """All parts in assembled pose: dict of manifolds + B-reps (the case is a mesh only)."""
    bez_b, bez_m = bezel_part()
    car, cap, sleeve, cry = carrier_part(), crown_cap(), crown_sleeve(), crystal_part()
    pcb, sw = pcb_context()
    M = {"case": case_part(), "bezel": bez_m, "carrier": to_manifold(car),
         "ring": to_manifold(Pos(0, 0, PCB_TOP) * ring_part()),
         "crystal": to_manifold(Pos(0, 0, CRYSTAL_BOT) * cry), "pcb": to_manifold(pcb), "switch": to_manifold(sw),
         "crown": to_manifold(crown_assembled(cap)), "crown_in": to_manifold(crown_assembled(cap, SW_TRAVEL)),
         "sleeve": to_manifold(crown_assembled(sleeve)), "sleeve_in": to_manifold(crown_assembled(sleeve, SW_TRAVEL)),
         "straps": [to_manifold(s) for s in strap_context()], "mk2": MK2_BODY}
    B = {"bezel": bez_b, "carrier": car, "crown": cap, "sleeve": sleeve, "crystal": cry}
    return M, B


def print_parts(M, B):
    """Print-oriented (name, manifold, B-rep for STEP or None) of the process: the PLA set, or the metal set."""
    case_p = M["case"].translate([0, 0, -CASE_BOT])
    cap_b = Pos(0, 0, CAP_L) * (Rot(180, 0, 0) * B["crown"])
    cap = ("crown_cap", to_manifold(cap_b), cap_b)
    if PROCESS == "slm":
        bezels = [(n, bezel_part(c, k + 1)[1].translate([0, 0, -LIP_BOT]), None)
                  for k, (n, c) in enumerate(zip(BEZELS, BEZEL_LADDER))]
        return [("case", case_p, None)] + bezels + [cap]
    z_c = PCB_TOP - 0.6
    coupon = (M["case"] ^ Manifold.cylinder(Z_RIM - z_c + 0.01, CASE_R + 0.02, CASE_R + 0.02, SEG)
              .translate([0, 0, z_c])).translate([0, 0, -z_c])
    sheet = sleeve_sheet()
    rings = [(n, to_manifold(r), r) for n, r in zip(RINGS, map(ring_part, RING_LADDER))]
    return [("case", case_p, None),
            ("bezel", M["bezel"].translate([0, 0, -LIP_BOT]), Pos(0, 0, -LIP_BOT) * B["bezel"]),   # right way up
            ("carrier", M["carrier"], B["carrier"]), cap, ("crown_sleeves", to_manifold(sheet), sheet)] + rings + [
            ("thread_coupon", coupon, None), ("crystal_dummy", to_manifold(B["crystal"]), B["crystal"])]


if __name__ == "__main__":
    for d in (OUTDIR, CAD, RENDERS):
        d.mkdir(parents=True, exist_ok=True)
    if "--plates" in sys.argv:                            # re-plate from the exported STLs only
        make_plates()
        sys.exit()
    print(f"process {PROCESS}")
    static_checks()
    print("building parts ...")
    M, B = build()
    print("checks:")
    for k in ("case", "bezel", "ring", "carrier", "crown", "sleeve", "crystal"):
        report(k, M[k], B.get(k))
    assembly_checks(M)
    prints = print_parts(M, B)
    if PROCESS == "slm":
        metal_wall_check(M)
        for n, m, _ in prints:
            export(m, None, OUT[n])
            lo, hi = np.array(m.bounding_box()[:3]), np.array(m.bounding_box()[3:])
            mb = OUT[n].with_suffix(".stl").stat().st_size / 1e6
            print(f"    {OUT[n].name:21s} {hi[0] - lo[0]:5.2f} x {hi[1] - lo[1]:5.2f} x {hi[2] - lo[2]:5.2f} mm, "
                  f"{m.volume() * 2.70e-3:5.2f} g in 6061, STL {mb:.1f} MB")
            assert m.status().name == "NoError" and len(m.decompose()) == 1 and mb < 100
        print("exported to print/jlc:", ", ".join(n for n, _, _ in prints))
        sys.exit()
    for n, m, p in prints:
        if n != "crystal_dummy":
            thin_scan(m, n)
            overhang_scan(m, n)
        export(m, p, OUT[n])
    bar, block, sheet = interface_coupon()
    overhang_scan(bar + block + sheet, "interface_coupon")
    print("exported", ", ".join(n for n, _, _ in prints), "(bezel STEP without the thread; the case has no STEP)")
    if "--no-plates" not in sys.argv:
        make_plates()
    renders(M, [(n, m) for n, m, _ in prints])
    print(f"wrote render_{VER}.png, render_parts_{VER}.png")
