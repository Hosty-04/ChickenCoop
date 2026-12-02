# V-A a výkonová charakteristika fotovoltaického panelu
# Data se čtou přímo z panel_characteristic.xlsx (sloupce U [V], I [A], P [W], hodnoty uložené Excelem),
# křivka je vyhlazená mezi body tabulky stejně jako v grafu v Excelu (smooth line), body tabulky jsou vyznačené.
# Styl sladěný s blokovými schématy v práci: Noto Sans, písmo 6,8 pt a čáry 0,56 mm po vložení
# na šířku 0.8\linewidth (120 mm), monochromní, varianta _black (černá) a _white (bílá) s průhledným pozadím.
# Použití: python3 gen_panel_characteristic.py <výstup.svg> [barva]
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.ticker import FuncFormatter, MultipleLocator

OUT = sys.argv[1]; C = sys.argv[2] if len(sys.argv) > 2 else '#000000'
import os, openpyxl
XLSX = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'panel_characteristic.xlsx')
UMPP = 9.0                                     # Umpp z PROTOTYPE.md

MM = 1/25.4                                    # palce na mm
W_MM, H_MM = 120.0, 72.0                       # velikost v práci (0.8\linewidth při \textwidth 150 mm)
FS = 6.8                                       # pt, jako písmo v blokových schématech po vložení
LW = 0.56/25.4*72                              # 0,56 mm v pt, jako čáry v blokových schématech
LW_GRID = 0.15/25.4*72

for f in ('Regular', 'Italic'):
    font_manager.fontManager.addfont(f'/usr/share/fonts/truetype/noto/NotoSans-{f}.ttf')
plt.rcParams.update({
    'font.family': 'Noto Sans', 'font.size': FS, 'svg.fonttype': 'path',
    'text.color': C, 'axes.labelcolor': C, 'axes.edgecolor': C, 'xtick.color': C, 'ytick.color': C,
    'axes.linewidth': LW, 'xtick.major.width': LW, 'ytick.major.width': LW,
    'xtick.major.size': 3, 'ytick.major.size': 3, 'xtick.direction': 'out', 'ytick.direction': 'out',
    'xtick.major.pad': 2.5, 'ytick.major.pad': 2.5,
})

def comma(dec):
    return FuncFormatter(lambda v, _: f'{v:.{dec}f}'.replace('.', ','))

ws = openpyxl.load_workbook(XLSX, data_only=True).active
rows = [r[:3] for r in ws.iter_rows(min_row=2, values_only=True) if r[0] is not None]
U, I, P = (np.array(c, dtype=float) for c in zip(*rows))
UOC = U[-1]
impp = I[U == UMPP][0]; pmpp = P[U == UMPP][0]

def smooth(x, y, n=40):
    # vyhlazení jako „smooth line“ v Excelu: Bézierovy úseky s řídicími body p_i ± (p_i+1 − p_i−1)/6
    X = np.r_[x[0], x, x[-1]]; Y = np.r_[y[0], y, y[-1]]
    t = np.linspace(0, 1, n)[:, None]; out = []
    for k in range(1, len(X) - 2):
        p0 = np.array([X[k], Y[k]]); p3 = np.array([X[k+1], Y[k+1]])
        p1 = p0 + (np.array([X[k+1], Y[k+1]]) - np.array([X[k-1], Y[k-1]]))/6
        p2 = p3 - (np.array([X[k+2], Y[k+2]]) - np.array([X[k], Y[k]]))/6
        out.append((1-t)**3*p0 + 3*(1-t)**2*t*p1 + 3*(1-t)*t**2*p2 + t**3*p3)
    c = np.vstack(out); return c[:, 0], c[:, 1]

fig = plt.figure(figsize=(W_MM*MM, H_MM*MM))
ax = fig.add_axes([0.085, 0.13, 0.83, 0.84])
ax2 = ax.twinx()
for a in (ax, ax2):
    a.patch.set_visible(False)
    a.spines['top'].set_visible(False)
ax.grid(True, color=C, alpha=0.3, linewidth=LW_GRID)
ax.set_axisbelow(True)

ax.plot(*smooth(U, I), color=C, lw=LW, solid_capstyle='butt')
ax2.plot(*smooth(U, P), color=C, lw=LW, dashes=(4, 2), dash_capstyle='butt')
ax.plot(U, I, 'x', ms=2.6, mew=LW*0.6, color=C, zorder=4)
ax2.plot(U, P, 'x', ms=2.6, mew=LW*0.6, color=C, zorder=4)

# bod maximálního výkonu (Umpp, Impp z PROTOTYPE.md)
ax.plot([UMPP, UMPP, 0], [0, impp, impp], color=C, lw=LW*0.6, dashes=(2.5, 1.5), zorder=1)   # čárkovaně k Umpp a Impp
ax.plot(UMPP, impp, 'o', ms=3.2, color=C, mec=C, zorder=5)
ax2.plot(UMPP, pmpp, 'o', ms=3.2, color=C, mec=C, zorder=5)
ax2.annotate('MPP', (UMPP, pmpp), xytext=(-4, 4), textcoords='offset points', ha='right', va='bottom')

# popisky křivek přímo u čar (místo legendy, monochromně čitelné)
ax.text(2.0, I[0] + 0.035, 'proud I', ha='center', va='bottom')
ax2.text(4.1, np.interp(4.1, U, P) + 0.3, 'výkon P', ha='right', va='bottom', rotation=0)

ax.set_xlim(0, UOC); ax.set_ylim(0, 1.5); ax2.set_ylim(0, 12)
ax.xaxis.set_major_locator(MultipleLocator(1)); ax.xaxis.set_major_formatter(comma(0))
ax.yaxis.set_major_locator(MultipleLocator(0.25)); ax.yaxis.set_major_formatter(comma(2))
ax2.yaxis.set_major_locator(MultipleLocator(2)); ax2.yaxis.set_major_formatter(comma(0))
ax.set_xlabel('U [V]', labelpad=2)
ax.set_ylabel('I [A]', labelpad=3)
ax2.set_ylabel('P [W]', labelpad=4)

fig.savefig(OUT, transparent=True)
