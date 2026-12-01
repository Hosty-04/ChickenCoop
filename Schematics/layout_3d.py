# Generuje izometrický náhled rozmístění komponent (layout_3d.svg) z rozložení v layout.svg.
# Spuštění: python3 layout_3d.py  (PNG: cairosvg layout_3d.svg -o layout_3d.png)
import math
C, S = math.cos(math.radians(30)), math.sin(math.radians(30))
K = 1.0
FS = 7.5
def P(x, y, z):  # isometric: x -> up-right, y (outward) -> down-right, z up
    return ((x + y) * C * K, (-x * S + y * S - z) * K)

out = []
def poly(pts, fill, stroke="#000", sw=0.6, extra=""):
    d = " ".join(f"{a:.2f},{b:.2f}" for a, b in (P(*p) for p in pts))
    out.append(f'<polygon points="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>')
def line(pts, stroke="#000", sw=0.6, extra=""):
    d = " ".join(f"{a:.2f},{b:.2f}" for a, b in (P(*p) for p in pts))
    out.append(f'<polyline points="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>')

def shade(hexc, f):
    h = hexc.lstrip('#'); r, g, b = (int(h[i:i+2], 16) for i in (0, 2, 4))
    if f >= 1: r, g, b = (int(v + (255 - v) * (f - 1)) for v in (r, g, b))
    else: r, g, b = (int(v * f) for v in (r, g, b))
    return f"#{r:02x}{g:02x}{b:02x}"

def box(x0, x1, y0, y1, z0, z1, col, sw=0.6):
    poly([(x0,y0,z0),(x0,y1,z0),(x0,y1,z1),(x0,y0,z1)], shade(col, 0.78), sw=sw)   # -x face
    poly([(x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1)], col, sw=sw)                # +y front
    poly([(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)], shade(col, 1.45), sw=sw)    # +z top

def duct(pts, col="#ffffff", w=2.6, d=1.4):
    """cable trunking (lišta) along wall face, orthogonal segments in x/z plane"""
    for (xa, _, za), (xb, _, zb) in zip(pts, pts[1:]):
        if za == zb:
            x0, x1 = sorted((xa, xb)); box(x0 - w/2, x1 + w/2, 0, d, za - w/2, za + w/2, col, sw=0.45)
        else:
            z0, z1 = sorted((za, zb)); box(xa - w/2, xa + w/2, 0, d, z0 - w/2, z1 + w/2, col, sw=0.45)

def label(anchor, dx, dy, text, anchor_side="start"):
    ax, ay = P(*anchor); tx, ty = ax + dx, ay + dy
    out.append(f'<circle cx="{ax:.2f}" cy="{ay:.2f}" r="0.9" fill="#000"/>')
    out.append(f'<polyline points="{ax:.2f},{ay:.2f} {tx:.2f},{ty:.2f} {tx + (3 if anchor_side=="start" else -3):.2f},{ty:.2f}" fill="none" stroke="#000" stroke-width="0.4"/>')
    lines = text.split("|")
    for i, t in enumerate(lines):
        x = tx + (4 if anchor_side == "start" else -4)
        out.append(f'<text x="{x:.2f}" y="{ty + FS*0.35 + i*FS*1.15:.2f}" font-family="DejaVu Sans, sans-serif" font-size="{FS}" text-anchor="{anchor_side}">{t}</text>')

WALL = "#e9e4dc"; GROUND = "#f4f4f2"; BOX = "#d9d9d9"; CABLE = "#ffffff"

def wall_base(W, H, depth_ground):
    box(-4, W + 4, -7, depth_ground, -3, 0, GROUND)            # ground / floor
    box(0, W, -6, 0, 0, H, WALL)                                 # wall slab, face at y = 0

# ---------------- A: exterior wall ----------------
def exterior():
    W, H = 192.5, 131.8
    wall_base(W, H, 58)
    # entrance door (people)
    box(166, 192.5, 0, 1.6, 0, 122, "#c8bba8")
    line([(187.5, 1.6, 58), (187.5, 1.6, 64)], sw=1.4)
    # cable ducts behind boxes: battery -> K, K -> panel
    duct([(17.8, 0, 96.6), (17.8, 0, 68.4), (49, 0, 68.4)])
    duct([(71.3, 0, 68.4), (148.8, 0, 68.4), (148.8, 0, 96.6)])
    # door guide rails (U-profile) + sliding door
    box(45.5, 49, 0, 2.6, 0, 58.5, "#bfc3c7")
    box(71, 74.5, 0, 2.6, 0, 58.5, "#bfc3c7")
    box(49, 71, 0.6, 1.8, 3, 47, "#f2f2f2")
    line([(60, 1.2, 47), (60, 1.2, 58.5)], sw=0.8)          # door ↔ box link as in original
    # boxes
    box(6.5, 29, 0, 10, 96.6, 117.8, BOX)                   # akumulátor
    box(49, 71.3, 0, 8, 58.5, 79.7, BOX)                    # krabička K
    # PV panel in frame + small roof
    box(137.6, 160, 0, 2, 96.6, 117.8, "#9aa0a6")
    poly([(139, 2, 98), (158.6, 2, 98), (158.6, 2, 116.4), (139, 2, 116.4)], "#2f4a6b", sw=0.4)
    for i in range(1, 4):
        xx = 139 + i * (19.6 / 4); line([(xx, 2, 98), (xx, 2, 116.4)], stroke="#8fa6c2", sw=0.3)
    for i in range(1, 3):
        zz = 98 + i * (18.4 / 3); line([(139, 2, zz), (158.6, 2, zz)], stroke="#8fa6c2", sw=0.3)
    poly([(133.6, 0, 125), (164, 0, 125), (164, 16, 121), (133.6, 16, 121)], shade("#a58f73", 1.25))
    poly([(133.6, 16, 121), (164, 16, 121), (164, 16, 119.6), (133.6, 16, 119.6)], "#a58f73")
    poly([(133.6, 0, 125), (133.6, 16, 121), (133.6, 16, 119.6), (133.6, 0, 123.6)], shade("#a58f73", 0.8))
    # run fence at the divider (x = 132), see-through mesh
    L, h = 52, 62
    for yy in (0.8, L / 2, L):
        box(130.8, 133.2, yy - 1.2, yy + 1.2, 0, h, "#8d7b66", sw=0.4)
    st = 5.0
    c = -h
    while c < L:
        # lines y - z = c  and  y + z = c'
        pts = [(y, y - c) for y in (max(0, c), min(L, c + h))]
        if pts[0][0] < pts[1][0]: line([(132, y, z) for y, z in pts], stroke="#666", sw=0.22)
        c += st
    c = 0
    while c < L + h:
        y0, y1 = max(0, c - h), min(L, c)
        if y0 < y1: line([(132, y0, c - y0), (132, y1, c - y1)], stroke="#666", sw=0.22)
        c += st
    line([(132, 0, h), (132, L, h)], sw=0.6); line([(132, 0, 0.2), (132, L, 0.2)], sw=0.4)
    # labels
    label((17.8, 10, 107), -34, -6, "Akumulátor", "end")
    label((60, 8, 69), -68, 8, "Krabička K", "end")
    label((60, 1.8, 25), -62, 14, "Dvířka", "end")
    label((153, 2, 103), 62, -14, "Fotovoltaický|panel pod|stříškou")
    label((180, 1.6, 75), 22, 8, "Vchod")
    label((132, L, 30), 22, 30, "Plot výběhu")
    label((100, 1.4, 68.4), -12, -82, "Lišta s kabely", "end")
    ax, ay = P(60, 40, 0); out.append(f'<text x="{ax:.1f}" y="{ay:.1f}" font-family="DejaVu Sans, sans-serif" font-size="{FS}" font-style="italic" text-anchor="middle" transform="rotate(-30 {ax:.1f} {ay:.1f})">výběh</text>')
    ax, ay = P(170, 52, 0); out.append(f'<text x="{ax:.1f}" y="{ay:.1f}" font-family="DejaVu Sans, sans-serif" font-size="{FS}" font-style="italic" text-anchor="middle" transform="rotate(-30 {ax:.1f} {ay:.1f})">mimo výběh</text>')

# ---------------- B: interior wall ----------------
def interior():
    W, H = 192.5, 131.6
    wall_base(W, H, 50)
    box(27.6, 72.6, 0, 1.6, 0, 114.9, "#c8bba8")            # Vchod (inside)
    line([(66.5, 1.6, 55), (66.5, 1.6, 61)], sw=1.4)
    nests = [(92, 114), (140, 162)]; kx = [(117, 135), (165, 183)]
    kz0, kz1 = 40, 57
    # data cable: from left wall edge high along wall, down to K1, K1 -> K2
    duct([(0, 0, 124), (126, 0, 124), (126, 0, kz1)])
    duct([(135, 0, 48.5), (165, 0, 48.5)])
    for (a, b) in kx:     # short load-cell cable from box down to nest base
        pass
    duct([(121, 0, kz0), (121, 0, 4), (114, 0, 4)], w=1.6, d=1.0)
    duct([(169, 0, kz0), (169, 0, 4), (162, 0, 4)], w=1.6, d=1.0)
    for (a, b), (c, d) in zip(nests, kx):
        box(c, d, 0, 8, kz0, kz1, BOX)
    for (a, b) in nests:
        Dp = 34
        box(a - 1, b + 1, 1, Dp + 1, 0, 2.2, "#c9b48f", sw=0.45)       # base board
        box(a, b, 1.5, Dp, 2.2, 3.6, "#8a8a8a", sw=0.35)              # load-cell gap
        box(a - 0.5, b + 0.5, 1, Dp + 0.5, 3.6, 5.0, "#c9b48f", sw=0.45)  # weighing board
        # sloped nest: higher at wall (30) lower at front (22)
        z0, zb, zf = 5.0, 30, 22
        poly([(a, 1, z0), (a, Dp, z0), (a, Dp, zf), (a, 1, zb)], shade("#d8c39e", 0.8))
        poly([(a, Dp, z0), (b, Dp, z0), (b, Dp, zf), (a, Dp, zf)], "#d8c39e")
        poly([(a, 1, zb), (b, 1, zb), (b, Dp, zf), (a, Dp, zf)], shade("#d8c39e", 1.35))
        poly([(a + 0.25*(b-a), Dp, z0 + 3), (b - 0.25*(b-a), Dp, z0 + 3), (b - 0.25*(b-a), Dp, zf - 4), (a + 0.25*(b-a), Dp, zf - 4)], "#5a4a35", sw=0.4)
    label((126, 8, 48), -22, -112, "Krabička K1", "end")
    label((174, 8, 48), 30, -20, "Krabička K2")
    label((103, 34, 14), -36, 28, "Snáškové hnízdo", "end")
    label((151, 34, 14), 26, 22, "Snáškové hnízdo")
    label((40, 1.6, 60), -48, 6, "Vchod", "end")
    label((20, 1.4, 124), -14, -22, "Lišta s datovým|kabelem z krabičky K", "end")
    label((169, 1, 30), 40, -6, "Kabel|tenzometru")

def render(fn, path):
    out.clear(); fn()
    import re
    xs, ys = [], []
    for m in re.finditer(r'(-?\d+\.\d+),(-?\d+\.\d+)', "".join(out)):
        xs.append(float(m.group(1))); ys.append(float(m.group(2)))
    for m in re.finditer(r'<text x="(-?[\d.]+)" y="(-?[\d.]+)"[^>]*text-anchor="(\w+)"[^>]*>([^<]*)<', "".join(out)):
        x, y, anc, t = float(m.group(1)), float(m.group(2)), m.group(3), m.group(4)
        w = len(t) * FS * 0.58
        xs += [x - (w if anc == "end" else (w/2 if anc == "middle" else 0)), x + (0 if anc == "end" else (w/2 if anc == "middle" else w))]; ys += [y - FS, y + 2]
    return out[:], (min(xs), min(ys), max(xs), max(ys))

A, ba = render(exterior, None); B, bb = render(interior, None)
pad = 4
wA = ba[2] - ba[0]; wB = bb[2] - bb[0]; Wt = max(wA, wB) + 2 * pad
hA = ba[3] - ba[1]; hB = bb[3] - bb[1]; gap = 10
Ht = hA + hB + gap + 2 * pad
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{Wt:.1f}mm" height="{Ht:.1f}mm" viewBox="0 0 {Wt:.1f} {Ht:.1f}">',
       f'<rect width="100%" height="100%" fill="#ffffff"/>',
       f'<g transform="translate({pad - ba[0] + (Wt - 2*pad - wA)/2:.2f},{pad - ba[1]:.2f})">'] + A + ['</g>',
       f'<g transform="translate({pad - bb[0] + (Wt - 2*pad - wB)/2:.2f},{pad + hA + gap - bb[1]:.2f})">'] + B + ['</g></svg>']
open("layout_3d.svg", "w").write("\n".join(svg))
print(Wt, Ht)
