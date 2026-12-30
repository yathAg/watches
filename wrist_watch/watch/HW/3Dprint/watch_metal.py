"""Binary wrist watch MK III, V9: the aluminum watch. Metal outside, PLA inside.
Outer shape, board and measured sizes come from V6 (watch_case.py, the PLA watch); the block "from V6" lists what differs.

V6 can't be made in metal: its walls (0.56 to 1.2), thread, PCB pocket and glass seat are finer than JLC3DP's SLM process. So the metal parts
carry only loose fits, and every precise fit is in a PLA part that genesis prints to the size of the metal that arrived (CUP_AS_MADE etc.).

  SHELL        SLM 6061, black. V6's outside with a plain cup inside: 1.55 walls, no thread, no ledge. Inside: a 45 deg groove for the core's
               bead, a boss at 3 o'clock around the crown hole, a key rib at 9. Outside: a short collar around the crown hole.
  CORE         PLA. V6's PCB ledge and pocket plus the female thread. A C ring, open at 3 o'clock: squeeze it, drop it in, its bead snaps
               into the groove. No glue: the PCB in its pocket keeps the C from closing, so the bead can't leave the groove.
  BEZEL RING   SLM 6061, natural. Carries the 38 x 1.0 glass. No thread.
  THREAD RING  PLA. Male thread and the lip that clamps the PCB. Glued into the bezel ring together with the glass.
  CROWN        SLM 6061 cap, natural, on a PLA sleeve (glued) with V8's D2.50 press-fit socket for the switch rod.
The PCB touches PLA only. Kapton tape goes on the shell's floor under the cell holder and the switch.

Limits used, JLC3DP help pages read 2026-12-22 and 2026-12-30: 6061 walls > 1.5, local spots 0.8; +-0.3; holes +-0.5 and they shrink;
holes >= 1.5; detail >= 1.0; printed threads not recommended; parts are built on metal supports, sanded and blasted; anodizing 8-25 um.
User, 2026-12-30: metal shell with a PLA core, no glue where it can be avoided; metal cap without the Y; black case, natural bezel and crown.

Frame: as V6. Origin on the case axis, +x = 3 o'clock (crown), +y = 12 o'clock, z up. The PCB's underside is at z 4.0.

    python watch_metal.py             -> checks, print/*_V9.*, cad/*_V9.step, renders/render_V9.png and render_parts_V9.png
    python watch_metal.py --metal     -> metal wall checks, print/jlc/*_metal_V9.stl (0.02 mm slabs, so no steps show)
    python watch_metal.py --look      -> renders only
    python render_metal.py            -> renders/assembly_V9.png and assembly_full_V9.png
Print (genesis, 0.08 mm, 3 walls, 100 %, interface_shells = 1, prime tower on): files are oriented, min Z = 0, no slicer supports.
  core, thread_ring     for the watch itself, black PLA.   sleeve   spigot down on a 0.2 mm disc: cut the disc off.
  trial_shell (3MF)     the shell in PLA on a PETG cradle (slot 2).   trial_bezel_ring, trial_crown_cap, trial_glass   the rest in PLA.
"""
import sys
from math import cos, degrees, pi, radians, sin, sqrt
from pathlib import Path

import numpy as np
from build123d import Compound, Plane, Pos, Rot, export_step, mirror
from manifold3d import CrossSection, JoinType, Manifold, OpType

import watch_case as W

assert W.VER == "V6", "V9 is built on V6's shape: check every value here before using another version"
VER = "V9"
PRINT, CAD, RENDERS, JLC = W.PRINT, W.CAD, W.RENDERS, W.PRINT / "jlc"
LAYER, FIRST = W.LAYER, W.FIRST
METAL = "--metal" in sys.argv
SLAB = 5 / 256                                     # metal: slab height of the outer form (binary fraction, so slabs meet)

# --- the metal as it arrived: measure, set, print core / thread ring / sleeve again. None = as drawn ---
CUP_AS_MADE = None                                 # shell: inner diameter just below the rim (drawn 38.9)
RING_BORE_AS_MADE = None                           # bezel ring: smallest inner diameter (drawn 36.0)

# --- from V6, changed for metal (set into watch_case, whose functions are used below) ---
FLOOR_Z = -0.04                                    # shell floor = underside of the core (puts the core's ledge on a layer boundary)
W.CASE_BOT = FLOOR_Z - 21 * LAYER                  # -1.72: floor 1.68 (V6 1.44)
W.Z_BED = W.CASE_BOT - W.LUG_DROP                  # -3.36
RIM_Z = 6.58
W.Z_RIM, W.SH_A, W.SH_B = RIM_Z, 0.3, 0.3          # rim edge rounded 0.3 (sharp edges burn in anodizing)
W.Z_SH = RIM_Z - W.SH_B
W.BAR_HOLE_D, W.BAR_Y = 1.5, 23.67                 # smallest SLM hole; 0.13 further in, so 1.08 of metal at the tip (V5)
W.LUG_TIP_TOP = W.BAR_Z + W.BAR_HOLE_D / 2 + 1.15
W.SHOULDER_Y = {k: round(W.BAR_Y - t / 2 - W.STRAP_GAP, 2) for k, t in W.STRAP_T.items()}
if METAL:
    W.FACET_STEPS = 32
W._TOP, W._UND, W.LUG_PLANS = W.lug_top(W._Y), W.lug_under(W._Y), W._lug_plans()
CASE_BOT, CASE_R, PCB_BOT, PCB_TOP, SW_Y, Z_CROWN = W.CASE_BOT, W.CASE_R, W.PCB_BOT, W.PCB_TOP, W.SW_Y, W.Z_CROWN

# --- shell ---
WALL = 1.55                                        # JLC3DP asks for more than 1.5
CUP_R = CASE_R - WALL                              # 19.45; lower down the cup stays WALL inside the rounded flank
SW_FLOOR = 10 * LAYER                              # 0.8: the only thin spot of the floor, under the switch
POCKET_CLR = 0.4                                   # beside the switch body
GROOVE_Z, GROOVE_D = 2.9, 0.5                      # 45 deg groove: centre and depth (1.0 of metal behind it)
BOSS_R, BOSS_W, BOSS_TOP = 18.6, 8.0, 4.80         # flat boss around the crown hole; its top slopes back at 45 deg, clear of the thread ring
KEY_R, KEY_W, KEY_TOP = 18.8, 2.0, 3.2             # rib at 9 o'clock: keeps the core from turning
HOLE_D, HOLE_FLAT = 4.6, 1.0                                      # crown hole; may come out 0.5 smaller, the sleeve is 3.6
COLLAR_D = 6.4                                     # 0.9 of metal around the hole where the flank rounds away
STOP_R = 20.6                                      # flat face behind the cap
CAP_D, CAP_L = 6.2, 2.6
RECESS_D = CAP_D + 0.8

# --- core ---
CORE_CLR = 0.15                                    # per side in the cup
CORE_WALL = 0.45                                   # behind the thread (metal behind that)
BEAD = 0.5                                         # reaches BEAD - CORE_CLR into the groove
CORE_TOP = 6.56
TH_P, TH_D, TH_CLR = W.TH_P, W.TH_D, W.TH_CLR       # V6's thread, which turned well: P1.0, 0.5 deep, 0.25 clearance
SQUEEZE = BEAD - CORE_CLR + 0.05                   # 0.40: the core's radius shrinks this much to go in
GAP_HW = BOSS_W / 2 + 0.2 + pi * SQUEEZE           # half the C's opening beside the boss: room to close
CHEEK_R = 18.25                                    # further in, the opening is only as wide as the switch: this stops the board from turning

# --- bezel ring, thread ring, glass ---
LIP_BOT = PCB_TOP                                  # 4.96
RING_U = LIP_BOT + FIRST + 19 * LAYER              # 6.68: underside of the bezel ring, 0.1 above the rim when the PCB is clamped
CRYSTAL_D, CRYSTAL_T = W.CRYSTAL_D, W.CRYSTAL_T     # 38 x 1.0
CRYSTAL_BOT = RING_U + 1.0                         # 7.68: 0.18 above the RTC
CRYSTAL_TOP = CRYSTAL_BOT + CRYSTAL_T
BEZ_TOP = CRYSTAL_TOP + 0.04                       # 8.72
REC_R = CRYSTAL_D / 2 + 0.25                       # 19.25: SLM openings come out up to 0.5 small
RING_IN, RING_R = 18.0, 20.9                       # bore; outside 0.1 inside the shell's flank, so an offset doesn't show
RING_LAND = 0.5                                    # flat land beside the glass; from there a quarter ellipse down to the flank
RING_FLANK = 0.4
LIP_IN, LIP_CH = W.LIP_IN, W.LIP_CH                # 16.9
COL_CLR, COL_LAND = 0.25, 0.45                     # the thread ring's collar centres the bezel ring
COL_TOP = CRYSTAL_BOT - 0.04

# --- crown: cap + sleeve ---
SLEEVE_D, SOCKET_D, SOCKET_LEAD = W.SLEEVE_D, W.SOCKET_D, W.SOCKET_LEAD      # 3.6, 2.50 (V8)
CAP_R0 = STOP_R + W.SW_TRAVEL + W.CAP_GAP          # 21.35: cap's inner face at rest; 0.5 still free at full press (V8)
SLEEVE_END_R, SOCKET_END_R = W.SLEEVE_END_R, W.SW_TIP_R + 0.01              # the rod ends on the socket's bottom
SPIGOT_D, SPIGOT_L = 2.6, 1.2                      # in the cap's pocket
CAP_POCKET_D, CAP_POCKET_L = SPIGOT_D + 0.5, SPIGOT_L + 0.1
CAP_FLUTES, FLUTE_D, FLUTE_CUT = 8, 1.6, 0.4       # flutes and lands >= 1.0 wide
DISC_D = 8.0                                       # the sleeve prints on this 0.2 mm disc

PRINT_SET = {"black": "#1A1A1C", "petg": "#3A3A3E"}


def set_fit(cup_r=None, ring_in=None):
    """Radii of the PLA parts for a cup and a ring bore as made (default: as drawn)."""
    global CORE_R, TH_MAJOR, BORE_R, MALE_R0, COL_R, CUP_FIT
    CUP_FIT = CUP_R if cup_r is None else cup_r
    CORE_R = CUP_FIT - CORE_CLR                    # 19.30
    TH_MAJOR = CORE_R - CORE_WALL                  # 18.85
    BORE_R = W.BORE_R = TH_MAJOR - TH_D            # 18.35 (the tilt-in check reads it from watch_case)
    MALE_R0 = BORE_R - TH_CLR                      # 18.10
    COL_R = (RING_IN if ring_in is None else ring_in) - COL_CLR              # 17.75


set_fit(CUP_AS_MADE and CUP_AS_MADE / 2, RING_BORE_AS_MADE and RING_BORE_AS_MADE / 2)


# ---------- helpers ----------
def box(cs, z0, z1):
    return Manifold.extrude(cs, z1 - z0).translate([0, 0, z0])


def rev(profile):
    return W.to_manifold(W.revolve_rz(profile), 0.004 if METAL else 0.02)


def rect_y(x0, x1, hw):
    return W.rect_cs(x0, SW_Y - hw, x1, SW_Y + hw)


def cup_profile(err=0.0):
    """[(r, z)] of the cup from the floor up: WALL inside the outer flank (measured square to it), CUP_R at most."""
    z = np.linspace(CASE_BOT, W.Z_EQ, 1500)
    f = np.c_[[W.flank_r(q) for q in z], z]
    out = []
    for q in np.arange(FLOOR_Z, W.Z_EQ + 0.01, 0.13):
        r = np.linspace(15.0, CUP_R, 901)
        d = np.sqrt((f[:, 0][:, None] - r) ** 2 + (f[:, 1][:, None] - q) ** 2).min(0)
        out.append((float(r[d >= WALL - 1e-3][-1]) + err, float(q)))
    return out


CUP = cup_profile()


def cup_r(z, err=0.0):
    return float(np.interp(z, [q for _, q in CUP], [r for r, _ in CUP])) + err


# ---------- shell ----------
def outline(z):
    """V6's outline plus the collar around the crown hole."""
    cs, h = W.outline_at(z), z - Z_CROWN
    if abs(h) < COLLAR_D / 2 - 0.02:
        cs = cs + rect_y(15, STOP_R, sqrt((COLLAR_D / 2) ** 2 - h * h))
    return cs


def outer_form():
    """The outside as a stack of slabs: print layers for the PLA trial, SLAB for metal."""
    if not METAL:
        W.EDGES = W.layer_edges(RIM_Z)
        W.OUTLINES = [(a, b, outline(W.to_z((a + b) / 2))) for a, b in zip(W.EDGES[:-1], W.EDGES[1:])]
        return W.stack(W.OUTLINES)
    n = round((RIM_Z - W.Z_BED) / SLAB)
    slabs = [Manifold.extrude(outline(W.Z_BED + (k + 0.5) * SLAB), 1.0).translate([0, 0, k]) for k in range(n)]
    return Manifold.batch_boolean(slabs, OpType.Add).scale([1, 1, SLAB]).translate([0, 0, W.Z_BED])


def shell_cutters(err=0.0):
    """err: the cup's radius as made, minus as drawn."""
    cup = rev([(0, FLOOR_Z)] + [(r + err, z) for r, z in CUP] + [(CUP_R + err, RIM_Z + 1), (0, RIM_Z + 1)])
    boss = Manifold.extrude(CrossSection([[(BOSS_R, FLOOR_Z - 1), (25, FLOOR_Z - 1), (25, BOSS_TOP + 25 - BOSS_R), (BOSS_R, BOSS_TOP)]]), BOSS_W).rotate(
        [90, 0, 0]).translate([0, SW_Y + BOSS_W / 2, 0])
    key = box(W.rect_cs(-25, -KEY_W / 2, -KEY_R, KEY_W / 2), FLOOR_Z - 1, KEY_TOP)
    g = cup_r(GROOVE_Z, err)
    groove = rev([(g - 1, GROOVE_Z - 1 - GROOVE_D), (g + GROOVE_D - 0.1, GROOVE_Z - 0.1), (g + GROOVE_D - 0.1, GROOVE_Z + 0.1),
                  (g - 1, GROOVE_Z + 1 + GROOVE_D)])
    groove = groove - box(rect_y(0, 25, BOSS_W / 2 + 1), -5, 10) - key
    pocket = box(W.rect_cs(W.SW_BACK - 0.8, SW_Y - W.SW_W / 2 - POCKET_CLR, W.SW_FRONT + 0.4, SW_Y + W.SW_W / 2 + POCKET_CLR),
                 CASE_BOT + SW_FLOOR, FLOOR_Z + 0.01)
    cut = {"cup": cup - boss - key, "groove": groove, "pocket": pocket,
           "hole": W.to_manifold(W.teardrop_x(HOLE_D, W.SW_FRONT, 24, SW_Y, Z_CROWN, HOLE_FLAT)),
           "recess": W.to_manifold(W.revolve_x([(STOP_R, 0), (STOP_R, RECESS_D / 2), (STOP_R + 3, RECESS_D / 2 + 3), (STOP_R + 3, 0)],
                                               SW_Y, Z_CROWN))}
    k = 0
    for sy in (1, -1):
        for x0, x1 in ((W.LUG_IN_X - 0.5, W.LUG_TIP_X + 3), (-W.LUG_TIP_X - 3, -W.LUG_IN_X + 0.5)):
            cut[f"bar{k}"] = W.to_manifold(W.rod_x(W.BAR_HOLE_D, x0, x1, sy * W.BAR_Y, W.BAR_Z))
            k += 1
    return cut


OUTER = None


def shell_part(err=0.0):
    global OUTER
    OUTER = OUTER or outer_form()
    return OUTER - Manifold.batch_boolean(list(shell_cutters(err).values()), OpType.Add)


# ---------- core ----------
def core_part():
    err = CUP_FIT - CUP_R
    outer = [(cup_r(FLOOR_Z, err) - CORE_CLR, FLOOR_Z)] + [(r + err - CORE_CLR, z) for r, z in CUP if z > FLOOR_Z + 0.3]
    body = rev([(0, FLOOR_Z)] + outer + [(CORE_R, CORE_TOP), (0, CORE_TOP)])
    g = cup_r(GROOVE_Z, err) - CORE_CLR
    body = body + rev([(g - 1, GROOVE_Z - 1 - BEAD), (g + BEAD - 0.1, GROOVE_Z - 0.1), (g + BEAD - 0.1, GROOVE_Z + 0.1), (g - 1, GROOVE_Z + 1 + BEAD)])
    zk, big = PCB_BOT - W.KO_DEPTH, CrossSection.circle(17.9, 360)
    inside = box(big - W.ledge_cs(0.0), FLOOR_Z - 1, zk + 0.01) + box(big - W.ledge_cs(PCB_BOT - 0.1), zk, PCB_BOT + 0.01)
    pocket = rev([(0, PCB_BOT), (W.POCKET_R, PCB_BOT), (W.POCKET_R, W.STEP_Z - W.STEP_CH), (W.POCKET_R + W.STEP_CH, W.STEP_Z), (BORE_R, W.STEP_Z),
                  (BORE_R, LIP_BOT - 0.1), (BORE_R - 0.3, LIP_BOT - 0.1), (BORE_R - 0.3, CORE_TOP + 1), (0, CORE_TOP + 1)])
    ring = CrossSection.circle(25, 180) - CrossSection.circle(CHEEK_R, 360)
    gap = box(rect_y(10, 25, W.SW_W / 2 + W.SW_CLR) + (ring ^ rect_y(10, 25, GAP_HW)), -5, 10)
    gap = gap + box((CrossSection.circle(25, 180) - CrossSection.circle(17.6, 360)) ^ rect_y(10, 25, GAP_HW), PCB_BOT, 10)      # no sliver of pocket wall there
    kr = KEY_R - 0.2                                                       # notch for the key rib, with a 45 deg roof
    notch = W.to_manifold(W.revolve_rz([(kr, -1), (25, -1), (25, KEY_TOP + 0.15 + 25 - kr), (kr, KEY_TOP + 0.15)])) ^ \
        box(W.rect_cs(-25, -KEY_W / 2 - 0.2, 0, KEY_W / 2 + 0.2), -5, W.STEP_Z - 0.3)
    core = body - inside - pocket - W.thread_solid(BORE_R, LIP_BOT - 0.15, CORE_TOP + 0.3) - gap - notch
    pieces = sorted(core.decompose(), key=lambda p: -p.volume())
    assert sum(p.volume() for p in pieces[1:]) < 0.01, "the core is in pieces"        # dust where three cuts meet at the C's ends
    return pieces[0]


def squeezed(core, d):
    """The C ring closed by hand: every point d closer to the axis, the ends of the C moved toward each other."""
    def bend(p):
        p = np.array(p, float)
        r, a = np.hypot(p[:, 0], p[:, 1]), np.arctan2(p[:, 1], p[:, 0])
        a = np.where(a < 0, a + 2 * pi, a) - pi                             # 0 at 9 o'clock, where the ring doesn't move
        a, r = a * 17.0 / (17.0 - d) + pi, r - d
        return np.c_[r * np.cos(a), r * np.sin(a), p[:, 2]]
    return core.warp_batch(bend)


# ---------- bezel ----------
def bezel_ring():
    a0, h = REC_R + RING_LAND, RING_U + 0.25 + RING_FLANK
    dome = [(a0 + (RING_R - a0) * cos(t), h + (BEZ_TOP - h) * sin(t)) for t in np.linspace(0, pi / 2, 48 if METAL else 20)]
    return W.revolve_rz([(RING_IN, RING_U), (RING_R - 0.25, RING_U), (RING_R, RING_U + 0.25)] + dome +
                        [(REC_R, BEZ_TOP), (REC_R, CRYSTAL_BOT), (RING_IN, CRYSTAL_BOT)])


def thread_ring():
    """(B-rep without the thread, manifold)."""
    r0, ri = MALE_R0, COL_R - COL_LAND
    b = W.revolve_rz([(LIP_IN + LIP_CH, LIP_BOT), (r0 - W.SKIRT_CH, LIP_BOT), (r0, LIP_BOT + W.SKIRT_CH), (r0, RING_U), (COL_R, RING_U), (COL_R, COL_TOP),
                      (ri, COL_TOP), (LIP_IN, COL_TOP - (ri - LIP_IN)), (LIP_IN, LIP_BOT + LIP_CH)])
    th = W.thread_solid(r0 - 0.02, LIP_BOT, RING_U) - W.cone_m(r0 - 0.4, r0 - 0.4, LIP_BOT - 1, RING_U + 1)
    th = th ^ W.cone_m(r0 - W.SKIRT_CH, r0 - W.SKIRT_CH + (RING_U - LIP_BOT) + 0.5, LIP_BOT, RING_U + 0.5)
    return b, W.to_manifold(b) + th


# ---------- crown (own frame: z = 0 at the cap's inner face, +z outward) ----------
def crown_cap():
    r = CAP_D / 2
    body = W.revolve_rz([(0, 0), (r - 0.3, 0), (r, 0.3), (r, CAP_L - 0.4), (r - 0.4, CAP_L), (0, CAP_L)])
    rc = r + FLUTE_D / 2 - FLUTE_CUT
    fl = [W.disc(rc * cos(2 * pi * k / CAP_FLUTES), rc * sin(2 * pi * k / CAP_FLUTES), FLUTE_D, -1, CAP_L + 1, 40) for k in range(CAP_FLUTES)]
    p = CAP_POCKET_D / 2
    return body - Compound(fl) - W.revolve_rz([(0, -1), (p + 0.2, -1), (p + 0.2, 0), (p, 0.2), (p, CAP_POCKET_L), (0, CAP_POCKET_L)])


def sleeve_part():
    r, s, z0, zs = SLEEVE_D / 2, SPIGOT_D / 2, SLEEVE_END_R - CAP_R0, SOCKET_END_R - CAP_R0
    lead, deep = SOCKET_LEAD
    return W.revolve_rz([(SOCKET_D / 2 + lead, z0), (r, z0), (r, -(r - s)), (s, 0), (s, SPIGOT_L), (0, SPIGOT_L), (0, zs), (SOCKET_D / 2, zs),
                         (SOCKET_D / 2, z0 + deep)])


def crown_at(part, travel=0.0):
    return Pos(CAP_R0 - travel, SW_Y, Z_CROWN) * (Rot(0, 90, 0) * part)


def crystal_part():
    return W.revolve_rz([(0, 0), (CRYSTAL_D / 2, 0), (CRYSTAL_D / 2, CRYSTAL_T), (0, CRYSTAL_T)])


# ---------- checks ----------
def static_checks():
    for n, z in {"back": CASE_BOT, "floor": FLOOR_Z, "pocket": CASE_BOT + SW_FLOOR}.items():
        assert W.on_layer(z, W.Z_BED), f"shell: {n} at {z} is not on a layer boundary"
    for n, z in {"ledge": PCB_BOT, "SMD pockets": PCB_BOT - W.KO_DEPTH, "step": W.STEP_Z, "top": CORE_TOP}.items():
        assert W.on_layer(z, FLOOR_Z), f"core: {n} at {z} is not on a layer boundary"
    assert W.on_layer(RING_U, LIP_BOT) and W.on_layer(COL_TOP, LIP_BOT) and W.on_layer(CRYSTAL_BOT, RING_U) and W.on_layer(BEZ_TOP, RING_U), "rings"
    gaps = {"switch to its floor": PCB_BOT - W.HANG_SWITCH - (CASE_BOT + SW_FLOOR), "cell holder to the floor": PCB_BOT - W.HANG_CELL - FLOOR_Z,
            "RTC to the glass": CRYSTAL_BOT - PCB_TOP - W.RTC_H, "bezel ring to the rim": RING_U - RIM_Z, "bezel ring to the core": RING_U - CORE_TOP}
    print("  gaps: " + ", ".join(f"{k} {v:.2f}" for k, v in gaps.items()))
    assert gaps["switch to its floor"] >= 0.2 and gaps["cell holder to the floor"] >= 0.2 and gaps["RTC to the glass"] >= 0.14
    assert 0.08 <= gaps["bezel ring to the rim"] <= 0.12 and gaps["bezel ring to the core"] >= 0.1, "the PCB must be clamped first"
    assert Z_CROWN - max(CAP_D, COLLAR_D) / 2 > CASE_BOT + 0.15, "crown or collar reaches the wrist"
    assert SLEEVE_END_R - W.SW_TRAVEL >= W.SW_FRONT + 0.15, "sleeve hits the switch at full press"
    turns = (CORE_TOP - (LIP_BOT + W.SKIRT_CH + TH_D)) / TH_P
    arc = 1 - 2 * GAP_HW / (2 * pi * CORE_R)
    area = (TH_D - TH_CLR) * 2 * pi * (BORE_R + TH_D / 2) * turns * arc
    print(f"  thickness {BEZ_TOP - CASE_BOT:.2f} (V6 10.12); glass {CRYSTAL_BOT:.2f}..{CRYSTAL_TOP:.2f}; feet {W.Z_BED:.2f}")
    print(f"  thread: {turns:.2f} turns at full depth, {100 * arc:.0f} % of the ring, contact {area:.0f} mm2 (V3 about 31, V6 39; at least 20)")
    print(f"  core: {CORE_WALL} behind the thread, lip wall {MALE_R0 - LIP_IN:.2f}; strain when squeezed by {SQUEEZE:.2f}: "
          f"{100 * (CORE_R - W.LEDGE_R0) / 2 * SQUEEZE / 16.5 ** 2:.2f} % (PLA breaks at about 3)")
    assert area >= 20 and MALE_R0 - LIP_IN >= 0.95


def thin_pieces(cs, t):
    """Pieces of a section that a disc of diameter t cannot reach: (x0, x1, y0, y1, area), without what a plain 90 deg corner loses (V5)."""
    r = t / 2 - 0.01
    lost = cs - cs.offset(-r, JoinType.Round, circular_segments=48).offset(r, JoinType.Round, circular_segments=48)
    lost = lost.offset(-0.015, JoinType.Miter).offset(0.015, JoinType.Miter)         # cut hairlines that join two corners along a wall
    corner = 1.1 * (1 - pi / 4) * r * r
    return [(b[0], b[2], b[1], b[3], c.area()) for c in lost.decompose() for b in [c.bounds()] if c.area() > corner]


def metal_wall_check(P):
    """Walls of the metal parts against JLC3DP: anything under 1.5 lies in a listed spot, nothing is under 0.8."""
    radial = lambda m, a: m.rotate([0, 0, -a]).rotate([-90, 0, 0]).slice(0.0)                                           # noqa: E731
    known = {"shell": {   # (angle range from 3 o'clock, r0, r1, z0, z1)
                 "behind the groove": (180, 18.9, CASE_R + 0.16, GROOVE_Z - 1.3, GROOVE_Z + 1.3),
                 "under the switch, around the crown hole": (22, W.SW_BACK - 2.5, CASE_R + 0.1, CASE_BOT - 0.1, RIM_Z + 0.1),
                 "key rib": (8, KEY_R - 0.1, 19.6, FLOOR_Z, KEY_TOP + 0.1),
                 "rounded rim edge": (180, CUP_R - 0.1, CASE_R + 0.1, RIM_Z - 0.8, RIM_Z + 0.1)},
             "bezel ring": {"under the glass": (180, RING_IN - 0.1, REC_R + 0.6, RING_U - 0.1, CRYSTAL_BOT + 0.1),
                            "rounded top": (180, REC_R - 0.1, RING_R + 0.1, CRYSTAL_BOT - 0.2, BEZ_TOP + 0.1)}}
    for name, angles in (("shell", sorted({*range(0, 360, 6), *range(-20, 21, 2), 180})), ("bezel ring", range(0, 360, 60))):
        found, bad = {}, []
        for a in angles:
            cs, off = radial(P[name], a), abs((a + 180) % 360 - 180)
            for t in (0.8, 1.0, 1.5):
                for q in thin_pieces(cs, t):
                    if q[4] < 0.08:                                              # the tip of a corner sharper than 90 deg, not a wall
                        continue
                    if q[0] < 0.5 or q[1] > CASE_R + 0.15:                        # the section's other half; lugs
                        continue
                    zone = next((k for k, z in known[name].items() if (off <= z[0] or (k == "key rib" and off >= 180 - z[0])) and q[0] >= z[1] - 1e-6
                                 and q[1] <= z[2] and q[2] >= z[3] and q[3] <= z[4]), None)
                    if t == 0.8 and off <= 12 and zone in ("under the switch, around the crown hole", "behind the groove"):
                        continue                                                 # these cuts graze the crown hole; it is cut squarely below
                    if zone is None or t == 0.8:
                        bad.append((a, t, zone) + tuple(round(float(v), 2) for v in q))
                    else:
                        found.setdefault(zone, set()).add(t)
        print(f"    {name}: under 1.5 only " + ", ".join(f"{k} ({'0.8-1.0' if 1.0 in v else '1.0-1.5'})" for k, v in found.items()))
        assert not bad, f"{name}: thin outside the known spots, or under 0.8: {bad[:10]}"
    for x in np.arange(17.4, STOP_R, 0.2):                                        # around the crown hole, square to its axis: (z, y)
        cs = P["shell"].translate([-float(x), 0, 0]).rotate([0, 90, 0]).slice(0.0) ^ W.rect_cs(-6, -4.2, 6, 4.2)
        edge = lambda q: q[4] < 0.08 or max(abs(q[2]), abs(q[3])) > 4.15                                                     # noqa: E731
        hole = [(round(float(x), 1),) + tuple(round(float(v), 2) for v in q) for q in thin_pieces(cs, 0.8) if not edge(q)]
        assert not hole, f"thin around the crown hole: {hole}"
    print(f"    crown hole: at least 0.8 all round; collar {(COLLAR_D - HOLE_D) / 2:.2f}")
    for x in np.arange(W.LUG_IN_X + 0.4, W.LUG_TIP_X, 0.6):
        cs = P["shell"].translate([-float(x), 0, 0]).rotate([0, 90, 0]).slice(0.0)
        lug = [q for q in thin_pieces(cs, 1.0) if max(abs(q[2]), abs(q[3])) > CASE_R + 0.5]
        assert not lug, f"lug thinner than 1.0 at x {x:.1f}: {lug}"
    print(f"    lugs: nothing under 1.0; {W.LUG_TIP_Y - W.BAR_Y - W.BAR_HOLE_D / 2:.2f} between the bar hole and the tip")


def core_checks(shell, core, pcb, label=""):
    """The squeezed core drops in, sits free, and stays: with the PCB in its pocket it can't close far enough to leave."""
    c = squeezed(core, SQUEEZE)
    assert c.status().name == "NoError" and len(c.decompose()) == 1
    v = lambda m, dz: W.overlap(m.translate([0, 0, dz]), shell)                                                            # noqa: E731
    way = max(v(c, dz) for dz in (0.05, 0.4, 0.8, 1.2, 1.6, 2.0, 2.5, 3.0, 3.6, 4.2, 5.0, 6.0))
    seated = v(core, 0.0)
    lift = min(v(squeezed(core, W.PCB_CLR), dz) for dz in (0.5, 0.7, 0.9))
    bite = W.overlap(squeezed(core, W.PCB_CLR + 0.05), pcb)
    print(f"  core{label}: squeezed by {SQUEEZE:.2f} it goes in (overlap {way:.3f}), seated {seated:.3f}; with the PCB in, pulling it up "
          f"catches {lift:.2f} mm3, and closing it further bites {bite:.2f} mm3 into the PCB")
    assert way < 0.02 and seated < 0.02, "the core doesn't go in"
    assert lift > 0.5 and bite > 0.05, "the core isn't held"


def assembly_checks(M):
    names = ["shell", "core", "bezel ring", "thread ring", "crystal", "pcb", "switch", "parts", "cap", "sleeve"]
    fine = [{"pcb", "switch"}, {"pcb", "parts"}, {"switch", "sleeve"}]
    bad = [(a, b, round(v, 3)) for i, a in enumerate(names) for b in names[i + 1:] if {a, b} not in fine
           for v in [W.overlap(M[a], M[b])] if v > 0.02]
    assert not bad, f"clashes: {bad}"
    print("  no clashes between the ten parts")
    core_checks(M["shell"], M["core"], M["pcb"])
    top, low = M["bezel ring"] + M["thread ring"], M["shell"] + M["core"]
    lip = W.overlap(top.translate([0, 0, -0.05]), M["pcb"])
    worst = W.unscrew_overlap(top, low)
    hold = max(W.overlap(top.translate([0, 0, dz]), low) for dz in np.arange(0.3, TH_P, 0.1))
    print(f"  bezel: 0.05 lower its lip bites {lip:.1f} mm3 into the PCB; unscrewing {worst:.3f}; pulled straight up it catches {hold:.1f} mm3")
    assert lip > 1.0 and worst < 0.05 and hold > 0.5
    W.tilt_in_check({"case": low, "pcb": M["pcb"], "switch": M["switch"], "parts": M["parts"]})
    crown = lambda t: W.to_manifold(crown_at(crown_cap(), t)) + W.to_manifold(crown_at(sleeve_part(), t))                  # noqa: E731
    for t in (0.0, W.SW_TRAVEL, W.SW_TRAVEL + W.CAP_GAP - 0.02):
        v = W.overlap(crown(t), low), W.overlap(crown(t), M["body"])
        print(f"  crown pressed {t:.2f}: vs shell and core {v[0]:.3f}, vs switch body {v[1]:.3f} mm3")
        assert v[0] < 0.02 and (v[1] < 0.02 or t > W.SW_TRAVEL), "crown hits something"
    stop = W.overlap(crown(W.SW_TRAVEL + W.CAP_GAP + 0.05), low) / 0.05
    print(f"  crown: stands {CAP_R0 + CAP_L - CASE_R:.2f} past the case (V8 2.29); stop face {stop:.1f} mm2")
    assert stop > 3


def tolerance_checks():
    """Metal parts off by JLC3DP's tolerance (openings +0.3 / -0.5 in diameter): the PLA parts printed to the measured size still fit."""
    pcb = W.board()[0]
    for d in (0.3, -0.5):
        shell = shell_part(d / 2)
        set_fit(CUP_R + d / 2, RING_IN + d / 2)
        core, tr = core_part(), thread_ring()[1]
        core_checks(shell, core, pcb, f", cup {d:+.1f}")
        worst = W.unscrew_overlap(tr, shell + core)
        shift = Manifold.cylinder(20, RING_IN + d / 2, RING_IN + d / 2, 360) - Manifold.cylinder(20, 10, 10, 90)
        inside = (tr ^ box(CrossSection.circle(30, 90), RING_U + 0.01, 20)) - shift
        print(f"    thread ring for it: unscrewing {worst:.3f}, collar outside the ring's bore {inside.volume():.3f} mm3, lip wall {MALE_R0 - LIP_IN:.2f}")
        assert worst < 0.05 and inside.volume() < 0.01 and MALE_R0 - LIP_IN >= 0.95
    set_fit(CUP_AS_MADE and CUP_AS_MADE / 2, RING_BORE_AS_MADE and RING_BORE_AS_MADE / 2)
    glass = REC_R - 0.25 - CRYSTAL_D / 2
    print(f"  glass: {glass:.2f} per side is left if the ring's recess comes out 0.5 small")
    assert glass >= -1e-9


# ---------- build ----------
def build():
    """All parts assembled: {name: manifold}, {name: B-rep}."""
    ring, (tb, tm), cap, sl, cry = bezel_ring(), thread_ring(), crown_cap(), sleeve_part(), crystal_part()
    pcb, sw, parts = W.board()
    M = {"shell": shell_part(), "core": core_part(), "bezel ring": W.to_manifold(ring, 0.004 if METAL else 0.02), "thread ring": tm,
         "crystal": W.to_manifold(Pos(0, 0, CRYSTAL_BOT) * cry), "pcb": pcb, "switch": sw, "parts": parts,
         "body": Manifold.extrude(W.switch_cs(), W.HANG_SWITCH).translate([0, 0, PCB_BOT - W.HANG_SWITCH]),
         "cap": W.to_manifold(crown_at(cap)), "sleeve": W.to_manifold(crown_at(sl)),
         "straps": [W.to_manifold(s) for s in W.strap_context()], "mk2": W.MK2_BODY}
    if not METAL:
        M["cradle"] = W.cradle()
    return M, {"bezel ring": ring, "thread ring": tb, "cap": cap, "sleeve": sl, "crystal": cry}


def print_parts(M, B):
    """{file name: (manifold, B-rep or None)} in print orientation."""
    disc = W.disc(0, 0, DISC_D, 0, FIRST, 64)
    sl = Pos(0, 0, SPIGOT_L) * (Rot(180, 0, 0) * B["sleeve"]) + disc
    cap = Pos(0, 0, CAP_L) * (Rot(180, 0, 0) * B["cap"])
    return {"core": (M["core"].translate([0, 0, -FLOOR_Z]), None), "thread_ring": (M["thread ring"].translate([0, 0, -LIP_BOT]), Pos(0, 0, -LIP_BOT) * B["thread ring"]),
            "sleeve": (W.to_manifold(sl), sl), "trial_bezel_ring": (M["bezel ring"].translate([0, 0, -RING_U]), Pos(0, 0, -RING_U) * B["bezel ring"]),
            "trial_crown_cap": (W.to_manifold(cap), cap), "trial_glass": (W.to_manifold(B["crystal"]), None)}


def export_pla(M, B):
    sys.path[:0] = [str(Path.home() / ".claude/skills/3d-print")]
    import bambu3mf
    shell, cradle = (M[k].translate([0, 0, -W.Z_BED]) for k in ("shell", "cradle"))
    W.thin_scan(shell, "trial_shell")
    W.overhang_scan(shell + cradle, "trial_shell")
    name = f"trial_shell_{VER}"
    bambu3mf.write(PRINT / f"{name}.3mf", name, [("shell", shell, 1), ("cradle", cradle, 2)], list(PRINT_SET.values()), settings=W.SETTINGS, printer="x2d")
    for n, (m, part) in print_parts(M, B).items():
        assert abs(m.bounding_box()[2]) < 1e-3 and len(m.decompose()) == 1 and m.status().name == "NoError", n
        W.thin_scan(m, n)
        W.overhang_scan(m, n)
        W.write_stl(m, PRINT / f"{n}_{VER}.stl")
        if part is not None and not n.startswith("trial"):
            export_step(part, str(CAD / f"{n}_{VER}.step"))


def export_metal(M, B):
    JLC.mkdir(exist_ok=True)
    cap = Pos(0, 0, CAP_L) * (Rot(180, 0, 0) * B["cap"])
    out = {"shell": (M["shell"].translate([0, 0, -W.Z_BED]), None), "bezel_ring": (M["bezel ring"].translate([0, 0, -RING_U]), Pos(0, 0, -RING_U) * B["bezel ring"]),
           "crown_cap": (W.to_manifold(cap, 0.004), cap)}
    for n, (m, part) in out.items():
        lo, hi = np.array(m.bounding_box()[:3]), np.array(m.bounding_box()[3:])
        assert abs(lo[2]) < 1e-3 and len(m.decompose()) == 1 and m.status().name == "NoError", n
        W.write_stl(m, JLC / f"{n}_metal_{VER}.stl")
        if part is not None:
            export_step(part, str(CAD / f"{n}_metal_{VER}.step"))
        print(f"  {n}_metal_{VER}.stl: {' x '.join(f'{v:.2f}' for v in hi - lo)} mm, {m.volume() / 1000:.2f} cm3, {m.volume() / 1000 * 2.68:.1f} g aluminum")


# ---------- technical renders ----------
COL = {"shell": (0.20, 0.20, 0.23), "core": (0.95, 0.75, 0.25), "bezel ring": (0.62, 0.63, 0.67), "thread ring": (0.90, 0.50, 0.20),
       "crystal": (0.55, 0.75, 0.95), "pcb": (0.10, 0.42, 0.22), "switch": (0.85, 0.15, 0.15), "parts": (0.55, 0.45, 0.75), "cap": (0.62, 0.63, 0.67),
       "sleeve": (0.90, 0.50, 0.20)}


def renders(M, B):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection

    def draw(ax, cs, c, fill=0.45, lw=0.9, ls="-", swap=False):
        for p in cs.to_polygons():
            p = np.vstack([p, p[:1]])
            xy = (p[:, 1], p[:, 0]) if swap else (p[:, 0], p[:, 1])
            ax.plot(*xy, color=c, lw=lw, ls=ls)
            if fill:
                ax.fill(*xy, color=c, alpha=fill, lw=0)

    y0 = lambda m: m.translate([0, -SW_Y, 0]).rotate([-90, 0, 0])                                                         # noqa: E731
    at = lambda a: (lambda m: m.rotate([0, 0, -a]).rotate([-90, 0, 0]))                                                   # noqa: E731
    fig = plt.figure(figsize=(21, 13))
    for k, (cut, xl, yl, t) in enumerate((
            (y0, (11, 25), (-4, 9.5), "crown axis: shell (dark), sleeve and cap, collar, PCB clamped by the thread ring"),
            (at(80), (12, 23), (-4, 9.5), "near 12 o'clock (80 deg): core (yellow) with its bead in the groove"),
            (y0, (-25, 25), (-10, 14), "full section through 9 and 3 o'clock: key rib at 9"))):
        ax = fig.add_subplot(2, 3, k + 1)
        for n, c in COL.items():
            draw(ax, cut(M[n]).slice(0.0), c)
        ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.grid(alpha=0.3); ax.set_title(t, fontsize=10)
    ax = fig.add_subplot(2, 3, 4)
    draw(ax, M["shell"].slice(3.9), COL["shell"]); draw(ax, M["core"].slice(3.9), COL["core"]); draw(ax, M["switch"].slice(3.9), COL["switch"])
    draw(ax, CrossSection.circle(W.PCB_R, 180), "tab:green", 0, 1.2)
    ax.set_xlim(-23, 23); ax.set_ylim(-23, 23); ax.set_aspect("equal"); ax.grid(alpha=0.3); ax.set_title("z 3.9: PCB ledge (yellow) in the shell, PCB edge (green)", fontsize=10)
    ax = fig.add_subplot(2, 3, 5)
    draw(ax, M["shell"].slice(2.0), COL["shell"]); draw(ax, M["core"].slice(2.0), COL["core"])
    draw(ax, squeezed(M["core"], SQUEEZE).slice(2.0), "tab:red", 0, 1.0, "--")
    ax.set_xlim(-23, 23); ax.set_ylim(-23, 23); ax.set_aspect("equal"); ax.grid(alpha=0.3); ax.set_title("z 2.0: C ring, boss and key; dashed: squeezed to go in", fontsize=10)
    ax = fig.add_subplot(2, 3, 6)
    x0 = lambda m: m.translate([-11.7, 0, 0]).rotate([0, 90, 0])                                                          # noqa: E731
    for n in ("shell", "core", "bezel ring", "thread ring"):
        draw(ax, x0(M[n]).slice(0.0), COL[n], swap=True)
    for s in M["straps"]:
        draw(ax, x0(s.translate([3, 0, 0])).slice(0.0), (0.45, 0.28, 0.15), swap=True)
    ax.set_xlim(-30, 30); ax.set_ylim(-6, 13); ax.set_aspect("equal"); ax.grid(alpha=0.3); ax.set_title("section x = 11.7 through the lugs", fontsize=10)
    plt.tight_layout(); plt.savefig(RENDERS / f"render_{VER}.png", dpi=75); plt.close(fig)

    parts = [("shell (metal)", M["shell"])] + [(n, m) for n, (m, _) in print_parts(M, B).items()]
    fig = plt.figure(figsize=(3.4 * len(parts), 6.8))
    for i, (n, m) in enumerate(parts):
        mesh = m.to_mesh()
        tri = np.asarray(mesh.vert_properties)[:, :3][np.asarray(mesh.tri_verts)]
        nrm = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
        nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-12
        fc = np.clip(np.outer(0.35 + 0.65 * np.clip(nrm @ np.array([0.3, -0.5, 0.8]), 0, 1), (0.75, 0.75, 0.78)), 0, 1)
        lo, hi = np.array(m.bounding_box()[:3]), np.array(m.bounding_box()[3:])
        c, r = (lo + hi) / 2, max(hi - lo) / 2 + 0.5
        for j, elev in enumerate((35, -30)):
            ax = fig.add_subplot(2, len(parts), j * len(parts) + i + 1, projection="3d")
            ax.add_collection3d(Poly3DCollection(tri, facecolors=fc, edgecolors="none"))
            ax.set_xlim(c[0] - r, c[0] + r); ax.set_ylim(c[1] - r, c[1] + r); ax.set_zlim(c[2] - r, c[2] + r)
            ax.set_box_aspect((1, 1, 1), zoom=1.45); ax.view_init(elev, -40); ax.set_axis_off()
            ax.set_title(n + ("" if j == 0 else " from below"), fontsize=10)
    plt.tight_layout(); plt.savefig(RENDERS / f"render_parts_{VER}.png", dpi=70); plt.close(fig)
    print(f"wrote render_{VER}.png, render_parts_{VER}.png")


if __name__ == "__main__":
    static_checks()
    M, B = build()
    for k in ("shell", "core", "bezel ring", "thread ring", "cap", "sleeve"):
        W.report(k, M[k], B.get(k))
    if METAL:
        metal_wall_check(M)
        export_metal(M, B)
        sys.exit()
    if "--look" not in sys.argv:
        W.cradle_checks({"case": M["shell"], "cradle": M["cradle"]})
        assembly_checks(M)
        tolerance_checks()
        export_pla(M, B)
    renders(M, B)
