#!/usr/bin/env python3
"""Figure `xtest` for c12-bio-inheritance-01: the rule behind part (b), drawn before the tap.
Rules version 2 (teachers' review, 21 December 2026): simplified for a Class 12 student. The portraits are gone; the father,
the mother and the daughter are the pedigree's own symbols (an open square, open circles).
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
W, H = 400, 104                    # one row (rules v2): father, daughter, mother side by side, so the block stays short under the pinned pedigree
FX, MX, DX = 34, 366, 200          # father, mother, daughter: the centres of their symbols
PY, R = 44, 17                     # the row, half-size of a symbol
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
    """The person as the pedigree draws them: an open square for a male, an open circle for a female."""
    shape = (f'x="{f(cx - R)}" y="{f(cy - R)}" width="{2 * R}" height="{2 * R}" rx="3"' if square else f'cx="{f(cx)}" cy="{f(cy)}" r="{R}"')
    tag = 'rect' if square else 'circle'
    return f'<{tag} {shape} style="fill:#F4FAFF;stroke:{C1};stroke-width:2.8"/>'

def arrow(x0, y0, x1, y1, col):
    a = math.atan2(y1 - y0, x1 - x0); L = 12
    h1 = (x1 - L * math.cos(a - 0.45), y1 - L * math.sin(a - 0.45)); h2 = (x1 - L * math.cos(a + 0.45), y1 - L * math.sin(a + 0.45))
    bx, by = x1 - 7 * math.cos(a), y1 - 7 * math.sin(a)
    return (f'<path d="M{f(x0)} {f(y0)}L{f(bx)} {f(by)}" style="fill:none;stroke:{col};stroke-width:2.8;stroke-dasharray:8 6;stroke-linecap:round"/>'
            f'<path d="M{f(x1)} {f(y1)}L{f(h1[0])} {f(h1[1])}L{f(h2[0])} {f(h2[1])}Z" style="fill:{col};stroke:{col};stroke-width:2;stroke-linejoin:round"/>')

FYX, FXX = FX + 34, FX + 62        # the father's Y, then his X (the X sits nearer the daughter)
MX2, MX1 = MX - 34, MX - 62        # the mother's two X (the one nearer the daughter goes to her)
DXL, DXR = DX - 50, DX + 50        # the daughter's two X
CY = PY - 2                        # centre of the chromosomes
LY = PY + 34                       # the letters under the chromosomes
out = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A daughter always gets one X from her father, who has only one X">']
out.append('<defs>'
           '<linearGradient id="xtest-wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF8E8"/><stop offset="1" stop-color="#EEF6FD"/></linearGradient>'
           '</defs>')
out.append(f'<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="12" style="fill:url(#xtest-wall)"/>')
# father: open square, Y and X (teal)
out.append(portrait(FX, PY, 'father', True)); out.append(txt(FX, PY + R + 21, 'Father', anchor='middle', size=16))
out.append(chromosome(FYX, CY + 4, '#56637F', 'Y')); out.append(chromosome(FXX, CY, C6, 'X'))
out.append(letter(FYX, LY, 'Y', NAVY)); out.append(letter(FXX, LY, 'X', C6))
# mother: open circle, two X (purple)
out.append(portrait(MX, PY, 'mother', False)); out.append(txt(MX, PY + R + 21, 'Mother', anchor='middle', size=16))
out.append(chromosome(MX1, CY, C5, 'X')); out.append(chromosome(MX2, CY, C5, 'X'))
out.append(letter(MX1, LY, 'X', C5)); out.append(letter(MX2, LY, 'X', C5))
# daughter: open circle, X from the father (teal) + X from the mother (purple)
out.append(portrait(DX, PY, 'daughter', False)); out.append(txt(DX, PY + R + 21, 'Daughter', anchor='middle', size=16))
out.append(chromosome(DXL, CY, C6, 'X')); out.append(chromosome(DXR, CY, C5, 'X'))
out.append(letter(DXL, LY, 'X', C6)); out.append(letter(DXR, LY, 'X', C5))
out.append(arrow(FXX + 14, CY, DXL - 13, CY, C6))
out.append(arrow(MX1 - 14, CY, DXR + 13, CY, C5))
out.append(txt((FXX + DXL) / 2 + 2, 17, 'his only X', C6, 16, 'middle'))
out.append('</svg>')
svg = ''.join(out)
assert 'class=' not in svg
open(os.path.join(HERE, 'fig_xtest.svg'), 'w').write(svg + '\n')
print('wrote fig_xtest.svg')
