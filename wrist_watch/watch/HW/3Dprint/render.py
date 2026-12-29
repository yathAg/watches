"""Presentation renders of the watch case V6: black PLA case, light gray PLA bezel and crown. File names follow W.VER.

  renders/assembly_<VER>.png       numbered steps (cradle off -> crystal -> PCB -> bezel -> crown -> straps)
  renders/assembly_full_<VER>.png  the assembled watch: hero view on 20 mm straps, the curved underside, side view against
                                the MK II body, and a labelled section through the crown axis

Rasteriser: numpy z-buffer on the manifold meshes, 2x supersampled, flat shaded, back faces culled, outlines where
the part changes or the surface creases (> 30 deg); the crystal is drawn as tinted glass over the scene. The watch PCB
is a stand-in (same layout as the programming jig's render.py): TQFP-32, SOIC-16, LED grid, the measured switch, a CR2032.

    python render.py
"""
from math import cos, radians, sin

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from manifold3d import CrossSection, FillRule, Manifold

import watch_case as W

R = W.RENDERS
BG_TOP, BG_BOT = np.array([0.97, 0.97, 0.96]), np.array([0.86, 0.87, 0.88])
EDGE_C = np.array([0.10, 0.10, 0.12])
CASE_C = (0.17, 0.17, 0.19)         # black PLA
BEZEL_C = (0.74, 0.75, 0.77)        # light gray PLA
CROWN_C = BEZEL_C
LETTER_C = (0.78, 0.06, 0.18)       # red PLA
CRADLE_C = (0.95, 0.62, 0.22)       # PETG, shown orange so it reads
DIAL_C = (0.13, 0.13, 0.16)
BLACK_C = (0.10, 0.10, 0.11)
METAL_C = (0.78, 0.79, 0.82)
LED_C = (0.96, 0.95, 0.90)
SMD_C = (0.62, 0.52, 0.38)
CELL_C = (0.72, 0.73, 0.76)
STRAP_C = (0.42, 0.25, 0.13)
GLASS_C = np.array([0.80, 0.90, 1.00])


# ---------- scene ----------
def box(x, y, z0, sx, sy, sz):
    return Manifold.cube([sx, sy, sz]).translate([x - sx / 2, y - sy / 2, z0])


def cyl(x, y, z0, d, h, n=96):
    return Manifold.cylinder(h, d / 2, d / 2, n).translate([x, y, z0])


def dial():
    """Watch PCB at its assembled height, LED side up (layout from the gerbers), PTS647 + CR2032 underneath."""
    zb, zt = W.PCB_BOT, W.PCB_TOP
    leds = [(-2.3, 4.5), (6.9, 4.5), (-2.3, 2.0), (2.3, 2.0), (6.9, 2.0)] + \
           [(x, y) for y in (-0.5, -3.0) for x in (-6.9, -2.3, 2.3, 6.9)]
    sw = box(W.SW_BACK + W.SW_DEPTH / 2, W.SW_Y, zb - W.HANG_SWITCH, W.SW_DEPTH, W.SW_W, W.HANG_SWITCH)
    stem = Manifold.cylinder(W.SW_TIP_R - W.SW_FRONT + 0.1, W.ROD_BASE_D / 2, W.ROD_TIP_D / 2, 64) \
        .rotate([0, 90, 0]).translate([W.SW_FRONT - 0.1, W.SW_Y, W.Z_CROWN])
    return [(cyl(0, 0, zb, 2 * W.PCB_R, W.PCB_T, 180), DIAL_C),
            (box(0, 11.38, zt, 7.0, 7.0, 1.0), BLACK_C),                      # TQFP-32
            (box(0, -10.76, zt, 7.5, 10.3, W.RTC_H), BLACK_C),                    # SOIC-16
            (box(-7.7, 11.0, zt, 2.0, 3.6, 0.8), SMD_C),
            (Manifold.batch_boolean([box(x, y, zt, 1.6, 0.8, 0.6) for x, y in leds], W.OpType.Add), LED_C),
            (sw, METAL_C), (stem, BLACK_C),
            (cyl(-0.66, -0.83, zb - W.HANG_CELL, 20.0, 3.2), CELL_C)]                  # CR2032 (holder omitted)


def strap(sign, t, length=62.0, bend_r=48.0):
    """Leather strap wrapped round the spring bar, curving down toward the wrist."""
    s = np.linspace(0, length, 80)
    a = s / bend_r
    cy, cz = W.BAR_Y + bend_r * np.sin(a), W.BAR_Z - bend_r * (1 - np.cos(a))
    ny, nz = np.sin(a), np.cos(a)
    outer = np.c_[cy + ny * t / 2, cz + nz * t / 2]
    inner = np.c_[cy - ny * t / 2, cz - nz * t / 2][::-1]
    cap = [(W.BAR_Y + t / 2 * cos(q), W.BAR_Z + t / 2 * sin(q)) for q in np.linspace(1.5 * np.pi, 0.5 * np.pi, 24)]
    cs = CrossSection([np.vstack([outer, inner, cap])], FillRule.NonZero)
    w = 2 * W.LUG_IN_X - 0.3
    m = Manifold.extrude(cs, w).translate([0, 0, -w / 2]).transform(
        np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], dtype=float))     # (y, z, x) -> (x, y, z)
    return m if sign > 0 else m.mirror([0, 1, 0])


def scene():
    M, B = W.build()
    straps = [(strap(1, W.STRAP_T[12]), STRAP_C), (strap(-1, W.STRAP_T[6]), STRAP_C)]
    return M, straps


# ---------- rasteriser ----------
def camera(centre, radius, azim, elev, dist):
    a, e = np.radians(azim), np.radians(elev)
    d = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    eye = centre + d * radius * dist
    fwd = -d
    right = np.cross(fwd, [0, 0, 1.0]); right /= np.linalg.norm(right)
    up = np.cross(right, fwd)
    return eye, right, up, fwd


def box_blur(a, r):
    c = np.cumsum(np.pad(a, ((r + 1, r), (0, 0)), mode="edge"), 0)
    a = (c[2 * r + 1:] - c[:-2 * r - 1]) / (2 * r + 1)
    c = np.cumsum(np.pad(a, ((0, 0), (r + 1, r)), mode="edge"), 1)
    return (c[:, 2 * r + 1:] - c[:, :-2 * r - 1]) / (2 * r + 1)


def tris_of(items):
    T, C, P = [], [], []
    for pid, (m, c, *_) in enumerate(items):
        mesh = m.to_mesh()
        v = np.asarray(mesh.vert_properties)[:, :3].astype(float)
        t = v[np.asarray(mesh.tri_verts)]
        T.append(t); C.append(np.tile(np.array(c, float), (len(t), 1))); P.append(np.full(len(t), pid))
    return np.concatenate(T), np.concatenate(C), np.concatenate(P)


def raster(items, glass=(), azim=-60, elev=30, dist=3.4, frame=None, size=(1800, 1250), top=0.05, ss=2, shadow=True):
    """-> (RGB image, proj(points) -> pixel xy). items: [(Manifold, colour)] or (Manifold, colour, True) for a
    part built from thin slabs (the case): it is shaded with normals taken from the smoothed depth buffer, so the
    slab steps read as the slope they stand for. glass: [Manifold] drawn tinted."""
    T, C, P = tris_of(items)
    pts = T.reshape(-1, 3) if frame is None else np.array(frame, float)
    centre = (pts.min(0) + pts.max(0)) / 2
    radius = np.linalg.norm(pts.max(0) - pts.min(0)) / 2
    eye, right, up, fwd = camera(centre, radius, azim, elev, dist)
    Wp, Hp = size
    W2, H2 = Wp * ss, Hp * ss
    fr = pts - eye
    fu, fv = (fr @ right) / (fr @ fwd), (fr @ up) / (fr @ fwd)
    s = min(W2 * 0.92 / (fu.max() - fu.min()), H2 * (0.94 - top) / (fv.max() - fv.min()))
    uc, vc = (fu.min() + fu.max()) / 2, (fv.min() + fv.max()) / 2

    def project(X):
        rel = X - eye
        z = rel @ fwd
        return ((rel @ right) / z - uc) * s + W2 / 2, H2 * (top + 0.97) / 2 - ((rel @ up) / z - vc) * s, 1.0 / z

    def scan(T, on_pixel):
        n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
        front = (n * (eye - T.mean(1))).sum(1) > 0
        px, py, iz = project(T.reshape(-1, 3))
        px, py, iz = px.reshape(-1, 3), py.reshape(-1, 3), iz.reshape(-1, 3)
        for k in np.nonzero(front)[0]:
            xs, ys, ws = px[k], py[k], iz[k]
            x0, x1 = int(max(np.floor(xs.min()), 0)), int(min(np.ceil(xs.max()), W2 - 1))
            y0, y1 = int(max(np.floor(ys.min()), 0)), int(min(np.ceil(ys.max()), H2 - 1))
            if x1 < x0 or y1 < y0:
                continue
            d = (ys[1] - ys[2]) * (xs[0] - xs[2]) + (xs[2] - xs[1]) * (ys[0] - ys[2])
            if abs(d) < 1e-12:
                continue
            gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
            b0 = ((ys[1] - ys[2]) * (gx - xs[2]) + (xs[2] - xs[1]) * (gy - ys[2])) / d
            b1 = ((ys[2] - ys[0]) * (gx - xs[2]) + (xs[0] - xs[2]) * (gy - ys[2])) / d
            inside = (b0 >= -1e-6) & (b1 >= -1e-6) & (1 - b0 - b1 >= -1e-6)
            if inside.any():
                on_pixel(k, slice(y0, y1 + 1), slice(x0, x1 + 1), inside, b0 * ws[0] + b1 * ws[1] + (1 - b0 - b1) * ws[2])

    n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
    n /= np.linalg.norm(n, axis=1)[:, None] + 1e-12
    view = eye - T.mean(1); view /= np.linalg.norm(view, axis=1)[:, None]
    key = -0.45 * right + 0.65 * up - 0.60 * fwd; key /= np.linalg.norm(key)
    fill = 0.70 * right + 0.10 * up - 0.70 * fwd; fill /= np.linalg.norm(fill)
    lam = 0.36 + 0.55 * np.clip(n @ key, 0, 1) + 0.20 * np.clip(n @ fill, 0, 1)
    h = key[None, :] + view; h /= np.linalg.norm(h, axis=1)[:, None]
    shade = np.clip(C * lam[:, None] + 0.25 * np.clip((n * h).sum(1), 0, 1)[:, None] ** 40, 0, 1)

    zbuf = np.zeros((H2, W2)); img = np.zeros((H2, W2, 3)); ids = np.full((H2, W2), -1); nb = np.zeros((H2, W2, 3))

    def paint(k, sy, sx, inside, wz):
        zb = zbuf[sy, sx]
        m = inside & (wz > zb)
        zb[m] = wz[m]
        img[sy, sx][m] = shade[k]; ids[sy, sx][m] = P[k]; nb[sy, sx][m] = n[k]
    scan(T, paint)

    soft = [pid for pid, it in enumerate(items) if len(it) > 2 and it[2]]
    if soft:                                             # slab-built parts: normals from the smoothed depth
        sm = np.isin(ids, soft)
        yy, xx = np.mgrid[0:H2, 0:W2]
        z = np.where(sm, 1.0 / np.maximum(zbuf, 1e-9), 0.0)
        pv = np.stack([((xx + 0.5 - W2 / 2) / s + uc) * z, ((H2 * (top + 0.97) / 2 - yy - 0.5) / s + vc) * z, z], -1)
        blur = lambda a: box_blur(box_blur(a, 4), 4)
        wb = blur(sm.astype(float))
        pb = np.stack([blur(pv[..., i]) for i in range(3)], -1) / np.maximum(wb, 1e-6)[..., None]
        good = sm & (wb > 0.6) & (np.abs(pb[..., 2] - z) < 0.3)          # not across a depth jump
        gx, gy = np.zeros_like(pb), np.zeros_like(pb)
        gx[:, 1:-1] = pb[:, 2:] - pb[:, :-2]
        gy[1:-1] = pb[2:] - pb[:-2]
        good[:, 1:-1] &= good[:, 2:] & good[:, :-2]
        good[1:-1] &= good[2:] & good[:-2]
        nv = np.cross(gx[good], gy[good])
        nv /= np.linalg.norm(nv, axis=1)[:, None] + 1e-12
        nv[(nv * pb[good]).sum(1) > 0] *= -1                             # toward the camera
        nw = nv[:, :1] * right + nv[:, 1:2] * up + nv[:, 2:] * fwd
        vw = -(pb[good][:, :1] * right + pb[good][:, 1:2] * up + pb[good][:, 2:] * fwd)
        vw /= np.linalg.norm(vw, axis=1)[:, None]
        col = np.array([items[i][1] for i in ids[good]], float)
        lam_s = 0.36 + 0.55 * np.clip(nw @ key, 0, 1) + 0.20 * np.clip(nw @ fill, 0, 1)
        hs = key[None, :] + vw
        hs /= np.linalg.norm(hs, axis=1)[:, None]
        img[good] = np.clip(col * lam_s[:, None] + 0.25 * np.clip((nw * hs).sum(1), 0, 1)[:, None] ** 40, 0, 1)
        nb[good] = nw
        nb[sm & ~good] = 0                                               # no crease lines on the raw slab steps

    grad = np.linspace(0, 1, H2)[:, None, None]
    bg = BG_TOP * (1 - grad) + BG_BOT * grad
    mask = (ids >= 0).astype(float)
    if shadow:
        dy, dx = int(0.012 * H2), int(0.008 * W2)
        sh = np.zeros_like(mask); sh[dy:, dx:] = mask[:-dy, :-dx]
        for r in (20, 20, 20):
            sh = box_blur(sh, r)
        bg = bg * (1 - 0.26 * sh[:, :, None])
    out = np.where(mask[:, :, None] > 0, img, bg)
    e = np.zeros((H2, W2), bool)
    fg = ids >= 0
    fg &= np.abs(nb).sum(-1) > 0
    e[:, :-1] |= (ids[:, :-1] != ids[:, 1:]) | (fg[:, :-1] & fg[:, 1:] & ((nb[:, :-1] * nb[:, 1:]).sum(-1) < 0.86))
    e[:-1, :] |= (ids[:-1, :] != ids[1:, :]) | (fg[:-1, :] & fg[1:, :] & ((nb[:-1, :] * nb[1:, :]).sum(-1) < 0.86))
    e[:, 1:] |= e[:, :-1].copy()
    lum = out.mean(-1)
    dark = e & (lum < 0.30)
    light = e & ~dark
    out[light] = out[light] * 0.30 + EDGE_C * 0.70
    out[dark] = out[dark] * 0.45 + 0.55 * np.array([0.55, 0.55, 0.58])

    if glass:                                            # tinted glass in front of what is behind it
        Tg = np.concatenate([np.asarray(g.to_mesh().vert_properties)[:, :3][np.asarray(g.to_mesh().tri_verts)]
                             for g in glass])
        gz = np.zeros((H2, W2))

        def gpaint(k, sy, sx, inside, wz):
            zb = gz[sy, sx]
            m = inside & (wz > zb) & (wz > zbuf[sy, sx])
            zb[m] = wz[m]
        scan(Tg, gpaint)
        gm = gz > 0
        out[gm] = out[gm] * 0.80 + GLASS_C * 0.20
        yy = np.arange(H2)[:, None] + np.arange(W2)[None, :] * 0.6             # soft diagonal glint
        glint = gm & (np.mod(yy, 0.9 * H2) < 0.05 * H2)
        out[glint] = out[glint] * 0.75 + 0.25

    out = out.reshape(Hp, ss, Wp, ss, 3).mean((1, 3))

    def proj(X):
        x, y, _ = project(np.atleast_2d(np.asarray(X, float)))
        return np.c_[x / ss, y / ss]
    return out, proj


# ---------- sheets ----------
def crown_items(M, dx=0.0):
    return [((M["crown"] - M["letter"]).translate([dx, 0, 0]), CROWN_C), (M["letter"].translate([dx, 0, 0]), LETTER_C)]


def steps(M, straps):
    body = [(M["case"], CASE_C, True)]
    bez, crown, cry, D = [(M["bezel"], BEZEL_C)], crown_items(M), M["crystal"], dial()
    lift = lambda items, dz: [(m.translate([0, 0, dz]), c, *r) for m, c, *r in items]
    frame = [(-28, -28, -4), (30, 28, 30)]
    kw = dict(azim=-58, elev=28, dist=3.0, frame=frame, size=(1000, 760), shadow=False)
    S = []
    img, pr = raster(lift(body, 14) + [(M["cradle"], CRADLE_C, True)], **kw)
    S.append((img, pr, [((-24, -3, 12), (-24, -3, 1))], "1  Pull the PETG cradle off",
              "Hold the case, take the tab at 9 o'clock and pull the cradle\nstraight down, away from the back."))
    img, pr = raster(bez, glass=[cry.translate([0, 0, 9])], **kw)
    S.append((img, pr, [((0, 0, W.CRYSTAL_BOT + 12), (0, 0, W.CRYSTAL_BOT + 3))], "2  Glue the crystal into the bezel",
              f"Thin bead of glue on the seat; drop the {W.CRYSTAL_D:.0f} x {W.CRYSTAL_T:.1f} crystal in and\npress it flat. Let it cure."))
    tilted = [(m.rotate([0, 8, 0]).translate([-1.6, 0, 11]), c) for m, c in D]   # 9 o'clock side up, rod low
    img, pr = raster(body + tilted, **kw)
    S.append((img, pr, [((6, 0, 25), (12, 0, 17))], "3  Watch PCB in, LEDs up",
              "Tilt it a little, 9 o'clock side up, and feed the switch rod into the hole\nat 3 o'clock; then press the board flat onto the ledge."))
    img, pr = raster(body + D + lift(bez, 12), glass=[cry.translate([0, 0, 12])], **kw)
    S.append((img, pr, [((0, -24, 24), (-17, -17, 24))], "4  Bezel on",
              "Screw it on clockwise, about two turns, until it is hand tight.\nIts lip then clamps the PCB. A hairline gap under the bezel is normal."))
    asm = body + D + bez
    img, pr = raster(asm + crown_items(M, 9), glass=[cry], **kw)
    S.append((img, pr, [((W.CAP_R0 + 8, W.SW_Y - 7, W.Z_CROWN - 3), (W.CAP_R0 + 1, W.SW_Y - 7, W.Z_CROWN - 3))],
              "5  Press the crown on", f"Push until the switch rod reaches the bottom of the socket. The cap then\nstays {W.SW_TRAVEL + W.CAP_GAP:.2f} mm clear of the case, so the switch can click."))
    img, pr = raster(asm + crown + straps, glass=[cry], azim=-58, elev=28, dist=3.0,
                     frame=[(-28, -60, -30), (30, 60, 14)], size=(1000, 760), shadow=False)
    S.append((img, pr, [], "6  Straps", f"The {W.BAR_HOLE_D} mm bar holes are used as printed. Fit 20 mm\nleather straps on 20 mm spring bars."))
    fig = plt.figure(figsize=(20, 14.2))
    fig.text(0.02, 0.985, f"Watch case MK III {W.VER}: assembly", fontsize=26, weight="bold", color="#2b2b2b", va="top")
    fig.text(0.02, 0.952, "Case in black PLA, bezel and crown in light gray PLA. No carrier, no springs, no screws: the board lies on the "
             "case's own ledge and the bezel clamps it.", fontsize=13, color="#555", va="top")
    for i, (img, pr, arrows, t, c) in enumerate(S):
        ax = fig.add_axes([0.01 + (i % 3) * 0.33, 0.50 - (i // 3) * 0.47, 0.32, 0.40])
        ax.imshow(img); ax.set_axis_off()
        for a, b in arrows:
            (x0, y0), (x1, y1) = pr(a)[0], pr(b)[0]
            ax.annotate("", (x1, y1), (x0, y0), arrowprops=dict(arrowstyle="-|>", lw=3, color="#d2441b",
                                                                 mutation_scale=28))
        ax.text(0.03, 1.07, t, transform=ax.transAxes, fontsize=17, weight="bold", color="#2b2b2b", va="top")
        ax.text(0.03, -0.01, c, transform=ax.transAxes, fontsize=12, color="#444", va="top")
    fig.savefig(R / f"assembly_{W.VER}.png", dpi=80)
    plt.close(fig)
    print("wrote", f"assembly_{W.VER}.png")


def silhouette(m):
    """Side elevation from 3 o'clock: (y, z) outline."""
    return m.transform(np.array([[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, 0]], dtype=float)).project()


def full(M, straps):
    D = dial()
    asm = [(M["case"], CASE_C, True), (M["bezel"], BEZEL_C)] + crown_items(M) + D
    hero, _ = raster(asm + straps, glass=[M["crystal"]], azim=-62, elev=30, dist=2.7,
                     frame=[(-26, -48, -24), (28, 48, 14)], size=(1500, 1300), top=0.02)
    low, _ = raster(asm, glass=[M["crystal"]], azim=-20, elev=-28, dist=3.0, size=(900, 560), shadow=False)
    fig = plt.figure(figsize=(24, 13))
    fig.text(0.015, 0.985, f"Watch case MK III {W.VER}: full assembly", fontsize=28, weight="bold", color="#2b2b2b", va="top")
    fig.text(0.015, 0.95, f"D42 x {W.BEZ_TOP - W.CASE_BOT:.1f} mm at the centre, 51 mm lug to lug, 20 mm straps. "
             "Black PLA case, light gray PLA bezel and crown, red Y.", fontsize=14, color="#555", va="top")
    ax = fig.add_axes([0.0, 0.0, 0.55, 0.93]); ax.imshow(hero); ax.set_axis_off()

    # side view vs MK II, and the underside
    ax = fig.add_axes([0.565, 0.68, 0.23, 0.24])
    body = Manifold.batch_boolean([M["case"], M["bezel"], M["crown"]], W.OpType.Add)
    for p in silhouette(body).to_polygons():
        ax.fill(*np.vstack([p, p[:1]]).T, fc="#4a4a50", ec="#222", lw=1.0)
    for p in silhouette(W.MK2_BODY).to_polygons():
        ax.plot(*np.vstack([p, p[:1]]).T, color="#b13bb1", lw=1.6, ls="--")
    ax.plot([], [], color="#b13bb1", ls="--", label="MK II body")
    ax.fill([], [], fc="#4a4a50", label=W.VER)
    ax.legend(loc="lower center", fontsize=11, ncol=2, frameon=False, bbox_to_anchor=(0.5, -0.5))
    ax.set_aspect("equal"); ax.set_xlim(-27, 27); ax.set_ylim(-4.5, 11); ax.grid(alpha=0.25)
    ax.set_title("side view from 3 o'clock (12 o'clock right), mm", fontsize=13, loc="left")
    ax = fig.add_axes([0.80, 0.64, 0.20, 0.29]); ax.imshow(low); ax.set_axis_off()
    ax.set_title("from below (printed on the PETG cradle)", fontsize=13, loc="left")

    # labelled section through the crown axis
    ax = fig.add_axes([0.555, 0.02, 0.44, 0.56])
    cutm = lambda m: m.translate([0, -W.SW_Y, 0]).rotate([-90, 0, 0])
    parts = [("case", M["case"], (0.30, 0.30, 0.33)), ("bezel", M["bezel"], BEZEL_C), ("crown", M["crown"], CROWN_C),
             ("crystal", M["crystal"], (0.70, 0.85, 1.0))] + [(f"d{i}", m, c) for i, (m, c) in enumerate(D)]
    for _, m, c in parts:
        for p in cutm(m).slice(0.0).to_polygons():
            ax.fill(*np.vstack([p, p[:1]]).T, fc=c, ec="#222", lw=0.6)
    labels = [(f"crystal {W.CRYSTAL_D:.0f} x {W.CRYSTAL_T:.1f}, glued", (-6, 8.2), (-17, 12.2), "left"),
              ("watch PCB, LEDs up", (-12, 4.5), (-37, 8.0), "left"),
              ("PCB ledge (one\npiece with the case)", (-16.6, 3.2), (-37, 4.6), "left"),
              ("CR2032", (-3, 1.8), (-37, 0.6), "left"),
              ("floor 1.44; 0.56 under the switch", (-8, -0.7), (-33, -4.6), "left"),
              ("PTS647 switch (on the PCB back)", (15.5, 1.5), (-3, -4.6), "left"),
              ("bezel: its lip clamps the PCB rim", (19.6, 8.2), (25.5, 11.4), "left"),
              (f"thread P{W.TH_P}", (19.4, 6.2), (25.5, 8.6), "left"),
              ("dished recess, never touched", (20.4, 4.6), (25.5, 6.0), "left"),
              ("crown, one piece", (22.4, 2.5), (25.5, 3.0), "left"),
              ("straight socket, press-fit;\nthe rod ends on its bottom", (18.6, 0.2), (25.5, -2.6), "left")]
    for t, xy, txt, ha in labels:
        ax.annotate(t, xy, txt, fontsize=12, color="#222", ha=ha, va="center",
                    arrowprops=dict(arrowstyle="-", color="#666", lw=0.8, shrinkA=3, shrinkB=1))
    ax.set_aspect("equal"); ax.set_xlim(-38, 46); ax.set_ylim(-6, 14); ax.set_yticks([]); ax.set_xticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.set_title("section through the crown axis (3 o'clock right), mm", fontsize=14, loc="left")
    fig.savefig(R / f"assembly_full_{W.VER}.png", dpi=80)
    plt.close(fig)
    print("wrote", f"assembly_full_{W.VER}.png")


if __name__ == "__main__":
    import sys
    M, straps = scene()
    if "--steps" not in sys.argv:                         # run "--full" and "--steps" side by side to save time
        full(M, straps)
    if "--full" not in sys.argv:
        steps(M, straps)
