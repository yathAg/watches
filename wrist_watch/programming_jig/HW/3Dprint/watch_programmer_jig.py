"""Programming jig for the binary wrist watch PCB ("dial"): tray V2, base V5, lid V3, 2x key V1. No screws, nuts, springs or glue:
  TRAY  - holds the programmer board; 4 pegs up through H1-H4; a pair of posts at 12 and at 6 o'clock.
  BASE  - sits on the board and the pegs, guides the pogo pins, centres + keys the dial; two tabs drop in between the posts.
  KEY   - 2 of them: a flat wedge pushed sideways through the posts over each tab holds base + board + tray together.
  LID   - twist-lock clamp ring that pulls the dial down onto the pins.
V1 (2 pieces, base self-tapped from below with 4 screws): archive/V1/ (watch_programmer_jig_V1.py, jig_*_V1.*).
Tray V2, base V5, key V1 (2026-12-29): the two M3 x 10 screws and nuts are gone (user: "can they be avoided?"; there are none in stock).
The lid's pull is small, about 90 gf per pin: 4 N with the four pins needed, 11 N with all twelve. The peg under the switch's button is
0.6 lower, so the button clears it. archive/V5/ has tray V1 and base V4.
Lid V3 (2026-12-28): the dial is 0.96 thick (calipers), not 1.57 as in the gerbers. With lid V2 the pins were compressed only 0.28. The
lip now reaches 0.61 lower, to the dial's real top face, and its tip is slimmer (r 17.5) because it dips into the base's centring band.
Fits base V3 (printed) and V4: neither changed. archive/V4/ has lid V2.
Base V4 (2026-12-22): the watch's side switch is now a C&K PTS647 standing on edge under the dial. Its body is
smaller than the TS11's and stays inside the bore, but its button reaches r 21.2 (TS11: 18.65), so the button slot
runs out to r 21.6. The slot now keys the dial's rotation (the TS11 body pocket did in V3). Drawn on estimates; the
switch as measured on 2026-12-28 fits it (checks()). Not printed yet.
Base V3 (2026-12-08): pin guide holes 1.9 -> 2.0 and flange pockets 2.6 x 0.8 -> 2.8 x 0.9 (the printed V2 holes
took the pins only with pressure, with no room for solder), and a pocket for the TS11 side switch. archive/V3/.

Sources
  Programmer : watches/wrist_watch/programming_jig/HW/PCB/programmer.kicad_pcb (KiCad, y down). Dial silk
               circle centre (127.4318, 103.2808) r 17.62 = jig origin. M3 NPTH H1-H4 (3.2) on r 20.574.
               Board edges are tangent to r 23.25 on the left/top/bottom -> jig OD 46.5.
               Pogo pads: serial row J1-J6 (RTS TXD RXD 3V3 CTS GND, CP2102N) and ISP group J7-J12 (J13).
  Watch PCB  : watches/wrist_watch/instructibles_archive/FLVZX1QJUSNBBNV.zip (EAGLE gerbers): round, D 35.2. Measured 0.96 thick.
               Its back-side pads match both programmer groups (<= 0.05 mm, not mirrored), so the dial
               sits LED side up at 0 deg. Top-side parts nearest the edge: TQFP-32 / SOIC-16 pads reach
               r 16.65, SOIC body r 16.3 x 2.65 tall. Side switch: 2 THT holes at (14.30, +1.143 / -1.397) = 3 o'clock.
  Side switch: C&K PTS647SM70SMTR2 LFS (datasheet Nov 2018), standing on edge on the dial's BACK: body 4.5 x 4.5 x
               2.9. Measured (user, 2026-12-28): hangs 4.66 below the dial, button D 2.22, tip 3.0 past the dial's edge. Its axis,
               2.33 below the dial's back face, is estimated (+-0.08), as in the watch case V6.
  Pogo pins  : Mill-Max 0907-2-15-20-75-14-11-0 (programming_jig/HW/PCB/*.pdf): height 7.493, stroke 1.397,
               plunger D 1.07, barrel D 1.50 up to 5.03, collar D 1.63 up to 0.71, flange D 1.83 x 0.41,
               #75 spring 60 gf @ 0.7 mm (~90 gf at the 0.89 mm used here).
  ESTIMATED  : coin-cell holder assumed < 6 mm tall.

Frame: jig origin = dial centre, +x right, +y toward the programmer's top edge (KiCad -y), z = 0 on the
programmer's top copper. Lid modelled in its LOCKED position. Twist CLOCKWISE (seen from above) to lock.

How it works: the lid lip sets the dial's top face at PCB_TOP, so the pins are compressed PIN_HEIGHT -
PCB_BOT = 0.89 mm (64 % of stroke). Dropped on at the entry slots, the lid sits 0.9 mm higher (pins just
touching); a ramp in each base groove pulls it down while twisting, then the lugs ride 0.3 mm lower
(DETENT) and pop up into the end pocket = click + end stop.
Key: flat on top against the roofs of the two windows, 1:10 taper below that lands on the edge of the base's tab. Pushing it in
closes any gap (+-0.4 mm for +-4 mm of travel) and friction holds it (slope 0.1, PLA on PLA slides from about 0.3).

Print (exported files already oriented, min Z = 0), PLA, 0.2 mm layers, 3-4 walls, no supports:
  jig_tray - floor on the bed, posts up. Window roofs are 3.4 mm bridges.
  jig_base - programmer face on the bed. Flange pockets are tiny bridges, groove roofs 1.0 mm overhangs.
  jig_key  - flat on its side, so its taper lies in the layers. Two needed.
  jig_lid  - top face on the bed, lip and 3 lug tabs up. Lugs are 0.9 mm overhangs. Engraved arrow on the bed face.
Lid lugs are unevenly spaced (fits one way only); the base has flats
facing the J13 / J15 headers so a 2x3 IDC plug clears it, and the lug tabs never sweep over them or the posts.
Hardware: only Mill-Max pogo pins, unsoldered: their spring keeps them on the pads. 4 are enough to upload: J1 RTS, J2 TXD, J3 RXD,
J6 GND. Flange D1.83, guide hole D2.0: a hole printed true lets a pin drop in from above, a tight one takes it from below.
Assembly: programmer board onto the tray's pegs -> base down onto the pegs -> 2 keys in -> pins into the base from above.

    python watch_programmer_jig.py  ->  jig_tray_V2, jig_base_V5, jig_key_V1, jig_lid_V3 (print/*.stl, cad/*.step), renders/preview.png
"""
from math import atan2, cos, degrees, hypot, radians, sin
from pathlib import Path

import numpy as np
from build123d import (Axis, Compound, Polyline, Pos, Rot, chamfer, export_step, export_stl, extrude,
                       make_face, revolve)
from manifold3d import CrossSection, JoinType, Manifold, Mesh

HERE = Path(__file__).parent
SEG = 120

# --- programmer board (KiCad coordinates, mm, y down) ---
ORIGIN = (127.4318, 103.2808)                     # F.SilkS dial circle centre
MOUNT_HOLES = [(127.381, 82.677), (106.807, 103.251), (127.381, 123.825), (147.955, 103.251)]  # H1 H2 H3 H4
PADS_SERIAL = [(113.9698, y) for y in (96.266, 99.06, 101.854, 104.648, 107.442, 110.236)]       # J1..J6
PADS_ISP = [(134.2898, 92.3798), (136.271, 90.424), (136.271, 94.361),                            # J7 J8 J9
            (138.2522, 92.3798), (138.2522, 96.3422), (140.208, 94.361)]                          # J10 J11 J12
HEADERS = {   # 2x3 THT headers (PTH drill file): ISP J13 and serial J15, both at 45 deg
    "J13": [(144.379, 84.46), (146.175, 82.664), (146.175, 86.256), (147.971, 84.46), (147.971, 88.052), (149.767, 86.256)],
    "J15": [(106.152, 121.036), (107.948, 119.24), (107.948, 122.832), (109.744, 121.036), (109.744, 124.628), (111.54, 122.832)]}
PLUG_MARGIN = (2.55, 2.45)                         # 2x3 IDC plug outline beyond the pad grid (rows, columns)
BOARD_EDGES = (104.14, 80.01, 164.084, 126.746)    # Edge.Cuts x0 y0 x1 y1, R1.27 corners
BOARD_T, BOARD_CORNER_R = 1.6, 1.27
USB_C = (158.8599, 107.696)                        # J14 (positions.csv); receptacle opens at the right edge
PTH_PINS = [p for pads in HEADERS.values() for p in pads]                                       # 1.0 drills
USB_SLOTS = [((156.689, 103.376), (157.639, 103.376)), ((156.689, 112.016), (157.639, 112.016)),
             ((160.994, 103.376), (161.694, 103.376)), ((160.994, 112.016), (161.694, 112.016))]  # shell legs

# --- watch PCB ---
PCB_R = 17.6                                       # D 35.2 (gerber job file)
PCB_T = 0.96                                       # calipers, 2026-12-28 (gerber job file: 1.57)

# --- pogo pin (Mill-Max 0907-2-15-20-75-14-11-0) ---
PIN_HEIGHT = 7.493                                 # free height above the pad
PIN_STROKE = 1.397
BARREL_D = 1.50
FLANGE_D, FLANGE_H = 1.83, 0.41
COMPRESS = 0.89                                    # working compression (~2/3 stroke)

# --- stack (z) ---
PCB_BOT = round(PIN_HEIGHT - COMPRESS, 2)          # 6.60 dial back face when locked
PCB_TOP = PCB_BOT + PCB_T                          # 7.56 lip contact plane
Z_TOP = 11.0                                       # base top
LID_GAP = 0.6                                      # base top -> lid plate when locked (> DETENT)
PLATE_T = 2.0

# --- base ---
BASE_R = 23.25                                     # tangent to the programmer's left/top/bottom edges
BORE_R = PCB_R + 0.2                               # centring band around the dial
BAND_TOP = 7.87                                    # printed bases V2-V3 and V4: drawn for a 1.57 dial; lid V3 dips into the band
UPPER_R = 18.2                                     # bore above the band (lip OD + 0.3)
GUIDE_D = 2.0                                      # V2 1.9 took the pins only with pressure (user, 2026-12-08)
POCKET_D, POCKET_H = 2.8, 0.9                      # flange D1.83 + solder fillet pocket (pad is D 2.0); V2 2.6 x 0.8
GUIDE_TOP = 4.8                                    # guide islands top; 1.8 mm below the dial's back
ISLAND_WALL = 1.6                                  # plastic around each guide hole
CHAMFER = 0.4                                      # bed-side edge chamfer

# --- pegs (H1-H4) ---
PEG_D = 3.0                                        # programmer NPTH is 3.2
PEG_TOPS = (3.0, 3.0, 3.0, 2.4)                    # H1..H4, reach into the base; H4 is under the switch's button
SOCKET_D = 3.3
SOCKET_DEEP = 0.4                                  # socket above the peg top

# --- keys: base tab between two tray posts, wedge over it (12 o'clock; the 6 o'clock set is the same turned 180 deg) ---
TAB_W, TAB_T, TAB_R = 8.0, 3.4, 30.2               # base tab: width, thickness, reach from the centre
TAB_EDGE = 0.4                                     # chamfer on its top edges; the key lands on one of them
POST_X, POST_Y = (4.4, 7.9), (25.4, 32.0)          # each post; r >= 25.8, outside the lid's tabs (r 25.1)
POST_TOP = 8.8
WIN_Y, WIN_Z = (27.0, 30.4), (2.2, 6.4)            # window through both posts
WALL_DROP = 0.4                                    # tray under the tab stays this far below the board's top, so the tab presses on the board
KEY_Y = (27.2, 30.2)                               # 3.0 thick
KEY_SLOPE = 0.1
KEY_TIP_X, KEY_GRIP_X = 12.0, (-19.0, -12.4)       # tip end, grip (stops 4.5 before the post)
KEY_GRIP_Z = (1.0, 8.4)

# --- tray (holds the programmer board) ---
TRAY_CLR = 0.3                                     # board -> pocket wall, per side
TRAY_WALL = 2.0
TRAY_GAP = 3.6                                     # under the board: THT pins stick out ~3 mm
TRAY_FLOOR = 2.0
TRAY_Z0 = -BOARD_T - TRAY_GAP - TRAY_FLOOR         # -7.2 tray bottom
LEDGE_W = 1.0                                      # perimeter ledge under the board edge
PTH_RELIEF_D = 3.0                                 # ledge/posts relieved around every through-hole joint
BOSS_D = 9.6                                       # under H1-H4
POST_D = 5.0                                       # support posts under the two pogo groups
USB_CUT_W, USB_CUT_Z = 14.0, -3.5                  # right-wall cut-out for the USB-C plug overmould

# --- side switch under the dial: C&K PTS647 on edge; its button in the slot = rotation key; base V4 ---
# measured with calipers (user, 2026-12-28), same values as watch_case.py V6; only the axis height is estimated (+-0.08)
SW_Y = -0.127                                      # midway between the dial's two switch holes (gerber drill file)
SW_BACK, SW_DEPTH = 14.0, 2.9                      # switch base, base -> body front
SW_W, SW_H = 4.5, 4.66                             # width, hang below the dial back
SW_STEM_D, SW_STEM_Z = 2.22, 2.33                  # button D at its base, axis below the dial's back face
SW_TIP_R = PCB_R + 3.0                             # 20.6
# base V4's openings, drawn on the older estimates (body 14.2..17.1, button D 2.3, tip 21.2). checks() proves the real switch fits
BODY_X, BODY_W = (13.8, 17.5), 5.3                 # body pocket
SLOT_W = 2.8                                       # button slot: 0.29 per side, holds the dial within 0.8 deg
SLOT_END_R = 21.6                                  # 1.65 of wall left outside it
SLOT_Z = 2.6                                       # slot floor; the H4 peg ends 0.2 below it
# --- V2 button notch: only the lid still uses these for its cut-out (as on lid V2) ---
BTN_W = 6.0                                        # width along the PCB edge
BTN_PROUD = 1.5                                    # sticks out past the PCB edge
BTN_H = 3.5                                        # height above the PCB top
BTN_CLR = 0.5                                      # per side
BTN_Z0 = BAND_TOP                                  # notch starts here (button is on the top side)
BTN_R_OUT = PCB_R + BTN_PROUD + 0.4

# --- bayonet (3 lugs on the lid, L-grooves in the base) ---
LOCK_ANGLE = 28.0                                  # twist from entry to locked (clockwise)
LUG_ANGLES = (113.5, 164.5, 319.0)                 # lug centres, locked (deg). Uneven = lid fits one way only;
                                                   # twist sweeps stay clear of the J13/J15 plugs and the ears
SLOT_ANGLES = tuple(a + LOCK_ANGLE for a in LUG_ANGLES)   # entry slot centres (base frame)
LUG_ARC = 6.0                                      # lug length along the circumference
LUG_H = 1.6
LUG_IN = 0.9                                       # radial reach of the lug inside the skirt
GROOVE_DEPTH = 1.0
GROOVE_R = BASE_R - GROOVE_DEPTH                   # 22.25 groove root
LID_CLR = 0.25                                     # skirt inner radius over the base
SKIRT_T = 1.6
LUG_TOP_LOCK = 9.4                                 # lug top = pocket roof when locked
LOCK_DROP = 0.9                                    # entry height above locked (pins just touching)
DETENT = 0.3                                       # extra dip before the pocket
GROOVE_FLOOR = 7.2
SLOT_CLR = 0.5                                     # mm, each side of the lug in slot and pocket

# --- lid ---
LIP_IN = 16.9                                      # clears TQFP/SOIC pads (r 16.65)
LIP_OUT = UPPER_R - 0.3                            # 17.9, above the centring band
LIP_LOW_R = BORE_R - 0.3                           # 17.5, the tip that goes down inside the band (r 17.8)
LIP_STEP_Z = BAND_TOP + DETENT                     # 8.17: the 45 deg step to LIP_OUT starts here and clears the band at the detent
SKIRT_IN = BASE_R + LID_CLR                        # 23.5
LID_R = SKIRT_IN + SKIRT_T                         # 25.1 (lug tabs only)
LID_PLATE_R = 22.2                                 # round plate: inside the J13/J15 plug keep-outs
TAB_MARGIN = 1.5                                   # deg, tab beyond the lug each side
PLATE_Z0 = Z_TOP + LID_GAP
PLATE_Z1 = PLATE_Z0 + PLATE_T
LUG_Z0 = LUG_TOP_LOCK - LUG_H                      # 7.8 skirt bottom
BTN_CUT_R = BTN_R_OUT + 0.5                        # lid cut-out clears the button through the twist
ENGRAVE = 0.6

PRINT, CAD = HERE / "print", HERE / "cad"
OUT_BASE, OUT_LID, OUT_TRAY, OUT_KEY = PRINT / "jig_base_V5", PRINT / "jig_lid_V3", PRINT / "jig_tray_V2", PRINT / "jig_key_V1"  # .step in CAD
OUT_PNG = HERE / "renders" / "preview.png"


# ---------- helpers ----------
def to_jig(p):
    """KiCad (y down) -> jig frame."""
    return (p[0] - ORIGIN[0], -(p[1] - ORIGIN[1]))


def face_from_xy(pts):
    return make_face(Polyline(*[(x, y, 0) for x, y in pts], close=True))


def prism(pts, z0, z1):
    return Pos(0, 0, z0) * extrude(face_from_xy(pts), z1 - z0)


def sector(r0, r1, a0, a1, z0, z1):
    """Annular sector, angles in degrees (a0 < a1)."""
    n = max(3, int(abs(a1 - a0) / 1.5) + 2)
    ang = np.radians(np.linspace(a0, a1, n))
    pts = [(r1 * cos(a), r1 * sin(a)) for a in ang] + [(r0 * cos(a), r0 * sin(a)) for a in ang[::-1]]
    return prism(pts, z0, z1)


def prism_xz(pts, y0, y1):
    """Outline in x, z pushed along y."""
    return Rot(90, 0, 0) * prism(pts, -y1, -y0)


def both(part):
    """At 12 and at 6 o'clock."""
    return [part, Rot(0, 0, 180) * part]


def disc(x, y, d, z0, z1, n=48):
    ang = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return prism([(x + d / 2 * cos(a), y + d / 2 * sin(a)) for a in ang], z0, z1)


def revolve_rz(profile):
    return revolve(make_face(Polyline(*[(r, 0, z) for r, z in profile], close=True)), Axis.Z)


def hull_pts(circles):
    """2D convex hull of circles [(x, y, r)] -> outline points (via manifold CrossSection)."""
    cs = CrossSection.batch_hull([CrossSection.circle(r, 48).translate((x, y)) for x, y, r in circles])
    return [tuple(p) for p in cs.to_polygons()[0]]


def ang_w(length, r):
    return degrees(length / r)


def plug_keepout(pads, margin=PLUG_MARGIN, n=60):
    """Sample points of a 2x3 IDC plug outline (jig frame) around the header pads."""
    P = np.array([to_jig(p) for p in pads])
    c = P.mean(0)
    u = (P[1] - P[0]) / np.linalg.norm(P[1] - P[0])
    v = (P[2] - P[0]) / np.linalg.norm(P[2] - P[0])
    pu, pv = (P - c) @ u, (P - c) @ v
    return np.array([c + a * u + b * v for a in np.linspace(pu.min() - margin[0], pu.max() + margin[0], n)
                     for b in np.linspace(pv.min() - margin[1], pv.max() + margin[1], n)])


# ---------- geometry ----------
pins_serial = [to_jig(p) for p in PADS_SERIAL]
pins_isp = [to_jig(p) for p in PADS_ISP]
pins = pins_serial + pins_isp
holes = [to_jig(p) for p in MOUNT_HOLES]
pegs = holes
LUG_W = ang_w(LUG_ARC, BASE_R)                     # lug angular width
SLOT_HW = LUG_W / 2 + ang_w(SLOT_CLR, BASE_R)
BTN_HW = ang_w(BTN_W / 2 + BTN_CLR, PCB_R)
TAB_HW = LUG_W / 2 + TAB_MARGIN
KEEPOUTS = {k: plug_keepout(v) for k, v in HEADERS.items()}
FLATS = {k: (atan2(*k_.mean(0)[::-1]), (k_ @ (k_.mean(0) / np.linalg.norm(k_.mean(0)))).min() - 0.3)
         for k, k_ in KEEPOUTS.items()}             # header direction (rad), flat distance from centre


def roof(theta, t0):
    """Groove roof z at base angle theta for the groove whose slot is centred at t0."""
    lock_c = t0 - LOCK_ANGLE
    pocket_hi = lock_c + LUG_W / 2 + ang_w(0.3, BASE_R)
    ramp_hi = t0 - SLOT_HW
    if theta <= pocket_hi:
        return LUG_TOP_LOCK
    f = (theta - pocket_hi) / (ramp_hi - pocket_hi)
    return LUG_TOP_LOCK - DETENT + f * (LOCK_DROP + DETENT)


def switch_cuts():
    """Pocket for the PTS647 body (inside the bore: it only trims a guide island if one is near) and a slot for
    its button, open to the top so the dial drops straight in. The slot is what keys the dial's rotation."""
    z_body = -1.0                                   # through: nothing on the programmer under it (KiCad)
    (x0, x1), h = BODY_X, BODY_W / 2
    body = prism([(x0, SW_Y - h), (x1, SW_Y - h), (x1, SW_Y + h), (x0, SW_Y + h)], z_body, Z_TOP + 1)
    hw = SLOT_W / 2
    stem = prism([(BORE_R - 1.0, SW_Y - hw), (SLOT_END_R, SW_Y - hw), (SLOT_END_R, SW_Y + hw),
                  (BORE_R - 1.0, SW_Y + hw)], SLOT_Z, Z_TOP + 1)
    return [body, stem]


def base_part():
    body = revolve_rz([(BORE_R + CHAMFER, 0), (BASE_R - CHAMFER, 0), (BASE_R, CHAMFER),
                       (BASE_R, Z_TOP - 0.6), (BASE_R - 0.6, Z_TOP), (UPPER_R + 0.4, Z_TOP),
                       (UPPER_R, Z_TOP - 0.4), (UPPER_R, BAND_TOP), (BORE_R + 0.2, BAND_TOP),
                       (BORE_R, BAND_TOP - 0.2), (BORE_R, CHAMFER)])
    # tabs for the keys: from the ring out between the tray's posts
    w, c = TAB_W / 2, TAB_EDGE
    tab = prism_xz([(-w, 0), (w, 0), (w, TAB_T - c), (w - c, TAB_T), (-w + c, TAB_T), (-w, TAB_T - c)], BASE_R - 2.5, TAB_R)
    body = body + Compound(both(tab))
    # guide islands, each merged into the wall
    r_isl = GUIDE_D / 2 + ISLAND_WALL
    row = [(x, y, r_isl) for x, y in pins_serial] + [(-BORE_R - 0.5, y, r_isl) for _, y in pins_serial[::5]]
    cx, cy = np.mean([p[0] for p in pins_isp]), np.mean([p[1] for p in pins_isp])
    a = atan2(cy, cx)
    isp = [(x, y, r_isl) for x, y in pins_isp] + [((BORE_R + 0.5) * cos(a + s), (BORE_R + 0.5) * sin(a + s), 3.0)
                                                  for s in (-0.12, 0.12)]
    body = body + prism(hull_pts(row), 0, GUIDE_TOP) + prism(hull_pts(isp), 0, GUIDE_TOP)
    cuts = []
    for x, y in pins:
        cuts += [disc(x, y, GUIDE_D, -1, GUIDE_TOP + 1, 64), disc(x, y, POCKET_D, -1, POCKET_H, 64)]
    for (x, y), top in zip(pegs, PEG_TOPS):         # sockets for the tray pegs
        cuts.append(disc(x, y, SOCKET_D, -1, top + SOCKET_DEEP, 48))
    # side switch (PTS647 under the dial): body pocket, and the button slot through the wall = rotation key at 0 deg
    cuts += switch_cuts()
    # bayonet: entry slot + ramped groove (1 deg steps; prints in 0.2 mm layers anyway)
    for t0 in SLOT_ANGLES:
        cuts.append(sector(GROOVE_R, BASE_R + 1, t0 - SLOT_HW, t0 + SLOT_HW, GROOVE_FLOOR, Z_TOP + 1))
        end = t0 - LOCK_ANGLE - SLOT_HW
        edges = np.arange(end, t0 - SLOT_HW, 1.0).tolist() + [t0 - SLOT_HW + 0.01]
        for a0, a1 in zip(edges[:-1], edges[1:]):
            cuts.append(sector(GROOVE_R, BASE_R + 1, a0, a1 + 0.01, GROOVE_FLOOR, roof(a0, t0)))
        # alignment tick below the slot (outer wall)
        cuts.append(sector(BASE_R - 0.5, BASE_R + 1, t0 - 1.0, t0 + 1.0, 1.0, GROOVE_FLOOR - 1.2))
    # flats facing J13 / J15 so a plugged-in IDC cable clears the base
    for a, d in FLATS.values():
        u, v = np.array([cos(a), sin(a)]), np.array([-sin(a), cos(a)])
        pts = [tuple(d * u + s * v) for s in (-30, 30)] + [tuple((d + 10) * u + s * v) for s in (30, -30)]
        cuts.append(prism(pts, -1, Z_TOP + 1))
    return body - Compound(cuts)


def lid_part():
    body = revolve_rz([(LIP_IN, PCB_TOP), (LIP_LOW_R, PCB_TOP), (LIP_LOW_R, LIP_STEP_Z),
                       (LIP_OUT, LIP_STEP_Z + LIP_OUT - LIP_LOW_R), (LIP_OUT, PLATE_Z0),
                       (LID_PLATE_R, PLATE_Z0), (LID_PLATE_R, PLATE_Z1 - CHAMFER),
                       (LID_PLATE_R - CHAMFER, PLATE_Z1), (LIP_IN + CHAMFER, PLATE_Z1), (LIP_IN, PLATE_Z1 - CHAMFER)])
    lugs, cuts = [], []
    for c in LUG_ANGLES:                            # lug centres in the locked lid frame
        lugs += [sector(LID_PLATE_R - 0.5, LID_R, c - TAB_HW, c + TAB_HW, PLATE_Z0, PLATE_Z1),   # plate tab
                 sector(SKIRT_IN, LID_R, c - TAB_HW, c + TAB_HW, LUG_Z0, PLATE_Z0 + 0.01),      # skirt
                 sector(SKIRT_IN - LUG_IN, SKIRT_IN + 0.2, c - LUG_W / 2, c + LUG_W / 2, LUG_Z0, LUG_TOP_LOCK)]
        cuts.append(sector(LID_R - 0.5, LID_R + 1, c - 1.0, c + 1.0, LUG_Z0 - 1, PLATE_Z1 + 1))  # tick
    body = body + Compound(lugs)
    # button cut-out: lip + inner plate over the button for the whole twist
    m = 3.0
    cuts.append(sector(LIP_IN - 1, BTN_CUT_R, -LOCK_ANGLE - BTN_HW - m, BTN_HW + m, PCB_TOP - 1, PLATE_Z1 + 1))
    # engraved clockwise arrow on the top face (left side)
    ra, w = (LIP_IN + LID_PLATE_R) / 2, 1.2
    a_tail, a_head = 160.0, 115.0
    cuts.append(sector(ra - w / 2, ra + w / 2, a_head, a_tail, PLATE_Z1 - ENGRAVE, PLATE_Z1 + 1))
    h = radians(a_head)
    tip = (ra * cos(h - 0.13), ra * sin(h - 0.13))
    b1 = ((ra - 1.8) * cos(h + 0.02), (ra - 1.8) * sin(h + 0.02))
    b2 = ((ra + 1.8) * cos(h + 0.02), (ra + 1.8) * sin(h + 0.02))
    cuts.append(prism([tip, b2, b1], PLATE_Z1 - ENGRAVE, PLATE_Z1 + 1))
    return body - Compound(cuts)


def board_cs(grow=0.0):
    """Programmer outline (jig frame) grown by `grow`, as a manifold CrossSection."""
    x0, y1 = to_jig(BOARD_EDGES[:2])
    x1, y0 = to_jig(BOARD_EDGES[2:])
    r = BOARD_CORNER_R
    cs = CrossSection.square((x1 - x0 - 2 * r, y1 - y0 - 2 * r)).translate((x0 + r, y0 + r))
    return cs.offset(r + grow, JoinType.Round, circular_segments=SEG)


def cs_pts(cs):
    return [tuple(p) for p in cs.to_polygons()[0]]


def key_bottom(x):
    """Underside of the key at x: on the tab's top edge at the grip side, 1:10."""
    return TAB_T - KEY_SLOPE * (-(TAB_W / 2 - TAB_EDGE) - x)


def key_part():
    """The 12 o'clock key, pushed in to its nominal place."""
    (g0, g1), (z0, z1), top, c = KEY_GRIP_X, KEY_GRIP_Z, WIN_Z[1], 1.0
    return prism_xz([(g0 + c, z0), (g1, z0), (g1, key_bottom(g1)), (KEY_TIP_X - 0.6, key_bottom(KEY_TIP_X)), (KEY_TIP_X, key_bottom(KEY_TIP_X) + 0.4),
                     (KEY_TIP_X, top - 0.4), (KEY_TIP_X - 0.6, top), (g1, top), (g1, z1), (g0 + c, z1), (g0, z1 - c), (g0, z0 + c)], *KEY_Y)


def tray_part():
    z_floor, z_board = TRAY_Z0 + TRAY_FLOOR, -BOARD_T
    foot = CrossSection.square((2 * POST_X[1], POST_Y[1] - 20)).translate((-POST_X[1], 20))      # under the posts, 12 and 6 o'clock
    outer = prism(cs_pts(board_cs(TRAY_CLR + TRAY_WALL) + foot + foot.rotate(180)), TRAY_Z0, 0)
    outer = chamfer(outer.edges().group_by(Axis.Z)[0], CHAMFER)
    pocket = board_cs(TRAY_CLR)
    body = outer - prism(cs_pts(pocket), z_floor, 1)
    # supports up to the board's underside: perimeter ledge, bosses under H1-H4, posts under the pogo groups
    ledge = pocket - pocket.offset(-LEDGE_W - TRAY_CLR, JoinType.Round, circular_segments=SEG)
    sup = [prism(p, z_floor - 0.01, z_board) for p in ([tuple(q) for q in poly] for poly in ledge.to_polygons())]
    ledge_part = sup[0]
    for s in sup[1:]:                                # outer loop minus inner loop
        ledge_part = ledge_part - s if s.volume < ledge_part.volume else s - ledge_part
    groups = [np.mean(pins_serial, 0), np.mean(pins_isp, 0)]
    supports = ledge_part + Compound([disc(x, y, BOSS_D, z_floor - 0.01, z_board, SEG) for x, y in holes] +
                                     [disc(x, y, POST_D, z_floor - 0.01, z_board, 64) for x, y in groups])
    relief = [disc(*to_jig(p), PTH_RELIEF_D, z_floor + 0.01, z_board + 1, 32) for p in PTH_PINS]
    for a, b in USB_SLOTS:
        relief += [disc(*to_jig(a), PTH_RELIEF_D + 0.6, z_floor + 0.01, z_board + 1, 32),
                   disc(*to_jig(b), PTH_RELIEF_D + 0.6, z_floor + 0.01, z_board + 1, 32)]
    body = body + (supports - Compound(relief))
    # pegs through H1-H4 into the base sockets (0.3 mm tip chamfer)
    for (x, y), top in zip(pegs, PEG_TOPS):
        body = body + Pos(x, y, 0) * revolve_rz([(0, z_board - 0.01), (PEG_D / 2, z_board - 0.01),
                                                 (PEG_D / 2, top - 0.3), (PEG_D / 2 - 0.3, top), (0, top)])
    # posts for the keys
    (x0, x1), (y0, y1) = POST_X, POST_Y
    rect = lambda a, b, c, d: [(a, c), (b, c), (b, d), (a, d)]                                                        # noqa: E731
    post = prism(rect(x0, x1, y0, y1), -1, POST_TOP) + prism(rect(-x1, -x0, y0, y1), -1, POST_TOP)
    body = body + Compound(both(post))
    cuts = both(prism(rect(-x1 - 1, x1 + 1, *WIN_Y), *WIN_Z)) + both(prism(rect(-x0, x0, BASE_R - 1, y1 + 1), -WALL_DROP, POST_TOP + 1))
    ux, uy = to_jig(USB_C)                           # USB-C plug overmould
    cuts.append(prism([(ux, uy - USB_CUT_W / 2), (ux + 20, uy - USB_CUT_W / 2), (ux + 20, uy + USB_CUT_W / 2),
                       (ux, uy + USB_CUT_W / 2)], USB_CUT_Z, 1))
    return body - Compound(cuts)


# ---------- checks / export / preview ----------
def to_manifold(part, tol=0.02):
    """B-rep -> watertight Manifold (tessellation duplicates vertices along face seams: weld them)."""
    v, t = part.tessellate(tol, 0.2)
    v = np.array([[p.X, p.Y, p.Z] for p in v])
    uniq, inv = np.unique(np.round(v, 5), axis=0, return_inverse=True)
    tri = inv.reshape(-1)[np.asarray(t)]
    tri = tri[(tri[:, 0] != tri[:, 1]) & (tri[:, 1] != tri[:, 2]) & (tri[:, 0] != tri[:, 2])]
    man = Manifold(Mesh(vert_properties=uniq.astype(np.float32), tri_verts=tri.astype(np.uint32)))
    assert man.status().name == "NoError", man.status()
    return man


def valid(part):
    iv = part.is_valid
    return iv() if callable(iv) else iv


def report(name, part, man):
    bb = part.bounding_box()
    vol = part.volume / 1000
    print(f"{name}: valid={valid(part)} genus={man.genus()} vol={vol:.2f} cm3 "
          f"(~{vol * 1.24 * 0.8:.1f} g PLA) size {bb.size.X:.2f} x {bb.size.Y:.2f} x {bb.size.Z:.2f}")


def checks():
    pin_r = [hypot(*p) for p in pins]
    for x, y in pegs:
        r = hypot(x, y)
        assert min(r - SOCKET_D / 2 - BORE_R, BASE_R - r - SOCKET_D / 2) >= 0.9, "peg socket wall < 0.9"
    assert TAB_R - KEY_Y[1] >= -1e-9 and WIN_Y[0] - POST_Y[0] >= 1.6 - 1e-9 and POST_Y[1] - WIN_Y[1] >= 1.6 - 1e-9 and POST_TOP - WIN_Z[1] >= 2
    assert hypot(POST_X[0], POST_Y[0]) >= LID_R + 0.4, "posts in the way of the lid's tabs"
    reach = 4.0                                     # the key may stop this much earlier or later
    assert key_bottom(-POST_X[1] - reach) >= WIN_Z[0] + 0.2 and KEY_GRIP_X[1] + reach <= -POST_X[1] and KEY_TIP_X - reach >= POST_X[1]
    box = np.array([[KEY_GRIP_X[0] - 1, POST_Y[0] - 0.5], [KEY_TIP_X + reach, POST_Y[1]]])
    for k in KEEPOUTS.values():                     # plugs on J13 / J15 vs posts and keys
        for q in (k, -k):
            assert not ((q >= box[0]) & (q <= box[1])).all(1).any(), "a key or post hits a header plug"
    print(f"keys: tab {TAB_W} x {TAB_T}, {WIN_Z[1] - TAB_T:.1f} of key over its edge, {KEY_SLOPE * reach:.1f} mm of height either way for {reach:.0f} mm of travel; "
          f"pull {len(pins) * 0.09 * 9.81:.0f} N with all pins, {4 * 0.09 * 9.81:.0f} N with four")
    assert max(pin_r) + GUIDE_D / 2 + 1.0 < BORE_R, "guide hole too close to the bore"
    web = min(hypot(a[0] - b[0], a[1] - b[1]) for i, a in enumerate(pins) for b in pins[i + 1:]) - GUIDE_D
    assert web >= 0.6, f"web between guide holes {web:.2f} < 0.6"
    # switch pocket vs the pin guides; the button passes over the H4 peg and stays inside the base wall
    for x, y in pins:
        dx = max(BODY_X[0] - x, 0, x - BODY_X[1])
        dy = max(SW_Y - BODY_W / 2 - y, 0, y - (SW_Y + BODY_W / 2))
        assert hypot(dx, dy) >= GUIDE_D / 2 + 0.8, f"switch pocket too close to the pin at ({x:.1f}, {y:.1f})"
    assert min(SW_BACK - BODY_X[0], BODY_X[1] - SW_BACK - SW_DEPTH, (BODY_W - SW_W) / 2) >= 0.19, "switch body vs its pocket"
    assert (SLOT_W - SW_STEM_D) / 2 >= 0.2 and SLOT_END_R - SW_TIP_R >= 0.3, "button vs its slot"
    stem_bot = PCB_BOT - SW_STEM_Z - SW_STEM_D / 2
    assert stem_bot - DETENT - 0.08 - PEG_TOPS[3] >= 0.3, "the button touches the H4 peg at the click"
    assert stem_bot - DETENT - 0.08 - SLOT_Z >= 0.15 and SLOT_Z >= 2.0, "button slot floor"
    assert BASE_R - SLOT_END_R >= 1.5, "wall outside the button slot < 1.5"
    assert PCB_BOT - SW_H >= 0.4, "switch body touches the programmer"
    a_slot = degrees(atan2(SW_Y - SLOT_W / 2, SLOT_END_R)) % 360        # slot corner nearest the groove
    a_groove = max(a + SLOT_HW for a in SLOT_ANGLES if a + SLOT_HW < 360)            # entry slot edge below 0 deg
    neck = hypot(GROOVE_R * cos(radians(a_groove)) - SLOT_END_R,
                 GROOVE_R * sin(radians(a_groove)) - (SW_Y - SLOT_W / 2))
    assert neck >= 0.5, f"neck between the button slot and the lid entry slot {neck:.2f} < 0.5"
    print(f"guide holes D{GUIDE_D} (web {web:.2f}), flange pockets D{POCKET_D} x {POCKET_H}; "
          f"switch body bottom z {PCB_BOT - SW_H:.2f}, button tip r {SW_TIP_R:.2f}, slot to r {SLOT_END_R:.2f} "
          f"from z {SLOT_Z}, button bottom z {stem_bot:.2f} over the H4 peg top {PEG_TOPS[3]}; neck to the lid entry slot "
          f"{neck:.2f} (slot edge {a_slot:.1f} deg, entry slot edge {a_groove:.1f} deg)")
    # angular keep-outs for the lid tabs (r 22.2-25.1, z >= 7.5) and the base grooves (r 22.25-24.25)
    def ang_span(pts, r_lo):
        pts = pts[np.hypot(pts[:, 0], pts[:, 1]) >= r_lo]
        a = np.degrees(np.arctan2(pts[:, 1], pts[:, 0])) % 360
        return a
    circ = lambda x, y, r: np.array([(x + rr * cos(t), y + rr * sin(t)) for rr in np.linspace(0, r, 8)
                                     for t in np.linspace(0, 2 * np.pi, 90)])
    for c in LUG_ANGLES:
        g_lo, g_hi = c - SLOT_HW - 1.0, c + LOCK_ANGLE + SLOT_HW + 1.0
        inside = lambda a, lo, hi: (((a - lo) % 360) <= hi - lo).any()
        sock = np.vstack([circ(x, y, SOCKET_D / 2) for x, y in pegs[:1] + pegs[2:3]])
        assert not inside(ang_span(sock, GROOVE_R), g_lo, g_hi), f"groove {c} over a socket"
    assert LUG_TOP_LOCK - LUG_H - DETENT > GROOVE_FLOOR, "lug hits groove floor at the detent"
    assert COMPRESS + DETENT < PIN_STROKE, "pins bottom out at the detent"
    assert LID_GAP - DETENT >= 0.2, "lid plate hits the base top at the detent"
    assert Z_TOP - (LUG_TOP_LOCK + LOCK_DROP) >= 0.6, "groove roof wall too thin at the slot"
    for name, k in KEEPOUTS.items():               # lug-tab twist sweeps vs the header plugs
        ang = np.degrees(np.arctan2(k[:, 1], k[:, 0])) % 360
        near = np.hypot(k[:, 0], k[:, 1]) < LID_R + 0.5
        for c in LUG_ANGLES:
            lo, hi = c - TAB_HW - 1.5, c + LOCK_ANGLE + TAB_HW + 1.5
            assert not (((ang[near] - lo) % 360) <= hi - lo).any(), f"lug tab {c} sweeps over {name}"
        assert np.hypot(k[:, 0], k[:, 1]).min() > LID_PLATE_R + 0.2, f"lid plate hits {name} plug"
    for a, d in FLATS.values():
        for t0 in SLOT_ANGLES:                      # grooves must not run into the flats
            half = degrees(np.arccos(min(1, d / BASE_R)))
            gap = abs((degrees(a) - (t0 - LOCK_ANGLE / 2) + 180) % 360 - 180)
            assert gap > half + LOCK_ANGLE / 2 + SLOT_HW + 2, f"groove at {t0} hits a flat"
    print("flats", {k: (round(degrees(a), 1), round(d, 2)) for k, (a, d) in FLATS.items()})
    print(f"stack: dial back {PCB_BOT:.2f}, top {PCB_TOP:.2f}; pins {COMPRESS:.2f} mm locked, "
          f"{COMPRESS + DETENT:.2f} at detent, {COMPRESS - LOCK_DROP:+.2f} at entry (stroke {PIN_STROKE})")
    print(f"lug {LUG_W:.1f} deg, twist {LOCK_ANGLE} deg; pin radii {min(pin_r):.2f}..{max(pin_r):.2f}")


def lid_sweep(lid_m, base_m, name):
    """The whole twist, from the entry slots to locked: the lid rides on the groove roofs and must touch nothing else."""
    worst, low = 0.0, 0.0
    for phi in np.arange(0.0, LOCK_ANGLE + 0.01, 1.0):
        dz = min(roof(t0 - LOCK_ANGLE + phi + d, t0) for t0 in SLOT_ANGLES for d in np.linspace(-LUG_W / 2, LUG_W / 2, 9)) - LUG_TOP_LOCK
        dz = LOCK_DROP if phi > LOCK_ANGLE - 0.5 else dz - 0.02            # at the slots it is dropped in; else 0.02 below the roof
        worst, low = max(worst, (lid_m.rotate([0, 0, phi]).translate([0, 0, dz]) ^ base_m).volume()), min(low, dz)
    lift = (lid_m.translate([0, 0, 0.1]) ^ base_m).volume()
    print(f"lid on {name}: twist 0..{LOCK_ANGLE:.0f} deg, worst overlap {worst:.3f} mm3 (lowest {low:+.2f}); locked and lifted 0.1 the lugs catch {lift:.1f} mm3")
    assert worst < 0.2 and lift > 0.5, f"lid vs {name}"


def key_checks(tray_m, base_m, key_m):
    keys = key_m + key_m.rotate([0, 0, 180])
    vol = lambda a, b: (a ^ b).volume()                                                                              # noqa: E731
    drop = max(vol(base_m.translate([0, 0, dz]), tray_m) for dz in np.arange(0, 12.1, 0.5))
    assert drop < 0.01, f"base does not drop straight in: {drop:.2f}"
    seat = vol(keys, tray_m + base_m)
    slide = max(vol(key_m.translate([-dx, 0, 0]), tray_m + base_m) for dx in np.arange(0, 36, 1.5))
    tight, lift = vol(key_m.translate([2, 0, 0]), base_m), vol(base_m.translate([0, 0, 0.1]), keys)
    print(f"keys: base drops in with {drop:.3f} mm3 overlap; key in place {seat:.3f}, sliding in {slide:.3f}; 2 mm further it bites {tight:.2f} mm3 "
          f"into the tab; base lifted 0.1 hits the keys with {lift:.2f} mm3")
    assert seat < 0.05 and slide < 0.05 and tight > 0.1 and lift > 0.1


def load_stl(path):
    d = np.fromfile(path, dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]), offset=84)["v"].reshape(-1, 3)
    v, i = np.unique(np.round(d, 5), axis=0, return_inverse=True)
    t = i.reshape(-1, 3)
    t = t[(t[:, 0] != t[:, 1]) & (t[:, 1] != t[:, 2]) & (t[:, 0] != t[:, 2])]
    m = Manifold(Mesh(vert_properties=v.astype(np.float32), tri_verts=t.astype(np.uint32)))
    assert m.status().name == "NoError", (path, m.status())
    return m


def preview(base_m, lid_m, tray_m, key_m):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection

    def add_mesh(ax, man, color, dz=0.0):
        m = man.to_mesh()
        v = np.asarray(m.vert_properties)[:, :3] + [0, 0, dz]
        tri = v[np.asarray(m.tri_verts)]
        n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
        shade = 0.45 + 0.55 * np.clip(n @ np.array([0.3, -0.4, 0.85]), 0, 1)
        ax.add_collection3d(Poly3DCollection(tri, facecolors=np.outer(shade, color), edgecolors="none"))

    def polys(ax, cs, **kw):
        for p in cs.to_polygons():
            p = np.vstack([p, p[:1]])
            ax.plot(p[:, 0], p[:, 1], **kw)

    fig = plt.figure(figsize=(18, 11))
    views = [("base", base_m, 0, (35, -60)), ("lid (locked, lifted 12 mm)", lid_m, 12, (35, -60)),
             ("tray", tray_m, 0, (40, -60))]
    for i, (title, man, dz, (el, az)) in enumerate(views):
        ax = fig.add_subplot(2, 3, i + 1, projection="3d")
        add_mesh(ax, man, np.array([0.35, 0.55, 0.85]) if "lid" in title else np.array([0.8, 0.8, 0.82]), dz)
        if title == "base":
            add_mesh(ax, lid_m, np.array([0.35, 0.55, 0.85]), 14)
        lim = (-26, 38) if title == "tray" else (-26, 26)
        ax.set_xlim(*lim); ax.set_ylim(lim[0], lim[1] - (12 if title == "tray" else 0))
        ax.set_zlim(-10, 42 if title == "base" else 30)
        ax.set_box_aspect((1, 1, 0.9)); ax.view_init(el, az); ax.set_title(title); ax.set_axis_off()
    # top view: base section at z=3 and z=9.5 + pins + pilots + dial
    ax = fig.add_subplot(2, 3, 4)
    polys(ax, base_m.slice(3.0), color="k", lw=0.8)
    polys(ax, base_m.slice(9.6), color="tab:orange", lw=0.8)
    polys(ax, lid_m.slice(PCB_TOP + 0.05), color="tab:blue", lw=0.8)
    for x, y in pins:
        ax.add_patch(Circle((x, y), 1.0, fc="gold", ec="none", alpha=0.7))
    polys(ax, tray_m.slice(-2.0), color="tab:green", lw=0.6)
    for x, y in holes:
        ax.add_patch(Circle((x, y), 1.6, fill=False, ec="r"))
    ax.add_patch(Circle((0, 0), PCB_R, fill=False, ec="g", ls="--"))
    ax.add_patch(Circle((0, 0), 16.65, fill=False, ec="m", ls=":"))
    ax.set_aspect("equal"); ax.grid(alpha=0.3)
    for q in (key_m, key_m.rotate([0, 0, 180])):
        polys(ax, q.slice(5.0), color="tab:red", lw=0.8)
    polys(ax, tray_m.slice(5.0), color="tab:green", lw=1.0)
    ax.set_title("base z3 (k) z9.6 (orange), lid lip (blue), tray z-2, posts (green), keys (red); pads gold")
    # vertical sections through the serial row (x = pin x) and through 0 deg (button)
    x_row = pins_serial[0][0]
    ky = sum(KEY_Y) / 2
    sections = [(f"section y={ky:.1f} through the 12 o'clock key", lambda m: m.translate([0, -ky, 0]).rotate([-90, 0, 0]), False),
                (f"section x={x_row:.2f} through the serial row", lambda m: m.translate([-x_row, 0, 0]).rotate([0, 90, 0]), True)]
    for k, (title, xf, swap) in enumerate(sections):
        ax = fig.add_subplot(2, 3, 5 + k)
        for man, col in ((base_m, "k"), (lid_m, "tab:blue"), (tray_m, "tab:green"), (key_m, "tab:red")):
            for p in xf(man).slice(0.0).to_polygons():
                p = np.vstack([p, p[:1]])
                ax.plot(*((p[:, 1], p[:, 0]) if swap else (p[:, 0], p[:, 1])), color=col, lw=1)
        if swap:
            for _, y in pins_serial:
                ax.plot([y, y], [0, PCB_BOT], color="gold", lw=3)
            ax.axhspan(PCB_BOT, PCB_TOP, color="g", alpha=0.25)
        ax.axhline(0, color="0.6", ls="--", lw=0.8)
        ax.set_aspect("equal"); ax.grid(alpha=0.3); ax.set_title(title + "  (dial green)")
    plt.tight_layout()
    plt.savefig(OUT_PNG, dpi=80)


if __name__ == "__main__":
    checks()
    parts = {"tray": tray_part(), "base": base_part(), "lid": lid_part(), "key": key_part()}
    m = {k: to_manifold(p) for k, p in parts.items()}
    for k, p in parts.items():
        report(k, p, m[k])
        assert valid(p) and len(m[k].decompose()) == 1, k
    key_checks(m["tray"], m["base"], m["key"])
    lid_sweep(m["lid"], m["base"] + m["tray"], "base V5 and its posts")
    lid_sweep(m["lid"], load_stl(HERE / "archive/V3/jig_base_V3.stl"), "base V3 (printed)")
    # print orientation: tray floor down, base as modelled, key on its side, lid flipped top face down
    out = {OUT_TRAY: Pos(0, 0, -TRAY_Z0) * parts["tray"], OUT_BASE: parts["base"],
           OUT_KEY: Pos(0, 0, KEY_Y[1]) * (Rot(-90, 0, 0) * parts["key"]), OUT_LID: Pos(0, 0, PLATE_Z1) * (Rot(180, 0, 0) * parts["lid"])}
    for path, part in out.items():
        lo = part.bounding_box().min.Z
        assert abs(lo) < 1e-3, (path.name, lo)
        export_stl(part, str(path.with_suffix(".stl")), tolerance=0.01, angular_tolerance=0.1)
        export_step(part, str(CAD / path.with_suffix(".step").name))
    preview(m["base"], m["lid"], m["tray"], m["key"])
    print("wrote", ", ".join(p.name for p in out), OUT_PNG.name)
