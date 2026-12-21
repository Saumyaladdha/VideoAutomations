#!/usr/bin/env python3
"""Figure `xtest` for c12-bio-inheritance-01 (visual rework): the rule behind part (b), drawn before the tap.
A father has one X and one Y; a mother has two X. A daughter gets one X from each parent, so the father's only X
always goes to his daughter. The figure does NOT say who would be affected (that is the student's tap on the pedigree).
It is shown as a `draw` block (in the copy), where the player's figure classes do not apply, so every style is inline,
in the player's palette: the father's X teal (c6), the mother's X purple (c5).

Figure polish: the three people are drawn as family portraits (faces from the scene kit, pipeline/tools/scene.py) in frames
that keep the pedigree's own symbols (a square frame for the father, round frames for the mother and the daughter, edged blue
like every unaffected person of the pedigree), and the sex chromosomes are drawn as chromosomes (two chromatids joined at the
centromere, banded; the Y smaller than the X) with their letters. Same facts, same labels, same caption as before.
usage: python3 lessons/biology/c12-bio-inheritance-01/fig_xtest.py   -> writes fig_xtest.svg (make_lesson.py reads it)
"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'pipeline', 'tools'))
import scene as K
NAVY, C1, C5, C6 = K.NAVY, K.C[1], K.C[5], K.C[6]
FONT = 'var(--chalkf)'
SANS = 'var(--ui, sans-serif)'     # visual review fix 5: chromosome letters in the player's sans, bold, so Y never reads as a small "y"
W, H = 400, 208
FX, MX, DX = 50, 350, 200          # father, mother, daughter: the centres of their portraits
PY, DY, R = 36, 146, 26            # parents' row, daughter's row, half-size of a portrait
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def txt(x, y, s, col=NAVY, size=19, anchor='start', weight=400, font=FONT):
    return f'<text x="{f(x)}" y="{f(y)}" text-anchor="{anchor}" style="font:{weight} {size}px {font};fill:{col}">{s}</text>'
def letter(x, y, s, col):
    return txt(x, y, s, col, 20, 'middle', 700, SANS)

def chromosome(cx, cy, col, kind='X'):
    """A chromosome as it looks at metaphase: two sister chromatids joined at the centromere, with bands and a shine.
    X: large, the centromere a little above the middle. Y: much smaller, with very short upper arms."""
    body, edge, band = K.mix(col, K.WHITE, .30), K.mix(col, NAVY, .55), K.mix(col, NAVY, .35)
    if kind == 'X': up, dn, wu, wd, cy0, sw = 13.5, 17.0, 7.0, 8.5, -2.0, 6.6
    else:           up, dn, wu, wd, cy0, sw = 5.5, 12.5, 3.6, 5.6, -3.0, 5.6
    o = ''
    arms = []
    for sgn in (-1, 1):
        x1, x2 = cx + sgn * wu, cx + sgn * wd; xc = cx + sgn * 1.4; yc = cy + cy0
        arms.append(f'M{f(x1)} {f(cy - up)}C{f(x1 - sgn * 3)} {f(cy - up * .45)} {f(xc)} {f(yc - 3)} {f(xc)} {f(yc)}'
                    f'C{f(xc)} {f(yc + 4)} {f(x2 - sgn * 3.6)} {f(cy + dn * .5)} {f(x2)} {f(cy + dn)}')
    d = ''.join(arms)
    o += f'<path d="{d}" style="fill:none;stroke:{edge};stroke-width:{sw + 2.6};stroke-linecap:round;stroke-linejoin:round"/>'
    o += f'<path d="{d}" style="fill:none;stroke:{body};stroke-width:{sw};stroke-linecap:round;stroke-linejoin:round"/>'
    o += f'<path d="{d}" style="fill:none;stroke:{band};stroke-width:{sw};stroke-dasharray:2.2 4.6;stroke-dashoffset:-3;opacity:.55"/>'      # the bands
    o += f'<path d="{d}" transform="translate(-1.3 -0.6)" style="fill:none;stroke:#fff;stroke-width:1.5;stroke-linecap:round;opacity:.55"/>'   # the shine
    o += f'<ellipse cx="{f(cx)}" cy="{f(cy + cy0)}" rx="{f(3.4 if kind == "X" else 2.8)}" ry="2.5" style="fill:{edge}"/>'                    # the centromere
    return f'<g style="filter:drop-shadow(0 1.5px 1.5px rgba(27,42,78,.25))">{o}</g>'

def portrait(cx, cy, who, square):
    """A family photo in the pedigree's own symbol: a square frame for a male, a round frame for a female."""
    cid = f'xtest-clip-{who}'
    shape = (f'x="{f(cx - R)}" y="{f(cy - R)}" width="{2 * R}" height="{2 * R}" rx="6"' if square else f'cx="{f(cx)}" cy="{f(cy)}" r="{R}"')
    tag = 'rect' if square else 'circle'
    face = {'father': dict(hair='short', top=6, hair_colour='black', skin='tan'),
            'mother': dict(hair='long', top=5, hair_colour='dark', skin='medium'),
            'daughter': dict(hair='pony', top=7, hair_colour='black', skin='medium', mood='happy')}[who]
    r = 15 if who != "daughter" else 14.5
    return (f'<clipPath id="{cid}"><{tag} {shape}/></clipPath>'
            f'<{tag} {shape} style="fill:url(#xtest-sky);filter:drop-shadow(0 2px 2.5px rgba(27,42,78,.28))"/>'
            f'<g clip-path="url(#{cid})">{K.bust(cx, cy + R + 5, r, **face)}</g>'
            f'<{tag} {shape} style="fill:none;stroke:{C1};stroke-width:2.8"/>')

def arrow(x0, y0, x1, y1, col):
    a = math.atan2(y1 - y0, x1 - x0); L = 12
    h1 = (x1 - L * math.cos(a - 0.45), y1 - L * math.sin(a - 0.45)); h2 = (x1 - L * math.cos(a + 0.45), y1 - L * math.sin(a + 0.45))
    bx, by = x1 - 7 * math.cos(a), y1 - 7 * math.sin(a)
    return (f'<path d="M{f(x0)} {f(y0)}L{f(bx)} {f(by)}" style="fill:none;stroke:{col};stroke-width:2.8;stroke-dasharray:8 6;stroke-linecap:round"/>'
            f'<path d="M{f(x1)} {f(y1)}L{f(h1[0])} {f(h1[1])}L{f(h2[0])} {f(h2[1])}Z" style="fill:{col};stroke:{col};stroke-width:2;stroke-linejoin:round"/>')

FXX, FYX = FX + 56, FX + 86        # the father's X and Y
MX1, MX2 = MX - 86, MX - 56        # the mother's two X (the one nearer her goes to the daughter)
DXL, DXR = DX - 52, DX + 52        # the daughter's two X
CY_P, CY_D = PY - 3, DY - 3        # centre of the chromosomes in each row
out = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A daughter always gets one X from her father, who has only one X">']
out.append('<defs>'
           '<linearGradient id="xtest-wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF8E8"/><stop offset="1" stop-color="#EEF6FD"/></linearGradient>'
           '<linearGradient id="xtest-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CFE6F8"/><stop offset="1" stop-color="#F4FAFF"/></linearGradient>'
           '</defs>')
out.append(f'<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14" style="fill:url(#xtest-wall)"/>')      # a soft wall behind the family
# father: square portrait, X (teal) and Y
out.append(portrait(FX, PY, 'father', True))
out.append(txt(FX, PY + R + 20, 'Father', anchor='middle'))
out.append(chromosome(FXX, CY_P, C6, 'X')); out.append(chromosome(FYX, CY_P + 4, '#56637F', 'Y'))
out.append(letter(FXX, PY + 38, 'X', C6)); out.append(letter(FYX, PY + 38, 'Y', NAVY))
# mother: round portrait, two X (purple)
out.append(portrait(MX, PY, 'mother', False))
out.append(txt(MX, PY + R + 20, 'Mother', anchor='middle'))
out.append(chromosome(MX1, CY_P, C5, 'X')); out.append(chromosome(MX2, CY_P, C5, 'X'))
out.append(letter(MX1, PY + 38, 'X', C5)); out.append(letter(MX2, PY + 38, 'X', C5))
# daughter: round portrait, X from the father (teal) + X from the mother (purple)
out.append(portrait(DX, DY, 'daughter', False))
out.append(txt(DX, DY + R + 22, 'Daughter', anchor='middle'))
out.append(chromosome(DXL, CY_D, C6, 'X')); out.append(chromosome(DXR, CY_D, C5, 'X'))
out.append(letter(DXL, DY + 38, 'X', C6)); out.append(letter(DXR, DY + 38, 'X', C5))
out.append(arrow(FXX + 4, PY + 45, DXL - 3, CY_D - 23, C6))
out.append(arrow(MX2 - 4, PY + 45, DXR + 3, CY_D - 23, C5))
out.append(txt(12, PY + 78, 'his only X', C6, 19))
out.append('</svg>')
svg = ''.join(out)
assert 'class=' not in svg
open(os.path.join(HERE, 'fig_xtest.svg'), 'w').write(svg + '\n')
print('wrote fig_xtest.svg')
