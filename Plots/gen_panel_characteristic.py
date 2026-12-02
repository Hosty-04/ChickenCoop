# V-A a výkonová charakteristika fotovoltaického panelu
# Data se čtou přímo z panel_characteristic.xlsx (sloupce U [V], I [A], P [W], hodnoty uložené Excelem),
# křivka je vyhlazená mezi body tabulky stejně jako v grafu v Excelu (smooth line).
# Všechna I se sazí přes mathtext (Noto Sans, I s patkami jako I2C ve schématech), aby vypadala stejně.
# Styl sladěný s blokovými schématy v práci: Noto Sans, písmo 6,8 pt a čáry 0,56 mm po vložení
# na šířku \linewidth (150 mm, přes půl stránky), monochromní (proud plnou čarou, výkon čárkovaně), varianta _black (černá) a _white (bílá) s průhledným pozadím.
# Použití: python3 gen_panel_characteristic.py <výstup.svg> [barva]
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.ticker import FuncFormatter, MultipleLocator, FixedLocator
from matplotlib.lines import Line2D

OUT = sys.argv[1]; C = sys.argv[2] if len(sys.argv) > 2 else '#000000'
import os, openpyxl
XLSX = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'panel_characteristic.xlsx')
UMPP = 9.0                                     # Umpp z PROTOTYPE.md

MM = 1/25.4                                    # palce na mm
W_MM, H_MM = 150.0, 115.0                      # velikost v práci (\linewidth při \textwidth 150 mm, přes půl stránky)
FS = 6.8                                       # pt, jako písmo v blokových schématech po vložení
LW = 0.56/25.4*72                              # 0,56 mm v pt, jako čáry v blokových schématech
LW_GRID = 0.15/25.4*72

for f in ('Regular', 'Italic'):
    font_manager.fontManager.addfont(f'/usr/share/fonts/truetype/noto/NotoSans-{f}.ttf')
plt.rcParams.update({
    'font.family': 'Noto Sans', 'mathtext.fontset': 'custom', 'mathtext.rm': 'Noto Sans', 'mathtext.default': 'regular', 'font.size': FS, 'svg.fonttype': 'path',
    'text.color': C, 'axes.labelcolor': C, 'axes.edgecolor': C, 'xtick.color': C, 'ytick.color': C,
    'axes.linewidth': LW, 'xtick.major.width': LW, 'ytick.major.width': LW,
    'xtick.major.size': 3, 'ytick.major.size': 3, 'xtick.direction': 'out', 'ytick.direction': 'out',
    'xtick.major.pad': 2.5, 'ytick.major.pad': 2.5,
})

def comma(dec):
    return FuncFormatter(lambda v, _: f'{v:.{dec}f}'.replace('.', ','))

ws = openpyxl.load_workbook(XLSX, data_only=True).active
wf = openpyxl.load_workbook(XLSX).active                 # vzorce (pro případ, že soubor nemá uložené hodnoty)
def val(ref):
    v = ws[ref].value
    if v is None and isinstance(wf[ref].value, str) and wf[ref].value.startswith('='):
        import re
        expr = re.sub(r'\$?([A-Z]+)\$?(\d+)', lambda m: repr(val(m[1] + m[2])), wf[ref].value[1:]).replace('^', '**')
        v = eval(expr, {'__builtins__': {}})             # jen aritmetika z vlastní tabulky
    return v if v is not None else wf[ref].value
rows = [(val(f'A{r}'), val(f'B{r}'), val(f'C{r}')) for r in range(2, ws.max_row + 1) if wf[f'A{r}'].value is not None]
U, I, P = (np.array(c, dtype=float) for c in zip(*rows))
UOC = U[-1]; ISC = I[0]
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
ax = fig.add_axes([0.07, 0.08, 0.86, 0.85])
ax2 = ax.twinx()
for a in (ax, ax2):
    a.patch.set_visible(False)
    a.spines['top'].set_visible(False)                                    # nahoře jen tenká čára mřížky
for gx in np.arange(1, 11):                                            # mřížka po 1 V a 0,25 A
    ax.plot([gx, gx], [0, 1.5], color=C, alpha=0.3, lw=LW_GRID, zorder=0, clip_on=False)
for gy in np.arange(0.25, 1.51, 0.25):
    ax.plot([0, UOC], [gy, gy], color=C, alpha=0.3, lw=LW_GRID, zorder=0, clip_on=False)
ax.set_axisbelow(True)

ax.plot(*smooth(U, I), color=C, lw=LW, solid_capstyle='butt')
ax2.plot(*smooth(U, P), color=C, lw=LW, dashes=(4, 2), dash_capstyle='butt')

# bod maximálního výkonu (Umpp, Impp z PROTOTYPE.md)
ax.plot([UMPP, UMPP, 0], [0, impp, impp], color=C, lw=LW*0.6, dashes=(2.5, 1.5), zorder=1)   # čárkovaně k Umpp a Impp
ax.plot(UMPP, impp, 'o', ms=3.2, color=C, mec=C, zorder=5)
ax2.plot(UMPP, pmpp, 'o', ms=3.2, color=C, mec=C, zorder=5)
ax2.annotate('MPP', (UMPP, pmpp), xytext=(0, 5), textcoords='offset points', ha='center', va='bottom')


ax.set_xlim(0, UOC); ax.set_ylim(0, 1.5); ax2.set_ylim(0, 12)
# osa U: 9 V a 11 V jako Umpp a Uoc; osa I: místo 1,25 značky Impp a Isc
UT = [0, 1, 2, 3, 4, 5, 6, 7, 8, UMPP, 10, UOC]
ax.xaxis.set_major_locator(FixedLocator(UT))
ax.set_xticklabels([r'$U_{mpp}$' if t == UMPP else r'$U_{oc}$' if t == UOC else f'{t:g}' for t in UT])
IT = [0, 0.25, 0.5, 0.75, 1.0, impp, ISC, 1.5]
ax.yaxis.set_major_locator(FixedLocator(IT))
ax.set_yticklabels([r'$I_{mpp}$' if t == impp else r'$I_{sc}$' if t == ISC else f'{t:.2f}'.replace('.', ',') for t in IT])

ax2.yaxis.set_major_locator(MultipleLocator(2)); ax2.yaxis.set_major_formatter(comma(0))
ax.set_xlabel('U [V]', labelpad=2)
ax.set_ylabel(r'$I$ [A]', labelpad=3)
ax2.set_ylabel('P [W]', labelpad=4)

fig.suptitle('V-A charakteristika fotovoltaického panelu', y=0.985, va='top', fontsize=FS*1.25)
ax.legend([Line2D([], [], color=C, lw=LW), Line2D([], [], color=C, lw=LW, dashes=(4, 2))], [r'$I$ [A]', 'P [W]'],
          loc='upper left', ncol=2, frameon=False, handlelength=3.2, borderaxespad=0.5, columnspacing=1.6)
fig.savefig(OUT, transparent=True)
