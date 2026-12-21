#!/usr/bin/env python3
"""Figure `lens` and the copy check for c12-lens-real-double-01 (convex lens, f = +20 cm, real image twice the size).

usage: python3 lessons/c12-lens-real-double-01/fig_lens.py            # checks the copy and the figure, writes fig_lens.svg
       python3 lessons/c12-lens-real-double-01/fig_lens.py --write    # ... and puts the SVG into lesson.json -> figures.lens

The figure is to scale: 3.4 px = 1 cm along the axis AND for the heights (object 8 cm tall, an assumed height).
Parts, in the order Sir reaches them:
  base   the principal axis and the convex lens (there from the start)
  fpts   F and 2F on both sides (20 cm and 40 cm from the lens)
  obj    the object arrow, 30 cm in front of the lens              (shown only after copy line 8)
  img    the image arrow, 60 cm behind the lens, inverted, 2x tall (shown only after copy line 9)
No rays are drawn: this is not a ray-diagram lesson. The ray rules are still used below to check the arrows.
"""
import json, os, re, sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
F_CM, M = 20, -2                    # focal length (convex: +), magnification (real image: inverted)

# ---------------- the copy, line by line (plain exact arithmetic)
def check_copy():
    bad = []; ok = lambda cond, msg: None if cond else bad.append(msg)
    us = [Fr(n) for n in (-90, -45, -30, -7, -1, 3, 11, 50)]            # test values of u (identities must hold for each)
    l5 = lambda u: 1 / (M * u) - 1 / u                                  # line 5, left side: 1/(-2u) - 1/u
    l6 = lambda u: -1 / (2 * u) - Fr(2) / (2 * u)                       # line 6: -1/2u - 2/2u
    l7 = lambda u: -Fr(3) / (2 * u)                                     # line 7: -3/2u
    ok(all(M * u == -2 * u for u in us), 'line 3: m = v/u with m = -2 must give v = -2u')
    ok(all(l5(u) == l6(u) for u in us), 'line 6 does not follow from line 5')
    ok(all(l6(u) == l7(u) for u in us), 'line 7 does not follow from line 6')
    two_u = -3 * F_CM / Fr(1)                                           # line 8: -3/2u = 1/20  =>  2u = -60
    u = two_u / 2
    ok(two_u == -60 and u == -30, f'line 8: 2u = {two_u}, u = {u}')
    ok(l7(u) == Fr(1, F_CM), 'line 8: u does not satisfy line 7')
    v = M * u                                                           # line 9
    ok(v == 60, f'line 9: v = {v}')
    ok(1 / v - 1 / u == Fr(1, F_CM), 'lens formula fails for the final u, v')
    ok(v / u == M and v > 0 and u < 0, 'the image must be real (v > 0), inverted, twice the size (m = -2)')
    ok(F_CM < -u < 2 * F_CM and v > 2 * F_CM, 'object between F and 2F, image beyond 2F')
    # the wrong tiles are real mistakes
    u_plus = Fr(-F_CM, 2)                                               # m = +2: 1/2u - 1/u = -1/2u = 1/20  =>  u = -10
    ok(1 / (2 * u_plus) - 1 / u_plus == Fr(1, F_CM) and u_plus == -10, 'tile -10 cm: the m = +2 mistake')
    ok(-u == 30, 'tile +30 cm: the sign dropped')
    ok((30 - 0) % 5 == 0 and 0 <= 30 <= 60 and 30 > F_CM, 'estimate: 30 on the 0-60 line in steps of 5, beyond F')
    print(f'copy: v = -2u · -1/2u - 2/2u = -3/2u · 2u = {two_u} · u = {u} cm · v = {v} cm · 1/v - 1/u = {1 / v - 1 / u} = 1/f · m = {v / u}')
    print(f'wrong tiles: m = +2 gives u = {u_plus} cm (v = {2 * u_plus} cm, virtual); sign dropped gives +30 cm')
    return bad

# the same markup rules as pipeline/player/kit.js (MX), to see which fractions a board line will show
def fractions_in(text):
    return [(a.strip(), b.strip()) for a, b in re.findall(r'\{([^{}/]+)/([^{}]+)\}', text)]

COPY = [   # (text, mark, fractions it must show)
    ('Real image is inverted, so m = −2', '½', []),
    ('m = {v/u}, so v = −2u', '½', [('v', 'u')]),
    ('Lens formula: {1/v} − {1/u} = {1/f}', None, [('1', 'v'), ('1', 'u'), ('1', 'f')]),
    ('{1/−2u} − {1/u} = {1/20}', None, [('1', '−2u'), ('1', 'u'), ('1', '20')]),
    ('−{1/2u} − {2/2u} = {1/20}', None, [('1', '2u'), ('2', '2u'), ('1', '20')]),
    ('−{3/2u} = {1/20}', None, [('3', '2u'), ('1', '20')]),
    ('2u = −60, so u = −30 cm', '1', []),
    ('v = −2u = +60 cm', '½', []),
    ('Object: 30 cm in front of the lens', None, []),
    ('Image: 60 cm behind, real, inverted, 2×', '½', []),
]

def check_lesson():
    """the board of lesson.json must hold exactly the checked copy, in order, with marks adding up to the question's marks"""
    f = os.path.join(HERE, 'lesson.json'); bad = []
    if not os.path.exists(f): print('lesson.json not written yet: copy lines not compared'); return bad
    L = json.load(open(f, encoding='utf8'))
    items = [it for sec in L['sections'] for sc in sec['scenes'] for it in sc.get('board', [])]
    types = [it['type'] for it in items]
    if 'given' not in types or types.index('given') > types.index('write'): bad.append('the given block must come before the first written line')
    lines = [(it['text'], it.get('mark')) for it in items if it['type'] == 'write']
    if lines != [(t, m) for t, m, _ in COPY]:
        bad.append('the written lines differ from the checked copy:\n     ' + '\n     '.join(f'{a!r}  vs  {b!r}' for a, b in zip(lines, [(t, m) for t, m, _ in COPY]) if a != b) + f'\n     ({len(lines)} lines, {len(COPY)} expected)')
    for t, m, fr in COPY:
        if fractions_in(t) != fr: bad.append(f'markup of {t!r} gives fractions {fractions_in(t)}, expected {fr}')
        plain = re.sub(r'[{}]', '', t)
        if len(plain) > (40 if m else 44): bad.append(f'{plain!r} is {len(plain)} characters')
    val = {'½': Fr(1, 2), '1': Fr(1), '1½': Fr(3, 2)}
    total = sum(val[m] for _, m, _ in COPY if m)
    if total != Fr(str(L['marks'])): bad.append(f'marks add up to {total}, the question carries {L["marks"]}')
    print(f'lesson.json: {len(lines)} written lines match the checked copy · marks {" + ".join(m for _, m, _ in COPY if m)} = {total}')
    for t, m, fr in COPY:
        if fr: print('   ' + t.ljust(38) + ' -> ' + '  '.join(f'[{a} over {b}]' for a, b in fr))
    return bad

# ---------------- the figure (to scale)
S = 3.4                              # px per cm, both directions
W, H = 400, 150
CX, Y0 = 160.0, 72.0                 # optical centre
U_CM, V_CM = -30, 60                 # from the copy
HO_CM = 8                            # object height (assumed; the question gives none)
HI_CM = M * HO_CM                    # image height: -16 cm (inverted)
LENS_HALF, LENS_BULGE = 44.0, 12.0   # half height of the lens, half thickness at the axis
f1 = lambda x: f'{x:.1f}'.rstrip('0').rstrip('.')

xo, xi = CX + U_CM * S, CX + V_CM * S
yo_tip, yi_tip = Y0 - HO_CM * S, Y0 - HI_CM * S
pts = {'2F_l': CX - 2 * F_CM * S, 'F_l': CX - F_CM * S, 'F_r': CX + F_CM * S, '2F_r': CX + 2 * F_CM * S}

def arrow(x, y_tip, cls):
    d = 1 if y_tip > Y0 else -1      # the head opens back towards the axis
    return (f'<path class="{cls} dr" pathLength="1" d="M{f1(x)} {f1(Y0)}V{f1(y_tip)}'
            f'M{f1(x - 5.5)} {f1(y_tip - d * 8.5)}L{f1(x)} {f1(y_tip)}L{f1(x + 5.5)} {f1(y_tip - d * 8.5)}"/>')

LB_OBJ = (12.0, yo_tip - 9.0, 'start', 'object at 30 cm')
LB_IMG = (xi - 12.0, Y0 + 42.0, 'end', 'image at 60 cm')
ticks = ''.join(f'<path class="ln thin" d="M{f1(x)} {f1(Y0 - 5)}V{f1(Y0 + 5)}"/><text class="lb sm" x="{f1(x)}" y="{f1(Y0 + 21)}" text-anchor="middle">{"2F" if k.startswith("2F") else "F"}</text>' for k, x in pts.items())
svg = (f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A convex lens on its principal axis with F and 2F marked on both sides">'
       f'<g data-p="base" data-on><path class="ln thin" d="M8 {f1(Y0)}H392"/>'
       f'<path class="fill2" d="M{f1(CX)} {f1(Y0 - LENS_HALF)}Q{f1(CX + 2 * LENS_BULGE)} {f1(Y0)} {f1(CX)} {f1(Y0 + LENS_HALF)}Q{f1(CX - 2 * LENS_BULGE)} {f1(Y0)} {f1(CX)} {f1(Y0 - LENS_HALF)}Z"/></g>'
       f'<g data-p="fpts">{ticks}</g>'
       f'<g data-p="obj">{arrow(xo, yo_tip, "ln")}<text class="lb sm g" x="{f1(LB_OBJ[0])}" y="{f1(LB_OBJ[1])}">{LB_OBJ[3]}</text></g>'
       f'<g data-p="img">{arrow(xi, yi_tip, "ln good")}<text class="lb sm g" x="{f1(LB_IMG[0])}" y="{f1(LB_IMG[1])}" text-anchor="end">{LB_IMG[3]}</text></g>'
       '</svg>')

def check_figure():
    """made on the numbers as written in the SVG"""
    bad = []; ok = lambda cond, msg: None if cond else bad.append(msg)
    nums = lambda s: [float(x) for x in re.findall(r'-?\d+\.?\d*', s)]
    ax = nums(re.search(r'data-p="base" data-on><path class="ln thin" d="([^"]+)"', svg).group(1)); y0 = ax[1]
    ln = nums(re.search(r'<path class="fill2" d="([^"]+)"', svg).group(1)); cx = ln[0]
    ok(abs((ln[1] + ln[5]) / 2 - y0) < 0.06 and ln[4] == cx, 'the lens is not centred on the axis')
    tk = [nums(d)[0] for d in re.findall(r'<path class="ln thin" d="(M[^"]+V[^"]+)"', svg)]
    cm = lambda x: (x - cx) / S
    ok([round(cm(x), 2) for x in tk] == [-40, -20, 20, 40], f'F and 2F are at {[round(cm(x), 2) for x in tk]} cm')
    lab = re.findall(r'text-anchor="middle">([^<]+)<', svg); ok(lab == ['2F', 'F', 'F', '2F'], f'tick labels {lab}')
    o = nums(re.search(r'data-p="obj"><path[^>]* d="([^"]+)"', svg).group(1)); i = nums(re.search(r'data-p="img"><path[^>]* d="([^"]+)"', svg).group(1))
    (ox, oy0, oyt), (ix, iy0, iyt) = o[:3], i[:3]
    u, v, ho, hi = cm(ox), cm(ix), (y0 - oyt) / S, (y0 - iyt) / S
    ok(abs(u + 30) < 0.02 and abs(v - 60) < 0.02, f'drawn u = {u:.2f} cm, v = {v:.2f} cm')
    ok(oy0 == y0 and iy0 == y0, 'the arrows do not stand on the axis')
    ok(ho > 0 > hi and abs(hi / ho + 2) < 0.01, f'drawn magnification {hi / ho:.3f} (must be -2: inverted, twice as tall)')
    ok(abs(1 / v - 1 / u - 1 / F_CM) < 1e-4, 'the drawn u and v do not satisfy the lens formula')
    # ray rules (not drawn): the ray through the optical centre goes straight; the ray parallel to the axis leaves through F
    ok(abs((iyt - y0) * (ox - cx) - (oyt - y0) * (ix - cx)) < 1.0, 'object tip, optical centre and image tip are not in one line')
    fr = cx + F_CM * S; y_at = oyt + (y0 - oyt) * (ix - cx) / (fr - cx)
    ok(abs(y_at - iyt) < 0.15, f'the parallel ray through F reaches y = {y_at:.1f}, the image tip is at {iyt:.1f}')
    ok(tk[0] < ox < tk[1] and ix > tk[3], 'object must sit between 2F and F, image beyond 2F')
    # labels inside the viewBox with 8 px margin (15 px handwriting: about 6.9 px a character, 11 px up, 4 px down)
    for x, y, anchor, t in (LB_OBJ, LB_IMG) + tuple((px, Y0 + 21, 'middle', '2F' if k.startswith('2F') else 'F') for k, px in pts.items()):
        w = 6.9 * len(t); x0 = x if anchor == 'start' else x - w if anchor == 'end' else x - w / 2
        ok(x0 >= 8 and x0 + w <= W - 8 and y - 11 >= 8 and y + 4 <= H - 8, f'label "{t}" is too close to the edge ({x0:.0f}..{x0 + w:.0f}, y {y:.0f})')
    ok(max(oyt, iyt) <= H - 8 and min(oyt, iyt) >= 8 and ix + 6 <= W - 8, 'an arrow is too close to the edge')
    # the labels do not sit on the lens, an arrow or a tick label
    ok(LB_OBJ[0] + 6.9 * len(LB_OBJ[3]) < cx - LENS_BULGE - 6 and LB_OBJ[1] + 4 < oyt - 2, 'the object label touches the lens or the arrow')
    ok(LB_IMG[0] < ix - 8 and LB_IMG[1] - 11 > y0 + 21 + 4 and LB_IMG[0] - 6.9 * len(LB_IMG[3]) > cx + LENS_BULGE + 6, 'the image label touches the arrow, a tick label or the lens')
    print(f'figure: scale {S} px/cm · F at ±20, 2F at ±40 cm · object at {u:.1f} cm, {ho:.1f} cm tall · image at {v:.1f} cm, {hi:.1f} cm tall · m drawn = {hi / ho:.2f}')
    return bad

if __name__ == '__main__':
    bad = check_copy() + check_figure()
    open(os.path.join(HERE, 'fig_lens.svg'), 'w', encoding='utf8').write(svg)
    print('wrote fig_lens.svg ·', len(svg), 'characters')
    if '--write' in sys.argv:
        f = os.path.join(HERE, 'lesson.json'); L = json.load(open(f, encoding='utf8')); L.setdefault('figures', {})['lens'] = svg
        json.dump(L, open(f, 'w', encoding='utf8'), ensure_ascii=False, indent=1); print('updated lesson.json -> figures.lens')
    bad += check_lesson()
    if bad:
        print('\nFAILED:'); [print('  ', b) for b in bad]; sys.exit(1)
    print('all checks passed')
