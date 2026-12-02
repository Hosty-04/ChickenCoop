# V-A a výkonová charakteristika fotovoltaického panelu
# Model a parametry převzaté 1:1 z panel_characteristic.xlsx: I = Isc·(1 − (U/Uoc)^n), P = U·I
# (Isc = 1,23 A, Uoc = 11 V, n = 11,5975 → v bodě Umpp = 9 V vychází Impp = 1,11 A jako v PROTOTYPE.md).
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
ISC, UOC, N = 1.23, 11.0, 11.5975
UMPP = 9.0

MM = 1/25.4                                    # palce na mm
W_MM, H_MM = 120.0, 72.0                       # velikost v práci (0.8\linewidth při \textwidth 150 mm)
FS = 6.8                                       # pt, jako písmo v blokových schématech po vložení
LW = 0.56/25.4*72                              # 0,56 mm v pt, jako čáry v blokových schématech
LW_GRID = 0.15/25.4*72

for f in ('Regular', 'Italic'):
    font_manager.fontManager.addfont(f'/usr/share/fonts/truetype/noto/NotoSans-{f}.ttf')
plt.rcParams.update({
    'font.family': 'Noto Sans', 'font.size': FS, 'svg.fonttype': 'path',
    'mathtext.fontset': 'custom', 'mathtext.rm': 'Noto Sans', 'mathtext.it': 'Noto Sans:italic',
    'text.color': C, 'axes.labelcolor': C, 'axes.edgecolor': C, 'xtick.color': C, 'ytick.color': C,
    'axes.linewidth': LW, 'xtick.major.width': LW, 'ytick.major.width': LW,
    'xtick.major.size': 3, 'ytick.major.size': 3, 'xtick.direction': 'out', 'ytick.direction': 'out',
    'xtick.major.pad': 2.5, 'ytick.major.pad': 2.5,
})

def comma(dec):
    return FuncFormatter(lambda v, _: f'{v:.{dec}f}'.replace('.', ','))

u = np.linspace(0, UOC, 1101)
i = ISC*(1 - (u/UOC)**N)
p = u*i
impp = ISC*(1 - (UMPP/UOC)**N); pmpp = UMPP*impp

fig = plt.figure(figsize=(W_MM*MM, H_MM*MM))
ax = fig.add_axes([0.085, 0.13, 0.83, 0.84])
ax2 = ax.twinx()
for a in (ax, ax2):
    a.patch.set_visible(False)
    a.spines['top'].set_visible(False)
ax.grid(True, color=C, alpha=0.3, linewidth=LW_GRID)
ax.set_axisbelow(True)

ax.plot(u, i, color=C, lw=LW, solid_capstyle='butt')
ax2.plot(u, p, color=C, lw=LW, dashes=(4, 2), dash_capstyle='butt')

# bod maximálního výkonu (Umpp, Impp z PROTOTYPE.md)
ax.plot([UMPP, UMPP], [0, impp], color=C, lw=LW*0.6, dashes=(1, 1.5), zorder=1)
ax.plot(UMPP, impp, 'o', ms=3.2, color=C, mec=C, zorder=5)
ax2.plot(UMPP, pmpp, 'o', ms=3.2, color=C, mec=C, zorder=5)
ax2.annotate('MPP', (UMPP, pmpp), xytext=(-4, 4), textcoords='offset points', ha='right', va='bottom')

# popisky křivek přímo u čar (místo legendy, monochromně čitelné)
ax.text(2.0, ISC + 0.035, 'proud $I$', ha='center', va='bottom')
ax2.text(4.1, 4.1*ISC*(1-(4.1/UOC)**N) + 0.3, 'výkon $P$', ha='right', va='bottom', rotation=0)

ax.set_xlim(0, UOC); ax.set_ylim(0, 1.5); ax2.set_ylim(0, 12)
ax.xaxis.set_major_locator(MultipleLocator(1)); ax.xaxis.set_major_formatter(comma(0))
ax.yaxis.set_major_locator(MultipleLocator(0.25)); ax.yaxis.set_major_formatter(comma(2))
ax2.yaxis.set_major_locator(MultipleLocator(2)); ax2.yaxis.set_major_formatter(comma(0))
ax.set_xlabel('$U$ [V]', labelpad=2)
ax.set_ylabel('$I$ [A]', labelpad=3)
ax2.set_ylabel('$P$ [W]', labelpad=4)

fig.savefig(OUT, transparent=True)
