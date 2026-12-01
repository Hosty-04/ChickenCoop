# Generuje izometrický náhled rozmístění komponent kurníku (layout_3d.svg).
# Nahoře: pohled zvenku od západu na stěnu se dvířky (SZ) a stěnu s panelem a vchodem (JZ).
# Dole: řez kurníkem bez střechy, pohled od jihu na zadní stěnu (SV) s hnízdy a stěnu se dvířky (SZ) zevnitř.
# Spuštění: python3 layout_3d.py   (PNG: cairosvg layout_3d.svg -o layout_3d.png)
# Rozměry vycházejí z layout.svg, obrázek není v měřítku.
import math, re, sys

C, S = math.cos(math.radians(30)), math.sin(math.radians(30))
FS = 7.5
FONT = "DejaVu Sans, sans-serif"

def P(x, y, z):  # x -> vpravo nahoru, y -> vpravo dolů, z -> nahoru; viditelné stěny -x, +y, +z
    return ((x + y) * C, (-x + y) * S - z)

out = []
def pts(p): return " ".join(f"{a:.2f},{b:.2f}" for a, b in (P(*q) for q in p))
def poly(p, fill, stroke="#000", sw=0.6):
    out.append(f'<polygon points="{pts(p)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>')
def line(p, stroke="#000", sw=0.6, dash=None):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts(p)}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"{da}/>')

def shade(hexc, f):
    h = hexc.lstrip('#'); r, g, b = (int(h[i:i+2], 16) for i in (0, 2, 4))
    if f >= 1: r, g, b = (int(v + (255 - v) * (f - 1)) for v in (r, g, b))
    else: r, g, b = (int(v * f) for v in (r, g, b))
    return f"#{r:02x}{g:02x}{b:02x}"

def box(x0, x1, y0, y1, z0, z1, col, sw=0.6, faces="xyz"):
    if "x" in faces: poly([(x0,y0,z0),(x0,y1,z0),(x0,y1,z1),(x0,y0,z1)], shade(col, 0.8), sw=sw)
    if "y" in faces: poly([(x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1)], col, sw=sw)
    if "z" in faces: poly([(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)], shade(col, 1.4), sw=sw)

def duct(p, axis, off, sign, w=2.6, d=1.4, col="#ffffff"):
    """Lišta po stěně. axis='y': stěna v rovině y=off (lišta směrem +y·sign),
    axis='x': stěna v rovině x=off. Body jsou (u, z) podél stěny."""
    for (ua, za), (ub, zb) in zip(p, p[1:]):
        if za == zb: u0, u1, z0, z1 = min(ua, ub) - w/2, max(ua, ub) + w/2, za - w/2, za + w/2
        else:        u0, u1, z0, z1 = ua - w/2, ua + w/2, min(za, zb) - w/2, max(za, zb) + w/2
        a, b = sorted((off, off + sign * d))
        if axis == "y": box(u0, u1, a, b, z0, z1, col, sw=0.45)
        else:           box(a, b, u0, u1, z0, z1, col, sw=0.45)

def text(x, y, t, anchor="start", italic=False, rot=0, size=None):
    st = ' font-style="italic"' if italic else ""
    tr = f' transform="rotate({rot} {x:.2f} {y:.2f})"' if rot else ""
    out.append(f'<text x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" font-size="{size or FS}"{st} text-anchor="{anchor}"{tr}>{t}</text>')

def label(anchor, dx, dy, t, side="start"):
    ax, ay = P(*anchor); tx, ty = ax + dx, ay + dy
    stub = 3 if side == "start" else -3
    out.append(f'<circle cx="{ax:.2f}" cy="{ay:.2f}" r="0.9" fill="#000"/>')
    out.append(f'<polyline points="{ax:.2f},{ay:.2f} {tx:.2f},{ty:.2f} {tx + stub:.2f},{ty:.2f}" fill="none" stroke="#000" stroke-width="0.4"/>')
    for i, s in enumerate(t.split("|")):
        text(tx + (4 if side == "start" else -4), ty + FS * 0.35 + i * FS * 1.15, s, side)

def ground_text(x, y, t, axis="x"):
    gx, gy = P(x, y, 0)
    text(gx, gy, t, "middle", italic=True, rot=(-30 if axis == "x" else 30))

def fence(axis, fixed, u0, u1, h=62, post=2.4):
    """Plot z pletiva: axis='x' -> plot běží podél x v rovině y=fixed."""
    L = u1 - u0
    def Q(u, z): return (u0 + u, fixed, z) if axis == "x" else (fixed, u0 + u, z)
    n = max(2, round(L / 30))
    for i in range(n + 1):
        u = u0 + L * i / n
        if axis == "x": box(u - post/2, u + post/2, fixed - post/2, fixed + post/2, 0, h, "#8d7b66", sw=0.4)
        else:           box(fixed - post/2, fixed + post/2, u - post/2, u + post/2, 0, h, "#8d7b66", sw=0.4)
    st, c = 5.0, -h
    while c < L:
        a, b = max(0, c), min(L, c + h)
        if a < b: line([Q(a, a - c), Q(b, b - c)], stroke="#666", sw=0.22)
        c += st
    c = 0.0
    while c < L + h:
        a, b = max(0, c - h), min(L, c)
        if a < b: line([Q(a, c - a), Q(b, c - b)], stroke="#666", sw=0.22)
        c += st
    line([Q(0, h), Q(L, h)], sw=0.6)

WALL, GROUND, BOX, ROOF = "#e9e4dc", "#f4f4f2", "#d9d9d9", "#a58f73"
DOOR, NEST, WOOD = "#c8bba8", "#d8c39e", "#c9b48f"
DX, DY, H, T = 110.0, 132.0, 131.8, 6.0   # SZ stěna = DY, JZ stěna = DX (souřadnice pohledu A)

# ---------- A: pohled zvenku (od západu) ----------
# x: od SZ stěny k JV, y: od SV stěny k JZ. Stěna SZ je plocha -x (x=0), stěna JZ plocha +y (y=DY).
def exterior():
    box(-88, DX + 8, -8, DY + 48, -3, 0, GROUND)
    box(0, DX, 0, DY, 0, H, WALL)                                    # budova
    # SZ stěna: lišty, akumulátor, krabička K, dvířka
    duct([(17.8, 96.6), (17.8, 68.4), (49, 68.4)], "x", 0, -1)
    duct([(71.3, 68.4), (DY, 68.4)], "x", 0, -1)
    duct([(0, 68.4), (16.8, 68.4), (16.8, 96.6)], "y", DY, +1)      # za rohem na JZ stěně k panelu
    box(-2.6, 0, 45.5, 49, 0, 58.5, "#bfc3c7"); box(-2.6, 0, 71, 74.5, 0, 58.5, "#bfc3c7")
    box(-1.8, -0.6, 49, 71, 3, 47, "#f2f2f2")
    line([(-1.2, 60, 47), (-1.2, 60, 58.5)], sw=0.8)
    box(-10, 0, 6.5, 29, 96.6, 117.8, BOX)                         # akumulátor
    box(-8, 0, 49, 71.3, 58.5, 79.7, BOX)                          # krabička K
    # JZ stěna: panel v rámečku, vchod
    box(5.6, 28, DY, DY + 2, 96.6, 117.8, "#9aa0a6")
    poly([(7, DY+2, 98), (26.6, DY+2, 98), (26.6, DY+2, 116.4), (7, DY+2, 116.4)], "#2f4a6b", sw=0.4)
    for i in range(1, 4): xx = 7 + i * 19.6 / 4; line([(xx, DY+2, 98), (xx, DY+2, 116.4)], stroke="#8fa6c2", sw=0.3)
    for i in range(1, 3): zz = 98 + i * 18.4 / 3; line([(7, DY+2, zz), (26.6, DY+2, zz)], stroke="#8fa6c2", sw=0.3)
    box(34, 60.5, DY, DY + 1.6, 0, 122, DOOR)
    line([(55.5, DY + 1.6, 58), (55.5, DY + 1.6, 64)], sw=1.4)
    # plochá střecha s přesahem
    box(-9, DX + 3, -3, DY + 9, H, H + 4.5, ROOF)
    # plot výběhu navazuje na JZ stěnu (pokračuje v její linii)
    fence("x", DY, -80, 0)
    # popisky
    label((-10, 17.8, 107), -38, -4, "Akumulátor", "end")
    label((-8, 60, 69), -66, 6, "Krabička K", "end")
    label((-1.8, 60, 25), -60, 12, "Dvířka", "end")
    label((16.8, DY + 1.4, 84), 62, 18, "Lišta s kabely")
    label((16.8, DY + 2, 103), 64, -26, "Fotovoltaický panel|pod přesahem střechy")
    label((47, DY + 1.6, 30), 58, 14, "Vchod")
    label((70, DY + 9, H + 4.5), 30, -44, "Plochá střecha|s přesahem")
    label((-40, DY, 40), 70, 66, "Plot výběhu")
    ground_text(-44, 52, "výběh", axis="y")
    ground_text(60, DY + 30, "mimo výběh", axis="x")
    # směrovka: sever leží ve směru (-1, -1) (SZ = -x, SV = -y)
    cx, cy = P(-60, DY + 30, 0); out.append(f'<line x1="{cx+9:.2f}" y1="{cy:.2f}" x2="{cx-9:.2f}" y2="{cy:.2f}" stroke="#000" stroke-width="0.7"/>')
    out.append(f'<polygon points="{cx-12:.2f},{cy:.2f} {cx-7:.2f},{cy-2.4:.2f} {cx-7:.2f},{cy+2.4:.2f}" fill="#000"/>')
    text(cx - 14, cy + FS * 0.35, "S", "end")
    text(-0, 0, "", "start")

# ---------- B: řez kurníkem (od jihu, bez střechy a bez JZ a JV stěny) ----------
# X: podél SZ stěny od JZ rohu (0) k S rohu (DY); Y: podél SV stěny od S rohu (0) k JV.
# SZ stěna zevnitř = plocha +Y v Y=0, SV stěna zevnitř = plocha -X v X=DY.
def interior():
    LOW = 14
    box(-T - 4, DY + T + 4, -T - 4, DX + T + 4, -3, 0, GROUND)
    box(0, DY, 0, DX, 0, 0.01, "#efebe4", faces="z")                # podlaha
    box(-T, DY + T, -T, 0, 0, H, WALL)                              # SZ stěna
    box(DY, DY + T, 0, DX + T, 0, H, WALL)                          # SV (zadní) stěna
    # vnitřní strana dvířek v SZ stěně (otvor) – X = DY - y
    poly([(DY-71, 0, 3), (DY-49, 0, 3), (DY-49, 0, 47), (DY-71, 0, 47)], "#6b6257", sw=0.5)
    # hnízda vzadu vpravo vedle sebe, krabičky nad nimi
    nests = [(DX - 62, DX - 38), (DX - 32, DX - 8)]
    kz0, kz1, cz = 44, 61, 76
    kx = [((a + b) / 2) for a, b in nests]
    # datový kabel: od krabiček po zadní stěně k S rohu, po SZ stěně ke krabičce K a skrz zeď
    duct([(kx[1], kz1), (kx[1], cz), (0, cz)], "x", DY, -1)
    duct([(kx[0], kz1), (kx[0], cz)], "x", DY, -1)
    duct([(DY, cz), (DY - 60, cz)], "y", 0, +1)
    px, py = P(DY - 60, 1.4, cz); out.append(f'<circle cx="{px:.2f}" cy="{py:.2f}" r="1.6" fill="#333" stroke="#000" stroke-width="0.4"/>')
    for k in kx: duct([(k, kz0), (k, 6)], "x", DY, -1, w=1.6, d=1.0)   # kabel tenzometru
    for k in kx: box(DY - 8, DY, k - 10, k + 10, kz0, kz1, BOX)
    for a, b in nests:
        Dp, x1 = 34, DY
        box(x1 - Dp - 1, x1, a - 1, b + 1, 0, 2.2, WOOD, sw=0.45)
        box(x1 - Dp, x1 - 0.5, a + 0.5, b - 0.5, 2.2, 3.6, "#8a8a8a", sw=0.35)
        box(x1 - Dp - 0.5, x1, a - 0.5, b + 0.5, 3.6, 5.0, WOOD, sw=0.45)
        z0, zb, zf, x0 = 5.0, 30, 22, x1 - Dp
        poly([(x0, a, z0), (x0, b, z0), (x0, b, zf), (x0, a, zf)], NEST)                       # čelo (otvor)
        poly([(x0, b, z0), (x1, b, z0), (x1, b, zb), (x0, b, zf)], shade(NEST, 0.8))            # bok
        poly([(x0, a, zf), (x0, b, zf), (x1, b, zb), (x1, a, zb)], shade(NEST, 1.35))           # spádovaná střecha
        q = 0.25 * (b - a)
        poly([(x0, a + q, z0 + 3), (x0, b - q, z0 + 3), (x0, b - q, zf - 4), (x0, a + q, zf - 4)], "#5a4a35", sw=0.4)
    # řez JZ a JV stěnou (nízké zbytky), vchod v JZ stěně
    door = (34, 60.5)
    box(-T, 0, 0, door[0], 0, LOW, WALL); box(-T, 0, door[1], DX + T, 0, LOW, WALL)
    box(0, DY + T, DX, DX + T, 0, LOW, WALL)
    # popisky
    label((DY - 8, kx[0], 61), 66, -46, "Krabička K1")
    label((DY - 8, kx[1] + 6, 52), 36, -22, "Krabička K2")
    label((DY - 34, (nests[0][0] + nests[0][1]) / 2, 14), -40, 42, "Snáškové hnízdo", "end")
    label((DY - 34, (nests[1][0] + nests[1][1]) / 2, 14), 26, 30, "Snáškové hnízdo")
    label((DY - 1, kx[1] + 6, 30), 44, -2, "Kabel|tenzometru")
    label((DY - 1.4, 30, cz), 70, -66, "Lišta s datovým kabelem|po zadní stěně")
    label((DY - 60, 1.4, cz), -40, -34, "Průchod zdí|ke krabičce K", "end")
    label((DY - 60, 0, 25), -60, 10, "Dvířka (zevnitř)", "end")
    label((-T, (door[0] + door[1]) / 2, 0), -40, 24, "Vchod", "end")
    ground_text(-T - 2, DX * 0.55, "", axis="y")

def render(fn):
    out.clear(); fn()
    s = "".join(out); xs, ys = [], []
    for m in re.finditer(r'(-?\d+\.\d+),(-?\d+\.\d+)', s): xs.append(float(m.group(1))); ys.append(float(m.group(2)))
    for m in re.finditer(r'<text x="(-?[\d.]+)" y="(-?[\d.]+)"[^>]*text-anchor="(\w+)"[^>]*>([^<]*)<', s):
        x, y, anc, t = float(m.group(1)), float(m.group(2)), m.group(3), m.group(4)
        if not t: continue
        w = len(t) * FS * 0.58
        l = x - (w if anc == "end" else w / 2 if anc == "middle" else 0)
        xs += [l, l + w]; ys += [y - FS, y + 2]
    return out[:], (min(xs), min(ys), max(xs), max(ys))

A, ba = render(exterior); B, bb = render(interior)
pad, gap = 4, 12
wA, wB = ba[2] - ba[0], bb[2] - bb[0]; Wt = max(wA, wB) + 2 * pad
hA, hB = ba[3] - ba[1], bb[3] - bb[1]; Ht = hA + hB + gap + 2 * pad
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{Wt:.1f}mm" height="{Ht:.1f}mm" viewBox="0 0 {Wt:.1f} {Ht:.1f}">',
       '<rect width="100%" height="100%" fill="#ffffff"/>',
       f'<g transform="translate({pad - ba[0] + (Wt - 2*pad - wA)/2:.2f},{pad - ba[1]:.2f})">'] + A + ['</g>',
       f'<g transform="translate({pad - bb[0] + (Wt - 2*pad - wB)/2:.2f},{pad + hA + gap - bb[1]:.2f})">'] + B + ['</g></svg>']
open(sys.argv[1] if len(sys.argv) > 1 else "layout_3d.svg", "w").write("\n".join(svg))
print(f"{Wt:.0f} x {Ht:.0f}")
