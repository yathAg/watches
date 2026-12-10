"""Binary wrist watch case MK III, V3: a parametric redesign of Sverd Industries' MK II case.
V3 (2026-12-10, after the V2 prints): break-away supports that release (ribs never touch; 64 tapered tips), a hedge
case B with weaker supports, a smooth bezel cone (tick slots strung), and a 7-crown socket ladder (V2's D3.8 socket
was very loose: the stem is thinner than D3.5). V2 is in archive/V2/.
One top-loading body with a screw-on bezel (V1's back-loading variant A and twist-lock variant B are in
archive/V1/). Everything drops in from the top: carrier, then the PCB with its side switch; the bezel, with the
crystal glued in, screws down onto the case and clamps the stack; the crown is pushed onto the switch last.

  CASE     Body with MK II-style curved lugs: the lug tops fall away in a convex arc, the lug undersides curve
           down 1.6 mm toward the wrist, and the lugs blend into the round body with R3 fillets in plan.
           Female thread in the top of the bore. The flat back sits on BUILT-IN BREAK-AWAY SUPPORTS (the lug
           tips are the lowest points), part of the same STL: ribs 0.24 below the part, contact only through
           tapered tips; peel them off and sand the back. case_b: the same case on weaker supports (hedge).
  BEZEL    Screws on (right-hand, P1.0, 45 deg flanks) and seats hard on the case top, flush with the flank
           (same OD, 0.2 mm chamfers on both edges of the joint). 45 deg bevel on the top edge, smooth flank.
           The crystal is glued into its top recess. Inside, one 45 deg cone runs from the crystal seat down to
           the lip that clamps the PCB rim (smooth: V2's tick slots strung).
  CARRIER  Printed PCB carrier / insulating liner: MK II ledge footprint (proven component keep-out), 4 leaf
           springs that push the PCB up against the bezel lip, anti-rotation key at 9 o'clock, a window for the
           crown sleeve and the switch stem. PLA (V1 needed PETG for the crown return tongue,
           which V2 dropped; the leaves only bend ~0.7 % once, at assembly).
  CROWN    Fluted cap with a sleeve that passes through the wall and press-fits onto the switch stem. Exported
           as a ladder of socket sizes (SOCKET_LADDER), marked by 1-7 notches in the sleeve end.
           Push it on until it stops on the boss (the switch bottoms, then the socket slides on), let go: the
           switch spring sets the gap, so the press always ends exactly at the switch's own travel.
  CRYSTAL  Dummy disc for fit tests. The real part is a 38 x 1.5 flat mineral crystal.
  COUPONS  Thread coupon (the top 2.8 mm of the case) and support-release coupon: STL only, not on the plate.

Sources
  MK II STLs   watches/wrist_watch/instructibles_archive/Watch_Body_-_MK_II.stl (measured 2026-11-11 and 2026-12-08):
               case D42.0, lug gap 20.0, lug-to-lug 51.0, spring-bar holes D1.0 at y +-24.07, PCB ledge r 15.5-17.7
               (footprint reused), lug top a convex arc (2.5 below the case top at the root, near the bar at the
               tip), lug underside curving down 2.4 from the case edge to the tip.
  Watch PCB    gerbers (FLVZX1QJUSNBBNV.zip): D35.2 x 1.57; side-switch THT holes D1.016 at (14.30, +1.143 / -1.397);
               top-side pads reach r 16.65. CR2032 holder underneath.
  Side switch  Same Sky TS11-674-55-BK-160-RA-D (DigiKey 2223-TS11-674-55-BK-160-RA-D-ND), ts11.pdf: body
               7.4 W x 6.0 H x 3.5 D (back face to cover), back face 1.15 behind the switching pins, stem D3.5 on an
               axis 4.0 from the PCB face, actuator height 5.5 from the back face (code 55), travel 0.25 (0.15-0.35),
               160 gf. Mounted on the PCB BACK; clip pegs 3 / 4, bend pins 1 / 2 from 4.5 to 2.54 pitch.
  Original     Hackaday.io 159919: D38 x 1.5 flat mineral crystal, CR2032, 20 mm spring bars.
  User         2026-12-08: screw-on top, flush ring, bevelled top edge, smooth flank, MK II lugs with built-in
               supports, TS11 switch, press-fit crown. Strap end 3.5-4 mm (one value tried at each end).

Frame: origin on the case axis. +x = 3 o'clock (crown), +y = 12 o'clock, z up (crystal side).
z = 0 is the inner floor. Modelled assembled.

Print (exported files are already oriented, min Z = 0). 0.08 mm layers (finest), 3 walls, Arachne. No slicer
supports: the case carries its own.
  case_V3, case_b_V3  back down, on built-in supports (gap 0.24 / 0.32 under the back, the lugs and the boss).
  bezel_V3            top face down (the bevel is on the bed). Thread on the outside of the skirt, 45 deg flanks.
  carrier_V3          bottom down. PLA. Same part as V2 (not on the plate).
  crown_s*_V3         end face down, sleeve up (the socket opens upward).
  *_coupon_V3         back down.
Hardware: TS11-674-55-BK-160-RA-D switch, 2x 20 mm spring bars, a 38 x 1.5 crystal, CA glue.

    python watch_case.py             -> print/*_V3.stl, cad/*_V3.step, renders/render_V3.png, render_parts_V3.png,
                                        and one Bambu plate per lab order (PLATES) in print/
    python watch_case.py --plates    -> only re-plate from the exported STLs
    python watch_case.py --no-plates -> everything except the plates
    python render.py                 -> renders/assembly_V3.png (steps) and assembly_full_V3.png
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
VER = "V3"

# --- process (sets fits) ---
PROCESS = "fdm"                                    # "fdm" | "sla" | "cnc" | "slm"
PROFILES = {   # per-side clearances (mm); supports = built-in break-away supports under the back (FDM only)
    "fdm": dict(slide=0.2, thread=0.25, supports=True),
    "sla": dict(slide=0.1, thread=0.15, supports=False),
    "cnc": dict(slide=0.05, thread=0.08, supports=False),
    "slm": dict(slide=0.3, thread=0.25, supports=False)}
PRO = PROFILES[PROCESS]
SLIDE = PRO["slide"]

# --- watch PCB ---
PCB_R, PCB_T = 17.6, 1.57
PCB_BOT = 6.5                                      # TS11 body hangs 6.0 below it (+0.5 above the floor)
PCB_TOP = PCB_BOT + PCB_T                          # 8.07
TOP_PADS_R = 16.65                                 # top-side pads reach this radius (gerber)

# --- side switch: Same Sky TS11-674-55-BK-160-RA-D (datasheet), on the PCB back ---
SW_PIN_X, SW_Y = 14.30, -0.127                     # switching pins (gerber), midway between the two holes
SW_BACK = SW_PIN_X - 1.15                          # body back face
SW_DEPTH, SW_W, SW_H = 3.5, 7.4, 6.0               # back -> cover front, width, height below the PCB
SW_FRONT = SW_BACK + SW_DEPTH                      # 16.65
SW_STEM_D, SW_STEM_Z = 3.3, 4.0                    # stem D ESTIMATED (V2 assumed 3.5; the user found it thinner:
                                                   # a D3.8 socket was very loose), axis below the PCB back face
SW_STEM_D_MEASURED = None                          # caliper value, if measured: the socket becomes it - 0.05
SW_ACT_H = 5.5                                     # code 55: body back -> stem tip
SW_TIP_R = SW_BACK + SW_ACT_H                      # 18.65: inside the bore, so the PCB drops straight in
SW_TRAVEL = 0.25                                   # 0.15-0.35
Z_CROWN = PCB_BOT - SW_STEM_Z                      # 2.5: switch / crown axis

# --- crystal + stack above the PCB ---
CRYSTAL_D, CRYSTAL_T = 38.0, 1.5
GAP_ABOVE_PCB = 2.5                                # MK II (proven)
CRYSTAL_BOT = PCB_TOP + GAP_ABOVE_PCB              # 10.57
CRYSTAL_TOP = CRYSTAL_BOT + CRYSTAL_T              # 12.07

# --- case ---
CASE_R = 21.0                                      # MK II
BORE_R = 19.15                                     # carrier (18.95) + PCB + switch stem (18.65) drop through it
CASE_BOT = -1.2                                    # floor 1.2 (MK II)
CASE_TOP = 10.3                                    # bezel seat (flush joint line)
CH = 0.6                                           # outer back chamfer
JOINT_CH = 0.2                                     # chamfer on both edges of the case / bezel joint
LEAD_IN = 0.3                                      # 45 deg lead-in into the female thread

# --- thread (right-hand, 45 deg flanks: prints support-free both ways up) ---
TH_P, TH_D = 1.0, 0.45                             # pitch, tooth depth
TH_CLR = PRO["thread"]                             # radial clearance (= axial clearance on 45 deg flanks)
TH_R0 = BORE_R - TH_CLR                            # 18.90: male root (bezel skirt); female minor = BORE_R
TH_Z0 = PCB_TOP + 0.2                              # male thread starts here (8.27)
TH_SEG = 360

# --- bezel ---
BEZ_TOP = CRYSTAL_TOP                              # crystal flush with the top face
BEVEL = 1.0                                        # 45 deg bevel on the top outer edge (on the bed: printable)
REC_R = CRYSTAL_D / 2 + 0.1                        # glued crystal recess
SEAT_R = REC_R - 0.8                               # crystal seat ring 0.7 wide
LIP_IN = 16.9                                      # lip on the PCB rim, clear of the pads (16.65)
LIP_TOP = CRYSTAL_BOT - (SEAT_R - LIP_IN)          # 45 deg cone from the seat down to the lip: smooth (V2's 12 tick
                                                   # slots split every layer into 12 pieces and strung)
BEZ_FLUTES = 0                                     # smooth flank (user); e.g. 72 adds grip flutes

# --- lugs + flush strap shoulder ---
LUG_IN_X = 10.0                                    # 20 mm strap
LUG_TIP_Y, LUG_TIP_X = 25.5, 13.4                  # lug-to-lug 51 (MK II)
LUG_ROOT = (15.6, 14.0)                            # lug outer face runs into the case here
LUG_FILLET = 3.0                                   # plan-view blend into the round body
BAR_Y, BAR_Z = 24.07, 0.0                          # MK II bar position
BAR_HOLE_D = 1.1                                   # drill 1.0 after printing (through-drilled lugs)
LUG_DROP = 1.6                                     # lug tips below the back (MK II: 2.4)
LUG_CURVE_Y0 = 17.0                                # underside starts curving down here (smoothstep, tangent at both ends)
LUG_FOOT = 1.5                                     # flat foot at the tip: a real footprint on the bed (a knife-edge tip
                                                   # slices to sub-line slivers and the lug starts in mid-air)
LUG_TIP_TOP = BAR_Z + BAR_HOLE_D / 2 + 1.25        # 1.8
LUG_ROOT_Y, LUG_ROOT_TOP = 16.5, 7.4               # top arc starts here
TIP_ROUND = 0.8
STRAP_T = {12: 4.0, 6: 3.5}                        # leather end thickness tried at each end (user: 3.5-4)
STRAP_GAP = 0.3
SHOULDER_Y = {k: round(BAR_Y - t / 2 - STRAP_GAP, 2) for k, t in STRAP_T.items()}   # 21.77 / 22.02

# --- built-in supports (FDM) ---
# V2 failed: ~360 solid 0.8 x 0.8 posts (every 2.4 mm on every rib, ~230 mm2, 11 % of the back) welded the grid on.
# V3: the ribs never touch; sparse tapered tips (~1 % contact) snap at the tip; 3-layer gap at 0.08 mm layers.
SUP_GAP = 0.24                                     # air gap under the part: 3 layers at 0.08
SUP_RIB, SUP_PITCH = 0.8, 2.4                      # ribs along x (the back bridges <= 1.6 between them)
SUP_RIB_TOP, SUP_RIB_TOP_H = 0.4, 0.24             # rib top narrowed to one line for its last 0.24 (welds less)
SUP_CROSS = 6.0                                    # cross ribs along y every 6 mm
SUP_INSET = 0.4                                    # ribs stay this far inside the outline
SUP_TIP_D, SUP_TIP_BASE = 0.7, 0.8                 # contact tip: cone from the rib width to D0.7 at the part (Bambu
                                                   # G-code: a D0.5 / 0.6 top is dropped in its last layers, no contact)
SUP_B = (0.32, 0.6)                                # hedge case B (gap, tip): near-zero contact, releases if A sticks
SUP_TIP_PITCH = 4.8                                # along every other rib, staggered
SUP_COUPONS = ((0.24, 0.6), (0.24, 0.7), (0.32, 0.6))   # (gap, tip) release coupons: as the case / stronger /
                                                        # weaker; 1 / 2 / 3 edge notches

# --- crown (printed cap + sleeve, press fit on the TS11 stem) ---
HOLE_D = 5.7                                       # wall hole (teardrop, point up)
SLEEVE_D = 5.2                                     # 0.25 per side in the hole
SOCKET_LADDER = ((SW_STEM_D_MEASURED - 0.05,) if SW_STEM_D_MEASURED else
                 (2.4, 2.6, 2.8, 3.0, 3.2, 3.35, 3.5))   # V2's D3.8 printed true at 0.08 mm layers: very loose.
                                                   # One crown per size (1-7 notches on the sleeve end): use the snug one
SOCKET_D = SOCKET_LADDER[-1]                       # drawn in the assembly / checks
BOSS_D, BOSS_PROUD = 7.2, 0.4
BOSS_END_R = CASE_R + BOSS_PROUD                   # 21.4: the cap stops here at full press
CAP_R0 = BOSS_END_R + SW_TRAVEL                    # cap inner face at rest (switch spring sets it)
SLEEVE_END_R = 17.15                               # sleeve inner end at rest (clear of the switch at press)
SOCKET_END_R = 20.3                                # socket bottom: beyond the stem even if code 55 runs from the pins
CAP_D, CAP_L = 7.6, 2.6
CAP_FLUTES, FLUTE_D, FLUTE_CUT = 14, 1.0, 0.35
FLOOR_RELIEF = 0.4                                 # floor groove under the sleeve

# --- carrier (PCB holder / liner / springs) ---
SLEEVE_IN = PCB_R + 0.2                            # 17.8: centres the PCB
SLEEVE_OUT = BORE_R - SLIDE                        # 18.95
SLEEVE_TOP = PCB_BOT + 1.1                         # 7.6: below the bezel lip
SEAT_Z = PCB_BOT - 0.35                            # rigid seat; leaves hold the PCB 0.35 above it
LEAF_FREE = 0.7                                    # leaf tip above the seat, free
LEAF_TIP_Z = SEAT_Z + LEAF_FREE
LEAF_T, LEAF_W, LEAF_R = 0.6, 1.2, 16.55
LEAF_ROOT_Z = LEAF_TIP_Z - 4.15                    # same leaf as V1
LEAF_ANGLES_TRY = (50.0, 135.0, 180.0, 225.0)
LEDGE_R0 = 15.4
LEDGE_OPEN = 0.25                                  # drop ledge slivers < 0.5 mm (do not print)
KEY_ANG, KEY_W = 180.0, 2.0                        # anti-rotation key at 9 o'clock
GROOVE_R = BORE_R + 0.75                           # key slot root
KEY_R_OUT = GROOVE_R - 0.25
WINDOW_HW_MM = SLEEVE_D / 2 + 0.5                  # carrier window half-width at 3 o'clock (crown sleeve, stem)
SW_CLR = 0.4                                       # carrier ledge clearance around the switch body

CROWNS = [f"crown_s{d:.2f}".rstrip("0").replace(".", "p").rstrip("p") + ("p0" if d == int(d) else "")
          for d in SOCKET_LADDER]                    # crown_s2p4 ... crown_s3p35, crown_s3p5
OUT = {k: PRINT / f"{k}_{VER}" for k in ["case", "case_b", "bezel", "carrier", "crystal_dummy", "thread_coupon", "support_coupon"]
       + CROWNS}
PLATES = {   # one lab order (colour and material are asked at order time); the V2 carriers are reused
    "black": ("#1A1A1C", "PLA, black", ["case", "case_b", "bezel"] + CROWNS)}   # last lab print of the semester:
                                                   # two cases (supports A and B) to hedge the break-away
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


def teardrop_x(d, x0, x1, y, z):
    """Horizontal hole along x, point up (45 deg roof): prints without a sagging top."""
    r = d / 2
    pts = [(y + r * cos(t), z + r * sin(t)) for t in np.linspace(radians(-225), radians(45), 40)]
    pts.append((y, z + r * sqrt(2)))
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
        f.write(b"watch_case V2".ljust(80, b" ") + struct.pack("<I", len(tri)) + rec.tobytes())


def mk2_file(name):
    for c in (HERE.parents[2] / "instructibles_archive" / name,                                # copy in the watches repo
              HERE.parents[1] / "watches" / "wrist_watch" / "instructibles_archive" / name):  # 3Dprints master copy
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


def thread_solid(r0, z0, z1, grow=0.0):
    """Right-hand threaded cylinder r <= r0 + grow + tooth(z - P*theta/2pi), as a twisted extrusion. The phase is
    global (independent of z0), so the male (grow 0) and the female void (grow = clearance) mesh."""
    th = np.linspace(0, 2 * np.pi, TH_SEG, endpoint=False)
    r = r0 + grow + tooth(-TH_P * th / (2 * np.pi) + z0)
    cs = CrossSection([np.c_[r * np.cos(th), r * np.sin(th)]])
    h = z1 - z0
    return Manifold.extrude(cs, h, n_divisions=max(2, int(h / 0.04)), twist_degrees=360 * h / TH_P).translate([0, 0, z0])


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
    body = revolve_rz([(SLEEVE_IN + 0.3, 0), (SLEEVE_OUT - 0.3, 0), (SLEEVE_OUT, 0.3), (SLEEVE_OUT, SLEEVE_TOP),
                       (SLEEVE_IN + 0.3, SLEEVE_TOP), (SLEEVE_IN, SLEEVE_TOP - 0.3), (SLEEVE_IN, 0.3)])
    body = body + Compound(cs_to_parts(carrier_ledge_cs(), 0, SEAT_Z))
    body = body + sector(SLEEVE_OUT - 0.3, KEY_R_OUT, KEY_ANG - ang(KEY_W / 2, SLEEVE_OUT),
                         KEY_ANG + ang(KEY_W / 2, SLEEVE_OUT), 0, SLEEVE_TOP)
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


def lug_side_pts(z_bot):
    """Side profile (y, z) of one lug end: flat back, underside curving down LUG_DROP to a flat foot at the tip,
    rounded tip, convex arc back up to the root."""
    pts = [(10.0, z_bot)]
    y_foot = LUG_TIP_Y - LUG_FOOT
    for s in np.linspace(0, 1, 20):
        pts.append((LUG_CURVE_Y0 + s * (y_foot - LUG_CURVE_Y0), z_bot - LUG_DROP * (3 * s ** 2 - 2 * s ** 3)))
    pts.append((LUG_TIP_Y, LUG_TIP_TOP - TIP_ROUND))
    for a in np.linspace(0, 90, 7)[1:]:
        pts.append((LUG_TIP_Y - TIP_ROUND + TIP_ROUND * cos(radians(a)),
                    LUG_TIP_TOP - TIP_ROUND + TIP_ROUND * sin(radians(a))))
    y1 = LUG_TIP_Y - TIP_ROUND
    for s in np.linspace(1, 0, 28)[1:]:
        pts.append((LUG_ROOT_Y + s * (y1 - LUG_ROOT_Y), LUG_TIP_TOP + (LUG_ROOT_TOP - LUG_TIP_TOP) * (1 - s ** 1.8)))
    pts.append((10.0, LUG_ROOT_TOP))
    return pts


def plan_cs():
    """Plan outline: round body + both lug pairs, blended with R LUG_FILLET (closing), rounded tips."""
    lug = [(LUG_IN_X, 10.0), (LUG_IN_X, LUG_TIP_Y), (LUG_TIP_X, LUG_TIP_Y), LUG_ROOT, (LUG_ROOT[0], 10.0)]
    lugs = None
    for sx in (1, -1):
        for sy in (1, -1):
            c = ncs([[(sx * x, sy * y) for x, y in lug]])
            lugs = c if lugs is None else lugs + c
    lugs = lugs.offset(-TIP_ROUND, JoinType.Round, circular_segments=48).offset(TIP_ROUND, JoinType.Round,
                                                                                circular_segments=48)
    body = CrossSection.circle(CASE_R, 360) + lugs
    return body.offset(LUG_FILLET, JoinType.Round, circular_segments=96).offset(-LUG_FILLET, JoinType.Round,
                                                                                circular_segments=96)


PLAN_CS = plan_cs()


def end_block(sign, z_bot):
    """Lugs + blends + flush strap shoulder at the 12 (sign +1) or 6 (sign -1) o'clock end."""
    sy = SHOULDER_Y[12 if sign > 0 else 6]
    half = (PLAN_CS - CrossSection.circle(CASE_R - 1.0, 360)) ^ rect_cs(-30, 8.0, 30, 30)
    plan = half + rect_cs(-LUG_IN_X - 0.5, 10.0, LUG_IN_X + 0.5, sy)
    plan_solid = Compound(cs_to_parts(plan, z_bot - LUG_DROP - 2, 20))
    side = prism_yz(lug_side_pts(z_bot), -30, 30)
    block = plan_solid & side
    holes = Compound([rod_x(BAR_HOLE_D, x0, x1, BAR_Y, BAR_Z) for x0, x1 in ((LUG_IN_X - 0.5, LUG_TIP_X + 3),
                                                                            (-LUG_TIP_X - 3, -LUG_IN_X + 0.5))])
    block = block - holes
    return block if sign > 0 else mirror(block, Plane.XZ)


def key_slot(z0, z1):
    hw = ang(KEY_W / 2 + SLIDE, BORE_R)
    return sector(BORE_R - 0.4, GROOVE_R, KEY_ANG - hw, KEY_ANG + hw, z0, z1)


def case_brep():
    """Case without the thread (STEP). Above the PCB the bore is left 0.3 small: the thread void cuts it, so no
    thread surface coincides with a B-rep face."""
    body = revolve_rz([(0, CASE_BOT), (CASE_R - CH, CASE_BOT), (CASE_R, CASE_BOT + CH), (CASE_R, CASE_TOP - JOINT_CH),
                       (CASE_R - JOINT_CH, CASE_TOP), (0, CASE_TOP)])
    body = body + end_block(1, CASE_BOT) + end_block(-1, CASE_BOT)
    body = body + rod_x(BOSS_D, CASE_R - 1.2, BOSS_END_R, SW_Y, Z_CROWN)
    cuts = [revolve_rz([(0, 0), (BORE_R, 0), (BORE_R, PCB_TOP - 0.1), (BORE_R - 0.3, PCB_TOP - 0.1),
                        (BORE_R - 0.3, CASE_TOP + 1), (0, CASE_TOP + 1)]),
            key_slot(0, CASE_TOP + 1),
            teardrop_x(HOLE_D, BORE_R - 1.0, BOSS_END_R + 1, SW_Y, Z_CROWN),
            prism([(SLEEVE_END_R - 0.5, SW_Y - SLEEVE_D / 2 - 0.3), (BORE_R + 0.1, SW_Y - SLEEVE_D / 2 - 0.3),  # floor
                   (BORE_R + 0.1, SW_Y + SLEEVE_D / 2 + 0.3), (SLEEVE_END_R - 0.5, SW_Y + SLEEVE_D / 2 + 0.3)],
                  -FLOOR_RELIEF, 0.01)]
    return body - Compound(cuts)


def case_part():
    """(B-rep without the thread, for STEP; manifold with the female thread)."""
    b = case_brep()
    void = thread_solid(TH_R0, PCB_TOP - 0.2, CASE_TOP + 0.5, grow=TH_CLR)
    lead = cone_m(TH_R0 + TH_CLR + TH_D - 0.01, TH_R0 + TH_CLR + TH_D + LEAD_IN + 0.5, CASE_TOP - LEAD_IN,
                  CASE_TOP + 0.5)
    return b, to_manifold(b) - void - lead


def bezel_brep():
    body = revolve_rz([(LIP_IN, PCB_TOP), (TH_R0 - 0.3, PCB_TOP), (TH_R0, PCB_TOP + 0.3), (TH_R0, CASE_TOP),
                       (CASE_R - JOINT_CH, CASE_TOP), (CASE_R, CASE_TOP + JOINT_CH), (CASE_R, BEZ_TOP - BEVEL),
                       (CASE_R - BEVEL, BEZ_TOP), (REC_R, BEZ_TOP), (REC_R, CRYSTAL_BOT), (SEAT_R, CRYSTAL_BOT),
                       (LIP_IN, LIP_TOP)])
    if not BEZ_FLUTES:
        return body
    cuts = [disc((CASE_R + 0.1) * cos(2 * np.pi * k / BEZ_FLUTES), (CASE_R + 0.1) * sin(2 * np.pi * k / BEZ_FLUTES),
                      0.6, CASE_TOP + 0.4, BEZ_TOP - BEVEL, 16) for k in range(BEZ_FLUTES)]
    return body - Compound(cuts)


def bezel_part():
    b = bezel_brep()
    th = thread_solid(TH_R0 - 0.02, TH_Z0, CASE_TOP - 0.01) - cone_m(TH_R0 - 0.4, TH_R0 - 0.4, TH_Z0 - 1, CASE_TOP + 1)
    th = th ^ cone_m(TH_R0 - 0.05, TH_R0 + (CASE_TOP - TH_Z0) + 0.5, TH_Z0, CASE_TOP + 0.5)   # 45 deg run-in
    return b, to_manifold(b) + th


def crown_part(socket_d=SOCKET_D, notches=0):
    """Crown in its own frame: z = 0 at the cap inner face, +z outward, sleeve along -z.
    `notches` 0.6 x 0.4 slots in the sleeve end mark the socket size (hidden inside the case)."""
    sl = CAP_R0 - SLEEVE_END_R
    so = CAP_R0 - SOCKET_END_R                              # socket from the sleeve end up to z = -so
    r = CAP_D / 2
    body = revolve_rz([(0, -sl), (SLEEVE_D / 2, -sl), (SLEEVE_D / 2, 0),       # sleeve end square: 0.4 land
                       (r - 0.3, 0), (r, 0.3), (r, CAP_L - 0.5), (r - 0.5, CAP_L), (0, CAP_L)])
    rc = r + FLUTE_D / 2 - FLUTE_CUT
    fl = [disc(rc * cos(2 * np.pi * k / CAP_FLUTES), rc * sin(2 * np.pi * k / CAP_FLUTES), FLUTE_D, 0.35,
               CAP_L - 0.6, 24) for k in range(CAP_FLUTES)]
    sock = revolve_rz([(0, -sl - 1), (socket_d / 2 + 0.3, -sl - 1), (socket_d / 2 + 0.3, -sl),   # lead-in chamfer
                       (socket_d / 2, -sl + 0.3), (socket_d / 2, -so), (0, -so)])
    hw = ang(0.3, SLEEVE_D / 2)
    marks = [sector(0.5, SLEEVE_D / 2 + 0.2, 40 * k - hw, 40 * k + hw, -sl - 0.1, -sl + 0.4) for k in range(notches)]
    return body - Compound(fl + marks) - sock


def crown_assembled(cap, travel=0.0):
    """Crown frame -> case frame (axis along +x at the switch), pushed in by `travel`."""
    return Pos(CAP_R0 - travel, SW_Y, Z_CROWN) * (Rot(0, 90, 0) * cap)


def crystal_part():
    return revolve_rz([(0, 0), (CRYSTAL_D / 2 - 0.05, 0), (CRYSTAL_D / 2 - 0.05, CRYSTAL_T), (0, CRYSTAL_T)])


TIP_SINK = 0.12                                    # tips run this far into the part: >1 layer, so the contact layer
                                                   # is never the slicer's boundary sample (V3 G-code check)


def supports_for(part_m, z_bed, z_top, gap=SUP_GAP, tip_d=SUP_TIP_D):
    """Break-away supports under every downward face of part_m between z_bed and z_top.
    Ribs (SUP_RIB wide, the last SUP_RIB_TOP_H narrowed to SUP_RIB_TOP) stop `gap` below the part and never touch it;
    tapered tips (SUP_TIP_BASE on the wide rib -> tip_d at the part) on every other rib, staggered, carry it.
    Returns (ribs, tips)."""
    bb = part_m.bounding_box()
    foot = part_m.project().offset(-SUP_INSET, JoinType.Round, circular_segments=48)
    cx = (bb[0] + bb[3]) / 2
    ys = np.arange(bb[1] + SUP_INSET, bb[4] - SUP_INSET + 0.01, SUP_PITCH)
    n = int((bb[3] - bb[0]) / 2 // SUP_CROSS)
    xs = cx + SUP_CROSS * np.arange(-n, n + 1)

    def grid(w):
        g = [rect_cs(bb[0] - 1, y - w / 2, bb[3] + 1, y + w / 2) for y in ys]
        g += [rect_cs(x - w / 2, bb[1] - 1, x + w / 2, bb[4] + 1) for x in xs]
        return CrossSection.batch_boolean(g, OpType.Add) ^ foot

    h = z_top - z_bed
    wide = Manifold.extrude(grid(SUP_RIB), h).translate([0, 0, z_bed]) - part_m.translate([0, 0, -gap - SUP_RIB_TOP_H])
    narrow = Manifold.extrude(grid(SUP_RIB_TOP), h).translate([0, 0, z_bed]) - part_m.translate([0, 0, -gap])
    sup = (wide + narrow) - part_m
    keep = [p for p in sup.decompose() if p.volume() > 0.3 and p.bounding_box()[5] - p.bounding_box()[2] > 0.4
            and p.bounding_box()[2] < z_bed + 0.01]                      # tall enough, standing on the bed
    ribs = Manifold.batch_boolean(keep, OpType.Add) if keep else Manifold()
    if ribs.is_empty():
        return ribs, Manifold()
    tips = []
    for i, y in enumerate(ys[::2]):
        x0 = bb[0] + SUP_INSET + (i % 2) * SUP_TIP_PITCH / 2
        for x in np.arange(x0, bb[3], SUP_TIP_PITCH):
            probe = Manifold.cylinder(h + 2, 0.05, 0.05, 8).translate([x, y, z_bed - 1])
            above, below = probe ^ part_m, probe ^ ribs
            if above.is_empty() or below.is_empty():
                continue
            z_part = above.bounding_box()[2]
            if z_part > z_top or abs(below.bounding_box()[5] - (z_part - gap)) > 0.05:
                continue                                                 # no rib right under this point
            z0 = z_part - gap - SUP_RIB_TOP_H - 0.05                     # on the wide rib
            tips.append(Manifold.cylinder(z_part + TIP_SINK - z0, SUP_TIP_BASE / 2, tip_d / 2, 24).translate([x, y, z0]))
    tips = Manifold.batch_boolean(tips, OpType.Add) - part_m.translate([0, 0, TIP_SINK]) if tips else Manifold()
    return ribs, tips


def support_coupon():
    """Release coupons: a 14 x 14 x 1.2 slab on supports per (gap, tip) in SUP_COUPONS, k+1 notches on one edge.
    A 2 mm foot along one side stands on the bed, as the case's lug feet do (a slab carried by tips alone warns
    "floating regions" in Bambu Studio)."""
    out = []
    for k, (gap, tip) in enumerate(SUP_COUPONS):
        x0 = 18.0 * k
        slab = Manifold.cube([14, 14, 1.2]).translate([x0, 0, LUG_DROP])
        for j in range(k + 1):
            slab -= Manifold.cube([1.0, 1.0, 3]).translate([x0 + 2 + 2 * j, -0.01, LUG_DROP - 1])
        ribs, tips = supports_for(slab, 0.0, LUG_DROP + 1.2, gap, tip)
        foot = Manifold.cube([2.0, 14, LUG_DROP + 1.2]).translate([x0 - 2.0, 0, 0])
        out.append(slab + foot + ribs + tips)
    return Manifold.batch_boolean(out, OpType.Add)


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
    v = f"valid={valid(part)} " if part is not None else ""
    print(f"  {name:14s} {v}status={man.status().name} genus={man.genus():3d} vol={vol:5.2f} cm3 "
          f"(~{vol * 1.24 * 0.85:4.1f} g PLA)  size {hi[0] - lo[0]:5.2f} x {hi[1] - lo[1]:5.2f} x {hi[2] - lo[2]:5.2f}")


def overlap(a, b):
    return (a ^ b).volume()


def static_checks():
    assert LIP_IN > TOP_PADS_R + 0.2, "bezel lip lands on top-side pads"
    assert SLEEVE_TOP < PCB_TOP - 0.3, "carrier sleeve reaches the bezel lip"
    assert LEAF_FREE - (PCB_BOT - SEAT_Z) >= 0.3, "leaf preload too small"
    assert TH_R0 + TH_CLR + TH_D + LEAD_IN < CASE_R - JOINT_CH - 0.8, "case seat ring < 0.8"
    assert CASE_R - (TH_R0 + TH_CLR + TH_D) >= 1.2, "case wall behind the thread < 1.2"
    cone_r_at_seat = SEAT_R - (CRYSTAL_BOT - CASE_TOP)
    assert TH_R0 - cone_r_at_seat >= 0.8, f"bezel skirt wall at the flange {TH_R0 - cone_r_at_seat:.2f} < 0.8"
    assert LIP_TOP - PCB_TOP >= 0.8, "bezel lip thinner than 0.8"
    assert SW_TIP_R < BORE_R - 0.2, "switch stem would block the PCB dropping in"
    assert PCB_BOT - SW_H >= 0.4, "switch body hits the floor"
    assert BOSS_END_R - (CAP_R0 - SLEEVE_END_R) > SW_FRONT + 0.15, "crown sleeve hits the switch at full press"
    sock_pressed = BOSS_END_R - (CAP_R0 - SOCKET_END_R)          # socket bottom with the cap on the boss
    assert sock_pressed > SW_PIN_X + SW_ACT_H - 0.15 + 0.2, "stem bottoms in the socket (if the code ran from the pins)"
    assert Z_CROWN - SLEEVE_D / 2 > -FLOOR_RELIEF + 0.2, "crown sleeve hits the floor"
    assert Z_CROWN + SLEEVE_D / 2 < PCB_BOT - 0.3, "crown sleeve hits the PCB"
    assert (SLEEVE_D - SOCKET_D) / 2 >= 0.65 and (BOSS_D - HOLE_D) / 2 >= 0.7, "crown sleeve / boss wall too thin"
    assert CASE_TOP - TH_Z0 >= 1.8 * TH_P, "less than ~2 turns of thread"
    assert BEZ_TOP - BEVEL - CASE_TOP >= 0.5, "bezel flank too short under the bevel"
    for k, y in SHOULDER_Y.items():
        print(f"  strap {k:2d} o'clock: shoulder y {y:.2f}, gap to a {STRAP_T[k]} mm strap end {BAR_Y - STRAP_T[k] / 2 - y:.2f}")
    print(f"  stack: floor 0, switch body {PCB_BOT - SW_H:.2f}..{PCB_BOT}, PCB {PCB_BOT}..{PCB_TOP:.2f}, "
          f"crystal {CRYSTAL_BOT:.2f}..{CRYSTAL_TOP:.2f}; case {CASE_BOT}..{CASE_TOP}, bezel to {BEZ_TOP:.2f} "
          f"-> {BEZ_TOP - CASE_BOT:.2f} thick at the centre (MK II 11.6, V1 B 12.15); lug tips {CASE_BOT - LUG_DROP:.2f}")
    print(f"  thread: P{TH_P} depth {TH_D} clearance {TH_CLR}, male r {TH_R0:.2f}..{TH_R0 + TH_D:.2f}, "
          f"female {BORE_R:.2f}..{BORE_R + TH_D:.2f}, {(CASE_TOP - TH_Z0) / TH_P:.1f} turns; skirt wall at the flange "
          f"{TH_R0 - cone_r_at_seat:.2f}; crown axis z {Z_CROWN}, stem tip r {SW_TIP_R:.2f}; leaves {LEAF_ANGLES}")


def assembly_checks(M):
    """M: dict of manifolds in assembled pose. Prints overlaps; asserts the ones that must be zero."""
    names = ["case", "bezel", "carrier", "crystal", "pcb", "switch", "crown", "support"]
    expected_touch = {frozenset(("case", "support"))}               # contact posts (face contact, ~0 volume)
    expected = [{"carrier", "pcb"}]                       # leaf preload
    bad = []
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            v = overlap(M[a], M[b])
            if v > 0.02:
                tag = "expected" if {a, b} in expected or frozenset((a, b)) in expected_touch else "CLASH"
                print(f"    {a:8s} x {b:8s} {v:7.3f} mm3  {tag}")
                if tag == "CLASH":
                    bad.append((a, b))
    assert not bad, f"clashes: {bad}"
    # bezel unscrewed by phi (CCW from above) rises phi/360 * P: must never touch the case
    worst = max(overlap(M["bezel"].rotate([0, 0, phi]).translate([0, 0, TH_P * phi / 360]), M["case"])
                for phi in np.arange(0, 1081, 15))
    print(f"  bezel unscrewing 3 turns: worst overlap with the case {worst:.3f} mm3")
    assert worst < 0.05
    wrong = overlap(M["bezel"].rotate([0, 0, -90]).translate([0, 0, TH_P * 90 / 360]), M["case"])
    print(f"  (wrong-hand check: turning the other way while rising hits {wrong:.2f} mm3)")
    assert wrong > 1.0
    # PCB + switch dropped in from above, past the carrier and the case
    drop = Manifold.batch_boolean([(M["pcb"] + M["switch"]).translate([0, 0, dz]) for dz in np.arange(0.5, 15, 0.5)],
                                  OpType.Add)
    v_case, v_car = overlap(drop, M["case"]), overlap(drop, M["carrier"])
    print(f"  PCB + switch dropping in: vs case {v_case:.3f}, vs carrier {v_car:.3f} mm3")
    assert v_case < 0.02 and v_car < 0.02
    # crown at full press: cap stops on the boss, sleeve clear of the switch
    v = overlap(M["crown_in"], M["case"]), overlap(M["crown_in"], M["switch"])
    print(f"  crown pressed {SW_TRAVEL}: vs case {v[0]:.3f}, vs switch {v[1]:.3f} mm3")
    assert max(v) < 0.05
    # supports: ribs exactly SUP_GAP below the case (never touching); every tip bonds; small total contact
    if not M["sup_ribs"].is_empty():
        near = overlap(M["sup_ribs"].translate([0, 0, SUP_GAP - 0.02]), M["case"])
        lift = overlap(M["sup_ribs"].translate([0, 0, SUP_GAP + 0.02]), M["case"])
        tips = M["sup_tips"].decompose()
        bonded = sum(overlap(t, M["case"].translate([0, 0, -0.01])) > 0 for t in tips)
        contact = len(tips) * np.pi * SUP_TIP_D ** 2 / 4
        print(f"  supports: ribs raised {SUP_GAP - 0.02:.2f} -> {near:.3f} mm3 into the case, raised "
              f"{SUP_GAP + 0.02:.2f} -> {lift:.1f} mm3 (gap {SUP_GAP} everywhere); {len(tips)} tips D{SUP_TIP_D}, "
              f"{bonded} bonded, contact ~{contact:.0f} mm2 (V2: ~230)")
        assert near < 0.05 and lift > 1.0, "rib gap is not SUP_GAP"
        assert bonded == len(tips) and contact < 30, "tips: unbonded, or too much contact"


def thin_scan(man, name, layer=0.08, w=0.2):
    """Material a 0.4 nozzle can't fill: per layer, cs minus its opening by w. Reports mm3."""
    lo, hi = man.bounding_box()[2], man.bounding_box()[5]
    vol = 0.0
    for z in np.arange(lo + layer / 2, hi, layer):
        cs = man.slice(z)
        thin = cs - cs.offset(-w, JoinType.Round, circular_segments=24).offset(w, JoinType.Round, circular_segments=24)
        vol += thin.area() * layer
    print(f"    thin-feature scan {name:14s} {vol:6.2f} mm3 narrower than {2 * w:.1f} mm")
    return vol


# ---------- export / plates ----------
def export(man, part, out):
    """STL from the manifold (print orientation), STEP from the B-rep (case / bezel without the thread)."""
    lo = man.bounding_box()[2]
    assert abs(lo) < 1e-3, f"{out.name} min Z {lo}"
    write_stl(man, out.with_suffix(".stl"))
    if part is not None:
        export_step(part, str(CAD / out.with_suffix(".step").name))


def write_plate(path, name, parts, colour, width=190.0, gap=6.0):
    """Shelf-pack print-oriented manifolds [(name, Manifold)] into rows <= width, write a Bambu project 3MF
    (one filament, template is PLA: the technician applies the ordered material's profile), then set the
    layer height and wall count."""
    sys.path[:0] = [str(HERE.parent / "_shared"),                 # 3Dprints master copy
                    str(HERE.parents[4] / "3Dprints" / "_shared")]  # copy in the watches repo
    try:
        import functools
        import bambu3mf                                  # shared Bambu project writer (3Dprints/_shared)
        if not hasattr(bambu3mf._filament_keys, "cache_info"):    # it reads ~1900 profile JSONs per call
            bambu3mf._filament_keys = functools.lru_cache(None)(bambu3mf._filament_keys)
    except ImportError:
        print("  bambu3mf not found: plate skipped")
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
    z = zipfile.ZipFile(path)
    items = {i.filename: z.read(i.filename) for i in z.infolist()}
    z.close()
    ps = json.loads(items["Metadata/project_settings.config"])
    ps["layer_height"] = LAYER_H
    ps["wall_loops"] = WALLS
    ps["wall_generator"] = "arachne"                 # variable-width walls: thin lips and leaves
    items["Metadata/project_settings.config"] = json.dumps(ps, indent=4).encode()
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zo:
        for k, v in items.items():
            zo.writestr(k, v)
    print(f"  plate {path.name}: {len(parts)} parts, layer {LAYER_H}, {WALLS} walls, arachne")


def make_plates():
    """One Bambu project per lab order, built from the exported (print-oriented) STLs."""
    for key, (colour, label, names) in PLATES.items():
        parts = [(n, load_stl(OUT[n].with_suffix(".stl"), np.zeros(3))) for n in names]
        write_plate(PRINT / f"watch_case_{key}_{VER}.3mf", f"watch_case_{key}", parts, colour)
        print(f"    {key}: {label}: {', '.join(names)}")


# ---------- technical renders ----------
COL = {"case": (0.20, 0.20, 0.23), "bezel": (0.62, 0.63, 0.67), "carrier": (0.95, 0.55, 0.15),
       "crystal": (0.55, 0.75, 0.95), "pcb": (0.10, 0.42, 0.22), "switch": (0.85, 0.15, 0.15),
       "crown": (0.45, 0.45, 0.50), "strap": (0.45, 0.28, 0.15), "mk2": (0.6, 0.1, 0.6), "support": (0.95, 0.8, 0.2)}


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
    keys = ("case", "bezel", "carrier", "pcb", "switch", "crystal", "crown")
    stack = [(M[k], COL[k]) for k in keys]
    fig = plt.figure(figsize=(21, 13))
    ax = fig.add_subplot(2, 3, 1, projection="3d")
    off = {"case": 0, "bezel": 24, "carrier": 6, "pcb": 13, "switch": 13, "crystal": 32, "crown": 0}
    for k, (man, c) in zip(keys, stack):
        add_mesh(ax, man.translate([6, 0, 0]) if k == "crown" else man, c, off[k])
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
    ax.set_xlim(12, 26); ax.set_ylim(-2, 13); ax.set_aspect("equal"); ax.grid(alpha=0.3)
    ax.set_title("section through the crown axis: TS11 (red), crown on the stem")
    ax = fig.add_subplot(2, 3, 4)
    section(ax, stack, at(60))
    ax.set_xlim(15, 22.5); ax.set_ylim(5, 13); ax.set_aspect("equal"); ax.grid(alpha=0.3)
    ax.set_title("section at 1 o'clock: thread, flush joint, bevel, crystal seat, lip on the PCB")
    ax = fig.add_subplot(2, 3, 5)
    section(ax, stack + [(M["support"], COL["support"])] + [(s, COL["strap"]) for s in M["straps"]], x0, swap=True)
    section(ax, [(M["mk2"], COL["mk2"])], x0, swap=True, lw=0.8, ls="--")
    ax.set_xlim(-30, 30); ax.set_ylim(-4, 14); ax.set_aspect("equal"); ax.grid(alpha=0.3)
    ax.set_title("section x=11.7 through the lugs (12 o'clock right), MK II dashed, supports yellow")
    ax = fig.add_subplot(2, 3, 6)
    for man, c, z, ls in ((M["case"], "k", 1.0, "-"), (M["mk2"], COL["mk2"], 3.0, "--")):
        for p in man.slice(z).to_polygons():
            p = np.vstack([p, p[:1]])
            ax.plot(p[:, 0], p[:, 1], color=c, lw=0.8, ls=ls)
    for p in M["support"].slice(CASE_BOT - 0.6).to_polygons():
        p = np.vstack([p, p[:1]])
        ax.fill(p[:, 0], p[:, 1], color=COL["support"], alpha=0.5)
    for s in M["straps"]:
        for p in s.slice(BAR_Z).to_polygons():
            p = np.vstack([p, p[:1]])
            ax.fill(p[:, 0], p[:, 1], color=COL["strap"], alpha=0.6)
    ax.set_xlim(-28, 30); ax.set_ylim(-40, 40); ax.set_aspect("equal"); ax.grid(alpha=0.3)
    ax.set_title("top: case z=1 (black), MK II (dashed), supports (yellow), straps")
    plt.tight_layout()
    plt.savefig(RENDERS / f"render_{VER}.png", dpi=75)
    plt.close(fig)
    fig = plt.figure(figsize=(20, 8))
    for i, (n, m) in enumerate(prints):
        for j, elev in enumerate((30, -30)):
            ax = fig.add_subplot(2, len(prints), i + 1 + j * len(prints), projection="3d")
            add_mesh(ax, m, (0.75, 0.75, 0.78))
            lo, hi = np.array(m.bounding_box()[:3]), np.array(m.bounding_box()[3:])
            c, r = (lo + hi) / 2, max(hi - lo) / 2 + 1
            ax.set_xlim(c[0] - r, c[0] + r); ax.set_ylim(c[1] - r, c[1] + r); ax.set_zlim(c[2] - r, c[2] + r)
            ax.set_box_aspect((1, 1, 1)); ax.view_init(elev, -60); ax.set_axis_off()
            ax.set_title(n + (" (as printed)" if j == 0 else " from below"))
    plt.tight_layout()
    plt.savefig(RENDERS / f"render_parts_{VER}.png", dpi=70)
    plt.close(fig)


def build():
    """All parts in assembled pose: dict of manifolds + B-reps."""
    case_b, case_m = case_part()
    bez_b, bez_m = bezel_part()
    car = carrier_part()
    crown = crown_part()
    cry = crystal_part()
    pcb, sw = pcb_context()
    M = {"case": case_m, "bezel": bez_m, "carrier": to_manifold(car),
         "crystal": to_manifold(Pos(0, 0, CRYSTAL_BOT) * cry), "pcb": to_manifold(pcb), "switch": to_manifold(sw),
         "crown": to_manifold(crown_assembled(crown)), "crown_in": to_manifold(crown_assembled(crown, SW_TRAVEL)),
         "straps": [to_manifold(s) for s in strap_context()], "mk2": MK2_BODY}
    if PRO["supports"]:
        M["sup_ribs"], M["sup_tips"] = supports_for(case_m, CASE_BOT - LUG_DROP, Z_CROWN + BOSS_D / 2)
    else:
        M["sup_ribs"], M["sup_tips"] = Manifold(), Manifold()
    M["support"] = M["sup_ribs"] + M["sup_tips"]
    B = {"case": case_b, "bezel": bez_b, "carrier": car, "crown": crown, "crystal": cry}
    for k, d in enumerate(SOCKET_LADDER):
        B[CROWNS[k]] = crown_part(d, notches=k + 1 if len(SOCKET_LADDER) > 1 else 0)
    return M, B


def print_parts(M, B):
    """Print-oriented (name, manifold, B-rep for STEP or None)."""
    z_bed = CASE_BOT - LUG_DROP
    case_p = (M["case"] + M["support"]).translate([0, 0, -z_bed])
    ribs_b, tips_b = supports_for(M["case"], z_bed, Z_CROWN + BOSS_D / 2, *SUP_B)
    print(f"  case B supports: gap {SUP_B[0]}, {len(tips_b.decompose())} tips D{SUP_B[1]}")
    case_b = (M["case"] + ribs_b + tips_b).translate([0, 0, -z_bed])
    bez_p = M["bezel"].rotate([180, 0, 0]).translate([0, 0, BEZ_TOP])
    z_c = PCB_TOP - 0.6
    coupon = (M["case"] ^ Manifold.cylinder(CASE_TOP - z_c + 0.01, CASE_R + 0.5, CASE_R + 0.5, SEG)
              .translate([0, 0, z_c])).translate([0, 0, -z_c])
    crowns = [(n, to_manifold(B[n]).rotate([180, 0, 0]).translate([0, 0, CAP_L]),
               Pos(0, 0, CAP_L) * (Rot(180, 0, 0) * B[n])) for n in CROWNS]
    return [("case", case_p, B["case"]), ("case_b", case_b, None), ("bezel", bez_p, Pos(0, 0, BEZ_TOP) * (Rot(180, 0, 0) * B["bezel"])),
            ("carrier", M["carrier"], B["carrier"])] + crowns + [
            ("support_coupon", support_coupon(), None),
            ("thread_coupon", coupon, None), ("crystal_dummy", to_manifold(B["crystal"]), B["crystal"])]


if __name__ == "__main__":
    if "--plates" in sys.argv:                            # re-plate from the exported STLs only
        make_plates()
        sys.exit()
    static_checks()
    print("building parts ...")
    M, B = build()
    print("checks:")
    for k in ("case", "bezel", "carrier", "crown", "crystal"):
        report(k, M[k], B[k])
    report("support", M["support"])
    print(f"  supports: {len(M['support'].decompose())} pieces, gap {SUP_GAP}, from z {CASE_BOT - LUG_DROP:.2f}")
    assembly_checks(M)
    prints = print_parts(M, B)
    for n, m, p in prints:
        if n != "crystal_dummy":
            thin_scan(m, n)
        export(m, p, OUT[n])
    print("exported", ", ".join(n for n, _, _ in prints), "(case and bezel STEP without the thread)")
    if "--no-plates" not in sys.argv:
        make_plates()
    renders(M, [(n, m) for n, m, _ in prints])
    print(f"wrote render_{VER}.png, render_parts_{VER}.png")
