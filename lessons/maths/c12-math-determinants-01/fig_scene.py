#!/usr/bin/env python3
"""Figures `shop`, `bills`, `expand` and `minor` for c12-math-determinants-01 (visual rework).

usage: python3 lessons/maths/c12-math-determinants-01/fig_scene.py            # checks, writes fig_<name>.svg
       python3 lessons/maths/c12-math-determinants-01/fig_scene.py --write    # ... and puts them into lesson.json -> figures

Every number comes from the bills in the question; nothing is typed in twice.

shop    the situation as a real shop scene, drawn part by part (opening, section `read`):
          shop        the shop itself: the back wall, the floor and the wooden shelf
          gau vik ank each customer (a person from the scene kit, pipeline/tools/scene.py) holding up his printed bill
                      (name, the three counts coloured by item, the total)
          items       the three things on the shelf with their shelf-edge name cards: ipen (a ball pen), ibag (a school bag),
                      ibox (an open instrument box with ruler, set square and pencil); tappable: data-pick pen / bag / box
          tot         yellow highlight behind the three totals
          tags        string price tags "₹ ?" tied to the three things
          tx ty tz    the tags with their letters (after the ask: which item costs ₹ z)
        Gradients are the figure's own (ids shop-…), each with a flat colour as fallback.
bills   the three bills one under the other (section `part1`): head, r1 r2 r3, h1 (row 1 glows), xl (x y z over the
        columns), brA (bracket + "A" round the counts), brB (bracket + "B" round the totals)
expand  |A| along row 1 (section `part2`): grid (there from the start), sg1 (signs + − +), for j = 1, 2, 3:
        h1j (highlight of the 4 cells left) + x1j (row 1 and column j struck out, the minor written on the right)
minor   cofactors (section `cof`): grid of A (there), sr1 sr2 sr3 (rows of the sign pattern), h/x for the cells of rows 2, 3,
        c21 … c33 the working line of that cofactor under the grids ("A21 = −(12 − 2) = −10"), in its sign's colour
"""
import json, os, re, sys
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'pipeline', 'tools'))     # the scene kit: people in the board's style
import scene as K
BILLS = [('Gautam', (5, 3, 1), 160), ('Vikram', (2, 1, 3), 190), ('Ankur', (1, 2, 4), 250)]
A = [list(b[1]) for b in BILLS]
B = [b[2] for b in BILLS]
ITEMS = [('pen', 'pens', 1), ('bag', 'bags', 2), ('box', 'boxes', 5)]      # name, plural, colour
PEOPLE_C = [6, 7, 8]                                                    # teal, gold, pink
LET = 'xyz'
FS = 19
assert A == [[5, 3, 1], [2, 1, 3], [1, 2, 4]] and B == [160, 190, 250]

def minor(m, i, j):
    r = [x for k, x in enumerate(m) if k != i]
    s = [[x for k, x in enumerate(row) if k != j] for row in r]
    return s
def det2(s): return s[0][0] * s[1][1] - s[0][1] * s[1][0]
assert sum((-1) ** j * A[0][j] * det2(minor(A, 0, j)) for j in range(3)) == -22
COF = [[(-1) ** (i + j) * det2(minor(A, i, j)) for j in range(3)] for i in range(3)]
assert COF == [[-2, -5, 3], [-10, 19, -7], [8, -13, -1]]          # the teachers' model answer
n1 = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
fmt = lambda n: ('−' + str(-n)) if n < 0 else str(n)
def T(x, y, s, cls='lb', anchor='middle', extra=''):
    return f'<text class="{cls}" x="{n1(x)}" y="{n1(y)}" text-anchor="{anchor}"{extra}>{s}</text>'
def svg_open(h, label): return f'<svg viewBox="0 0 400 {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}">'

# ------------------------------------------------------------------ shop
# A real stationery shop (figure polish): a warm back wall, a wooden shelf with grain and shelf-edge name cards, a ball pen
# leaning on the wall, a school bag and an open instrument box drawn with their true shapes, light and shade; string price
# tags; three customers from the scene kit (faces, shirts in their own colours) each holding up his printed bill.
NAVY = K.NAVY
WALL, WALL_D, FLOOR, FLOOR_D = '#FBF3E2', '#F1E4CB', '#E9DCC6', '#D6C5A8'
MINT, MINT_D = '#E9F6F2', '#CFE9E2'                      # the wall behind the shelf: a cool colour, so the blue, orange and purple things stand out
def lin(i, stops, x1=0, y1=0, x2=0, y2=1):
    return (f'<linearGradient id="shop-{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'
            + ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>')
def P(d, fill='none', stroke=NAVY, sw=2, extra=''):
    st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ''
    return f'<path d="{d}" fill="{fill}"{st}{" " + extra if extra else ""}/>'

def shop():
    H = 186; o = [svg_open(H, 'A stationery shop: a pen, a school bag and an instrument box on a wooden shelf, each with a price tag; Gautam, Vikram and Ankur each hold up a bill')]
    o.append('<defs>'
             + lin('wall', [(0, '#FFF9EC'), (1, WALL_D)]) + lin('mint', [(0, MINT), (1, MINT_D)])
             + lin('wood', [(0, '#F0CD9C'), (.55, '#E3B57F'), (1, '#CF9C63')])
             + lin('pen', [(0, '#7DB6E6'), (.45, K.C[1]), (1, '#14507F')])
             + lin('bag', [(0, '#FBBF6B'), (.6, '#E98A1C'), (1, '#C96A06')], 0, 0, .9, 1)
             + lin('box', [(0, '#A98AD8'), (1, '#6B42A3')])
             + lin('lid', [(0, '#D9C8F1'), (1, '#B095DC')], 0, 0, 1, 1)
             + lin('bill', [(0, '#FFFFFF'), (1, '#F7F3EA')])
             + '</defs>')
    CX = [66, 196, 326]
    SH, PB = 52, 73                                          # the shelf: its top surface, the bottom of its front board
    FLY, FY = 166, 181                                       # the floor line, the customers' feet
    # ---- the shop: back wall, floor, the wooden shelf (there first)
    g = [f'<rect x="3" y="2" width="394" height="{H - 4}" rx="10" fill="url(#shop-wall) {WALL}"/>']
    g.append(f'<path d="M3 {SH}V12Q3 2 13 2H387Q397 2 397 12V{SH}Z" fill="url(#shop-mint) {MINT}"/>')
    g.append(''.join(f'<path d="M{x} 3V{SH - 2}" stroke="#fff" stroke-opacity=".8" stroke-width="1.4" fill="none"/>' for x in (131, 261)))     # wall panels
    g.append(f'<path d="M3 {FLY}H397V{H - 12}Q397 {H - 2} 387 {H - 2}H13Q3 {H - 2} 3 {H - 12}Z" fill="{FLOOR}"/>')
    g.append(f'<path d="M3 {FLY}H397" stroke="{FLOOR_D}" stroke-width="1.6" fill="none"/>'
             + ''.join(f'<path d="M{200 + (x - 200) * .86:.1f} {FLY}L{x} {H - 2}" stroke="{FLOOR_D}" stroke-opacity=".7" stroke-width="1.2" fill="none"/>' for x in range(40, 400, 64)))
    g.append(f'<rect x="6" y="{PB}" width="388" height="6" fill="{NAVY}" opacity=".09"/>')                  # the shelf's shadow on the wall
    g.append(P(f'M12 {SH - 3}H388L394 {SH + 2}H6Z', '#F6DDB6', NAVY, 1.8))                               # the top surface, seen from a little above
    g.append(f'<rect x="6" y="{SH + 2}" width="388" height="{PB - SH - 2}" rx="2.5" fill="url(#shop-wood) #E3B57F" stroke="{NAVY}" stroke-width="2.2"/>')
    grain = [(14, 58, 70), (96, 66, 88), (150, 60, 54), (226, 68, 76), (236, 58.5, 40), (318, 64, 60), (340, 69.5, 44)]
    g.append(''.join(f'<path d="M{x} {y}q{w * .25:.1f} -2.2 {w * .5:.1f} 0t{w * .5:.1f} 0" stroke="#B98755" stroke-opacity=".6" stroke-width="1.1" fill="none" stroke-linecap="round"/>' for x, y, w in grain))
    g.append(''.join(f'<ellipse cx="{x}" cy="{y}" rx="3.4" ry="1.5" fill="none" stroke="#B98755" stroke-opacity=".6" stroke-width="1"/>' for x, y in ((120, 60), (300, 68.5))))
    o.append(f'<g data-p="shop">{"".join(g)}</g>')

    # ---- the three things on the shelf
    def pen(c):
        cx, cy = c - 27, 33
        b = [f'<rect x="-21" y="-4.6" width="40" height="9.2" rx="2" fill="url(#shop-pen) {K.C[1]}" stroke="{NAVY}" stroke-width="2"/>',      # barrel
             P('M-16 -2.1H13', stroke='#fff', sw=1.5, extra='stroke-opacity=".75"'),                                                           # shine
             f'<rect x="-32" y="-3.3" width="6" height="6.6" rx="1.6" fill="#14507F" stroke="{NAVY}" stroke-width="1.8"/>',                    # push button
             f'<rect x="-27" y="-5" width="8" height="10" rx="1.6" fill="{K.STEEL}" stroke="{NAVY}" stroke-width="1.8"/>',                     # the ring
             P('M-25 -5.4V-8.6H-5Q-2.6 -8.6 -2.6 -6.4', K.STEEL_L, NAVY, 1.7),                                                                 # the clip
             f'<rect x="18" y="-4.6" width="9" height="9.2" rx="1.4" fill="#14507F" stroke="{NAVY}" stroke-width="1.8"/>',                     # the grip
             P('M20.6 -3.4V3.4M23.4 -3.4V3.4', stroke='#7DB6E6', sw=1),
             P('M27 -4.2L35.4 -1.1V1.1L27 4.2Z', K.STEEL, NAVY, 1.7), P('M35.4 0H38', stroke=NAVY, sw=1.8)]                                    # the cone and the tip
        return (f'<ellipse cx="{c - 36}" cy="{SH}" rx="24" ry="2.6" fill="{NAVY}" opacity=".13"/>'
                f'<g transform="translate({cx} {cy}) rotate(-31)">{"".join(b)}</g>')
    def bag(c):
        x = c - 22; y = SH - .6                              # the middle of its base
        b = [f'<ellipse cx="{x}" cy="{SH}" rx="26" ry="2.8" fill="{NAVY}" opacity=".14"/>',
             P(f'M{x - 19} {y - 30}Q{x - 25.5} {y - 18} {x - 21.5} {y - 5}M{x + 19} {y - 30}Q{x + 25.5} {y - 18} {x + 21.5} {y - 5}', stroke=NAVY, sw=6.4),      # shoulder straps behind
             P(f'M{x - 19} {y - 30}Q{x - 25.5} {y - 18} {x - 21.5} {y - 5}M{x + 19} {y - 30}Q{x + 25.5} {y - 18} {x + 21.5} {y - 5}', stroke='#B45F06', sw=3),
             P(f'M{x - 6.5} {y - 39}Q{x} {y - 50} {x + 6.5} {y - 39}', stroke=NAVY, sw=5.6), P(f'M{x - 6.5} {y - 39}Q{x} {y - 50} {x + 6.5} {y - 39}', stroke='#B45F06', sw=2.4),   # the top handle
             P(f'M{x - 16} {y}Q{x - 21} {y} {x - 21} {y - 6}L{x - 19} {y - 29}Q{x - 17.5} {y - 42} {x} {y - 42}Q{x + 17.5} {y - 42} {x + 19} {y - 29}L{x + 21} {y - 6}Q{x + 21} {y} {x + 16} {y}Z',
               'url(#shop-bag) #E98A1C', NAVY, 2.2),
             P(f'M{x - 15.5} {y - 31}Q{x} {y - 39.5} {x + 15.5} {y - 31}', stroke='#9A5205', sw=1.5, extra='stroke-dasharray="2.2 1.8"'),                   # the main zip
             f'<rect x="{x + 12}" y="{y - 32.5}" width="3.4" height="6" rx="1.4" fill="{K.STEEL_L}" stroke="{NAVY}" stroke-width="1.2"/>',
             P(f'M{x - 13} {y - 3}V{y - 17}Q{x - 13} {y - 22.5} {x - 8} {y - 22.5}H{x + 8}Q{x + 13} {y - 22.5} {x + 13} {y - 17}V{y - 3}Z', '#FCD08F', NAVY, 1.8),   # the front pocket
             P(f'M{x - 10} {y - 16.5}H{x + 10}', stroke='#9A5205', sw=1.4, extra='stroke-dasharray="2.2 1.8"'),
             f'<rect x="{x + 5.4}" y="{y - 18}" width="5.6" height="3" rx="1.4" fill="{K.STEEL_L}" stroke="{NAVY}" stroke-width="1.2"/>',
             P(f'M{x - 15.5} {y - 12}Q{x - 16.5} {y - 30} {x - 9.5} {y - 36.5}', stroke='#fff', sw=2, extra='stroke-opacity=".6"')]                          # the light on its side
        return ''.join(b)
    def box(c):
        x = c - 22; y = SH - .6
        b = [f'<ellipse cx="{x}" cy="{SH}" rx="33" ry="2.8" fill="{NAVY}" opacity=".14"/>',
             P(f'M{x - 25} {y - 20}L{x - 20} {y - 43}Q{x - 19.6} {y - 45} {x - 17.5} {y - 45}H{x + 28.5}Q{x + 30.6} {y - 45} {x + 30.2} {y - 43}L{x + 25} {y - 20}Z',
               'url(#shop-lid) #C2ACE6', NAVY, 2.2),                                                                                                           # the open lid
             P(f'M{x - 14.5} {y - 39.5}H{x + 24.5}L{x + 20.6} {y - 24}H{x - 17.8}Z', '#F3ECFB', '#8E6CC6', 1.3),                                            # the chart inside the lid
             P(f'M{x - 9} {y - 27}A8.5 8.5 0 0 1 {x + 8} {y - 27}Z', 'none', K.C[5], 1.5), P(f'M{x - .5} {y - 27}V{y - 31}', stroke=K.C[5], sw=1.2),         # a protractor on the chart
             P(f'M{x + 12.5} {y - 27}L{x + 16.5} {y - 36.5}L{x + 20} {y - 27}', stroke=K.C[5], sw=1.5),                                                      # a compass on the chart
             # the instruments standing in the tray: a ruler, a set square, a pencil
             f'<g transform="rotate(-14 {x - 16} {y - 14})"><rect x="{x - 20}" y="{y - 37}" width="8.4" height="30" rx="1" fill="#F8D25A" stroke="{NAVY}" stroke-width="1.6"/>'
             + P(''.join(f'M{x - 20} {y - 33 + 4 * i}h{3.6 if i % 2 == 0 else 2.2}' for i in range(6)), stroke=NAVY, sw=1) + '</g>',
             P(f'M{x - 5} {y - 12}V{y - 31}L{x + 9} {y - 12}Z', '#8FD3D1', NAVY, 1.6), P(f'M{x - 2} {y - 14.5}V{y - 22}L{x + 3.4} {y - 14.5}Z', '#F3ECFB', K.C[6], 1),
             f'<g transform="rotate(16 {x + 17} {y - 14})">' + P(f'M{x + 14.6} {y - 10}V{y - 30}L{x + 17} {y - 35.5}L{x + 19.4} {y - 30}V{y - 10}Z', '#F26B6B', NAVY, 1.5)
             + P(f'M{x + 14.6} {y - 30}H{x + 19.4}', stroke=NAVY, sw=1.1) + P(f'M{x + 16.2} {y - 33.6}L{x + 17} {y - 35.5}L{x + 17.8} {y - 33.6}Z', NAVY, NAVY, .8) + '</g>',
             f'<rect x="{x - 29}" y="{y - 20}" width="58" height="20" rx="3.2" fill="url(#shop-box) {K.C[5]}" stroke="{NAVY}" stroke-width="2.2"/>',         # the tray
             P(f'M{x - 25} {y - 16}H{x + 25}', stroke='#fff', sw=1.6, extra='stroke-opacity=".5"'),
             f'<rect x="{x - 11}" y="{y - 13.4}" width="22" height="8.6" rx="2" fill="#F3ECFB" stroke="{NAVY}" stroke-width="1.3"/>',                       # its name plate
             P(f'M{x - 7} {y - 9.1}H{x + 7}', stroke='#8E6CC6', sw=1.6)]
        return ''.join(b)
    icon = {'pen': pen, 'bag': bag, 'box': box}

    # ---- a printed bill: paper with a pinked lower edge, a band in its owner's colour, a soft shadow
    BT, BB = 77, 175                                         # top and bottom of a bill
    NAME_Y, ITEM_Y, STEP, TOT_Y = 95, 111, 16, 167
    def bill(x0, x1, pc):
        teeth = ''; n = 10; w = (x1 - x0) / n
        for i in range(n): teeth += f'L{n1(x1 - w * (i + .5))} {BB + 2.6}L{n1(x1 - w * (i + 1))} {BB}'
        d = f'M{x0} {BT + 4}Q{x0} {BT} {x0 + 4} {BT}H{x1 - 4}Q{x1} {BT} {x1} {BT + 4}V{BB}{teeth}Z'
        return (f'<path d="{d}" fill="{NAVY}" opacity=".16" transform="translate(2.2 2.6)"/>'
                + P(d, 'url(#shop-bill) #fff', NAVY, 1.7)
                + f'<path d="M{x0 + 1.4} {BT + 5.4}Q{x0 + 1.4} {BT + 1.4} {x0 + 5} {BT + 1.4}H{x1 - 5}Q{x1 - 1.4} {BT + 1.4} {x1 - 1.4} {BT + 5.4}V{BT + 5.6}H{x0 + 1.4}Z" fill="{K.col(pc)}" opacity=".85"/>')
    LOOKS = [dict(hair_colour='black', skin='medium', mood='smile', collar=True),
             dict(hair_colour='dark', skin='tan', mood='smile', glasses=True),
             dict(hair_colour='brown', skin='light', mood='smile', collar=True)]
    for k, ((name, counts, tot), pc) in enumerate(zip(BILLS, PEOPLE_C)):
        x0 = 6 + 132 * k; px = x0 + 19; bx0, bx1 = x0 + 44, x0 + 126; bc = (bx0 + bx1) / 2
        g = [f'<g data-p="{["gau", "vik", "ank"][k]}">']
        g.append(bill(bx0, bx1, pc))
        g.append(f'<ellipse cx="{px}" cy="{FY}" rx="17" ry="3" fill="{NAVY}" opacity=".15"/>')
        g.append(str(K.person(px, FY, 97, hair='short', top=pc, pose='pointing', **LOOKS[k])))          # he holds his bill up by its edge
        g.append(T(bc, NAME_Y, name, f'lb t{pc}'))
        for i, (n, (it, pl, ic)) in enumerate(zip(counts, ITEMS)):
            g.append(f'<text class="lb" x="{n1(bc)}" y="{n1(ITEM_Y + STEP * i)}" text-anchor="middle"><tspan class="t{ic}">{n}</tspan> {it if n == 1 else pl}</text>')
        g.append(f'<path class="ln thin" stroke-dasharray="3 2.4" d="M{bx0 + 8} {TOT_Y - 17.5}H{bx1 - 8}"/>')
        g.append('</g>')
        o.append(''.join(g))
    o.append('<g data-p="tot">' + ''.join(f'<rect class="hi" x="{6 + 132 * k + 56}" y="{TOT_Y - 15.5}" width="58" height="20.5" rx="5"/>' for k in range(3)) + '</g>')
    for k, (name, counts, tot) in enumerate(BILLS):
        x0 = 6 + 132 * k; bc = (x0 + 44 + x0 + 126) / 2
        o.append(f'<g data-p="{["gau", "vik", "ank"][k]}">' + T(bc, TOT_Y, f'₹ {tot}', 'lb') + '</g>')
    for c, (it, pl, ic) in zip(CX, ITEMS):
        s = it if it != 'box' else 'instrument box'; w = 8.1 * len(s) + 16
        card = f'<rect x="{n1(c - 20 - w / 2)}" y="{SH + 3.6}" width="{n1(w)}" height="{PB - SH - 5.2}" rx="3.5" fill="#FFFDF6" stroke="{NAVY}" stroke-width="1.3"/>'
        lab = T(c - 20, PB - 5.2, s, f'lb t{ic}')
        o.append(f'<g data-p="items i{it}" data-pick="{it}">{icon[it](c)}{card}{lab}<rect x="{c - 64}" y="2" width="128" height="{PB - 1}" fill="transparent"/></g>')
    # ---- the price tags: a card on a string, tied to its item
    TIE = {'pen': (-14, 30), 'bag': (-18, 9), 'box': (7, 9)}                                                # where the string is tied, from c
    def tag(c, it, s, cls):
        hx, hy = c + 21.5, 20; tx, ty = c + TIE[it][0], TIE[it][1]
        string = P(f'M{hx} {hy}Q{n1((hx + tx) / 2)} {n1(max(hy, ty) + 7)} {tx} {ty}', stroke='#8A6A4A', sw=1.3)
        d = f'M{c + 14} 20L{c + 22} 10.5H{c + 58}Q{c + 60.5} 10.5 {c + 60.5} 13V27Q{c + 60.5} 29.5 {c + 58} 29.5H{c + 22}Z'
        return (string + f'<g transform="rotate(-4 {hx} {hy})"><path d="{d}" fill="{NAVY}" opacity=".16" transform="translate(1.6 2)"/>' + P(d, '#FFFDF6', NAVY, 1.6)
                + f'<circle cx="{hx}" cy="{hy}" r="1.9" fill="{MINT}" stroke="{NAVY}" stroke-width="1.2"/>' + T(c + 41.5, 26, s, cls) + '</g>')
    o.append('<g data-p="tags" pointer-events="none">' + ''.join(tag(c, it, '₹ ?', 'lb') for c, (it, pl, ic) in zip(CX, ITEMS)) + '</g>')
    for c, l, (it, pl, ic) in zip(CX, LET, ITEMS):
        o.append(f'<g data-p="t{l}" pointer-events="none">' + tag(c, it, f'₹ {l}', f'lb t{ic}') + '</g>')
    o.append('</svg>')
    return ''.join(o), H

# ------------------------------------------------------------------ bills
def bills():
    H = 200; o = [svg_open(H, 'The three bills one under the other: the counts of pens, bags and boxes form A, the totals form B')]
    COLX, TOTX, NAMEX = [150, 205, 260], 352, 56
    RY = [92, 126, 160]
    o.append('<g data-p="h1"><rect class="hi" x="124" y="74" width="162" height="26" rx="6"/></g>')
    o.append('<g data-p="head">' + ''.join(T(x, 24, pl, f'lb t{ic}') for x, (it, pl, ic) in zip(COLX, ITEMS)) + T(TOTX, 24, 'paid (₹)', 'lb') + '</g>')
    o.append('<g data-p="xl">' + ''.join(T(x, 50, l, f'lb mth t{ic}') for x, l, (it, pl, ic) in zip(COLX, LET, ITEMS)) + '</g>')
    for k, ((name, counts, tot), pc, y) in enumerate(zip(BILLS, PEOPLE_C, RY)):
        o.append(f'<g data-p="r{k + 1}">' + T(NAMEX, y, name, f'lb t{pc}') + ''.join(T(x, y, n) for x, n in zip(COLX, counts)) + T(TOTX, y, str(tot)) + '</g>')
    def br(x0, x1, y0, y1):
        return f'<path class="ln" d="M{x0 + 7} {y0}H{x0}V{y1}H{x0 + 7}M{x1 - 7} {y0}H{x1}V{y1}H{x1 - 7}"/>'
    o.append('<g data-p="brA">' + br(120, 290, 66, 170) + T(205, 188, 'A', 'lb b') + '</g>')
    o.append('<g data-p="brB">' + br(320, 384, 66, 170) + T(305, 132, '=') + T(352, 188, 'B', 'lb b') + '</g>')
    o.append('</svg>')
    return ''.join(o), H

# ------------------------------------------------------------------ a determinant grid with cross-outs
def grid(gx, gy, cw, ch, cells_on):
    """the values of A between determinant bars; returns svg and centre helpers"""
    cx = lambda j: gx + cw * (j + .5); cy = lambda i: gy + ch * (i + .5)
    bars = f'<path class="ln" d="M{gx - 6} {gy - 2}V{gy + 3 * ch + 2}M{gx + 3 * cw + 6} {gy - 2}V{gy + 3 * ch + 2}"/>'
    vals = ''.join(T(cx(j), cy(i) + 6.5, A[i][j]) for i in range(3) for j in range(3))
    return f'<g data-p="grid" data-on>{bars}{vals}{cells_on}</g>', cx, cy

def cross(gx, gy, cw, ch, i, j):
    cx = lambda j: gx + cw * (j + .5); cy = lambda i: gy + ch * (i + .5)
    hi = ''.join(f'<rect class="hi" x="{gx + cw * c + 4}" y="{gy + ch * r + 4}" width="{cw - 8}" height="{ch - 8}" rx="5"/>'
                 for r in range(3) for c in range(3) if r != i and c != j)
    ln = (f'<path class="ln s4" d="M{gx - 2} {n1(cy(i))}H{gx + 3 * cw + 2}"/>' f'<path class="ln s4" d="M{n1(cx(j))} {gy - 2}V{gy + 3 * ch + 2}"/>')
    return hi, ln

def expand():
    H = 168; GX, GY, CW, CH = 44, 44, 46, 36
    o = [svg_open(H, 'The determinant of A expanded along row 1: signs plus, minus, plus; each element with its row and column struck out')]
    his, lns = [], []
    for j in range(3):
        hi, ln = cross(GX, GY, CW, CH, 0, j)
        m = minor(A, 0, j)
        rx, ry = 236, 58                                     # the minor, written on the right
        right = (f'<path class="ln" d="M{rx} {ry}V{ry + 64}M{rx + 76} {ry}V{ry + 64}"/>'
                 + ''.join(T(rx + 20 + 36 * c, ry + 24 + 30 * r, m[r][c]) for r in range(2) for c in range(2))
                 + T(rx + 86, ry + 39, f'= {m[0][0] * m[1][1]} − {m[0][1] * m[1][0]}', 'lb t4', 'start'))
        his.append(f'<g data-p="h1{j + 1}">{hi}</g>'); lns.append(f'<g data-p="x1{j + 1}">{ln}{right}</g>')
    g, cx, cy = grid(GX, GY, CW, CH, '')
    o += his + [g]
    o.append('<g data-p="sg1">' + ''.join(T(cx(j), GY - 12, s, f'lb {c}') for j, (s, c) in enumerate([('+', 't3'), ('−', 't4'), ('+', 't3')])) + '</g>')
    o += lns
    o.append('</svg>')
    return ''.join(o), H

SIGN = lambda i, j: '+' if (i + j) % 2 == 0 else '−'
def minorfig():
    H = 204; SX, GX, GY, CW, CH = 40, 236, 44, 44, 36
    o = [svg_open(H, 'Left: the sign pattern of the cofactors, row by row. Right: A with one row and one column struck out')]
    sx = lambda j: SX + CW * (j + .5)
    his, lns = [], []
    for i in (1, 2):
        for j in range(3):
            hi, ln = cross(GX, GY, CW, CH, i, j)
            his.append(f'<g data-p="h{i + 1}{j + 1}">{hi}</g>'); lns.append(f'<g data-p="x{i + 1}{j + 1}">{ln}</g>')
    g, cx, cy = grid(GX, GY, CW, CH, '')
    o.append(T(SX + 1.5 * CW, 26, 'Signs', 'lb b') + T(GX + 1.5 * CW, 26, 'A', 'lb b'))
    o.append(f'<path class="ln thin" style="stroke-opacity:.25" d="M{SX} {GY}H{SX + 3 * CW}V{GY + 3 * CH}H{SX}Z'
             + ''.join(f'M{SX + CW * k} {GY}V{GY + 3 * CH}M{SX} {GY + CH * k}H{SX + 3 * CW}' for k in (1, 2)) + '"/>')
    for i in range(3):
        o.append(f'<g data-p="sr{i + 1}">' + ''.join(T(sx(j), GY + CH * (i + .5) + 7, SIGN(i, j), 'lb ' + ('t3' if SIGN(i, j) == '+' else 't4')) for j in range(3)) + '</g>')
    o += his + [g] + lns
    # the working of each cofactor of rows 2 and 3, under the two grids, in the colour of its sign (one shown at a time)
    for i in (1, 2):
        for j in range(3):
            m = minor(A, i, j); a, b = m[0][0] * m[1][1], m[0][1] * m[1][0]; v = (-1) ** (i + j) * (a - b)
            assert v == COF[i][j], (i, j, v)
            sg = SIGN(i, j); col = 't3' if sg == '+' else 't4'
            o.append(f'<g data-p="c{i + 1}{j + 1}">' + T(200, 186, f'A<tspan class="sm" dy="5">{i + 1}{j + 1}</tspan><tspan dy="-5"> = {sg}({a} − {b}) = {fmt(v)}</tspan>', f'lb {col}') + '</g>')
    o.append('</svg>')
    return ''.join(o), H

FIGS = {'shop': shop, 'bills': bills, 'expand': expand, 'minor': minorfig}

def check(name, svg, H):
    bad = []; ok = lambda c, m: None if c else bad.append(m)
    root = ET.fromstring(svg.replace(' data-on>', ' data-on="">'))
    ns = '{http://www.w3.org/2000/svg}'
    ok(150 <= H <= 240, 'height out of 150..240')
    ok(not re.search(r'<script|foreignObject|\son\w+=|href|url\((?!#shop-)|[ऀ-ॿ]', svg), 'forbidden content')
    for t in root.iter(ns + 'text'):
        s = ''.join(t.itertext()); x, y = float(t.get('x')), float(t.get('y'))
        ok('-' not in s, f'hyphen as minus in {s!r}')
        w = 0.5 * FS * len(s); a = t.get('text-anchor')
        x0 = x - w / 2 if a == 'middle' else x
        ok(8 <= x0 and x0 + w <= 392 and y - 14 >= 8 - 4 and y + 5 <= H - 8 + 1, f'{name}: text {s!r} at {x},{y} near the edge')
    return bad

def check_numbers(figs):
    """the bills on the shop and bills figures say exactly the question's numbers"""
    bad = []
    for k, (name, counts, tot) in enumerate(BILLS):
        for f in ('shop', 'bills'):
            if name not in figs[f] or (f'₹ {tot}' if f == 'shop' else f'>{tot}<') not in figs[f]: bad.append(f'{f}: {name} or {tot} missing')
    for j in range(3):
        m = minor(A, 0, j)
        if f'= {m[0][0] * m[1][1]} − {m[0][1] * m[1][0]}' not in figs['expand']: bad.append(f'minor {j} wrong')
    assert [m for m in [det2(minor(A, 0, j)) for j in range(3)]] == [-2, 5, 3]
    return bad

if __name__ == '__main__':
    out, bad = {}, []
    for n, f in FIGS.items():
        s, H = f(); out[n] = s; bad += check(n, s, H)
        open(os.path.join(HERE, f'fig_{n}.svg'), 'w', encoding='utf-8').write(s + '\n')
    bad += check_numbers(out)
    if bad:
        print('PROBLEMS:'); [print('  -', b) for b in bad]; sys.exit(1)
    print('wrote', ', '.join(f'fig_{n}.svg' for n in out))
    if '--write' in sys.argv:
        lp = os.path.join(HERE, 'lesson.json'); L = json.load(open(lp, encoding='utf-8'))
        L.setdefault('figures', {}).update(out)
        json.dump(L, open(lp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('put into lesson.json -> figures', ', '.join(out))
