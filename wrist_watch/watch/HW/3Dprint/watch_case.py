"""Binary wrist watch case MK III, V6: a thin, curved PLA watch to wear until the aluminum one.
V6 (2026-12-28) is PLA only and is drawn on the user's caliper values, not on estimates. The metal version starts again from
archive/V5/ (one shape for PLA and SLM 6061, drawn for a 36 mm crystal) with these values.

  CASE     Black PLA, one piece. Round body whose flank rounds under to a D35 back; lugs with undersides that curve down
           LUG_DROP toward the wrist and tops that fall in an arc. The PCB lies directly on a solid ledge that is part of
           the case (no carrier, no springs: the user found the leaf springs useless and they broke). The ledge is cut
           only where the parts under the PCB are (KEEPOUTS). Female thread and a 45 deg cone in the top of the bore.
  BEZEL    Light gray PLA. Screws on (right-hand, pitch 1.0). Its lip reaches the PCB rim CLAMP before its cone reaches the
           case, so the board is always clamped. The crystal is glued into its top recess, flush.
  CROWN    One piece, V8 (2026-12-29): a straight sleeve with a straight D2.50 socket, press-fit on the switch rod, and a fluted cap in
           light gray PLA with a red Y flush in its face. The rod ends on the socket's bottom, so the crown can't creep toward the
           case: the cap stays CAP_GAP clear of it even when the switch is fully pressed. History: V6's sockets (2.10-2.25) didn't go on
           the rod; of V7's six the 2.50 fitted best, but its cap almost touched the case and the click was weak (user).
  CRADLE   PETG, thrown away. Fills everything between the bed and the curved underside at zero gap. PETG and PLA do not
           weld, so the underside prints on a solid surface and the cradle pulls off downward (tab at 9 o'clock).

Sources
  User, calipers, 2026-12-28: PCB 0.96 thick; PCB + switch 5.62; PCB + cell holder 4.70; PCB + RTC 3.50; switch 4.5 wide;
               switch rod D2.22 at the base, 2.15 at the tip; rod tip 3.0 past the PCB edge.
  User, choices, 2026-12-28: thinnest possible; curved, on PETG supports; black body, light gray bezel and crown; 38 x 1.0
               crystal in a D42 case; straight crown held by the press fit; ledge built into the case, no springs, cut only
               for the SMDs, most support, least play.
  Watch PCB    gerbers (HW/PCB): D35.2, switch holes at (14.30, +1.143 / -1.397), underside pads. The user's board is a
               later revision: R2 and the cell holder's tabs were added from a photo (ref/post_switch/2.jpeg) registered to
               the gerber pads and SMDs (fit within 0.25 mm).
  Side switch  C&K PTS647SM70SMTR2 LFS on edge under the PCB: body 4.5 x 4.5 x 2.9, 7.0 base to tip, travel 0.25.
  ESTIMATED    how the 4.66 hang splits into gap, 4.5 body and cut leads (so the rod axis is 2.25-2.41 below the PCB),
               the body front (r 16.5-16.9) and the heights of the SMDs (the pockets are 2.4 deep).

Frame: origin on the case axis. +x = 3 o'clock (crown), +y = 12 o'clock, z up (crystal side).
z = 0 is the inner floor. Modelled assembled.

Print on genesis (X2D), 0.08 mm layers, 3 walls, Arachne, 100 % infill; files are already oriented, min Z = 0:
  watch_case_black_V6.3mf  slot 1 black PLA: case, back down, only the four lug feet touch the bed. Slot 2 PETG: cradle.
                           Main nozzle PLA, auxiliary nozzle PETG. interface_shells = 1. Every underside face lies on a layer
                           boundary (first layer 0.2, then 0.08).
  bezel_V6.stl             light gray PLA, the right way up (lip down).
  crown_V8.3mf             slot 1 light gray PLA, slot 2 red PLA (the Y, first layers), both on the main nozzle; stands on its cap.
Hardware: PTS647 switch (fitted), 2x 20 mm spring bars, a 38 x 1.0 flat crystal, CA or UV glue.

    python watch_case.py     -> checks, print/*_V6.stl, cad/*_V6.step, print/*_V6.3mf, renders/render_V6.png, render_parts_V6.png
    python watch_case.py --crown  -> only the crown: checks against print/case_V6.stl, print/crown_V8.3mf, cad/crown_V8.step
    python render.py         -> renders/assembly_V6.png (steps) and assembly_full_V6.png
"""
import struct
import sys
from math import cos, degrees, pi, radians, sin, sqrt
from pathlib import Path

import numpy as np
from build123d import (Axis, Compound, Plane, Polyline, Pos, Rot, export_step, extrude, make_face, mirror,
                       revolve)
from manifold3d import CrossSection, FillRule, JoinType, Manifold, Mesh, OpType

HERE = Path(__file__).parent
PRINT, CAD, RENDERS = HERE / "print", HERE / "cad", HERE / "renders"
SEG = 128
VER = "V6"
CROWN_VER = "V8"

# --- print layers: every face over PETG and every seat lies on a layer boundary ---
LAYER, FIRST = 0.08, 0.2

# --- watch PCB (user, calipers) ---
PCB_R, PCB_T = 17.6, 0.96
HANG_SWITCH = 5.62 - PCB_T                         # 4.66: lowest point of the switch below the PCB
HANG_CELL = 4.70 - PCB_T                           # 3.74: cell holder below the PCB
RTC_H = 3.50 - PCB_T                               # 2.54: RTC above the PCB
PCB_BOT = 4.0                                      # ledge height above the floor: cell holder 0.26 clear
PCB_TOP = PCB_BOT + PCB_T                          # 4.96
TOP_PADS_R = 16.65                                 # top-side pads reach this radius (gerber)

# --- side switch: C&K PTS647SM70 on edge under the PCB ---
SW_Y = -0.127                                      # midway between its two PCB holes (gerber)
SW_W, SW_DEPTH = 4.5, 2.9                          # body width (user), base -> front (datasheet)
SW_FRONT = 16.9                                    # body front: 16.5 from the measured tip, 16.9 from the hole position
SW_BACK = SW_FRONT - SW_DEPTH                      # 14.0
ROD_BASE_D, ROD_TIP_D = 2.22, 2.15                 # user
SW_TIP_R = PCB_R + 3.0                             # 20.6 (user)
SW_STEM_Z = 2.33                                   # rod axis below the PCB: 2.25 (body on the PCB) .. 2.41 (body lowest)
SW_TRAVEL = 0.25                                   # datasheet
Z_CROWN = PCB_BOT - SW_STEM_Z                      # 1.67

# --- what the ledge has to leave free under the PCB: (points, half sizes x / y, height) ---
KO_CLR = 0.4                                       # around pads and parts
KO_DEPTH = 2.4                                     # pocket depth below the PCB
PARTS = {   # pad centres from the gerber mask (two pads = one part); height ESTIMATED
    "R6": ([(15.0, -5.71), (13.2, -5.71)], (0.5, 0.7), 0.7), "R8": ([(13.72, 5.85), (13.72, 4.05)], (0.7, 0.5), 0.7),
    "R5": ([(10.51, -3.27), (10.51, -5.07)], (0.7, 0.5), 0.7), "R7": ([(10.53, 3.60), (10.53, 1.80)], (0.7, 0.5), 0.7),
    "R4": ([(11.57, -10.17), (9.77, -10.17)], (0.5, 0.7), 0.7), "R3": ([(11.19, -7.44), (9.39, -7.44)], (0.5, 0.7), 0.7),
    "R10k": ([(2.42, 12.57), (0.62, 12.57)], (0.5, 0.7), 0.7), "C0.1": ([(-5.21, 14.95), (-5.21, 13.15)], (0.7, 0.5), 1.4),
    "C4.7": ([(8.77, -12.50), (6.46, -14.12)], (0.95, 0.95), 2.1), "C0.1b": ([(6.86, -10.80), (5.38, -11.83)], (0.7, 0.7), 1.4),
    # not in the gerbers, read off the registered photo:
    "R2": ([(-8.0, -13.87), (-8.0, -12.17)], (0.7, 0.5), 0.7), "cell tab": ([(1.05, -13.5), (-2.55, -13.5)], (0.9, 0.8), 0.8)}
DOMES = {   # soldered through-hole pads D2.08
    "ISP": [(8.80, 12.82), (10.77, 10.84), (12.75, 8.87), (6.82, 10.84), (8.80, 8.87), (10.77, 6.89)],
    "serial": [(-13.5, y) for y in (-7.0, -4.21, -1.41, 1.38, 4.18, 6.97)]}
DOME_R, DOME_H = 1.04, 1.2
CELL_R = 12.2                                      # cell holder with its corners (photo)

# --- PCB seat: a ledge that is part of the case ---
LEDGE_R0 = 13.6                                    # inner radius of the ledge
LEDGE_MIN = 0.8                                    # narrower remains are dropped
PCB_CLR = 0.1                                      # per side: least play
POCKET_R = PCB_R + PCB_CLR                         # 17.7
STEP_Z = 4.72                                      # the pocket ends here and opens to the bezel bore
STEP_CH = 0.24                                     # its lead-in chamfer
SW_CLR = 0.25                                      # beside the switch body: this stops the board from turning
SW_FLOOR = 0.56                                    # case floor under the switch (7 layers); 0.22 below the switch
STUB_FLOOR = 0.40                                  # and under its two cut leads (5 layers), if they stand out

# --- crystal + bezel stack ---
CRYSTAL_D, CRYSTAL_T = 38.0, 1.0                   # user
SEAT_H = FIRST + 31 * LAYER                        # 2.68: crystal seat above the lip (RTC 2.54 + 0.14)
LIP_BOT = PCB_TOP
CRYSTAL_BOT = LIP_BOT + SEAT_H                     # 7.64
CRYSTAL_TOP = CRYSTAL_BOT + CRYSTAL_T              # 8.64
BEZ_TOP = LIP_BOT + FIRST + 44 * LAYER             # 8.68: 0.04 above the crystal
CLAMP = 0.1                                        # the lip is on the PCB while the 45 deg cones are still this far apart (in z)

# --- thread (right-hand, 45 deg flanks: prints support-free both ways up) ---
TH_P, TH_D = 1.0, 0.5
TH_CLR = 0.25                                      # radial, as V3 (turned well in PLA)
BORE_R = 19.3                                      # female minor
TH_MAJOR = BORE_R + TH_D                           # 19.8: 1.2 of wall behind it
MALE_R0 = BORE_R - TH_CLR                          # 19.05
TH_Z0 = LIP_BOT
SKIRT_CH = 0.1
TH_SEG = 360

# --- bezel (prints the right way up: every outward step is a 45 deg cone) ---
REC_R = CRYSTAL_D / 2 + 0.15                       # 19.15: glued crystal recess
SEAT_R = REC_R - 1.0
LIP_IN = 16.9                                      # lip on the PCB rim, clear of the pads (16.65)
LIP_CH = 0.3
LIP_TOP = CRYSTAL_BOT - (SEAT_R - LIP_IN)          # 45 deg cone from the seat down to the lip
BEZ_NECK = 0.85                                    # wall between the crystal recess and the cone underneath
CONE_K = REC_R - CRYSTAL_BOT + BEZ_NECK * sqrt(2)  # 12.71: bezel cone r - z = CONE_K
CASE_K = CONE_K + CLAMP                            # 12.81: the case's cone, CLAMP lower
BEZ_R = 20.3                                       # flank radius
BEZ_FLANK_H = 0.3
BEZ_LAND = 0.42                                    # flat land around the crystal (one line)
TH_Z1 = MALE_R0 + TH_D - CONE_K                    # the thread crest runs into the cone here
TH_TURNS = (TH_Z1 - (TH_Z0 + SKIRT_CH + TH_D)) / TH_P       # turns at full depth

# --- case ---
CASE_R = 21.0
CASE_BOT = -1.44                                   # floor 1.44 (18 layers)
R_BACK = 17.5                                      # flat back; the flank leaves it tangentially (quarter ellipse) ...
Z_EQ = 3.6                                         # ... and is vertical here
R_STEP = BEZ_R + 0.05                              # rim inner radius: the case's cone ends here
Z_RIM = R_STEP - CASE_K                            # 7.54
SH_A, SH_B = 0.22, 1.6                             # shoulder: quarter ellipse at the rim
Z_SH = Z_RIM - SH_B
LUG_DROP = FIRST + 18 * LAYER                      # 1.64: lug feet below the back
Z_BED = CASE_BOT - LUG_DROP                        # -3.08

# --- lugs + flush strap shoulder ---
LUG_IN_X = 10.0                                    # 20 mm strap
LUG_TIP_Y, LUG_TIP_X = 25.5, 13.4                  # lug-to-lug 51 (MK II)
LUG_ROOT = (15.6, 14.0)                            # lug outer face runs into the case here
LUG_FILLET = 3.0                                   # plan-view blend into the round body (at every height)
BAR_Y, BAR_Z = 23.8, -0.9                          # spring bar: a 4 mm strap end is level with the lug tips
BAR_HOLE_D = 1.3                                   # as printed, no drilling
LUG_TIP_TOP = BAR_Z + BAR_HOLE_D / 2 + 1.15        # 0.9
LUG_ROOT_Y, LUG_ROOT_TOP = 16.5, 5.0               # top arc starts here
LUG_CURVE_P = 2.0                                  # top = root - drop * s^p (convex)
UNDER_Y0, LUG_FOOT = 16.0, 1.5                     # underside: smoothstep from here to a flat foot at the tip
TIP_ROUND = 0.8
FACET, FACET_STEPS = 0.9, 10                       # 45 deg facet along the outer top edge of each lug
UND_R = 0.9                                        # rounding along the outer lower edge of each lug
STRAP_T = {12: 4.0, 6: 3.5}                        # leather end thickness at each end (user: 3.5-4)
STRAP_GAP = 0.3
SHOULDER_Y = {k: round(BAR_Y - t / 2 - STRAP_GAP, 2) for k, t in STRAP_T.items()}

# --- PETG cradle ---
CRADLE_TOP = 0.2                                   # it follows the flank up to here; above, the flank is steeper than 45 deg
CRADLE_MIN = 0.42                                  # thinner crescents are left out (one line)
TAB = (5.0, 8.0, 1.24)                             # pull tab at 9 o'clock: past the case, wide, thick

# --- crown: one piece, straight socket, press fit on the switch rod ---
HOLE_D, HOLE_FLAT = 4.3, 1.15                      # wall hole (teardrop, flat-topped)
SLEEVE_D = 3.6
SOCKET_D = 2.50                                    # best of V7's 2.30-2.50 on the 2.22-2.15 rod (user, 2026-12-29)
SOCKET_LEAD = (0.15, 0.3)                          # lead-in at the mouth: radius, depth
RECESS_R = 20.1                                    # stop face in the flank
CAP_D = 5.8
RECESS_D = CAP_D + 0.8
CAP_GAP = 0.5                                      # still free under the cap at full press (user: "pipe 0.5 mm longer")
CAP_R0 = RECESS_R + SW_TRAVEL + CAP_GAP            # 20.85: cap inner face at rest
SLEEVE_END_R = 17.35                               # sleeve's inner end at rest: 0.2 off the switch at full press
SOCKET_END_R = CAP_R0 - 3 * LAYER                  # 20.61, on a layer boundary: the rod (tip r 20.6) ends here
CAP_L = FIRST + 28 * LAYER                         # 2.44
CAP_FLUTES, FLUTE_D, FLUTE_CUT = 12, 1.0, 0.3
LETTER_T = FIRST + 3 * LAYER                       # 0.44 deep: the first four layers
LETTER = [(-0.47, -2.0), (0.47, -2.0), (0.47, -0.3), (1.5, 1.5), (0.463, 1.5), (0, 0.69), (-0.463, 1.5), (-1.5, 1.5), (-0.47, -0.3)]   # Y
CROWN_COLOURS = ("#B9BCC0", "#C8102E")             # light gray, red

PLATES = {"black": [("#1A1A1C", "black PLA", ["case"]), ("#3A3A3E", "PETG", ["cradle"])]}
SETTINGS = {"layer_height": "0.08", "wall_loops": "3", "wall_generator": "arachne", "sparse_infill_density": "100%",
            "sparse_infill_pattern": "zig-zag",      # the default pattern is refused at 100 %
            "interface_shells": "1"}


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
    """Right-hand threaded cylinder r <= r0 + tooth(z - P*theta/2pi), as a twisted extrusion. The phase is global
    (independent of z0), so the male and the female void (r0 larger by the clearance) mesh."""
    th = np.linspace(0, 2 * np.pi, TH_SEG, endpoint=False)
    r = r0 + tooth(-TH_P * th / (2 * np.pi) + z0)
    cs = CrossSection([np.c_[r * np.cos(th), r * np.sin(th)]])
    h = z1 - z0
    return Manifold.extrude(cs, h, n_divisions=max(2, int(h / 0.04)), twist_degrees=360 * h / TH_P).translate([0, 0, z0])


def cone_m(r_bot, r_top, z0, z1):
    """Solid frustum (manifold)."""
    return Manifold.cylinder(z1 - z0, r_bot, r_top, TH_SEG).translate([0, 0, z0])


# ---------- PCB ledge ----------
def part_cs(name, grow=0.0):
    """Footprint of a part under the PCB: hull of its pads, grown."""
    pts, (hx, hy), _ = PARTS[name]
    return CrossSection.batch_hull([rect_cs(x - hx, y - hy, x + hx, y + hy) for x, y in pts]).offset(
        grow, JoinType.Round, circular_segments=32)


def dome_cs(grow=0.0):
    return CrossSection.batch_boolean([CrossSection.circle(DOME_R + grow, 48).translate(p)
                                       for ps in DOMES.values() for p in ps], OpType.Add)


def switch_cs(clr=0.0, r0=SW_BACK, r1=SW_FRONT):
    return rect_cs(r0, SW_Y - SW_W / 2 - clr, r1, SW_Y + SW_W / 2 + clr)


def keepouts_cs():
    return CrossSection.batch_boolean([part_cs(n, KO_CLR) for n in PARTS] + [dome_cs(KO_CLR)], OpType.Add)


def rounded_open(cs, w):
    """Drop what is narrower than w, round the corners left."""
    return cs.offset(-w / 2, JoinType.Round, circular_segments=32).offset(w / 2, JoinType.Round, circular_segments=32)


def ledge_cs(z):
    """Ledge at height z (it runs into the wall): full below the pockets, cut around the parts above."""
    cs = CrossSection.circle(CASE_R - 1, 360) - CrossSection.circle(LEDGE_R0, 360)
    if z > PCB_BOT - KO_DEPTH:
        cs = rounded_open(cs - keepouts_cs(), LEDGE_MIN)
        cs = cs.offset(-0.03, JoinType.Round, circular_segments=32).offset(0.03, JoinType.Round, circular_segments=32)
        cs = CrossSection.compose([p for p in cs.decompose() if np.abs(p.bounds()).max() > 18.5])   # no loose pillars
    return cs


# ---------- case outer form: one outline per print layer ----------
def flank_r(z):
    """Outer radius of the round body: quarter ellipse from the flat back, vertical band, quarter-ellipse shoulder."""
    if z <= CASE_BOT:
        return R_BACK
    if z <= Z_EQ:
        return R_BACK + (CASE_R - R_BACK) * sqrt(1 - ((Z_EQ - z) / (Z_EQ - CASE_BOT)) ** 2)
    if z <= Z_SH:
        return CASE_R
    u = min(1.0, (z - Z_SH) / SH_B)
    return CASE_R - SH_A * (1 - sqrt(1 - u * u))


def lug_top(y):
    """Top height of a lug (and of the strap shoulder) at |y|: a convex arc down to the tip, the tip rounded."""
    y = np.asarray(y, float)
    y1 = LUG_TIP_Y - TIP_ROUND
    s = np.clip((y - LUG_ROOT_Y) / (y1 - LUG_ROOT_Y), 0, 1)
    top = LUG_TIP_TOP + (LUG_ROOT_TOP - LUG_TIP_TOP) * (1 - s ** LUG_CURVE_P)
    d = np.clip(y - y1, 0, TIP_ROUND)
    return top - (TIP_ROUND - np.sqrt(TIP_ROUND ** 2 - d ** 2))


def lug_under(y):
    """Underside height at |y|: level with the back, then a smoothstep down to the flat foot at the tip."""
    s = np.clip((np.asarray(y, float) - UNDER_Y0) / (LUG_TIP_Y - LUG_FOOT - UNDER_Y0), 0, 1)
    return CASE_BOT - LUG_DROP * (3 * s ** 2 - 2 * s ** 3)


_Y = np.linspace(10.0, LUG_TIP_Y, 4000)
_TOP, _UND = lug_top(_Y), lug_under(_Y)


def y_range(h_top, h_und):
    """|y| from where the underside is at or below h_und to where the top is still at or above h_top."""
    ok = _Y[(_TOP >= h_top) & (_UND <= h_und + 1e-9)]
    return (float(ok[0]), float(ok[-1])) if len(ok) else None


def _lug_plans():
    """[(d, plan of the +x +y lug with its outer edge moved in by d)] for the edge steps; tip corners rounded."""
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
    """Section of the four lugs at height z (None where there are none). Material d inside the outer edge stops FACET - d
    below the top (45 deg facet) and starts above the underside by a quarter circle of UND_R."""
    acc = []
    for d, plan in LUG_PLANS:
        u = max(0.0, 1 - d / UND_R)
        r = y_range(z + max(0.0, FACET - d), z - UND_R * (1 - sqrt(1 - u * u)))
        if r and r[1] > 10.05:
            acc.append(plan ^ rect_cs(0, r[0], 30, r[1]))
    return four(CrossSection.batch_boolean(acc, OpType.Add)) if acc else None


def shoulder_cs(z):
    """Section of the two flush strap shoulders (between the lugs, up to the strap end) at height z."""
    r, out = y_range(z, z), None
    for sign, key in ((1, 12), (-1, 6)):
        if r is None or min(r[1], SHOULDER_Y[key]) <= r[0] + 0.05:
            continue
        s = rect_cs(-LUG_IN_X - 0.5, r[0], LUG_IN_X + 0.5, min(r[1], SHOULDER_Y[key]))
        s = s if sign > 0 else s.mirror([0, 1])
        out = s if out is None else out + s
    return out


def outline_at(z):
    """Outline of the case at height z: round body + lugs blended with R LUG_FILLET + strap shoulders."""
    body = CrossSection.circle(flank_r(z), 240) if z > CASE_BOT else CrossSection()
    lugs = lug_cs(z)
    if lugs is None:
        return body
    plan = (body + lugs).offset(LUG_FILLET, JoinType.Round, circular_segments=96).offset(
        -LUG_FILLET, JoinType.Round, circular_segments=96) if z > CASE_BOT else lugs
    sh = shoulder_cs(z)
    if sh is not None:
        plan = plan + sh
    return plan.simplify(0.004)


def layer_edges(z_top):
    """Print-layer boundaries from the bed to z_top, in units of LAYER (exact binary fractions, so slabs meet)."""
    top, edges = (z_top - Z_BED) / LAYER, [0.0, FIRST / LAYER]
    while edges[-1] + 1 < top - 1e-6:
        edges.append(edges[-1] + 1)
    return edges + [round(top * 1024) / 1024]


def to_z(u):
    return Z_BED + u * LAYER


EDGES = layer_edges(Z_RIM)
OUTLINES = [(a, b, outline_at(to_z((a + b) / 2))) for a, b in zip(EDGES[:-1], EDGES[1:])]


def stack(slabs):
    """[(u0, u1, outline)] in layer units -> one solid in mm."""
    s = [Manifold.extrude(cs, b - a).translate([0, 0, a]) for a, b, cs in slabs if not cs.is_empty()]
    return Manifold.batch_boolean(s, OpType.Add).scale([1, 1, LAYER]).translate([0, 0, Z_BED])


def cradle():
    """PETG under the case: on every layer the outlines of all layers above (up to CRADLE_TOP) minus the case itself, plus
    a pull tab. Crescents thinner than one line are left out."""
    need, out = CrossSection(), []
    tab = rect_cs(-CASE_R - TAB[0], -TAB[1] / 2, -R_BACK, TAB[1] / 2)
    for a, b, cs in reversed(OUTLINES):
        if to_z(a) >= CRADLE_TOP:
            continue
        need = need + cs
        s = need + tab if to_z(b) <= Z_BED + TAB[2] + 1e-6 else need
        s = s - cs
        s = s.offset(-CRADLE_MIN / 2, JoinType.Round, circular_segments=32).offset(CRADLE_MIN / 2, JoinType.Round,
                                                                                   circular_segments=32) - cs
        parts = [p for p in s.decompose() if p.area() > 0.4]
        if parts:
            out.append((a, b, CrossSection.compose(parts)))
    m = stack(out)
    pieces = sorted(m.decompose(), key=lambda p: -p.volume())
    if len(pieces) > 1:
        print(f"  cradle: dropped {len(pieces) - 1} loose sliver(s), {sum(p.volume() for p in pieces[1:]):.2f} mm3")
    return pieces[0]


def case_cutters():
    """Everything cut out of the outer form except the thread (manifolds)."""
    box = lambda cs, z0, z1: Manifold.extrude(cs, z1 - z0).translate([0, 0, z0])
    zk = PCB_BOT - KO_DEPTH
    room = CrossSection.circle(18.5, 360)                  # inside the ledge band, so no edges coincide
    sw = switch_cs(SW_CLR, SW_BACK - 0.8, SW_FRONT + 0.3)
    slot_hw = SLEEVE_D / 2 + 0.5
    cut = {"room": box(room - ledge_cs(0.0), 0, zk + 0.01) + box(room - ledge_cs(PCB_BOT - 0.1), zk, PCB_BOT + 0.01),
           # PCB pocket, step, bore; above the PCB the bore is left 0.3 small: the thread void cuts it. Then the cone
           "bore": to_manifold(revolve_rz([(0, PCB_BOT), (POCKET_R, PCB_BOT), (POCKET_R, STEP_Z - STEP_CH),
                                           (POCKET_R + STEP_CH, STEP_Z), (BORE_R, STEP_Z), (BORE_R, TH_Z0 - 0.1),
                                           (BORE_R - 0.3, TH_Z0 - 0.1), (BORE_R - 0.3, BORE_R - 0.3 - CASE_K),
                                           (R_STEP, Z_RIM), (R_STEP, Z_RIM + 1), (0, Z_RIM + 1)])),
           "switch": box(sw, CASE_BOT + SW_FLOOR, PCB_BOT + 0.01)
                     + box(switch_cs(SW_CLR, SW_BACK - 0.6, SW_BACK + 1.0), CASE_BOT + STUB_FLOOR, 0),
           "slot": box(rect_cs(SW_FRONT, SW_Y - slot_hw, BORE_R, SW_Y + slot_hw), Z_CROWN, STEP_Z + 0.01),
           "hole": to_manifold(teardrop_x(HOLE_D, SW_FRONT, CASE_R + 2, SW_Y, Z_CROWN, HOLE_FLAT)),
           "recess": to_manifold(revolve_x([(RECESS_R, 0), (RECESS_R, RECESS_D / 2), (RECESS_R + 3, RECESS_D / 2 + 3),
                                            (RECESS_R + 3, 0)], SW_Y, Z_CROWN))}
    k = 0
    for sy in (1, -1):
        for x0, x1 in ((LUG_IN_X - 0.5, LUG_TIP_X + 3), (-LUG_TIP_X - 3, -LUG_IN_X + 0.5)):
            cut[f"bar{k}"] = to_manifold(rod_x(BAR_HOLE_D, x0, x1, sy * BAR_Y, BAR_Z))
            k += 1
    return cut


def case_part():
    """Mesh only (no STEP): slab-stack outer form minus the cutters minus the female thread."""
    void = thread_solid(BORE_R, TH_Z0 - 0.15, TH_MAJOR - CASE_K + 0.3)
    return stack(OUTLINES) - Manifold.batch_boolean(list(case_cutters().values()), OpType.Add) - void


# ---------- bezel ----------
def bezel_brep():
    """Bezel without the thread: lip (on the bed), skirt, 45 deg cone, short flank, rounded top, land, crystal recess,
    seat, 45 deg inner cone back down to the lip."""
    r0, r1, h = MALE_R0, REC_R + BEZ_LAND, BEZ_R - CONE_K + BEZ_FLANK_H
    dome = [(r1 + (BEZ_R - r1) * cos(a), h + (BEZ_TOP - h) * sin(a)) for a in np.linspace(0, pi / 2, 16)]
    return revolve_rz([(LIP_IN + LIP_CH, LIP_BOT), (r0 - SKIRT_CH, LIP_BOT), (r0, LIP_BOT + SKIRT_CH), (r0, r0 - CONE_K),
                       (BEZ_R, BEZ_R - CONE_K)] + dome + [(REC_R, BEZ_TOP), (REC_R, CRYSTAL_BOT), (SEAT_R, CRYSTAL_BOT),
                       (LIP_IN, LIP_TOP), (LIP_IN, LIP_BOT + LIP_CH)])


def bezel_part():
    b, r0 = bezel_brep(), MALE_R0
    th = thread_solid(r0 - 0.02, TH_Z0, TH_Z1) - cone_m(r0 - 0.4, r0 - 0.4, TH_Z0 - 1, TH_Z1 + 1)
    th = th ^ cone_m(r0 - SKIRT_CH, r0 - SKIRT_CH + (TH_Z1 - TH_Z0) + 0.5, TH_Z0, TH_Z1 + 0.5)   # 45 deg run-in
    return b, to_manifold(b) + th


# ---------- crown ----------
def crown_part():
    """Crown in its own frame: z = 0 at the cap's inner face, +z outward, the sleeve at z < 0. Straight sides, straight socket."""
    r, zs = CAP_D / 2, SLEEVE_END_R - CAP_R0
    body = revolve_rz([(0, zs), (SLEEVE_D / 2, zs), (SLEEVE_D / 2, 0), (r - 0.1, 0), (r, 0.1), (r, CAP_L - 0.3),
                       (r - 0.3, CAP_L), (0, CAP_L)])
    rc = r + FLUTE_D / 2 - FLUTE_CUT
    fl = [disc(rc * cos(2 * pi * k / CAP_FLUTES), rc * sin(2 * pi * k / CAP_FLUTES), FLUTE_D, -0.01, CAP_L + 1, 32)
          for k in range(CAP_FLUTES)]
    lead, deep = SOCKET_LEAD
    socket = revolve_rz([(0, zs - 1), (SOCKET_D / 2 + lead, zs - 1), (SOCKET_D / 2 + lead, zs), (SOCKET_D / 2, zs + deep),
                         (SOCKET_D / 2, SOCKET_END_R - CAP_R0), (0, SOCKET_END_R - CAP_R0)])
    return body - Compound(fl) - socket


def letter_part():
    """The red Y, flush in the cap's face. It is part of the crown's volume: cut it out of the gray body."""
    return prism(LETTER, CAP_L - LETTER_T, CAP_L)


def crown_assembled(crown, travel=0.0):
    """Crown frame -> case frame (axis along +x at the switch, the Y upright), pushed in by `travel`."""
    return Pos(CAP_R0 - travel, SW_Y, Z_CROWN) * (Rot(0, 90, 0) * (Rot(0, 0, 90) * crown))


def crown_checks(case, body):
    """Crown on the switch: free at full press, and what stops it if it is pushed further."""
    at = lambda t: to_manifold(crown_assembled(crown_part(), t))                                                    # noqa: E731
    for t in (0.0, SW_TRAVEL, SW_TRAVEL + CAP_GAP - 0.02):
        v = overlap(at(t), case), overlap(at(t), body)
        print(f"  crown pressed {t:.2f}: vs case {v[0]:.3f}, vs switch body {v[1]:.3f} mm3")
        assert v[0] < 0.02 and (v[1] < 0.02 or t > SW_TRAVEL), "crown hits something"
    stop = overlap(at(SW_TRAVEL + CAP_GAP + 0.05), case) / 0.05
    print(f"  crown: {SW_TRAVEL + CAP_GAP:.2f} free at rest, {CAP_GAP:.2f} at full press; stop face {stop:.1f} mm2 of the recess")
    assert stop > 3, "the crown has too little stop face in the recess"
    assert -0.02 <= SOCKET_END_R - SW_TIP_R <= 0.05, "the rod should end on the socket's bottom"
    edge = min(CAP_D / 2 - 0.3 - sqrt(x * x + y * y) for x, y in LETTER)
    print(f"  letter: {edge:.2f} of gray around it, {LETTER_T:.2f} deep")
    assert edge >= 0.42, "less than one line of gray around the letter"


def crystal_part():
    return revolve_rz([(0, 0), (CRYSTAL_D / 2, 0), (CRYSTAL_D / 2, CRYSTAL_T), (0, CRYSTAL_T)])


# ---------- context: the watch board ----------
def board():
    """(PCB, switch, everything else on it) at the assembled height."""
    down = lambda cs, h: Manifold.extrude(cs, h).translate([0, 0, PCB_BOT - h])
    pcb = Manifold.cylinder(PCB_T, PCB_R, PCB_R, 360).translate([0, 0, PCB_BOT])
    rod = Manifold.cylinder(SW_TIP_R - SW_FRONT + 0.1, ROD_BASE_D / 2, ROD_TIP_D / 2, 64).rotate([0, 90, 0]).translate(
        [SW_FRONT - 0.1, SW_Y, Z_CROWN])
    sw = down(switch_cs(), HANG_SWITCH) + rod
    octagon = CrossSection.circle(CELL_R, 8).rotate(22.5)
    up = Manifold.cube([7.5, 10.3, RTC_H]).translate([-3.75, -10.76 - 5.15, PCB_TOP])
    rest = [down(part_cs(n), PARTS[n][2]) for n in PARTS] + [down(dome_cs(), DOME_H), down(octagon, HANG_CELL), up]
    return pcb, sw, Manifold.batch_boolean(rest, OpType.Add)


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
    print(f"  {name:10s} {v}status={man.status().name} genus={man.genus():3d} pieces={len(man.decompose())} "
          f"vol={vol:5.2f} cm3 (~{vol * 1.24:4.1f} g)  size {hi[0] - lo[0]:5.2f} x {hi[1] - lo[1]:5.2f} x {hi[2] - lo[2]:5.2f}")
    assert man.status().name == "NoError" and len(man.decompose()) == 1, name


def overlap(a, b):
    return (a ^ b).volume()


def on_layer(z, z0):
    n = (z - z0 - FIRST) / LAYER
    return abs(n - round(n)) < 1e-6


def static_checks():
    for n, z in {"back": CASE_BOT, "floor": 0.0, "ledge": PCB_BOT, "SMD pockets": PCB_BOT - KO_DEPTH, "step": STEP_Z,
                 "switch floor": CASE_BOT + SW_FLOOR, "stub floor": CASE_BOT + STUB_FLOOR}.items():
        assert on_layer(z, Z_BED), f"{n} at {z} is not on a layer boundary"
    assert on_layer(CRYSTAL_BOT, LIP_BOT) and on_layer(BEZ_TOP, LIP_BOT), "bezel seat / top off the layer grid"
    assert LIP_IN > TOP_PADS_R + 0.2, "bezel lip lands on top-side pads"
    assert SEAT_H - RTC_H >= 0.1, "RTC closer than 0.1 to the crystal"
    assert PCB_BOT - HANG_SWITCH - (CASE_BOT + SW_FLOOR) >= 0.2, "switch closer than 0.2 to its floor"
    assert PCB_BOT - HANG_CELL >= 0.2, "cell holder closer than 0.2 to the floor"
    assert LIP_BOT - CLAMP - STEP_Z >= 0.1, "bezel skirt lands on the step"
    assert CASE_R - TH_MAJOR >= 1.2 - 1e-9 and flank_r(TH_MAJOR - CASE_K) - TH_MAJOR >= 1.0, "wall behind the thread"
    assert BEZ_R - REC_R >= 1.0 and LIP_TOP - LIP_BOT >= 1.2 and MALE_R0 - LIP_IN >= 1.4, "bezel walls"
    assert TH_TURNS >= 1.2, "too little thread at full depth"
    assert SLEEVE_END_R - SW_TRAVEL >= SW_FRONT + 0.15, "crown sleeve hits the switch at full press"
    assert (SLEEVE_D - SOCKET_D) / 2 >= 0.55 - 1e-9 and SOCKET_D >= ROD_BASE_D + 0.05 and (HOLE_D - SLEEVE_D) / 2 >= 0.35 - 1e-9, "crown sleeve"
    assert Z_CROWN - CAP_D / 2 > CASE_BOT + 0.2, "crown cap reaches the wrist"
    assert BAR_Z - BAR_HOLE_D / 2 - lug_under(BAR_Y) >= 1.2, "under the spring-bar hole < 1.2"
    assert LUG_TIP_Y - BAR_Y - BAR_HOLE_D / 2 >= 1.0, "spring-bar hole closer than 1.0 to the lug tip"
    thick = BEZ_TOP - CASE_BOT
    print(f"  stack: back {CASE_BOT}, floor 0, switch {PCB_BOT - HANG_SWITCH:.2f} (floor {CASE_BOT + SW_FLOOR:.2f}), cell "
          f"{PCB_BOT - HANG_CELL:.2f}, PCB {PCB_BOT}..{PCB_TOP:.2f}, RTC to {PCB_TOP + RTC_H:.2f}, crystal {CRYSTAL_BOT:.2f}.."
          f"{CRYSTAL_TOP:.2f}, bezel {BEZ_TOP:.2f}, rim {Z_RIM:.2f} -> {thick:.2f} thick (V5 11.37, V3 13.27); feet {Z_BED:.2f}")
    area = (TH_D - TH_CLR) * 2 * pi * (BORE_R + TH_D / 2) * TH_TURNS
    print(f"  thread: P{TH_P}, depth {TH_D}, clearance {TH_CLR}, {TH_TURNS:.2f} turns at full depth, contact {area:.0f} mm2 "
          f"(V3: about 31); wall {CASE_R - TH_MAJOR:.2f}")
    print(f"  crown: axis z {Z_CROWN:.2f}, rod to r {SW_TIP_R:.2f}, {SW_TIP_R - SLEEVE_END_R:.2f} of rod in the socket, cap "
          f"stands {CAP_R0 + CAP_L - CASE_R:.2f} past the case")
    for k, y in SHOULDER_Y.items():
        print(f"  strap {k:2d} o'clock: {STRAP_T[k]} mm end, shoulder y {y:.2f}")
    rim = CrossSection.circle(PCB_R, 360)
    led = (ledge_cs(PCB_BOT - 0.1) - switch_cs(SW_CLR, SW_BACK - 0.8, CASE_R)) ^ rim
    mk2 = None
    for z in (0.3, 1.0, 2.0, 3.0, 4.0, 4.6):
        s = MK2_BODY.slice(z) ^ rim
        s = s - CrossSection.circle(LEDGE_R0, 360)
        mk2 = s if mk2 is None else mk2 ^ s
    a = np.radians(np.arange(0, 360, 1.0))
    dot = lambda t: CrossSection.circle(0.02, 8).translate([17.3 * cos(t), 17.3 * sin(t)])
    cover = np.mean([(led ^ dot(t)).area() > 0.0008 for t in a])
    gaps = [int(round(degrees(t))) for t in a if (led ^ dot(t)).area() <= 0.0008]
    print(f"  ledge: {led.area():.0f} mm2 under the PCB (MK II {mk2.area():.0f}); its rim at r 17.3 is carried over "
          f"{100 * cover:.0f} % of the circle; not at {gaps[0] if gaps else '-'}..{gaps[-1] if gaps else '-'} deg: {gaps}")


def tilt_in_check(M):
    """The rod reaches past the bore, so the PCB goes in tilted, rod first into the wall hole. Search for a collision-free
    way out from the seated pose: tilt about the 12-6 axis (9 o'clock side up) and slide in x / z, best-first on how far the
    rod tip has come back. The cell holder and the SMDs move with the board."""
    obst = M["case"] ^ Manifold.cylinder(20, 21.5, 21.5, 64).translate([0, 0, -5])
    mover = M["pcb"] + M["switch"] + M["parts"]
    px, pz = BORE_R + 0.9, Z_CROWN                               # pivot: on the rod's axis, mid-wall
    step_a, step = 1.0, 0.1

    def pose(i, j, k):
        return mover.translate([-px, 0, -pz]).rotate([0, i * step_a, 0]).translate([px + j * step, 0, pz + k * step])

    def tip_x(i, j):
        a = radians(i * step_a)
        return px + j * step + (SW_TIP_R - px) * cos(a) + ROD_TIP_D / 2 * abs(sin(a))

    def lifts_out(m):
        up = Manifold.batch_boolean([m.translate([0, 0, 0.5 * n]) for n in range(1, 31)], OpType.Add)
        return overlap(up, obst) < 0.01

    seated = overlap(pose(0, 0, 0), obst)
    assert seated < 0.01, f"seated board overlaps the case by {seated:.3f} mm3"
    import heapq
    seen, heap, tested = {(0, 0, 0)}, [(tip_x(0, 0), 0, 0, 0)], 0
    while heap and tested < 12000:
        _, i, j, k = heapq.heappop(heap)
        if tip_x(i, j) < BORE_R - 0.15 and lifts_out(pose(i, j, k)):
            print(f"  PCB tilt-in: free at a tilt of {i * step_a:.0f} deg (board moved {j * step:+.2f} in x, "
                  f"{k * step:+.2f} in z), {tested} poses tested")
            return True
        for di, dj, dk in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
            s = (i + di, j + dj, k + dk)
            if s in seen or not (0 <= s[0] <= 50 and -60 <= s[1] <= 4 and -6 <= s[2] <= 60):
                continue
            seen.add(s)
            tested += 1
            if overlap(pose(*s), obst) < 0.01:
                heapq.heappush(heap, (tip_x(s[0], s[1]) - 0.02 * s[0] - 0.01 * s[2], *s))
    raise AssertionError(f"no collision-free way to tilt the PCB in ({tested} poses tested)")


def unscrew_overlap(bezel, case):
    """Bezel unscrewed by phi (CCW from above) rises phi / 360 * P: the worst overlap with the case on the way."""
    top = case ^ Manifold.cylinder(20, 30, 30, 32).translate([0, 0, PCB_BOT])
    return max(overlap(bezel.rotate([0, 0, phi]).translate([0, 0, TH_P * phi / 360]), top)
               for phi in np.arange(0, 1081, 15))


def assembly_checks(M):
    """M: dict of manifolds in assembled pose."""
    names = ["case", "bezel", "crystal", "pcb", "switch", "parts", "crown"]
    bad = []
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            v = overlap(M[a], M[b])
            if v > 0.02 and {a, b} != {"pcb", "switch"} and {a, b} != {"pcb", "parts"} and {a, b} != {"switch", "crown"}:
                print(f"    {a} x {b}: {v:.3f} mm3 CLASH")
                bad.append((a, b))
    assert not bad, f"clashes: {bad}"
    print("  no clashes between case, bezel, crystal, board, switch, parts under and over the PCB, crown")
    seat = overlap(M["bezel"].translate([0, 0, -CLAMP + 0.01]), M["case"]), overlap(M["bezel"].translate([0, 0, -CLAMP - 0.05]), M["case"])
    lip = overlap(M["bezel"].translate([0, 0, -0.05]), M["pcb"])
    print(f"  bezel: 0.05 lower its lip bites {lip:.1f} mm3 into the PCB (it clamps); its cone meets the case {CLAMP} lower")
    assert lip > 1.0 and seat[0] < 0.05 and seat[1] > 1.0, (lip, seat)
    worst = unscrew_overlap(M["bezel"], M["case"])
    wrong = overlap(M["bezel"].rotate([0, 0, -120]).translate([0, 0, TH_P * 120 / 360]), M["case"])
    hold = max(overlap(M["bezel"].translate([0, 0, dz]), M["case"]) for dz in np.arange(0.3, TH_P, 0.1))
    print(f"  bezel unscrewing 3 turns: worst overlap {worst:.3f} mm3; pulled straight up {hold:.1f}; wrong hand {wrong:.1f}")
    assert worst < 0.05 and wrong > 0.5 and hold > 0.5
    tilt_in_check(M)
    crown_checks(M["case"], M["body"])


def cradle_checks(M):
    case, crad = M["case"], M["cradle"]
    v = overlap(case, crad)
    pull = max(overlap(crad.translate([0, 0, -d]), case) for d in (0.05, 0.2, 0.5, 1, 2, 3, 4))
    foot = case.slice(Z_BED + 0.1)
    print(f"  cradle: {crad.volume() / 1000:.2f} cm3 PETG, up to z {crad.bounding_box()[5]:.2f}; overlap with the case {v:.3f}, "
          f"pulled straight down it catches {pull:.3f} mm3; PLA on the bed: {len(foot.decompose())} feet, {foot.area():.0f} mm2")
    assert v < 0.01 and pull < 0.01 and len(foot.decompose()) == 4


def thin_scan(man, name, w=0.2):
    """Material a 0.4 nozzle can't fill: per layer, cs minus its opening by w. Reports mm3 and where the worst layer is."""
    lo, hi = man.bounding_box()[2], man.bounding_box()[5]
    vol, worst = 0.0, (0.0, 0.0)
    for z in np.arange(lo + FIRST + LAYER / 2, hi, LAYER):
        cs = man.slice(z)
        a = (cs - cs.offset(-w, JoinType.Round, circular_segments=24).offset(w, JoinType.Round, circular_segments=24)).area()
        vol += a * LAYER
        worst = max(worst, (a, z))
    print(f"    thin-feature scan {name:14s} {vol:6.2f} mm3 narrower than {2 * w:.1f} mm, worst layer {worst[0]:.2f} mm2 at z {worst[1]:.2f}")
    return vol


def overhang_scan(man, name, tol=0.03):
    """Material printed over air: per layer, the part of the slice further than one layer height (45 deg) plus tol
    outside the slice below. Reports mm3 and the worst layer. Short bridges (hole roofs) count too."""
    lo, hi = man.bounding_box()[2], man.bounding_box()[5]
    prev, vol, worst = man.slice(lo + FIRST / 2), 0.0, (0.0, 0.0)
    for z in np.arange(lo + FIRST + LAYER / 2, hi, LAYER):
        cs = man.slice(z)
        a = (cs - prev.offset(LAYER + tol, JoinType.Round, circular_segments=24)).area()
        vol += a * LAYER
        worst = max(worst, (a, z))
        prev = cs
    print(f"    overhang scan     {name:14s} {vol:6.2f} mm3 past 45 deg, worst layer {worst[0]:.2f} mm2 at z {worst[1]:.2f}")
    return vol


# ---------- export / plates ----------
def export(man, part, name):
    """STL from the manifold (print orientation), STEP from the B-rep (bezel without the thread; no case STEP)."""
    lo = man.bounding_box()[2]
    assert abs(lo) < 1e-3, f"{name} min Z {lo}"
    write_stl(man, PRINT / f"{name}_{VER}.stl")
    if part is not None:
        export_step(part, str(CAD / f"{name}_{VER}.step"))


def make_plates(prints):
    """One Bambu project for genesis per print job. The case and its cradle keep their common position."""
    sys.path[:0] = [str(Path.home() / ".claude/skills/3d-print")]
    import bambu3mf
    man = {n: m for n, m, _ in prints}
    for key, slots in PLATES.items():
        parts = [(n, man[n], k + 1) for k, (_, _, names) in enumerate(slots) for n in names]
        path = PRINT / f"watch_case_{key}_{VER}.3mf"
        bambu3mf.write(path, path.stem, parts, [c for c, _, _ in slots], settings=SETTINGS, printer="x2d")
        print(f"  {path.name}: " + "; ".join(f"slot {i + 1} {lab}: {', '.join(ns)}" for i, (_, lab, ns) in enumerate(slots)))


# ---------- technical renders ----------
COL = {"case": (0.20, 0.20, 0.23), "bezel": (0.62, 0.63, 0.67), "cradle": (0.95, 0.55, 0.15),
       "crystal": (0.55, 0.75, 0.95), "pcb": (0.10, 0.42, 0.22), "switch": (0.85, 0.15, 0.15), "parts": (0.55, 0.45, 0.75),
       "crown": (0.45, 0.45, 0.50), "strap": (0.45, 0.28, 0.15), "mk2": (0.6, 0.1, 0.6)}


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

    def draw(ax, cs, c, fill=0.35, lw=1.0, ls="-", swap=False):
        for p in cs.to_polygons():
            p = np.vstack([p, p[:1]])
            xy = (p[:, 1], p[:, 0]) if swap else (p[:, 0], p[:, 1])
            ax.plot(*xy, color=c, lw=lw, ls=ls)
            if fill:
                ax.fill(*xy, color=c, alpha=fill, lw=0)

    y0 = lambda m: m.translate([0, -SW_Y, 0]).rotate([-90, 0, 0])      # crown plane -> (x, z)
    at = lambda a: (lambda m: m.rotate([0, 0, -a]).rotate([-90, 0, 0]))  # radial plane at angle a -> (r, z)
    x0 = lambda m: m.translate([-11.7, 0, 0]).rotate([0, 90, 0])        # x = 11.7 plane (through a lug) -> (z, y)
    keys = ("case", "cradle", "bezel", "pcb", "switch", "parts", "crystal", "crown")
    fig = plt.figure(figsize=(21, 13))
    ax = fig.add_subplot(2, 3, 1)
    for k in keys:
        draw(ax, y0(M[k]).slice(0.0), COL[k])
    ax.set_xlim(11, 24); ax.set_ylim(-3.5, 9.5); ax.set_aspect("equal"); ax.grid(alpha=0.3)
    ax.set_title("crown axis: switch (red), crown, PETG cradle (orange)")
    ax = fig.add_subplot(2, 3, 2)
    for k in keys:
        draw(ax, at(80)(M[k]).slice(0.0), COL[k])
    ax.set_xlim(12, 23); ax.set_ylim(-3.5, 9.5); ax.set_aspect("equal"); ax.grid(alpha=0.3)
    ax.set_title("near 12 o'clock (80 deg): ledge, thread, bezel lip on the PCB")
    ax = fig.add_subplot(2, 3, 3)
    for k in keys:
        draw(ax, y0(M[k]).slice(0.0), COL[k])
    ax.set_xlim(-24, 24); ax.set_ylim(-8, 13); ax.set_aspect("equal"); ax.grid(alpha=0.3)
    ax.set_title("full section through 9 and 3 o'clock")
    ax = fig.add_subplot(2, 3, 4)
    draw(ax, M["case"].slice(PCB_BOT - 0.1), COL["case"], 0.55)
    draw(ax, dome_cs(), "tab:orange", 0.6)
    for n in PARTS:
        draw(ax, part_cs(n), "tab:orange", 0.6)
        ax.annotate(n, np.mean(PARTS[n][0], 0), fontsize=7, ha="center", va="center")
    draw(ax, switch_cs(), "tab:red", 0.5)
    draw(ax, CrossSection.circle(PCB_R, 180), "tab:green", 0, 1.2)
    draw(ax, CrossSection.circle(CELL_R, 8).rotate(22.5), "0.6", 0.15)
    ax.set_xlim(-23, 23); ax.set_ylim(-23, 23); ax.set_aspect("equal"); ax.grid(alpha=0.3)
    ax.set_title("PCB ledge from above (dark), parts under the PCB (orange), PCB edge (green)")
    ax = fig.add_subplot(2, 3, 5)
    for k in ("case", "cradle", "bezel"):
        draw(ax, x0(M[k]).slice(0.0), COL[k], swap=True)
    for s in M["straps"]:
        draw(ax, x0(s.translate([3, 0, 0])).slice(0.0), COL["strap"], swap=True)
    draw(ax, x0(MK2_BODY).slice(0.0), COL["mk2"], 0, 0.8, "--", swap=True)
    ax.set_xlim(-30, 30); ax.set_ylim(-6, 13); ax.set_aspect("equal"); ax.grid(alpha=0.3)
    ax.set_title("section x = 11.7 through the lugs (12 o'clock right), MK II dashed")
    ax = fig.add_subplot(2, 3, 6)
    for z, c in ((Z_BED + 0.1, "tab:orange"), (CASE_BOT + 0.04, "0.6"), (0.04, "0.35"), (4.5, "k")):
        draw(ax, M["case"].slice(z), c, 0, 0.9)
    draw(ax, M["cradle"].slice(Z_BED + 0.1), COL["cradle"], 0.2, 0.6)
    ax.set_xlim(-28, 28); ax.set_ylim(-28, 28); ax.set_aspect("equal"); ax.grid(alpha=0.3)
    ax.set_title("top: first layer (orange), back, floor level, z = 4.5 (black)")
    plt.tight_layout()
    plt.savefig(RENDERS / f"render_{VER}.png", dpi=75)
    plt.close(fig)
    cols = len(prints)
    fig = plt.figure(figsize=(3.6 * cols, 6.8))
    for i, (n, m, _) in enumerate(prints):
        for j, elev in enumerate((30, -30)):
            ax = fig.add_subplot(2, cols, j * cols + i + 1, projection="3d")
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
    """All parts in assembled pose: dict of manifolds + B-reps (case and cradle are meshes only)."""
    bez_b, bez_m = bezel_part()
    crown, cry = crown_part(), crystal_part()
    pcb, sw, parts = board()
    M = {"case": case_part(), "cradle": cradle(), "bezel": bez_m, "crystal": to_manifold(Pos(0, 0, CRYSTAL_BOT) * cry),
         "pcb": pcb, "switch": sw, "parts": parts,
         "body": Manifold.extrude(switch_cs(), HANG_SWITCH).translate([0, 0, PCB_BOT - HANG_SWITCH]),
         "crown": to_manifold(crown_assembled(crown)), "letter": to_manifold(crown_assembled(letter_part())),
         "straps": [to_manifold(s) for s in strap_context()], "mk2": MK2_BODY}
    return M, {"bezel": bez_b, "crown": crown, "crystal": cry}


def print_parts(M, B):
    """Print-oriented (name, manifold, B-rep for STEP or None)."""
    out = [("case", M["case"].translate([0, 0, -Z_BED]), None), ("cradle", M["cradle"].translate([0, 0, -Z_BED]), None),
           ("bezel", M["bezel"].translate([0, 0, -LIP_BOT]), Pos(0, 0, -LIP_BOT) * B["bezel"])]     # right way up
    return out


def crown_print():
    """[(name, manifold, B-rep)] of the gray body and the red letter, cap end down."""
    c = [Pos(0, 0, CAP_L) * (Rot(180, 0, 0) * p) for p in (crown_part(), letter_part())]
    whole, y = to_manifold(c[0]), to_manifold(c[1])
    assert abs((whole ^ y).volume() - y.volume()) < 1e-3, "the letter sticks out of the crown"
    return [("crown", whole - y, c[0] - c[1]), ("letter_Y", y, c[1])]


def export_crown():
    sys.path[:0] = [str(Path.home() / ".claude/skills/3d-print")]
    import bambu3mf
    parts = crown_print()
    for n, m, p in parts:
        assert p.is_valid and len(m.decompose()) == 1 and abs(m.bounding_box()[2]) < 1e-3, n
        thin_scan(m, n)
    overhang_scan(parts[0][1] + parts[1][1], "crown")
    name = f"crown_{CROWN_VER}"
    bambu3mf.write(PRINT / f"{name}.3mf", name, [(n, m, k + 1) for k, (n, m, _) in enumerate(parts)], list(CROWN_COLOURS),
                   settings=SETTINGS, printer="x2d")
    export_step(Compound([p for _, _, p in parts]), str(CAD / f"{name}.step"))
    print(f"  {name}.3mf: slot 1 light gray, slot 2 red")


def read_stl(path):
    b = path.read_bytes()
    v = np.frombuffer(b[84:], np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]))["v"].reshape(-1, 3)
    uniq, inv = np.unique(np.round(v, 5), axis=0, return_inverse=True)
    return Manifold(Mesh(vert_properties=uniq.astype(np.float32), tri_verts=inv.reshape(-1, 3).astype(np.uint32)))


if __name__ == "__main__":
    for d in (PRINT, CAD, RENDERS):
        d.mkdir(parents=True, exist_ok=True)
    static_checks()
    if "--crown" in sys.argv:                             # the crown alone, on the case as printed
        case = read_stl(PRINT / f"case_{VER}.stl").translate([0, 0, Z_BED])
        assert case.volume() > 1000, "case STL not readable"
        crown_checks(case, Manifold.extrude(switch_cs(), HANG_SWITCH).translate([0, 0, PCB_BOT - HANG_SWITCH]))
        export_crown()
        sys.exit()
    M, B = build()
    print("parts:")
    for k in ("case", "cradle", "bezel", "crown"):
        report(k, M[k], B.get(k))
    if "--look" not in sys.argv:                          # --look: renders only, skip the slow checks
        print("checks:")
        cradle_checks(M)
        assembly_checks(M)
    prints = print_parts(M, B)
    for n, m, p in prints:
        thin_scan(m, n)
        overhang_scan(m + prints[1][1] if n == "case" else m, n)
        export(m, p, n)
    export_crown()
    make_plates(prints)
    renders(M, prints)
    print(f"wrote render_{VER}.png, render_parts_{VER}.png")
