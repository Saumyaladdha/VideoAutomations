#!/usr/bin/env python3
"""The four test tubes of the question, one per clue, drawn part by part (section 2 of the lesson).

  tube 1  2,4-DNP       asks "C=O ?"      orange precipitate       yes
  tube 2  Tollens'      asks "–CHO ?"     no silver mirror         no
  tube 3  NaOH + I2     asks "CH3CO– ?"   yellow precipitate B     yes
  tube 4  KMnO4         asks "8 C → 7 C"  acid C (C7H6O2)          one carbon lost
  (visual review v1 fix 5: tube 4 is pale, almost colourless, with only a thin purple band of KMnO4 being added at the top:
   benzoic acid is colourless and the permanganate is used up.)

Figure polish: the tubes are now real glass in a wooden rack on a lab bench, in front of a tiled wall.
  glass       a see-through body with a shine down the left wall, a round bottom and a lip seen a little from above
  liquid      a curved surface (meniscus) and a darker edge, so the tube reads as round
  precipitate a lumpy heap with grains and a few particles still settling (orange for 2,4-DNP, lemon yellow for iodoform)
  KMnO4       the purple band at the top with wisps spreading down into the pale liquid; a few white crystals of the acid
  rack        two wooden planks with grain; each tube passes through a hole in the upper plank and stands on the lower one

Parts (unchanged): tN (tube, liquid, reagent name; data-pick dnp / tol / iodo / kmn), qN (the question the test asks),
rN (what is seen + tick). New parts, there from the start (data-on): bg (wall, bench, the rack behind the tubes) and
rack (the front of the upper plank, in front of the tubes; it takes no taps).
Nothing here names A, B or C as a compound, so no ask is given away. The empty rack shows no result before its tube is named.
usage (from the project root): python3 lessons/chemistry/c12-chem-carbonyl-01/fig_clues.py   writes fig_clues.svg
Standard library only."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ID = 'carbonyl-clues'
W, H = 400, 216
XS = [52, 150, 250, 348]                 # tube centres
TW, TOP, BOT, R = 34, 42, 148, 17         # tube width, lip, bottom of the straight part + radius of the round bottom
LIQ = 98                                  # liquid surface
PX0, PY0, PX1, PY1 = 4, 30, 396, 174      # the lab panel (wall + bench)
BENCH = 150                               # back edge of the bench
UP_T, UP_F, UP_B = 63.5, 70, 78           # upper plank: back edge of its top face, front edge, bottom of its front face
LO_T, LO_F, LO_B = 157, 166, 171          # lower plank, the same three lines
RX0, RX1 = 15, 385                        # the planks from left to right
NAVY, WOOD_L, WOOD, WOOD_D, WOOD_DD = '#1B2A4E', '#F3D6AC', '#E2B682', '#BC8A58', '#8A5F38'
Y_REAG, Y_SEEN, Y_Q = 191, 208, 22
tubes = [
    dict(pick='dnp', reag='2,4-DNP', q='C=O ?', liq=('#FFE9B0', '#FFD27A', '#F2B450'), ok='✓', seen='orange ppt', t=2,
         ppt=('#F8A862', '#E8772E', '#BF5514')),
    dict(pick='tol', reag="Tollens'", q='–CHO ?', liq=('#F3F9FD', '#E2EFF8', '#C6DCEC'), ok='✗', seen='no mirror', t=6, ppt=None),
    dict(pick='iodo', reag='NaOH + I<tspan dy="4" font-size="12">2</tspan>', q='CH<tspan dy="4" font-size="12">3</tspan><tspan dy="-4">CO– ?</tspan>',
         liq=('#FFF8D2', '#FBEBA6', '#E9D078'), ok='✓', seen='yellow ppt B', t=7, ppt=('#FFE873', '#F2C200', '#C99A00')),
    dict(pick='kmn', reag='KMnO<tspan dy="4" font-size="12">4</tspan>', q='8 C → 7 C', liq=('#FBF7FD', '#F1E8F7', '#DCCBE8'), ok='', seen='acid C', t=2, ppt=None),
]


def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')


def tube_path(x, inset=0, top=TOP):
    """The U of a tube: down the left wall, round the bottom, up the right wall."""
    l, r = x - TW / 2 + inset, x + TW / 2 - inset; rr = R - inset
    return f'M{f(l)} {f(top)}V{BOT}A{f(rr)} {f(rr)} 0 0 0 {f(r)} {BOT}V{f(top)}'


def grad(name, stops, x2=1, y2=0, kind='linear', extra=''):
    s = ''.join(f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a}"' if a != 1 else '') + '/>' for o, c, a in stops)
    if kind == 'radial': return f'<radialGradient id="{ID}-{name}" {extra}>{s}</radialGradient>'
    return f'<linearGradient id="{ID}-{name}" x1="0" y1="0" x2="{x2}" y2="{y2}">{s}</linearGradient>'


# ---------------------------------------------------------------- the paints
defs = [
    grad('wall', [(0, '#F1F8FB', 1), (1, '#DCEAF3', 1)], 0, 1),
    grad('light', [(0, '#FFFFFF', .85), (1, '#FFFFFF', 0)], kind='radial', extra='cx=".22" cy=".1" r=".75"'),
    grad('bench', [(0, '#F1EADD', 1), (1, '#D9CDBA', 1)], 0, 1),
    grad('woodtop', [(0, WOOD_L, 1), (1, '#EAC595', 1)], 0, 1),
    grad('woodfront', [(0, WOOD, 1), (1, WOOD_D, 1)], 0, 1),
    grad('post', [(0, WOOD_D, 1), (.35, WOOD_L, 1), (1, WOOD_D, 1)]),
    grad('glass', [(0, '#FFFFFF', .75), (.22, '#EAF5FB', .3), (.7, '#EAF5FB', .22), (1, '#BFD8E8', .6)]),
    grad('kmn', [(0, '#8E3DB8', .95), (.45, '#B57BD6', .8), (1, '#D9BCEB', 0)], 0, 1),
]
for i, t in enumerate(tubes):
    a, b, c = t['liq']
    defs.append(grad(f'liq{i}', [(0, c, 1), (.2, b, 1), (.42, a, 1), (.78, b, 1), (1, c, 1)]))       # darker at the two walls: a round tube
    if t['ppt']:
        a, b, c = t['ppt']
        defs.append(grad(f'ppt{i}', [(0, a, 1), (.6, b, 1), (1, c, 1)], kind='radial', extra='cx=".38" cy=".2" r=".85"'))
defs.append(f'<clipPath id="{ID}-panel"><rect x="{PX0}" y="{PY0}" width="{PX1 - PX0}" height="{PY1 - PY0}" rx="12"/></clipPath>')
defs += [f'<clipPath id="{ID}-in{i}"><path d="{tube_path(x, 2)}Z"/></clipPath>' for i, x in enumerate(XS)]

out = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
       f'aria-label="Four test tubes in a wooden rack on a lab bench, one for each test on compound A: 2,4-DNP, Tollens\', NaOH and iodine, potassium permanganate">',
       '<defs>' + ''.join(defs) + '</defs>']

# ---------------------------------------------------------------- the lab: wall, bench and the rack behind the tubes (there from the start)
bg = [f'<g clip-path="url(#{ID}-panel)">',
      f'<rect x="{PX0}" y="{PY0}" width="{PX1 - PX0}" height="{BENCH - PY0}" fill="url(#{ID}-wall)"/>']
tiles = ''.join(f'M{x} {PY0}V{BENCH}' for x in range(PX0 + 22, PX1, 31)) + ''.join(f'M{PX0} {y}H{PX1}' for y in range(PY0 + 27, BENCH, 31))
bg.append(f'<path d="{tiles}" stroke="#FFFFFF" stroke-width="1.6" fill="none" opacity=".9"/>')
bg.append(f'<path d="{tiles}" stroke="#B9D0DF" stroke-width=".5" fill="none" opacity=".7" transform="translate(1 1)"/>')
bg.append(f'<rect x="{PX0}" y="{PY0}" width="{PX1 - PX0}" height="{BENCH - PY0}" fill="url(#{ID}-light)"/>')
# the bench: a stone top with a lit back edge and a few flecks
bg.append(f'<rect x="{PX0}" y="{BENCH}" width="{PX1 - PX0}" height="{PY1 - BENCH}" fill="url(#{ID}-bench)"/>')
bg.append(f'<path d="M{PX0} {BENCH}H{PX1}" stroke="#BDAF99" stroke-width="1.4"/><path d="M{PX0} {BENCH + 1.6}H{PX1}" stroke="#FFFFFF" stroke-width="1.2" opacity=".8"/>')
bg.append(''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#B8AA93" opacity=".55"/>' for x, y, r in
                  ((30, 154, .8), (71, 172, .9), (112, 153.5, .7), (176, 172.5, .8), (205, 154, .9), (262, 172, .7), (301, 153.6, .8), (344, 172.6, .9), (372, 154.2, .7))))
# the soft shadow the rack throws on the bench
bg.append(f'<ellipse cx="200" cy="{LO_B + 1}" rx="{(RX1 - RX0) / 2 + 6}" ry="4.2" fill="{NAVY}" opacity=".16"/>')
bg.append('</g>')
bg.append(f'<rect x="{PX0}" y="{PY0}" width="{PX1 - PX0}" height="{PY1 - PY0}" rx="12" fill="none" stroke="#C5D6E2" stroke-width="1.4"/>')


def plank(yt, yf, yb, holes):
    """A plank seen a little from above: its top face (a trapezium, lighter) and its front face (darker, with grain)."""
    s = [f'<path d="M{RX0 + 7} {yt}H{RX1 - 7}L{RX1} {yf}H{RX0}Z" fill="url(#{ID}-woodtop)" stroke="{NAVY}" stroke-width="1.5" stroke-linejoin="round"/>']
    for x in XS:
        if holes:            # the hole the tube passes through: dark inside, a lit far rim
            s.append(f'<ellipse cx="{x}" cy="{f((yt + yf) / 2 + .2)}" rx="{TW / 2 + 3.5}" ry="{f((yf - yt) / 2 - .9)}" fill="{WOOD_DD}" stroke="{NAVY}" stroke-width="1.1"/>')
        else:                # the shallow cup the round bottom sits in
            s.append(f'<ellipse cx="{x}" cy="{f((yt + yf) / 2 + .6)}" rx="{TW / 2 - 1}" ry="{f((yf - yt) / 2 - 1.6)}" fill="{WOOD_D}" opacity=".75"/>')
    return ''.join(s)


def front(yf, yb):
    s = [f'<rect x="{RX0}" y="{yf}" width="{RX1 - RX0}" height="{yb - yf}" rx="1.5" fill="url(#{ID}-woodfront)" stroke="{NAVY}" stroke-width="1.5" stroke-linejoin="round"/>']
    m = (yf + yb) / 2                                   # wood grain: long, slightly wavy strokes and one knot
    grain = ''.join(f'M{x0} {f(m + dy)}q{f(w / 4)} {f(-b)} {f(w / 2)} 0t{f(w / 2)} 0' for x0, w, dy, b in
                    ((24, 70, -1.2, .9), (112, 52, 1.2, -.8), (182, 84, -1, .7), (286, 60, 1.1, -.9), (58, 40, 1.6, .5), (322, 50, -1.4, .6)))
    s.append(f'<path d="{grain}" stroke="{WOOD_DD}" stroke-width=".8" fill="none" opacity=".55" stroke-linecap="round"/>')
    s.append(f'<path d="M{RX0 + 2} {yf + 1.3}H{RX1 - 2}" stroke="#FFFFFF" stroke-width="1" opacity=".55"/>')
    return ''.join(s)


def post(x):
    s = f'<rect x="{x - 5}" y="57" width="10" height="{LO_B - 57}" rx="2.5" fill="url(#{ID}-post)" stroke="{NAVY}" stroke-width="1.5"/>'
    return s + f'<path d="M{x - 1.5} 62V{LO_B - 6}M{x + 2} 70V{LO_B - 20}" stroke="{WOOD_DD}" stroke-width=".7" opacity=".45" fill="none"/>'


bg.append(plank(LO_T, LO_F, LO_B, holes=False) + front(LO_F, LO_B))
bg.append(plank(UP_T, UP_F, UP_B, holes=True))
# 21 Dec 2026 (teachers): no wall, bench or rack; every shape in the figure carries information from the question
# out.append('<g data-p="bg" data-on="">' + ''.join(bg) + '</g>')

# ---------------------------------------------------------------- the four tubes, each with its question and what is seen
for i, (x, t) in enumerate(zip(XS, tubes)):
    n = i + 1; l, r = x - TW / 2, x + TW / 2
    g = [f'<g data-p="t{n}" data-pick="{t["pick"]}">']
    pass                 # where it stands in its cup
    g.append(f'<path d="{tube_path(x, 0, TOP + 2)}Z" fill="#FFFFFF" opacity=".5"/>')                                             # the glass: a little milky, the wall shows through
    pass                         # the tube fills its hole: no dark wood seen through the glass
    # the liquid: darker at the walls, a curved surface seen a little from above
    liq = (f'<g class="lq"><rect x="{l}" y="{LIQ}" width="{TW}" height="{BOT + R - LIQ + 2}" fill="url(#{ID}-liq{i})"/>'
           f'<ellipse cx="{x}" cy="{LIQ}" rx="{TW / 2 - 1.5}" ry="2.8" fill="{t["liq"][0]}" stroke="{t["liq"][2]}" stroke-width="1"/>')
    if t['pick'] == 'kmn':          # permanganate just added: a thin purple band at the top, wisps spreading down
        liq += (f'<rect x="{l}" y="{LIQ - 1}" width="{TW}" height="17" fill="url(#{ID}-kmn)"/>'
                f'<path d="M{x - 8} {LIQ + 6}q-3 7 1 12t-1 11M{x + 2} {LIQ + 7}q4 6 0 11t2 9M{x + 10} {LIQ + 6}q-2 5 1 9" stroke="#9B5CC4" stroke-width="1.5" '
                f'fill="none" opacity=".4" stroke-linecap="round"/>'
                f'<ellipse cx="{x}" cy="{LIQ}" rx="{TW / 2 - 1.5}" ry="2.8" fill="#A765CC" stroke="#7E35A6" stroke-width="1"/>')
    g.append(f'<g clip-path="url(#{ID}-in{i})">{liq}</g></g>')
    # the shine of the glass and its outline
    g.append(f'<path d="{tube_path(x, 0, TOP + 2)}Z" fill="url(#{ID}-glass)"/>')
    g.append(f'<path d="M{l + 5.5} {TOP + 9}V{BOT - 4}" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" opacity=".9" fill="none"/>'
             f'<path d="M{r - 5} {TOP + 12}V{TOP + 30}" stroke="#FFFFFF" stroke-width="1.6" stroke-linecap="round" opacity=".7" fill="none"/>'
             f'<path d="M{l + 6.5} {BOT + 3}q2.5 7 8 9" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" opacity=".75" fill="none"/>')
    g.append(f'<path class="ln" d="{tube_path(x, 0, TOP + 2)}" fill="none"/>')
    # the lip: an opening seen a little from above
    g.append(f'<ellipse cx="{x}" cy="{TOP + 1}" rx="{TW / 2 + 3.4}" ry="3.6" fill="#F4FAFD" stroke="{NAVY}" stroke-width="2.2"/>'
             f'<ellipse cx="{x}" cy="{TOP + 1.3}" rx="{TW / 2 - 1.2}" ry="1.7" fill="#CFE2EE"/>')
    g.append(f'<text class="lb sm t8" x="{x}" y="{Y_REAG}" text-anchor="middle">{t["reag"]}</text>')
    g.append(f'<rect x="{x - 46}" y="{TOP - 8}" width="92" height="{Y_REAG + 6 - TOP + 8}" fill="transparent"/></g>')
    out.append(''.join(g))
    # the question the test asks
    out.append(f'<text data-p="q{n}" class="lb sm" x="{x}" y="{Y_Q}" text-anchor="middle">{t["q"]}</text>')
    # what is seen, with its tick
    seen = []
    if t['ppt']:
        lite, mid, dark = t['ppt']; b = BOT + R
        heap = (f'M{l} {b + 2}V{BOT + 5}q3 -5 6.5 -3.5q2.5 -6 7 -4.5q3 -4.5 7 -1.5q3.5 -3 6.5 1q4 -1 4.5 3.5l2.5 4V{b + 2}Z')
        seen.append(f'<g clip-path="url(#{ID}-in{i})"><path d="{heap}" fill="url(#{ID}-ppt{i})" stroke="{dark}" stroke-width="1" stroke-linejoin="round"/>')
        seen += [f'<circle cx="{f(x + dx)}" cy="{f(BOT + dy)}" r="{rr}" fill="{c}"/>' for dx, dy, rr, c in
                 ((-8, 6, 1.5, lite), (-2, 3.5, 1.3, lite), (5, 5, 1.6, lite), (10, 8, 1.2, lite), (-5, 11, 1.4, dark), (3, 12, 1.5, dark), (8, 13, 1.1, dark), (-10, 12, 1, dark), (0, 8, 1.1, dark))]
        seen.append('</g>')
        # grains still settling through the liquid
        seen += [f'<circle cx="{f(x + dx)}" cy="{f(BOT + dy)}" r="{rr}" fill="{c}"/>' for dx, dy, rr, c in
                 ((-9, -9, 2, mid), (3, -13, 2.2, mid), (10, -5, 1.6, dark), (-3, -20, 1.7, mid), (7, -25, 1.4, mid), (-8, -31, 1.2, lite), (1, -36, 1, lite))]
        seen.append(f'<path d="M{l + 6.5} {BOT + 3}q2.5 7 8 9" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round" opacity=".6" fill="none"/>')
    if t['pick'] == 'tol':          # no silver mirror: the wall where it would have formed stays clear (a dashed outline, nothing in it)
        seen.append(f'<path class="ln thin dash" d="{tube_path(x, 5.5, LIQ + 9)}" fill="none"/>')
    if t['pick'] == 'kmn':          # the acid C: a few white crystals at the bottom
        cr = ''.join(f'<path d="M{f(x + dx)} {f(BOT + dy)}l{w} -{h}l{w} {h}l-{w} {h}Z" fill="#FFFFFF" stroke="#9FB6C9" stroke-width=".9" stroke-linejoin="round"/>'
                     for dx, dy, w, h in ((-11, 10, 3.4, 2.6), (-3, 12.5, 3.8, 2.8), (5, 10.5, 3.2, 2.4), (-7, 6, 2.6, 2), (1, 7, 2.8, 2.1), (8, 5.5, 2.2, 1.8)))
        seen.append(f'<g clip-path="url(#{ID}-in{i})">{cr}</g>')
    if t['ok']:                     # the tick or cross on a small white tag beside the mouth of the tube
        col = 'g' if t['ok'] == '✓' else 'r'; cx, cy = x + 41, TOP + 12     # in free space: 8 units clear of the lip, 25 from the next tube
        seen.append(f'<circle cx="{cx}" cy="{cy + .8}" r="10.5" fill="{NAVY}" opacity=".14"/><circle cx="{cx}" cy="{cy}" r="10.5" fill="#FFFFFF" stroke="#C5D6E2" stroke-width="1"/>'
                    f'<text class="lb {col}" x="{cx}" y="{cy + 6.5}" text-anchor="middle">{t["ok"]}</text>')
    out.append(f'<g data-p="r{n}">' + ''.join(seen) +
               f'<text class="lb sm t{t["t"]}" x="{x}" y="{Y_SEEN}" text-anchor="middle">{t["seen"]}</text></g>')

# ---------------------------------------------------------------- the front of the rack, in front of the tubes (there from the start; taps pass through it)
fr = []
for x in XS:                        # the near rim of each hole, so the tube sits IN the hole
    rx, cy, ry = TW / 2 + 3.5, (UP_T + UP_F) / 2 + .2, (UP_F - UP_T) / 2 - .9
    fr.append(f'<path d="M{f(x - rx)} {f(cy)}A{rx} {f(ry)} 0 0 0 {f(x + rx)} {f(cy)}V{UP_F}H{f(x - rx)}Z" fill="#EAC595"/>'
              f'<path d="M{f(x - rx)} {f(cy)}A{rx} {f(ry)} 0 0 0 {f(x + rx)} {f(cy)}" fill="none" stroke="{NAVY}" stroke-width="1.1"/>')
fr.append(front(UP_F, UP_B))
fr.append(post(RX0 - 2) + post(RX1 + 2))
# out.append('<g data-p="rack" data-on="" pointer-events="none">' + ''.join(fr) + '</g>')
out.append('</svg>')
svg = ''.join(out)
# checks: every label inside the viewBox with 8 px margin (labels are centred, at most ~92 px wide)
assert XS[0] - 46 >= 0 and XS[-1] + 46 <= W, 'tube columns leave the canvas'
assert Y_SEEN <= H - 8, 'bottom label too low'
assert PY1 + 4 <= Y_REAG - 12, 'the reagent names touch the bench'
assert UP_B + 12 <= LIQ, 'the upper plank hides the liquid surface'
for part in [f'{k}{n}' for k in 'tqr' for n in range(1, 5)]:
    assert svg.count(f'data-p="{part}"') == 1, part
assert 'data-p="bg"' not in svg and 'data-p="rack"' not in svg
assert XS[0] + 41 - 10.5 >= XS[0] + TW / 2 + 4.5 + 7 and XS[0] + 41 + 10.5 + 7 <= XS[1] - TW / 2 - 4.5, 'the tick has its own free space'
assert all(f'data-pick="{t["pick"]}"' in svg for t in tubes)
open(os.path.join(HERE, 'fig_clues.svg'), 'w', encoding='utf-8').write(svg)
print('wrote fig_clues.svg', W, 'x', H)
