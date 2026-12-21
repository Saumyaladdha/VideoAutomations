#!/usr/bin/env python3
"""Figure `shelf` for c12-chem-d-block-01: the four options as four glass reagent bottles on the lab's wooden shelf (the anchor for the
sort ask: acid, base or indicator).

usage: python3 fig_shelf.py            checks the figure, writes fig_shelf.svg (make_lesson.py reads it)

The same lab wall as the story figure (pale tiles), a wooden shelf on two steel brackets, and on it four real reagent bottles: glass body
with shoulders and a neck, a coloured stopper, the liquid inside with its surface, a shine on the glass, a paper label with the letter.

Parts:
  shelf          the wall and the wooden shelf, there from the start
  b1 … b4        bottle A NaHCO3 · B methyl orange · C NaOH · D HCl, shown one by one as Sir names A, B, C, D
  okD            after the sort: a green ring round bottle D and a blue H+ beside it (H+ is blue in the whole lesson)
  noB            in the copy scene, with the trap line: a red cross over bottle B and "no H+"
Colour: glass outlines navy; each stopper, letter and name in its own colour (A purple 5, B teal 6, C green 3, D pink 8), none of them
blue, gold or orange (those name the drops, chromate and dichromate in the story figure), so no colour hints the answer. All four bottles
have the same shape. Liquids keep their real look: A, C, D colourless (the same clear tint for all three), B methyl orange (orange-red).
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'pipeline', 'tools'))
import scene as K

W, H = 400, 172
MARGIN = 8
PID = 'c12chemdblock01-shelf'
NAVY = K.NAVY
PX0, PY0, PX1, PY1 = 3, 3, 397, 169
CXS = [52.0, 150.0, 250.0, 348.0]
LET = ['A', 'B', 'C', 'D']; COL = [5, 6, 3, 8]
WOOD_L, WOOD_D = '#F6E2BF', '#B98755'
# a bottle, from its base up: body, shoulders, neck, stopper
BASE_Y = 110.0                 # the bottles stand here, on the top face of the shelf
BW, NW, CW = 46.0, 16.0, 22.0  # widths: body, neck, stopper
BODY_T, NECK_T, CAP_B, CAP_T = 70.0, 56.0, 52.0, 42.0      # where the straight body ends, the neck starts, the stopper sits, the top
LIQ_T = 76.0
PLANK0, PLANK1, PLANK2 = 106.0, 112.0, 120.0               # shelf: back edge and front edge of its top face, bottom of its front face
NAME_Y = 138.0
SUB, SMALL = 5.0, 15
f1 = lambda x: f'{x:.1f}'.rstrip('0').rstrip('.')
NAMES = [[('NaHCO', 0), ('3', -1)], [('methyl', 0)], [('NaOH', 0)], [('HCl', 0)]]
NAME2 = {1: 'orange'}

def name(i):
    out, cur = '', 0.0
    for t, l in NAMES[i]:
        want = SUB if l < 0 else 0.0; dy = want - cur; cur = want
        out += (f'<tspan dy="{f1(dy)}" style="font-size:{SMALL}px">{t}</tspan>' if l else (f'<tspan dy="{f1(dy)}">{t}</tspan>' if dy else t))
    return out

def glass(cx):
    """The outline of a bottle's glass: base, straight body, round shoulders, neck."""
    b, nk = BW / 2, NW / 2
    return (f'M{f1(cx - b)} {f1(BASE_Y - 4)}Q{f1(cx - b)} {f1(BASE_Y)} {f1(cx - b + 4)} {f1(BASE_Y)}H{f1(cx + b - 4)}Q{f1(cx + b)} {f1(BASE_Y)} {f1(cx + b)} {f1(BASE_Y - 4)}'
            f'V{f1(BODY_T)}C{f1(cx + b)} {f1(BODY_T - 9)} {f1(cx + nk)} {f1(NECK_T + 6)} {f1(cx + nk)} {f1(NECK_T)}V{f1(CAP_B)}H{f1(cx - nk)}V{f1(NECK_T)}'
            f'C{f1(cx - nk)} {f1(NECK_T + 6)} {f1(cx - b)} {f1(BODY_T - 9)} {f1(cx - b)} {f1(BODY_T)}Z')

def bottle(i):
    cx, c = CXS[i], COL[i]
    b = BW / 2
    liquid = 'mo' if i == 1 else 'clear'
    top_light = '#FFB27A' if i == 1 else '#F2FAFF'
    g = [f'<g data-p="b{i + 1}">',
         f'<ellipse cx="{f1(cx)}" cy="{f1(BASE_Y + .6)}" rx="{f1(b + 3)}" ry="2.4" fill="{NAVY}" opacity=".16"/>',
         '<g class="dep">',
         f'<path d="{glass(cx)}" fill="#F8FCFF"/>',
         f'<g clip-path="url(#{PID}-g{i + 1})"><rect x="{f1(cx - b)}" y="{f1(LIQ_T)}" width="{f1(BW)}" height="{f1(BASE_Y - LIQ_T)}" fill="url(#{PID}-{liquid})"/>'
         f'<ellipse cx="{f1(cx)}" cy="{f1(LIQ_T + .3)}" rx="{f1(b - 1)}" ry="2.6" fill="{top_light}"/></g>',
         f'<path d="{glass(cx)}" fill="none" stroke="{NAVY}" stroke-width="2.3" stroke-linejoin="round"/>',
         # the lip of the neck and the stopper
         f'<rect x="{f1(cx - NW / 2 - 2)}" y="{f1(CAP_B - 1)}" width="{f1(NW + 4)}" height="4" rx="2" fill="#F8FCFF" stroke="{NAVY}" stroke-width="1.6"/>',
         f'<path class="ln s{c}" style="stroke-width:2.2;fill:{K.col(c)}" d="M{f1(cx - CW / 2)} {f1(CAP_B - 1)}V{f1(CAP_T + 4)}Q{f1(cx - CW / 2)} {f1(CAP_T)} {f1(cx - CW / 2 + 4)} {f1(CAP_T)}'
         f'H{f1(cx + CW / 2 - 4)}Q{f1(cx + CW / 2)} {f1(CAP_T)} {f1(cx + CW / 2)} {f1(CAP_T + 4)}V{f1(CAP_B - 1)}Z"/>',
         f'<path d="M{f1(cx - CW / 2 + 4.5)} {f1(CAP_T + 3.4)}H{f1(cx - 1)}" stroke="#fff" stroke-width="1.8" stroke-linecap="round" opacity=".75"/>',
         # the shine on the glass
         f'<path d="M{f1(cx - b + 5)} {f1(BODY_T + 3)}V{f1(BASE_Y - 8)}" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".85"/>'
         f'<path d="M{f1(cx + b - 4.5)} {f1(BODY_T + 6)}V{f1(BASE_Y - 10)}" stroke="{NAVY}" stroke-width="1.2" stroke-linecap="round" opacity=".13"/>',
         # the paper label with the letter
         f'<rect x="{f1(cx - 14)}" y="{f1(LIQ_T + 5)}" width="28" height="24" rx="3" fill="#fff" stroke="{NAVY}" stroke-width="1.3"/>',
         f'<path class="s{c}" d="M{f1(cx - 10)} {f1(LIQ_T + 9)}H{f1(cx + 10)}" fill="none" stroke-width="2" stroke-linecap="round"/>',
         '</g>',
         f'<text class="lb t{c}" x="{f1(cx)}" y="{f1(LIQ_T + 26)}" text-anchor="middle">{LET[i]}</text>',
         f'<text class="lb t{c}" x="{f1(cx)}" y="{f1(NAME_Y)}" text-anchor="middle">{name(i)}</text>']
    if i in NAME2: g.append(f'<text class="lb t{c}" x="{f1(cx)}" y="{f1(NAME_Y + 20)}" text-anchor="middle">{NAME2[i]}</text>')
    g.append('</g>')
    return ''.join(g)

def room():
    o = [f'<rect x="{PX0}" y="{PY0}" width="{PX1 - PX0}" height="{PY1 - PY0}" rx="12" fill="url(#{PID}-wall)"/>']
    tiles = ''.join(f'M{x} {PY0}V{PY1}' for x in range(29, PX1, 26)) + ''.join(f'M{PX0} {y}H{PX1}' for y in range(29, PY1, 26))
    o.append(f'<path d="{tiles}" fill="none" stroke="#fff" stroke-width="1.2" opacity=".7"/>')
    for bx in (101.0, 299.0):                                                 # two steel brackets under the shelf, between the names
        o.append(f'<path d="M{f1(bx - 6)} {f1(PLANK2 - 1)}H{f1(bx + 8)}L{f1(bx - 3)} {f1(PLANK2 + 17)}Q{f1(bx - 6)} {f1(PLANK2 + 20)} {f1(bx - 6)} {f1(PLANK2 + 15)}Z" '
                 f'fill="#C8D0DC" stroke="{NAVY}" stroke-width="1.5" stroke-linejoin="round"/>'
                 f'<path d="M{f1(bx - 2.6)} {f1(PLANK2 + 3)}H{f1(bx + 1.6)}L{f1(bx - 2.6)} {f1(PLANK2 + 10)}Z" fill="#EEF6FB"/>')
    st = f'stroke="{NAVY}" stroke-width="1.6" stroke-linejoin="round"'
    o.append(f'<rect x="12" y="{f1(PLANK2)}" width="376" height="6" fill="url(#{PID}-shade)"/>')                       # the shelf's shadow on the wall
    o.append(f'<path d="M14 {PLANK0}H386L392 {PLANK1}H8Z" fill="{WOOD_L}" {st}/>')
    o.append(f'<rect x="8" y="{PLANK1}" width="384" height="{f1(PLANK2 - PLANK1)}" rx="1.5" fill="url(#{PID}-wood)" {st}/>')
    o.append(f'<path d="M26 {f1(PLANK1 + 3)}h52M120 {f1(PLANK1 + 5)}h34M196 {f1(PLANK1 + 3.4)}h60M292 {f1(PLANK1 + 5)}h30M342 {f1(PLANK1 + 3)}h34" fill="none" stroke="{WOOD_D}" '
             f'stroke-width="1.1" stroke-linecap="round" opacity=".7"/>')
    return f'<g data-p="shelf" data-on>{"".join(o)}</g>'

def build():
    vgrad = lambda i, stops: (f'<linearGradient id="{PID}-{i}" x1="0" x2="0" y1="0" y2="1">' + ''.join(f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a}"' if a is not None else '') + '/>'
                              for o, c, a in stops) + '</linearGradient>')
    hgrad = lambda i, a, b, c: (f'<linearGradient id="{PID}-{i}" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="{a}"/><stop offset=".4" stop-color="{b}"/>'
                                f'<stop offset="1" stop-color="{c}"/></linearGradient>')
    defs = ('<defs>' + ''.join(f'<clipPath id="{PID}-g{i + 1}"><path d="{glass(cx)}"/></clipPath>' for i, cx in enumerate(CXS))
            + vgrad('wall', [(0, '#EEF6FB', None), (1, '#DDECF5', None)]) + vgrad('wood', [(0, '#EBC996', None), (1, '#D3A56F', None)])
            + vgrad('shade', [(0, NAVY, .16), (1, NAVY, 0)])
            + hgrad('clear', '#B3D7EE', '#D6ECF9', '#ABD1EA') + hgrad('mo', '#DB4F08', '#F57A2C', '#D34A06') + '</defs>')
    s = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Four glass reagent bottles on a wooden lab shelf: A sodium hydrogen carbonate, B methyl orange, C sodium hydroxide, D hydrochloric acid">',
         defs, room()]
    s += [bottle(i) for i in range(4)]
    cx = CXS[3]
    s.append(f'<g data-p="okD"><rect class="ln good" x="{f1(cx - 31)}" y="{f1(CAP_T - 6)}" width="62" height="{f1(PLANK2 - CAP_T + 8)}" rx="11" fill="none" style="stroke-width:3"/>'
             f'<text class="lb t1" x="{f1(cx - 40)}" y="{f1(CAP_T + 14)}" text-anchor="end">H<tspan dy="-7" style="font-size:{SMALL}px">+</tspan></text></g>')
    bx = CXS[1]
    s.append(f'<g data-p="noB"><path class="ray" d="M{f1(bx - 19)} {f1(BODY_T - 6)}L{f1(bx + 19)} {f1(BASE_Y - 4)}M{f1(bx + 19)} {f1(BODY_T - 6)}L{f1(bx - 19)} {f1(BASE_Y - 4)}" fill="none"/>'
             f'<text class="lb r" x="{f1(bx)}" y="{f1(CAP_T - 8)}" text-anchor="middle">no H<tspan dy="-7" style="font-size:{SMALL}px">+</tspan></text></g>')
    s.append('</svg>')
    return ''.join(s)

def check(svg):
    bad = []; ok = lambda c, m: None if c else bad.append(m)
    ok(f'viewBox="0 0 {W} {H}"' in svg and 150 <= H <= 240, 'canvas')
    ok(not re.search(r'<script|\son\w+\s*=|javascript:|<foreignObject|href\s*=', svg, re.I), 'no scripts or links')
    ok('data-pick' not in svg, 'no tap areas: the sort ask is in the card')
    names = {x for m in re.findall(r'data-p="([^"]+)"', svg) for x in m.split()}
    ok(names == {'shelf', 'b1', 'b2', 'b3', 'b4', 'okD', 'noB'}, f'parts {sorted(names)}')
    ok(svg.count('data-on') == 1, 'only the shelf is there from the start')
    both = [bottle(i) for i in range(4)]
    ok(not re.search(r'\b[stf][127]\b', ''.join(both)), 'no blue, orange or gold on the bottles')
    strip = lambda t, i: re.sub(r'-?\d+(\.\d+)?', '#', t.replace(K.col(COL[i]), 'CAP'))
    ok(len({re.sub(r'[stf]#', 'c', strip(re.sub(r'<text.*', '', t), i)) for i, t in enumerate(both) if i != 1}) == 1, 'bottles A, C and D are drawn alike')
    ok(CAP_T - 8 - 15 >= MARGIN and NAME_Y + 20 + 5 <= H - MARGIN, 'top and bottom margins')
    ok(NAME_Y - 15 >= PLANK2 + 3, 'names below the shelf')
    ok(all(b - a >= 96 for a, b in zip(CXS, CXS[1:])), 'bottles and names do not touch')
    ok(CXS[0] - 0.5 * 19 * len('NaHCO3') / 2 >= MARGIN, 'NaHCO3 inside the edge')
    ok(CXS[3] - 40 - 0.5 * 19 * 2 > CXS[2] + BW / 2, 'the H+ beside D stays clear of bottle C')
    ok(PLANK0 < BASE_Y < PLANK1 and LIQ_T > BODY_T and CAP_T < CAP_B < NECK_T < BODY_T, 'bottles stand on the shelf; liquid below the shoulders')
    sizes = [float(x) for x in re.findall(r'font-size:([\d.]+)px', svg)]
    ok(all(x >= 15 for x in sizes), 'smallest text 15 px')
    if bad: raise SystemExit('FIGURE CHECK FAILED:\n  ' + '\n  '.join(bad))
    print('checks passed')

if __name__ == '__main__':
    svg = build(); check(svg)
    open(os.path.join(HERE, 'fig_shelf.svg'), 'w').write(svg + '\n'); print('wrote fig_shelf.svg', len(svg), 'characters')
