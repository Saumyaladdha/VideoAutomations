"""Draws fig_tube.svg for c12-chem-d-block-01: the test tube of the question, and nothing else.
Every shape is something the question names: the test tube, the yellow potassium chromate solution poured in, the orange
solution it turns into, the few drops that were already inside. No person, no room, no decoration (the user's rule of
21 December 2026: nothing covers anything else, every shape carries information, later parts have their space kept free).

Parts: name · tube · bottle · pour · st1 (yellow liquid + word) · ion1 · st2 (orange liquid + word) · ion2 · drops · q · hplus
Run: python3 fig_tube.py   (writes fig_tube.svg and checks that no two labels come closer than 6 units)
"""
import os, re
D = os.path.dirname(os.path.abspath(__file__))
W, H = 400, 172
ID = 'c12chemdblock01-tube'
YEL, YEL_E, ORG = '#FFD93B', '#C99700', '#F28C1E'

# the test tube: mouth at the top, round bottom
XL, XR, TOP, YC = 176, 224, 40, 128          # inner walls, mouth, centre of the round bottom
R = (XR - XL) / 2
LEVEL = 82                                    # the liquid surface after pouring
liquid = f'M{XL} {LEVEL}V{YC}A{R:g} {R:g} 0 0 0 {XR} {YC}V{LEVEL}Z'    # the inside of the tube below the liquid surface

def chem(parts, sub='70%'):
    """parts: list of (text, kind) with kind '' | 'sub' | 'sup' -> tspans."""
    o, dy = [], 0
    for t, k in parts:
        want = {'': 0, 'sub': 4, 'sup': -7}[k]
        o.append(f'<tspan dy="{want - dy}"' + (f' font-size="{sub}"' if k else '') + f'>{t}</tspan>'); dy = want
    return ''.join(o)

ION1 = [('CrO', ''), ('4', 'sub'), ('2−', 'sup')]
ION2 = [('Cr', ''), ('2', 'sub'), ('O', ''), ('7', 'sub'), ('2−', 'sup')]
HPLUS = [('H', ''), ('+', 'sup')]
K2 = [('K', ''), ('2', 'sub'), ('CrO', ''), ('4', 'sub')]

# label boxes (x0, y0, x1, y1) for the overlap check; text sizes: lb = 19, lb sm = 15 (about 0.36 em a letter in the handwriting font, measured on a render; 0.38 used)
def box(x, y, n, size, anchor='start'):
    w = n * size * 0.38
    x0 = x - w if anchor == 'end' else x
    return (x0, y - size * 0.8, x0 + w, y + size * 0.25)

LX = XL - 14                                  # labels on the left end here
WORD_Y, ION_Y = 96, 124
NOTE_X, NOTE_Y = XR + 24, 152                 # "a few drops :" on the right, level with the bottom of the tube
SYM_X = NOTE_X + 104
BX, BY = 278, 42                              # the bottle: centre of its body

def bottle():
    # drawn upright about (0,0), mouth up, then turned so the mouth points to the tube
    body = ('<path d="M-13 -14h26v30a4 4 0 0 1-4 4h-18a4 4 0 0 1-4-4Z" fill="#fff" stroke="#22315C" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<path d="M-11.5 -2h23v17a3 3 0 0 1-3 3h-17a3 3 0 0 1-3-3Z" fill="{YEL}"/>'
            '<path d="M-5 -14v-9h10v9" fill="#fff" stroke="#22315C" stroke-width="2.2" stroke-linejoin="round"/>')
    return f'<g data-p="bottle"><g transform="translate({BX} {BY}) rotate(-112) scale(1.3)">{body}</g>' \
           f'<text class="lb t7" x="{BX + 36}" y="{BY - 12}">{chem(K2)}</text>' \
           f'<text class="lb t7" x="{BX + 36}" y="{BY + 14}">(yellow)</text></g>'

def build():
    # the mouth of the turned bottle: the point (0,-23) of the upright bottle, turned by -112 degrees about the centre
    import math
    a = math.radians(-112)
    mx = BX + 1.3 * (0 * math.cos(a) - (-23) * math.sin(a)); my = BY + 1.3 * (0 * math.sin(a) + (-23) * math.cos(a))
    cx = (XL + XR) / 2
    stream = f'M{mx:.1f} {my:.1f}Q{cx + 6:.1f} {my - 2:.1f} {cx} {TOP + 10}V{LEVEL + 6}'
    s = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A test tube: yellow potassium chromate solution is poured in and turns orange; a few drops of a liquid were already inside">',
         f'<text data-p="name" class="lb" x="14" y="24">Abhishek\'s test tube</text>',
         # liquids: a path with the inside shape of the tube below the surface (no clip-path: a clipped group lost its liquid in the copy of an earlier board)
         f'<path data-p="st1" class="lq" d="{liquid}" fill="{YEL}"/>'
         f'<path data-p="st2" style="animation:none" d="{liquid}" fill="{YEL}"/>'
         f'<path data-p="st2" class="fd" d="{liquid}" fill="{ORG}"/>',
         f'<path data-p="pour" class="dr" pathLength="1" d="{stream}" fill="none" stroke="{YEL_E}" stroke-width="5" stroke-linecap="round"/>'
         f'<path data-p="pour" class="dr" pathLength="1" d="{stream}" fill="none" stroke="{YEL}" stroke-width="3" stroke-linecap="round"/>',
         # the tube itself, over the liquid
         f'<g data-p="tube"><path class="ln" d="M{XL} {TOP}V{YC}A{R} {R} 0 0 0 {XR} {YC}V{TOP}" fill="none"/>'
         f'<path class="ln" d="M{XL - 5} {TOP}H{XL + 2}M{XR - 2} {TOP}H{XR + 5}"/></g>',
         bottle(),
         f'<text data-p="st1" class="lb t7" x="{LX}" y="{WORD_Y}" text-anchor="end">yellow</text>',
         f'<text data-p="ion1" class="lb t7" x="{LX}" y="{ION_Y}" text-anchor="end">{chem(ION1)}</text>',
         f'<text data-p="st2" class="lb t2" x="{LX}" y="{WORD_Y}" text-anchor="end">orange</text>',
         f'<text data-p="ion2" class="lb t2" x="{LX}" y="{ION_Y}" text-anchor="end">{chem(ION2)}</text>',
         f'<g data-p="drops"><path class="ln thin" d="M{XR - 14} {NOTE_Y - 6}H{NOTE_X - 6}"/><circle cx="{XR - 14}" cy="{NOTE_Y - 6}" r="2.8" fill="#22315C"/>'
         f'<text class="lb t1" x="{NOTE_X}" y="{NOTE_Y}">a few drops :</text></g>',
         f'<text data-p="q" class="lb r" x="{SYM_X}" y="{NOTE_Y}">?</text>',
         f'<text data-p="hplus" class="lb t1" x="{SYM_X}" y="{NOTE_Y}">{chem(HPLUS)}</text>',
         '</svg>']
    return ''.join(s), (mx, my)

def check(svg):
    names = {x for m in re.findall(r'data-p="([^"]+)"', svg) for x in m.split()}
    need = {'name', 'tube', 'bottle', 'pour', 'st1', 'ion1', 'st2', 'ion2', 'drops', 'q', 'hplus'}
    assert names == need, names ^ need
    assert 'data-on' not in svg and '<script' not in svg
    assert 'clip-path' not in svg and 'clipPath' not in svg and svg.count('M176 82V128A24 24 0 0 0 224 128V82Z') == 3
    # labels that can be on screen together must keep 6 units apart; (st1, ion1) and (st2, ion2) and (q, hplus) share a place by swap
    L = {'name': box(14, 24, 20, 19), 'word': box(LX, WORD_Y, 6, 19, 'end'), 'ion': box(LX, ION_Y, 7, 19, 'end'),
         'k2': box(BX + 36, BY - 12, 6, 19), 'ysol': box(BX + 36, BY + 14, 8, 19), 'drops': box(NOTE_X, NOTE_Y, 13, 19), 'sym': box(SYM_X, NOTE_Y, 2, 19),
         'tube': (XL - 5, TOP, XR + 5, YC + R), 'bottle': (BX - 30, BY - 22, BX + 30, BY + 22)}
    def gap(a, b):
        dx = max(a[0] - b[2], b[0] - a[2], 0); dy = max(a[1] - b[3], b[1] - a[3], 0); return max(dx, dy) if dx == 0 or dy == 0 else (dx * dx + dy * dy) ** .5
    ks = list(L)
    for i, a in enumerate(ks):
        for b in ks[i + 1:]:
            if {a, b} == {'word', 'ion'}: g = L['ion'][1] - L['word'][3]
            else: g = gap(L[a], L[b])
            assert g >= 6 or {a, b} in ({'drops', 'tube'},), (a, b, round(g, 1))   # the pointer of "a few drops" starts inside the tube on purpose
        assert L[a][0] >= 8 and L[a][2] <= W - 8 and L[a][1] >= 4 and L[a][3] <= H - 4, (a, L[a])
    print('fig_tube: parts and label gaps OK')

svg, mouth = build()
check(svg)
open(os.path.join(D, 'fig_tube.svg'), 'w', encoding='utf-8').write(svg)
print('wrote fig_tube.svg', len(svg), 'bytes · bottle mouth at', tuple(round(v, 1) for v in mouth))
