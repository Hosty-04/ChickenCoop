# Generuje izometrický náhled rozmístění komponent kurníku (layout_3d.svg).
# Vnější pohled (layout_3d_vnejsi.svg): kurník zvenku od západu, stěna se dvířky (SZ) a stěna s panelem a vchodem (JZ).
# Vnitřní pohled (layout_3d_vnitrni.svg): řez kurníkem bez střechy, hnízda u JV stěny vzadu, kabel po zadní stěně.
# Spuštění: python3 layout_3d.py   (PNG: cairosvg layout_3d_vnejsi.svg -o layout_3d_vnejsi.png)
# Rozměry vycházejí z layout.svg, obrázek není v měřítku.
import math, re, sys

C, S = math.cos(math.radians(30)), math.sin(math.radians(30))
FS = 8.5
FONT = "DejaVu Sans, sans-serif"

XO = 0.0   # posun x (prvky na vnější straně SZ stěny v řezu leží na ploše x = -T)
def P(x, y, z):
    x = x + XO  # x -> vpravo nahoru, y -> vpravo dolů, z -> nahoru; viditelné stěny -x, +y, +z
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

LBL = []
def label(anchors, side, t, dy=0.0):
    """Popisek ve sloupci vlevo/vpravo od kresby. anchors: bod nebo seznam bodů (x, y, z),
    dy: posun preferované výšky textu proti první kotvě (v jednotkách obrazovky)."""
    if isinstance(anchors[0], (int, float)): anchors = [anchors]
    pts = [P(*a) for a in anchors]
    LBL.append(dict(pts=pts, side=side, lines=t.split("|"), y=pts[0][1] + dy))

def place_labels(x0, x1, gap=10, step=None):
    step = step or FS * 1.15
    for side, colx in (("L", x0 - gap), ("R", x1 + gap)):
        items = sorted([l for l in LBL if l["side"] == side], key=lambda l: l["y"])
        prev = -1e9
        for l in items:  # posun dolů, aby se nepřekrývaly
            h = len(l["lines"]) * step
            l["top"] = max(l["y"] - h / 2, prev + 3)
            prev = l["top"] + h
        for l in items:
            h = len(l["lines"]) * step
            cy = l["top"] + h / 2
            tx = colx - 2 if side == "L" else colx + 2
            for ax, ay in l["pts"]:
                out.append(f'<circle cx="{ax:.2f}" cy="{ay:.2f}" r="0.9" fill="#000"/>')
                out.append(f'<line x1="{ax:.2f}" y1="{ay:.2f}" x2="{colx:.2f}" y2="{cy:.2f}" stroke="#000" stroke-width="0.4"/>')
            for k, line_t in enumerate(l["lines"]):
                text(tx, l["top"] + step * (k + 0.75), line_t, "end" if side == "L" else "start")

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

# Souřadnice: x od SZ stěny (x=0) k JV stěně (x=DX), y od SV stěny (y=0) k JZ stěně (y=DY).
# Pohled je od západu: viditelné jsou plochy směřující na SZ (-x), JZ (+y) a nahoru.
ZC = 76.0                         # výška lišty a krabičky K, zarovnaná s datovým kabelem uvnitř

def compass(x, y, r=13):
    """Kompas ležící na zemi. Sever je ve směru (-1, -1) (SZ = -x, SV = -y), západ míří k pozorovateli."""
    n = 48
    ring = [(x + r * math.cos(2*math.pi*i/n), y + r * math.sin(2*math.pi*i/n), 0) for i in range(n)]
    poly(ring, "#ffffff", sw=0.5)
    k = r / math.sqrt(2)
    dirs = {"S": (-k, -k), "J": (k, k), "V": (k, -k), "Z": (-k, k)}
    for name, (dx, dy) in dirs.items():
        w = 0.16 * r; px, py = -dy / r * w * math.sqrt(2) / 2, dx / r * w * math.sqrt(2) / 2
        tip = (x + dx, y + dy, 0)
        fill = "#000" if name == "S" else "#ffffff"
        poly([tip, (x + px, y + py, 0), (x - px, y - py, 0)], fill, sw=0.4)
        lx, ly = P(x + dx * 1.45, y + dy * 1.45, 0)
        out.append(f'<text x="{lx:.2f}" y="{ly + FS*0.35:.2f}" font-family="{FONT}" font-size="{FS*0.85:.2f}" text-anchor="middle"{" font-weight=\"bold\"" if name == "S" else ""}>{name}</text>')

KY = 55.0   # střed dvířek a krabičky K podél SZ stěny (od SV rohu)

def nw_wall_items(ymax=DY, dz=0.0):
    """Vnější strana SZ stěny: lišty, akumulátor, drážky, dvířka, krabička K."""
    duct([(17.8, 101.9), (17.8, ZC), (KY - 5.55, ZC)], "x", 0, -1)
    duct([(KY + 5.55, ZC), (ymax, ZC)], "x", 0, -1)
    # drážky (U-profily otevřené k dvířkům) s mezerou nad zemí; dvířka zasahují mezi jejich ramena
    rz0, rz1, RC = 1.5 + dz, 39 + dz, "#bfc3c7"
    L0, L1, R0, R1 = KY - 9.7, KY - 7.35, KY + 7.35, KY + 9.7
    box(-0.5, 0, L0, L1, rz0, rz1, RC, sw=0.4); box(-0.5, 0, R0, R1, rz0, rz1, RC, sw=0.4)   # zadní ramena
    box(-2.6, 0, L0, L0 + 0.5, rz0, rz1, RC, sw=0.4)                                          # stojina levé drážky
    box(-1.8, -0.7, KY - 8.6, KY + 8.6, 3 + dz, 32.3 + dz, "#f2f2f2")                          # dvířka
    box(-2.6, -2.1, L0, L1, rz0, rz1, RC, sw=0.4); box(-2.6, -2.1, R0, R1, rz0, rz1, RC, sw=0.4)   # přední ramena
    box(-2.6, 0, R1 - 0.5, R1, rz0, rz1, RC, sw=0.4)                                          # stojina pravé drážky
    line([(-1.2, KY, 32.3 + dz), (-1.2, KY, ZC - 5.3)], sw=0.45)                                                      # lanko
    box(-5, 0, 12.1, 23.4, 101.9, 112.5, BOX)                                                                    # akumulátor
    box(-4, 0, KY - 5.55, KY + 5.55, ZC - 5.3, ZC + 5.3, BOX)                                                    # krabička K

# ---------- A: pohled zvenku (od západu) ----------
def exterior():
    box(-88, DX + 8, -8, DY + 48, -3, 0, GROUND)
    box(0, DX, 0, DY, 0, H, WALL)                                    # budova
    nw_wall_items(dz=T * S)   # stejná výška nad zemí jako ve vnitřním pohledu
    duct([(0, ZC), (16.8, ZC), (16.8, 96.6)], "y", DY, +1)          # za rohem na JZ stěně k panelu
    # JZ stěna: panel v rámečku, vchod (do poloviny výšky panelu)
    box(5.6, 28, DY, DY + 2, 96.6, 117.8, "#9aa0a6")
    poly([(7, DY+2, 98), (26.6, DY+2, 98), (26.6, DY+2, 116.4), (7, DY+2, 116.4)], "#2f4a6b", sw=0.4)
    for i in range(1, 4): xx = 7 + i * 19.6 / 4; line([(xx, DY+2, 98), (xx, DY+2, 116.4)], stroke="#8fa6c2", sw=0.3)
    for i in range(1, 3): zz = 98 + i * 18.4 / 3; line([(7, DY+2, zz), (26.6, DY+2, zz)], stroke="#8fa6c2", sw=0.3)
    box(34, 60.5, DY, DY + 1.6, 0, 107.2, DOOR)
    line([(55.5, DY + 1.6, 50), (55.5, DY + 1.6, 56)], sw=1.4)
    box(-9, DX + 3, -3, DY + 9, H, H + 4.5, ROOF)                   # plochá střecha s přesahem
    fence("x", DY, -80, 0)                                          # plot výběhu navazuje na JZ stěnu
    label((-5, 17.8, 107), "L", "Akumulátor")
    label((-4, KY, ZC), "L", "Krabička K")
    label((-1.2, KY, 55), "L", "Lanko")
    label((-1.8, KY, 18), "L", "Dvířka")
    label((-50, 40, 0), "L", "Výběh")
    label((-56, DY, 30), "L", "Plot výběhu")
    label((50, DY + 9, H + 4.5), "R", "Plochá střecha", dy=-40)
    label((16.8, DY + 2, 110), "R", "Fotovoltaický panel", dy=-62)
    label((16.8, DY + 1.4, 88), "R", "Lišta s kabely", dy=-30)
    label((47, DY + 1.6, 40), "R", "Vchod")

# ---------- B: řez kurníkem (od západu, bez střechy, SZ a JZ stěna odříznuté) ----------
def interior():
    LOW, CUT = 14, 78                                               # výška řezu, konec plné části SZ stěny
    box(-T - 4, DX + T + 4, -T - 4, DY + T + 30, -3, 0, GROUND)
    box(0, DX, 0, DY, 0, 0.01, "#efebe4", faces="z")                # podlaha
    box(-T, DX + T, -T, 0, 0, H, WALL)                              # SV (zadní) stěna
    # JV (pravá) stěna: vnitřní plocha a horní hrana (čelo u jižního rohu kreslí řez níže)
    poly([(DX, 0, 0), (DX, DY + T, 0), (DX, DY + T, H), (DX, 0, H)], shade(WALL, 0.8))
    poly([(DX, 0, H), (DX + T, 0, H), (DX + T, DY + T, H), (DX, DY + T, H)], shade(WALL, 1.4))
    # hnízda vedle sebe u JV stěny vzadu, krabičky nad nimi
    nests = [(8, 32), (46, 70)]
    cz = 58.0; kz0, kz1 = cz - 4.25, cz + 4.25    # krabičky K1, K2 a lišty uvnitř ve stejné výšce
    ky = [(a + b) / 2 for a, b in nests]
    duct([(ky[0] - 5 - 1.3, cz), (1.4 + 1.3, cz)], "x", DX, -1)      # z K1 po JV stěně do rohu
    duct([(ky[1] - 5 - 1.3, cz), (ky[0] + 5 + 1.3, cz)], "x", DX, -1) # mezi K1 a K2
    duct([(DX - 1.3, cz), (0, cz)], "y", 0, +1)                      # po zadní stěně na protější stranu
    for k in ky: duct([(k, kz0), (k, 6)], "x", DX, -1, w=1.6, d=1.0) # kabel tenzometru
    for k in ky: box(DX - 4, DX, k - 5, k + 5, kz0, kz1, BOX)
    for a, b in nests:
        Dp = 34; x1 = DX; x0 = x1 - Dp
        box(x0 - 1, x1, a - 1, b + 1, 0, 2.0, WOOD, sw=0.45)          # základová deska
        box(x0 - 1, x1, a - 1, b + 1, 3.0, 5.0, WOOD, sw=0.45)        # vážicí deska (stejná)
        z0, zb, zf = 5.0, 5.0 + 25 * 4 / 3, 5.0 + 17 * 4 / 3
        # plochy bez obrysu, obrys bez spodní hrany (hnízdo leží na vážicí desce)
        poly([(x0, a, z0), (x0, b, z0), (x0, b, zf), (x0, a, zf)], NEST, stroke="none")         # čelo s otvorem
        poly([(x0, b, z0), (x1, b, z0), (x1, b, zb), (x0, b, zf)], shade(NEST, 0.8), stroke="none")  # bok
        poly([(x0, a, zf), (x0, b, zf), (x1, b, zb), (x1, a, zb)], shade(NEST, 1.35), stroke="none") # spádovaná střecha
        line([(x0, a, z0), (x0, a, zf), (x1, a, zb), (x1, b, zb), (x1, b, z0)])
        line([(x0, a, zf), (x0, b, zf), (x1, b, zb)])
        line([(x0, b, z0), (x0, b, zf)])
        q = 0.25 * (b - a)
        poly([(x0, a + q, z0 + 3), (x0, b - q, z0 + 3), (x0, b - q, zf - 4), (x0, a + q, zf - 4)], "#5a4a35", sw=0.4)
    # SZ stěna: plná u severního rohu (s krabičkou K), dál odříznutá; JZ stěna odříznutá s vchodem
    # SZ stěna: plná část a odříznutý zbytek jako jeden celek (bez spár)
    poly([(-T, -T, 0), (-T, DY + T, 0), (-T, DY + T, LOW), (-T, CUT, LOW), (-T, CUT, H), (-T, -T, H)], shade(WALL, 0.8))
    poly([(-T, -T, H), (0, -T, H), (0, CUT, H), (-T, CUT, H)], shade(WALL, 1.4))
    poly([(-T, CUT, LOW), (0, CUT, LOW), (0, CUT, H), (-T, CUT, H)], WALL)                  # čelo řezu
    nw_wall_items(ymax=CUT - T - 1.3)   # lišta končí před hranou řezu
    door = (34, 60.5)
    # odříznutý zbytek JZ stěny navazuje na SZ i JV stěnu bez spár
    poly([(-T, CUT, LOW), (0, CUT, LOW), (0, DY, LOW), (door[0], DY, LOW), (door[0], DY + T, LOW), (-T, DY + T, LOW)], shade(WALL, 1.4))
    poly([(-T, DY + T, 0), (door[0], DY + T, 0), (door[0], DY + T, LOW), (-T, DY + T, LOW)], WALL)
    poly([(door[1], DY, 0), (door[1], DY + T, 0), (door[1], DY + T, LOW), (door[1], DY, LOW)], shade(WALL, 0.8))
    poly([(door[1], DY, LOW), (DX, DY, LOW), (DX, DY + T, LOW), (door[1], DY + T, LOW)], shade(WALL, 1.4))
    poly([(door[1], DY + T, 0), (DX + T, DY + T, 0), (DX + T, DY + T, H), (DX, DY + T, H), (DX, DY + T, LOW), (door[1], DY + T, LOW)], WALL)
    label((DX - 0.7, (ky[0] + ky[1]) / 2, cz + 1.3), "R", "Lišta s datovým kabelem")   # z horní plochy lišty
    label((DX - 4, ky[0], cz), "R", "Krabička K1")
    label((DX - 4, ky[1], cz), "R", "Krabička K2")
    label((DX - 1, ky[1], 46), "R", "Kabel tenzometru")
    label([(DX - 18, ky[0] + 4, 27), (DX - 18, ky[1] + 4, 27)], "R", "Snášková hnízda", dy=30)
    label(((door[0] + door[1]) / 2, DY + T / 2, 0), "R", "Vchod")
    label((82, 1.4, cz), "L", "Dál za stěnou po její vnitřní straně|a skrz zeď ke krabičce K", dy=-30)
    label((-4, KY, ZC), "L", "Krabička K")
    label((-1.8, KY, 18), "L", "Dvířka")

def render(fn):
    out.clear(); LBL.clear(); fn()
    g = "".join(out)
    gx = [float(m.group(1)) for m in re.finditer(r'(-?\d+\.\d+),(-?\d+\.\d+)', g)]
    place_labels(min(gx), max(gx))
    s = "".join(out); xs, ys = [], []
    for m in re.finditer(r'(-?\d+\.\d+),(-?\d+\.\d+)', s): xs.append(float(m.group(1))); ys.append(float(m.group(2)))
    for m in re.finditer(r'<text x="(-?[\d.]+)" y="(-?[\d.]+)"[^>]*text-anchor="(\w+)"[^>]*>([^<]*)<', s):
        x, y, anc, t = float(m.group(1)), float(m.group(2)), m.group(3), m.group(4)
        w = len(t) * FS * 0.58
        l = x - (w if anc == "end" else w / 2 if anc == "middle" else 0)
        xs += [l, l + w]; ys += [y - FS, y + 2]
    return out[:], (min(xs), min(ys), max(xs), max(ys))

def write(fn, path, pad=4):
    body, (x0, y0, x1, y1) = render(fn)
    W, Hh = x1 - x0 + 2 * pad, y1 - y0 + 2 * pad
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.1f}mm" height="{Hh:.1f}mm" viewBox="0 0 {W:.1f} {Hh:.1f}">',
           '<rect width="100%" height="100%" fill="#ffffff"/>',
           f'<g transform="translate({pad - x0:.2f},{pad - y0:.2f})">'] + body + ['</g></svg>']
    open(path, "w").write("\n".join(svg))
    print(path, f"{W:.0f} x {Hh:.0f}")

write(exterior, "layout_3d_vnejsi.svg")
write(interior, "layout_3d_vnitrni.svg")
