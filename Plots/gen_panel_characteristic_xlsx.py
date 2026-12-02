# Přestylování grafu v panel_characteristic.xlsx do stejné podoby jako panel_characteristic.svg/png:
# bodový graf s vyhlazenými čarami bez bodů, proud plnou čarou (levá osa), výkon čárkovaně (pravá osa),
# čárkované vodicí čáry k Umpp a Impp, bod MPP s popiskem nad ním, nadpis, legenda (jen I a P) v levém horním rohu,
# Noto Sans, čáry 0,56 mm, velikost 150 × 115 mm (přes půl stránky).
# Popisky os Umpp, Uoc, Impp, Isc místo čísel Excel neumí (popisky os jsou jen čísla) – ty má jen SVG/PNG.
# Tabulka (vzorce) zůstává beze změny; vodicí čáry a MPP berou hodnoty z řádku U = 9 V přes vzorce.
# Použití: python3 gen_panel_characteristic_xlsx.py Plots/panel_characteristic.xlsx
import sys, openpyxl
from openpyxl.chart import ScatterChart, Reference, Series
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.chart.text import RichText
from openpyxl.chart.label import DataLabelList
from openpyxl.drawing.line import LineProperties
from openpyxl.drawing.text import Paragraph, ParagraphProperties, CharacterProperties, Font, RegularTextRun
from openpyxl.chart.layout import Layout, ManualLayout
from openpyxl.chart.axis import ChartLines
from openpyxl.chart.marker import Marker

F = sys.argv[1]
wb = openpyxl.load_workbook(F); ws = wb.active
ws._charts = []
EMU_PT = 12700
LW = int(0.56/25.4*72*EMU_PT); LWG = int(0.15/25.4*72*EMU_PT); LWH = int(LW*0.6)
FS = 680                                     # 6,8 pt jako ve schématech
rows = [r for r in range(2, ws.max_row + 1) if ws.cell(r, 1).value is not None]
r0, r1 = rows[0], rows[-1]
rm = next(r for r in rows if ws.cell(r, 1).value == 9)        # Umpp = 9 V

# pomocná data pro vodicí čáru a MPP (vzorce odkazují na tabulku)
# (dvě rovné úsečky, protože LibreOffice vyhlazuje všechny řady jednoho grafu stejně)
ws['E1'] = 'Vodicí čáry U [V]'; ws['F1'] = 'Vodicí čáry I [A]'; ws['G1'] = 'MPP P [W]'
for k, (u, i) in enumerate([('=0', f'=B{rm}'), (f'=A{rm}', f'=B{rm}'), (f'=A{rm}', '=0'), (f'=A{rm}', f'=B{rm}')], start=2):
    ws[f'E{k}'] = u; ws[f'F{k}'] = i
ws['G2'] = f'=C{rm}'
for col in 'EFG': ws.column_dimensions[col].width = 18
for k in range(2, 6):
    ws[f'E{k}'].number_format = '0.0'; ws[f'F{k}'].number_format = '0.00'
ws['G2'].number_format = '0.00'

def font(size=FS, color='000000'):
    cp = CharacterProperties(sz=size, b=False, solidFill=color, latin=Font(typeface='Noto Sans'))
    return cp
def rich(size=FS):
    return RichText(p=[Paragraph(pPr=ParagraphProperties(defRPr=font(size)), endParaRPr=font(size))])
def title(text, size=FS):
    from openpyxl.chart.title import Title
    from openpyxl.chart.text import Text
    t = Title(tx=Text(rich=RichText(p=[Paragraph(pPr=ParagraphProperties(defRPr=font(size)),
              r=[RegularTextRun(rPr=font(size), t=text)])])), overlay=False)
    return t
def line(w=LW, dash=None, color='000000'):
    ln = LineProperties(w=w, solidFill=color); ln.prstDash = dash
    return GraphicalProperties(ln=ln)
def ser(x, y, name, w=LW, dash=None, marker=False):
    s = Series(y, x, title=name); s.smooth = True
    s.graphicalProperties = line(w, dash)
    if marker:
        s.marker = Marker(symbol='circle', size=5); s.marker.graphicalProperties = GraphicalProperties(solidFill='000000', ln=LineProperties(solidFill='000000'))
        s.graphicalProperties.line.noFill = True
    else:
        s.marker = Marker(symbol='none')
    return s

U = Reference(ws, min_col=1, min_row=r0, max_row=r1)
c1 = ScatterChart(); c1.style = 1; c1.title = title('V-A charakteristika fotovoltaického panelu', 850)
c1.series.append(ser(U, Reference(ws, min_col=2, min_row=r0, max_row=r1), 'I [A]'))
for a in (2, 4):
    gs = ser(Reference(ws, min_col=5, min_row=a, max_row=a+1), Reference(ws, min_col=6, min_row=a, max_row=a+1), 'Vodicí čára', LWH, 'dash')
    gs.smooth = False; c1.series.append(gs)
c1.series.append(ser(Reference(ws, min_col=1, min_row=rm), Reference(ws, min_col=2, min_row=rm), 'MPP I', marker=True))

c2 = ScatterChart(); c2.style = 1
c2.series.append(ser(U, Reference(ws, min_col=3, min_row=r0, max_row=r1), 'P [W]', dash='dash'))
mp = ser(Reference(ws, min_col=1, min_row=rm), Reference(ws, min_col=7, min_row=2), 'MPP', marker=True)
mp.dLbls = DataLabelList(); mp.dLbls.showSerName = True; mp.dLbls.showVal = False; mp.dLbls.position = 't'; mp.dLbls.txPr = rich()
for k in ('showLegendKey', 'showCatName', 'showPercent', 'showLeaderLines'): setattr(mp.dLbls, k, False)
c2.series.append(mp)

def style_axis(ax, ttl, lo, hi, step, fmt):
    ax.title = title(ttl); ax.scaling.min = lo; ax.scaling.max = hi; ax.majorUnit = step
    ax.number_format = fmt; ax.numFmt.sourceLinked = False if ax.numFmt else None
    ax.majorTickMark = 'out'; ax.minorTickMark = 'none'; ax.tickLblPos = 'nextTo'
    ax.graphicalProperties = line(); ax.txPr = rich(); ax.delete = False
style_axis(c1.x_axis, 'U [V]', 0, 11, 1, '0')
style_axis(c1.y_axis, 'I [A]', 0, 1.5, 0.25, '0.00')
c1.x_axis.majorGridlines = ChartLines(spPr=line(LWG, color='B3B3B3'))
c1.y_axis.majorGridlines = ChartLines(spPr=line(LWG, color='B3B3B3'))
style_axis(c2.y_axis, 'P [W]', 0, 12, 2, '0')
c2.y_axis.axId = 200; c2.y_axis.crosses = 'max'; c2.y_axis.majorGridlines = None
c2.x_axis.axId = 500; c2.x_axis.delete = True; c2.x_axis.title = None
c2.y_axis.crossAx = 500; c2.x_axis.crossAx = 200
c1 += c2
c1.width, c1.height = 15.0, 11.5                 # cm, velikost v práci (přes půl stránky)
# legenda jen pro I a P (pořadí řad: I, vodicí ×2, MPP I, P, MPP), v levém horním rohu grafu
from openpyxl.chart.legend import Legend, LegendEntry
c1.legend = Legend(); c1.legend.overlay = True; c1.legend.txPr = rich()
c1.legend.legendEntry = [LegendEntry(idx=k, delete=True) for k in (1, 2, 3, 5)]
c1.legend.layout = Layout(manualLayout=ManualLayout(xMode='edge', yMode='edge', x=0.14, y=0.13, w=0.2, h=0.06))
c1.graphical_properties = GraphicalProperties(noFill=True); c1.graphical_properties.line.noFill = True
c1.plot_area.graphicalProperties = GraphicalProperties(noFill=True)
c1.plot_area.graphicalProperties.line = LineProperties(w=LW, solidFill='000000')   # rámeček i nahoře
wb.calculation.fullCalcOnLoad = True           # Excel po otevření vše přepočítá
ws.add_chart(c1, f'A{r1 + 3}')               # pod tabulkou
wb.save(F)

# openpyxl ukládá vzorce bez vypočtených hodnot a graf bez mezipaměti dat, takže prohlížeče bez přepočtu
# (náhled souboru, mobil) ukážou prázdné buňky i prázdný graf. Hodnoty se proto spočítají a doplní do XML.
import re, zipfile, shutil, tempfile
def evaluate(ws):
    vals = {}
    def val(ref):
        if ref in vals: return vals[ref]
        v = ws[ref].value
        if isinstance(v, str) and v.startswith('='):
            expr = re.sub(r'\$?([A-Z]+)\$?(\d+)', lambda m: repr(val(m[1] + m[2])), v[1:]).replace('^', '**')
            v = eval(expr, {'__builtins__': {}})             # jen aritmetika z vlastní tabulky
        vals[ref] = v; return v
    for row in ws.iter_rows():
        for c in row:
            if c.value is not None: val(c.coordinate)
    return vals
vals = evaluate(openpyxl.load_workbook(F).active)
tmp = tempfile.mktemp(suffix='.xlsx'); shutil.copy(F, tmp)
with zipfile.ZipFile(tmp) as zin, zipfile.ZipFile(F, 'w', zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename.startswith('xl/worksheets/sheet'):
            x = data.decode()
            x = re.sub(r'<c r="([A-Z]+\d+)"([^>]*)><f>([^<]*)</f><v\s*/?>(</v>)?',
                       lambda m: f'<c r="{m[1]}"{m[2]}><f>{m[3]}</f><v>{float(vals[m[1]])!r}</v>', x)
            data = x.encode()
        elif item.filename.startswith('xl/charts/chart'):
            x = data.decode()
            def cache(m):
                ref = m[1]; sh, rng = ref.split('!'); rng = rng.replace('$', '')
                a, b = (rng.split(':') + [rng])[:2]
                col_a, ra = re.match(r'([A-Z]+)(\d+)', a).groups(); col_b, rb = re.match(r'([A-Z]+)(\d+)', b).groups()
                cells = [f'{col_a}{r}' for r in range(int(ra), int(rb) + 1)]
                pts = ''.join(f'<pt idx="{k}"><v>{float(vals[c])!r}</v></pt>' for k, c in enumerate(cells))
                return f'<numRef><f>{ref}</f><numCache><formatCode>General</formatCode><ptCount val="{len(cells)}"/>{pts}</numCache></numRef>'
            x = re.sub(r'<numRef><f>([^<]+)</f>(<numCache>.*?</numCache>)?</numRef>', cache, x)   # openpyxl píše graf bez prefixu c:
            data = x.encode()
        zout.writestr(item, data)
