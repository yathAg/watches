"""Presentation renders of the aluminum watch V9 (watch_metal.py), with the rasteriser of render.py.

  renders/assembly_V9.png       numbered steps: core -> PCB -> bezel (ring, thread ring, glass) -> screw it on -> crown -> straps
  renders/assembly_full_V9.png  the watch on 20 mm straps, the underside, all parts apart, and a labelled section through the crown axis

    python render_metal.py            (--full or --steps: only one of them)
"""
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import watch_metal as T                  # first: it sets V9's sizes in watch_case, which render.py reads
import render as R

W, OUT = T.W, T.RENDERS
SHELL_C, RING_C, PLA_C = (0.15, 0.15, 0.17), (0.80, 0.81, 0.83), (0.93, 0.66, 0.25)          # PLA parts in amber, so they can be told apart
BLACK_PLA = (0.13, 0.13, 0.14)


def lift(items, dz=0.0, dx=0.0):
    return [(m.translate([dx, 0, dz]), c, *r) for m, c, *r in items]


def scene():
    M, _ = T.build()
    return M, [(R.strap(1, W.STRAP_T[12]), R.STRAP_C), (R.strap(-1, W.STRAP_T[6]), R.STRAP_C)]


def steps(M, straps):
    shell, core, D = [(M["shell"], SHELL_C, True)], [(M["core"], PLA_C)], R.dial()
    ring, tr, cry, crown = [(M["bezel ring"], RING_C)], [(M["thread ring"], PLA_C)], M["crystal"], [(M["cap"], RING_C), (M["sleeve"], PLA_C)]
    kw = dict(azim=-50, elev=30, dist=3.0, frame=[(-28, -28, -4), (30, 28, 30)], size=(1000, 760), shadow=False)
    S = []
    img, pr = R.raster(shell + lift([(T.squeezed(M["core"], T.SQUEEZE), PLA_C)], 14), **kw)
    S.append((img, pr, [((0, -24, 25), (0, -20, 11))], "1  Core into the shell",
              "Kapton tape on the floor first. Squeeze the C ring, opening at 3 o'clock,\npush it down and let go: its bead snaps into the groove. No glue."))
    img, pr = R.raster(shell + core + [(m.rotate([0, 8, 0]).translate([-2.2, 0, 12]), c) for m, c in D], **kw)
    S.append((img, pr, [((6, 0, 27), (12, 0, 18))], "2  Watch PCB in, LEDs up",
              "9 o'clock side up a little, switch rod into the hole at 3 o'clock, then flat\nonto the ledge. The PCB now keeps the core from coming out."))
    img, pr = R.raster(lift(tr, 0) + lift(ring, 9), glass=[cry.translate([0, 0, 17])], **kw)
    S.append((img, pr, [((0, 0, 30), (0, 0, 20))], "3  Glue the bezel together",
              "Thread ring into the metal ring from below, glass from above, one thin\nbead of glue for both. Press it flat and let it cure."))
    img, pr = R.raster(shell + core + D + lift(ring + tr, 12), glass=[cry.translate([0, 0, 12])], **kw)
    S.append((img, pr, [((-2, -26, 24), (-19, -16, 24))], "4  Bezel on",
              "Clockwise, about one and a half turns, hand tight.\nIts lip clamps the PCB; a hairline gap to the shell is normal."))
    asm = shell + core + D + ring + tr
    img, pr = R.raster(asm + lift(crown, 0, 9), glass=[cry], **kw)
    S.append((img, pr, [((T.CAP_R0 + 8, W.SW_Y - 7, W.Z_CROWN - 3), (T.CAP_R0 + 1, W.SW_Y - 7, W.Z_CROWN - 3))], "5  Press the crown on",
              f"The PLA sleeve is glued into the metal cap before. Push until the rod\nreaches the bottom: the cap stays {W.SW_TRAVEL + W.CAP_GAP:.2f} mm clear of the shell."))
    img, pr = R.raster(asm + crown + straps, glass=[cry], azim=-58, elev=28, dist=3.0, frame=[(-28, -60, -30), (30, 60, 14)], size=(1000, 760), shadow=False)
    S.append((img, pr, [], "6  Straps", "20 mm leather straps on 20 mm spring bars.\nThe 1.5 mm holes are used as delivered."))
    fig = plt.figure(figsize=(20, 14.2))
    fig.text(0.02, 0.985, f"Aluminum watch {T.VER}: assembly", fontsize=26, weight="bold", color="#2b2b2b", va="top")
    fig.text(0.02, 0.952, "Shell, bezel ring and crown cap: SLM aluminum. Parts drawn in amber: PLA, printed black on genesis to fit the metal.",
             fontsize=13, color="#555", va="top")
    for i, (img, pr, arrows, t, c) in enumerate(S):
        ax = fig.add_axes([0.01 + (i % 3) * 0.33, 0.50 - (i // 3) * 0.47, 0.32, 0.40])
        ax.imshow(img); ax.set_axis_off()
        for a, b in arrows:
            (x0, y0), (x1, y1) = pr(a)[0], pr(b)[0]
            ax.annotate("", (x1, y1), (x0, y0), arrowprops=dict(arrowstyle="-|>", lw=3, color="#d2441b", mutation_scale=28))
        ax.text(0.03, 1.07, t, transform=ax.transAxes, fontsize=17, weight="bold", color="#2b2b2b", va="top")
        ax.text(0.03, -0.01, c, transform=ax.transAxes, fontsize=12, color="#444", va="top")
    fig.savefig(OUT / f"assembly_{T.VER}.png", dpi=80)
    plt.close(fig)
    print("wrote", f"assembly_{T.VER}.png")


def full(M, straps):
    D = R.dial()
    asm = [(M["shell"], SHELL_C, True), (M["bezel ring"], RING_C), (M["thread ring"], BLACK_PLA), (M["core"], BLACK_PLA), (M["cap"], RING_C),
           (M["sleeve"], BLACK_PLA)] + D
    hero, _ = R.raster(asm + straps, glass=[M["crystal"]], azim=-62, elev=30, dist=2.7, frame=[(-26, -48, -24), (28, 48, 14)], size=(1500, 1300), top=0.02)
    low, _ = R.raster(asm, glass=[M["crystal"]], azim=-20, elev=-28, dist=3.0, size=(900, 560), shadow=False)
    apart = [(M["shell"], SHELL_C, True)] + lift([(M["core"], PLA_C)], 13) + lift(D, 23) + lift([(M["thread ring"], PLA_C)], 32) + \
        lift([(M["bezel ring"], RING_C)], 39) + lift([(M["sleeve"], PLA_C)], 0, 8) + lift([(M["cap"], RING_C)], 0, 14)
    parts, _ = R.raster(apart, glass=[M["crystal"].translate([0, 0, 46])], azim=-55, elev=22, dist=3.2, size=(800, 900), shadow=False)
    fig = plt.figure(figsize=(24, 13))
    fig.text(0.015, 0.985, f"Aluminum watch {T.VER}: full assembly", fontsize=28, weight="bold", color="#2b2b2b", va="top")
    fig.text(0.015, 0.95, f"D42 x {T.BEZ_TOP - T.CASE_BOT:.1f} mm, 51 mm lug to lug, 38 x 1.0 glass. Black anodized shell, natural ring and crown.", fontsize=14, color="#555", va="top")
    ax = fig.add_axes([0.0, 0.0, 0.52, 0.93]); ax.imshow(hero); ax.set_axis_off()
    ax = fig.add_axes([0.53, 0.47, 0.22, 0.47]); ax.imshow(parts); ax.set_axis_off()
    ax.set_title("all parts (amber = PLA inside)", fontsize=13, loc="left")
    ax = fig.add_axes([0.77, 0.58, 0.22, 0.32]); ax.imshow(low); ax.set_axis_off()
    ax.set_title("from below", fontsize=13, loc="left")
    ax = fig.add_axes([0.53, 0.01, 0.47, 0.44])
    cut = lambda m: m.translate([0, -W.SW_Y, 0]).rotate([-90, 0, 0])                                                      # noqa: E731
    for m, c in [(M["shell"], (0.36, 0.36, 0.39)), (M["core"], PLA_C), (M["thread ring"], PLA_C), (M["bezel ring"], RING_C), (M["sleeve"], PLA_C),
                 (M["cap"], RING_C), (M["crystal"], (0.70, 0.85, 1.0))] + [(m, c) for m, c in D]:
        for p in cut(m).slice(0.0).to_polygons():
            ax.fill(*np.vstack([p, p[:1]]).T, fc=c, ec="#222", lw=0.6)
    labels = [("glass 38 x 1.0", (-6, 8.2), (-17, 12.2)), ("watch PCB, LEDs up", (-12, 4.5), (-38, 9.6)), ("PLA core: ledge, thread;\nbead in the groove", (-17.6, 3.0), (-38, 6.0)),
              ("key rib", (-19.1, 1.2), (-38, 2.8)), ("CR2032", (-3, 1.8), (-38, 0.4)),
              (f"floor {T.FLOOR_Z - T.CASE_BOT:.2f}; {T.SW_FLOOR:.1f} under the switch", (-8, -0.9), (-34, -5.0)), ("PTS647 switch", (15.5, 1.5), (2, -5.0)),
              ("metal bezel ring", (19.8, 8.0), (26, 11.6)), ("PLA thread ring: clamps the PCB", (17.6, 6.0), (26, 9.2)), ("metal shell", (20.2, 5.8), (26, 6.9)),
              ("metal cap", (23.0, 3.6), (26, 4.6)), ("PLA sleeve, press-fit on the rod", (20.0, 3.1), (26, 2.0)), ("collar around the hole", (19.8, -1.0), (26, -1.6))]
    for t, xy, txt in labels:
        ax.annotate(t, xy, txt, fontsize=12, color="#222", ha="left", va="center", arrowprops=dict(arrowstyle="-", color="#666", lw=0.8, shrinkA=3, shrinkB=1))
    ax.set_aspect("equal"); ax.set_xlim(-39, 48); ax.set_ylim(-6.5, 14); ax.set_yticks([]); ax.set_xticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.set_title("section through the crown axis (3 o'clock right)", fontsize=14, loc="left")
    fig.savefig(OUT / f"assembly_full_{T.VER}.png", dpi=80)
    plt.close(fig)
    print("wrote", f"assembly_full_{T.VER}.png")


if __name__ == "__main__":
    M, straps = scene()
    if "--steps" not in sys.argv:
        full(M, straps)
    if "--full" not in sys.argv:
        steps(M, straps)
