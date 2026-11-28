"""Logo Aline Waxing em vetor: "Aline" e "Waxing" em curvas da Sacramento (OFL, fontes-logo/), engrossadas com contorno,
flor de lótus em traço e o laço que sai do W, como no logo atual do Instagram (@alinewaxing) e das artes de novembro de 2026."""
import pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
F = pathlib.Path(__file__).resolve().parent / "fontes-logo"
def _fonte(nome):
    f = TTFont(str(F / nome)); return f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm, f
def word(fonte, s, x0, y0, size, track=0):
    gs, cmap, upm, f = fonte; sc = size / upm; x = x0; d = []
    kern = {}
    for ch in s:
        g = cmap[ord(ch)]; pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (sc, 0, 0, -sc, x, y0))); d.append(pen.getCommands()); x += gs[g].width * sc + track
    return " ".join(d), x
SAC = _fonte("Sacramento-Regular.ttf")
PLUM = "#5E0B33"; BERRY = "#B0125E"
def lotus(cx, cy, s, cor, sw):
    # cinco pétalas em traço, como a flor das artes
    k = s
    p = (f'M{cx} {cy} C{cx-7*k} {cy-8*k} {cx-6*k} {cy-17*k} {cx} {cy-22*k} C{cx+6*k} {cy-17*k} {cx+7*k} {cy-8*k} {cx} {cy}Z '
         f'M{cx} {cy} C{cx-9*k} {cy-3*k} {cx-16*k} {cy-9*k} {cx-17*k} {cy-17*k} C{cx-9*k} {cy-15*k} {cx-4*k} {cy-8*k} {cx} {cy}Z '
         f'M{cx} {cy} C{cx+9*k} {cy-3*k} {cx+16*k} {cy-9*k} {cx+17*k} {cy-17*k} C{cx+9*k} {cy-15*k} {cx+4*k} {cy-8*k} {cx} {cy}Z '
         f'M{cx-3*k} {cy+.5*k} C{cx-12*k} {cy+1*k} {cx-20*k} {cy-3*k} {cx-24*k} {cy-8*k} C{cx-17*k} {cy-9*k} {cx-9*k} {cy-5*k} {cx-3*k} {cy+.5*k}Z '
         f'M{cx+3*k} {cy+.5*k} C{cx+12*k} {cy+1*k} {cx+20*k} {cy-3*k} {cx+24*k} {cy-8*k} C{cx+17*k} {cy-9*k} {cx+9*k} {cy-5*k} {cx+3*k} {cy+.5*k}Z')
    return f'<path d="{p}" fill="none" stroke="{cor}" stroke-width="{sw}" stroke-linejoin="round"/>'
a, xa = word(SAC, "Aline", 40, 92, 104)
w, xw = word(SAC, "Waxing", 92, 170, 104)
W = max(xa, xw) + 24
laco = (f'<path d="M128 122 C70 126 22 158 40 186 C58 210 200 206 320 200 C430 194 {W-90:.0f} 184 {W-12:.0f} 132" '
        f'fill="none" stroke="{BERRY}" stroke-width="3.2" stroke-linecap="round"/>')
LOGO = (f'<svg viewBox="0 0 {W:.0f} 236" role="img" aria-label="Aline Waxing">'
        f'{lotus(312, 66, 0.95, BERRY, 2.3)}'
        f'<path d="{a}" fill="{PLUM}" stroke="{PLUM}" stroke-width="2.6" stroke-linejoin="round"/>'
        f'<path d="{w}" fill="{BERRY}" stroke="{BERRY}" stroke-width="2.6" stroke-linejoin="round"/>{laco}</svg>')
def logo(cor_a=PLUM, cor_w=BERRY):
    return LOGO.replace(PLUM, cor_a).replace(BERRY, cor_w)
MARCA = (f'<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="31" fill="#FBE4EC"/>'
         f'{lotus(32, 44, 1.05, BERRY, 2.4)}</svg>')
if __name__ == "__main__":
    pathlib.Path("/tmp/claude-1000/-home-ortiz-projetos-sentiero/c4d0defb-0e37-4021-9cef-28b8e85d4f26/scratchpad/aw/logo.html").write_text(
        f'<body style="margin:0;background:#fff7f3"><div style="width:600px">{LOGO.replace("<svg ","<svg xmlns=\'http://www.w3.org/2000/svg\' ")}</div><div style="width:120px">{MARCA}</div></body>')
