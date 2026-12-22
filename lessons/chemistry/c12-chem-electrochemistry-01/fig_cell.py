#!/usr/bin/env python3
"""Figures for c12-chem-electrochemistry-01: the Zn–Cu cell of the passage, and the zinc pot of part (c).

usage: python3 fig_cell.py        checks the figures and writes fig_cell.svg, fig_cell_a.svg, fig_cell_b.svg, fig_pot.svg
                                  (make_lesson.py reads them)

One drawing of the cell, used three times with different parts (a figure keeps its state from section to section, and a student
may play one part alone, so every part of the question has its own copy):

  cell     the opening. Parts, in the order Sir names them:
             zn       left beaker, ZnSO4 solution (colourless), the zinc rod, "Zn", "ZnSO4"
             cu       right beaker, CuSO4 solution (blue), the copper rod, "Cu", "CuSO4"
             wire     the wire joining the rods, through a voltmeter
             bridge   the salt bridge and its name
             e0       the two electrode potentials of the question, under their half-cells
           --- hidden until the first ask is answered ---
             flow     electrons running in the wire from zinc to copper, two arrowheads, "e−"
             anode    "anode (−)" above the zinc rod
             cathode  "cathode (+)" above the copper rod
  cell_a   part (a). There from the start: the working cell (zn, cu, wire, bridge, flow, anode, cathode).
           --- hidden until the ask is answered (they are the reason of the answer) ---
             plus     "+" marks in the ZnSO4 solution and "Zn2+ builds up" under the beaker
             minus    "−" marks in the CuSO4 solution and "Cu2+ used up" under the beaker
             ions     the two arrows under the bridge: anions towards the anode side, cations towards the cathode side
           Tap spots (data-pick): znsol, cusol (the two beakers), stay (the top of the bridge).
  cell_b   part (b). There from the start: zn, cu, bridge, the wire.
             src      the external source in the wire, its − end towards zinc and its + end towards copper (it opposes the cell)
           --- hidden until the ask is answered ---
             rev      electrons run copper → zinc
             znback   "Zn deposits" under the zinc half-cell
             cuout    "Cu dissolves" under the copper half-cell
  pot      part (c): a zinc pot holding blue copper sulphate solution.
             pot      the pot and the solution (there from the start)
             names    "zinc pot" with its leader, "CuSO4 solution" in the solution
             same     "Zn(s)" under the pot's name and "Cu2+(aq)" in the solution: the same pair as the cell
             e0       the two E° values of the question under the pot, shown for the ask; hidden again when attack comes (same row)
           --- hidden until the ask is answered and Sir reaches the conclusion ---
             attack   Zn2+ leaving both walls (two arrows), the copper layer on the wall, "Zn dissolves", "Cu deposits"

Every label has its own free space, also the ones that appear later: the top row (above the wire) holds "anode (−)", the two
"e−" and "cathode (+)"; the row under the beakers holds one caption for each half-cell; the space under the bridge holds its name
(or, in part (a), the two ion arrows). Nothing is drawn over anything else.

Colours (the same in every figure): zinc and its ions blue (1), copper and its ions orange (2), electrons crimson (4), the salt
bridge and its ions purple (5), the external source green (3). Charges that build up and the names of the solutions are navy.
Metals and solutions keep their real look: zinc grey, copper brown, CuSO4 blue, ZnSO4 colourless. Facts kept: anode on the left (NCERT's convention), electrons leave zinc and enter copper, the salt bridge dips
into both solutions, the opposing source has like poles facing the cell's (NCERT Fig. 2.2). Standard library only.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
W = 400
NAVY = '#1B2A4E'
ZN_FILL, ZN_EDGE = '#C3CCD6', '#5F6F82'
CU_FILL, CU_EDGE = '#DE9255', '#9A5524'
SOL_ZN, SOL_CU = '#EEF4F8', '#9CCDF2'
BR_FILL = '#E9DFF6'
SUB, SUP, SMALL = 4.5, -6.5, 12.5

# ---- the cell: every coordinate from these
H = 172                        # short and wide: on a small phone the pinned figure is limited by its height
TOP_Y = 15                     # baseline of the row above the wire: anode (−), cathode (+)
WIRE_Y = 34
VM_R = 12.5
BR_Y = 67                      # centre line of the top of the salt bridge
BR_W = 14
BK_TOP, BK_BOT = 82, 144       # beaker
SOL_TOP = 96
ROD_TOP, ROD_BOT, ROD_W = 47, 134, 18
LEG_BOT = 132
BKL, BKR = (40, 160), (240, 360)
ZN_X, CU_X = 71, 329           # centre of each rod
LEG_L, LEG_R = 143, 257        # centre of each leg of the bridge
TAG_Y = 164


def f1(v): return ('%.1f' % v).rstrip('0').rstrip('.')


def chem(parts):
    """[(text, level)] with level -1 subscript, +1 superscript, 0 on the line -> tspans."""
    out, cur = '', 0.0
    for txt, lvl in parts:
        want = SUB if lvl < 0 else SUP if lvl > 0 else 0.0
        dy = want - cur; cur = want
        if lvl == 0: out += f'<tspan dy="{f1(dy)}">{txt}</tspan>' if dy else txt
        else: out += f'<tspan dy="{f1(dy)}" style="font-size:{SMALL}px">{txt}</tspan>'
    return out


def text(x, y, body, cls='lb sm', anchor='middle', size=None):
    st = f' style="font-size:{size}px"' if size else ''
    return f'<text class="{cls}" x="{f1(x)}" y="{f1(y)}" text-anchor="{anchor}"{st}>{body}</text>'


def part(name, body, on=False): return f'<g data-p="{name}"{" data-on" if on else ""}>{body}</g>'


ZNSO4 = [('ZnSO', 0), ('4', -1)]
CUSO4 = [('CuSO', 0), ('4', -1)]
E_ZN = [('E°(Zn', 0), ('2+', 1), ('/Zn) = −0.76 V', 0)]
E_CU = [('E°(Cu', 0), ('2+', 1), ('/Cu) = +0.34 V', 0)]
EMINUS = [('e', 0), ('−', 1)]
ZN2 = [('Zn', 0), ('2+', 1)]
CU2 = [('Cu', 0), ('2+', 1)]


def beaker(x0, x1, sol):
    r = 8
    return (f'<path d="M{x0 + 1.3} {SOL_TOP}H{x1 - 1.3}V{BK_BOT - r}Q{x1 - 1.3} {BK_BOT - 1.3} {x1 - r} {BK_BOT - 1.3}H{x0 + r}Q{x0 + 1.3} {BK_BOT - 1.3} {x0 + 1.3} {BK_BOT - r}Z" fill="{sol}"/>'
            f'<path class="ln thin" style="stroke:#7FB4DD;stroke-opacity:.8" d="M{x0 + 2} {SOL_TOP}H{x1 - 2}"/>'
            f'<path class="ln" d="M{x0 - 4} {BK_TOP}H{x0}V{BK_BOT - r}Q{x0} {BK_BOT} {x0 + r} {BK_BOT}H{x1 - r}Q{x1} {BK_BOT} {x1} {BK_BOT - r}V{BK_TOP}H{x1 + 4}"/>')


def rod(cx, fill, edge):
    x = cx - ROD_W / 2
    return (f'<rect x="{f1(x)}" y="{ROD_TOP}" width="{ROD_W}" height="{ROD_BOT - ROD_TOP}" rx="2.5" fill="{fill}" stroke="{edge}" stroke-width="2.2"/>'
            f'<path d="M{f1(x + 5)} {ROD_TOP + 5}V{ROD_BOT - 5}" stroke="#fff" stroke-opacity=".55" stroke-width="2.4" stroke-linecap="round" fill="none"/>')


def half_zn(names=True):
    b = beaker(*BKL, SOL_ZN) + rod(ZN_X, ZN_FILL, ZN_EDGE) + text(ZN_X - ROD_W / 2 - 7, ROD_TOP + 20, 'Zn', 'lb t1', 'end')
    if names: b += text(108, BK_BOT - 13, chem(ZNSO4), 'lb sm')
    return b


def half_cu(names=True):
    b = beaker(*BKR, SOL_CU) + rod(CU_X, CU_FILL, CU_EDGE) + text(CU_X + ROD_W / 2 + 7, ROD_TOP + 20, 'Cu', 'lb t2', 'start')
    if names: b += text(292, BK_BOT - 13, chem(CUSO4), 'lb sm')
    return b


WIRE_D = f'M{ZN_X} {ROD_TOP}V{WIRE_Y}H{CU_X}V{ROD_TOP}'
WIRE_REV = f'M{CU_X} {ROD_TOP}V{WIRE_Y}H{ZN_X}V{ROD_TOP}'


def wire(): return f'<path class="ln" d="{WIRE_D}"/>'


def voltmeter():
    return (f'<circle cx="200" cy="{WIRE_Y}" r="{VM_R}" fill="#fff" stroke="{NAVY}" stroke-width="2.4"/>' + text(200, WIRE_Y + 5.5, 'V', 'lb sm', size=16))


SRC_X0, SRC_X1 = 128, 272


def source():
    """The external source: a named box in the wire, − end towards zinc, + end towards copper: it pushes electrons back towards zinc."""
    y0, y1 = WIRE_Y - 14, WIRE_Y + 14
    return (f'<rect x="{SRC_X0}" y="{y0}" width="{SRC_X1 - SRC_X0}" height="{y1 - y0}" rx="7" fill="#fff"/>'
            f'<rect class="s3 f3" x="{SRC_X0}" y="{y0}" width="{SRC_X1 - SRC_X0}" height="{y1 - y0}" rx="7" stroke-width="2.4"/>'
            + text(SRC_X0 + 11, WIRE_Y + 5.5, '−', 'lb sm t3', size=17) + text(SRC_X1 - 11, WIRE_Y + 5.5, '+', 'lb sm t3', size=17)
            + text(200, WIRE_Y + 5, chem([('source : E', 0), ('ext', -1)]), 'lb sm t3', size=15))


def arrowhead(x, right=True):
    y, a = WIRE_Y, 6.5
    pts = f'{x - a},{y - a} {x + a + 2},{y} {x - a},{y + a}' if right else f'{x + a},{y - a} {x - a - 2},{y} {x + a},{y + a}'
    return f'<polygon points="{pts}" style="fill:var(--c4)"/>'


def flow(right=True, xs=(122, 278), lab=(156, 244)):
    d = WIRE_D if right else WIRE_REV
    b = f'<path class="flow4" d="{d}"/>' + ''.join(arrowhead(x, right) for x in xs)
    return b + text(lab[0], WIRE_Y - 9, chem(EMINUS), 'lb sm t4', size=16) + text(lab[1], WIRE_Y - 9, chem(EMINUS), 'lb sm t4', size=16)


def bridge(label=True):
    d = f'M{LEG_L} {LEG_BOT}V{BR_Y + 10}Q{LEG_L} {BR_Y} {LEG_L + 10} {BR_Y}H{LEG_R - 10}Q{LEG_R} {BR_Y} {LEG_R} {BR_Y + 10}V{LEG_BOT}'
    b = (f'<path d="{d}" fill="none" stroke-width="{BR_W}" style="stroke:var(--c5)" stroke-linejoin="round"/>'
         f'<path d="{d}" fill="none" stroke-width="{BR_W - 4.6}" stroke="{BR_FILL}" stroke-linejoin="round"/>')
    if label: b += text(200, BR_Y + 35, 'salt', 'lb sm t5') + text(200, BR_Y + 51, 'bridge', 'lb sm t5')
    return b


def svg(h, label, body):
    return f'<svg viewBox="0 0 {W} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}">{body}</svg>'


def fig_cell():
    b = part('zn', half_zn()) + part('cu', half_cu())
    b += part('wire', wire())
    b += part('flow', flow(True))
    b += part('wire', voltmeter())
    b += part('bridge', bridge())
    b += part('e0', text(100, TAG_Y, chem(E_ZN), 'lb sm t1') + text(300, TAG_Y, chem(E_CU), 'lb sm t2'))
    b += part('anode', text(ZN_X, TOP_Y, 'anode (−)', 'lb sm t1'))
    b += part('cathode', text(CU_X, TOP_Y, 'cathode (+)', 'lb sm t2'))
    return svg(H, 'A zinc rod in zinc sulphate solution and a copper rod in copper sulphate solution, joined by a wire through a voltmeter and by a salt bridge', b)


def sign(x, y, s):
    return (f'<circle cx="{x}" cy="{y}" r="6.5" fill="#fff" stroke="{NAVY}" stroke-width="1.6"/>'
            f'<text class="lb sm" x="{x}" y="{f1(y + 4.8)}" text-anchor="middle" style="font-size:14px">{s}</text>')


def fig_cell_a():
    b = part('zn', half_zn(), True) + part('cu', half_cu(), True)
    b += part('wire', wire(), True) + part('flow', flow(True), True) + part('wire', voltmeter(), True)
    b += part('bridge', bridge(False), True)
    b += part('anode', text(ZN_X, TOP_Y, 'anode (−)', 'lb sm t1'), True)
    b += part('cathode', text(CU_X, TOP_Y, 'cathode (+)', 'lb sm t2'), True)
    b += part('plus', ''.join(sign(x, y, '+') for x, y in ((51, SOL_TOP + 13), (51, SOL_TOP + 33), (95, SOL_TOP + 11), (120, SOL_TOP + 11)))
              + text(100, TAG_Y, chem(ZN2 + [(' builds up', 0)]), 'lb sm t1'))
    b += part('minus', ''.join(sign(x, y, '−') for x, y in ((349, SOL_TOP + 13), (349, SOL_TOP + 33), (305, SOL_TOP + 11), (280, SOL_TOP + 11)))
              + text(300, TAG_Y, chem(CU2 + [(' used up', 0)]), 'lb sm t2'))
    ax0, ax1, y1, y2 = 166, 234, BR_Y + 33, BR_Y + 57
    ions = (f'<path class="ln s5" d="M{ax1 - 2} {y1}H{ax0 + 4}"/><polygon points="{ax0 + 9},{y1 - 5.5} {ax0},{y1} {ax0 + 9},{y1 + 5.5}" style="fill:var(--c5)"/>'
            + text(200, y1 - 7, 'anions', 'lb sm t5')
            + f'<path class="ln s5" d="M{ax0 + 2} {y2}H{ax1 - 4}"/><polygon points="{ax1 - 9},{y2 - 5.5} {ax1},{y2} {ax1 - 9},{y2 + 5.5}" style="fill:var(--c5)"/>'
            + text(200, y2 + 17, 'cations', 'lb sm t5'))
    b += part('ions', ions)
    # the two tap spots of part (a): each beaker with its solution (120 x 62 units: over 48 px on a 360 px phone)
    b += ''.join(f'<g data-pick="{n}"><rect x="{x0}" y="{BK_TOP}" width="{x1 - x0}" height="{BK_BOT - BK_TOP}" fill="transparent"/></g>' for n, (x0, x1) in (('znsol', BKL), ('cusol', BKR)))
    # a third spot, the top of the bridge itself ("the anions stay in the bridge"): the lucky tap is one in three
    b += f'<g data-pick="stay"><rect x="166" y="{BR_Y - 10}" width="68" height="20" fill="transparent"/></g>'
    return svg(H, 'The working cell: positive charge builds up round the zinc rod and negative charge round the copper rod; ions of the salt bridge move to balance it', b)


def fig_cell_b():
    b = part('zn', half_zn(), True) + part('cu', half_cu(), True)
    b += part('wire', wire(), True)
    b += part('rev', flow(False, xs=(108, 292), lab=(84, 316)))
    b += part('src', source())
    b += part('bridge', bridge(), True)
    b += part('znback', text(100, TAG_Y, 'Zn deposits', 'lb sm t1'))
    b += part('cuout', text(300, TAG_Y, 'Cu dissolves', 'lb sm t2'))
    return svg(H, 'The same cell with an external source in the wire that opposes it', b)


# ---- the zinc pot of part (c)
PH = 158
PX0, PX1, PY0, PY1 = 104, 296, 22, 126          # outside of the pot
WALL = 10
LIQ = 42


def fig_pot():
    xi0, xi1, yb = PX0 + WALL, PX1 - WALL, PY1 - WALL
    pot = (f'<path d="M{xi0} {LIQ}H{xi1}V{yb - 6}Q{xi1} {yb} {xi1 - 6} {yb}H{xi0 + 6}Q{xi0} {yb} {xi0} {yb - 6}Z" fill="{SOL_CU}"/>'
           f'<path d="M{PX0 - 6} {PY0}H{PX0 + WALL}V{yb - 6}Q{xi0} {yb} {xi0 + 6} {yb}H{xi1 - 6}Q{xi1} {yb} {xi1} {yb - 6}V{PY0}H{PX1 + 6}V{PY0 + 7}H{PX1}V{PY1 - 10}Q{PX1} {PY1} {PX1 - 10} {PY1}H{PX0 + 10}Q{PX0} {PY1} {PX0} {PY1 - 10}V{PY0 + 7}H{PX0 - 6}Z" '
           f'fill="{ZN_FILL}" stroke="{ZN_EDGE}" stroke-width="2.2" stroke-linejoin="round"/>'
           f'<path class="ln thin" style="stroke:#7FB4DD" d="M{xi0 + 1} {LIQ}H{xi1 - 1}"/>'
           f'<path class="ln thin" style="stroke:#8a96a3;stroke-opacity:.6" d="M{PX0 - 26} {PY1 + 4}H{PX1 + 26}"/>')
    names = (text(46, 40, 'zinc pot', 'lb sm t1') + f'<path class="ln thin s1" d="M78 36H{PX0 - 9}"/>'
             + text(200, LIQ + 17, chem(CUSO4 + [(' solution', 0)]), 'lb sm'))
    same = text(46, 57, 'Zn(s)', 'lb sm t1') + text(200, LIQ + 40, chem(CU2 + [('(aq)', 0)]), 'lb t2', size=18)
    cu_layer = (f'<path d="M{xi0 + 1.8} {LIQ + 5}V{yb - 8}Q{xi0 + 1.8} {yb - 1.8} {xi0 + 8} {yb - 1.8}H{xi1 - 8}Q{xi1 - 1.8} {yb - 1.8} {xi1 - 1.8} {yb - 8}V{LIQ + 5}" fill="none" stroke="{CU_FILL}" stroke-width="4" stroke-linecap="round"/>')

    def out(x0, y, right=True):
        x1 = x0 + (24 if right else -24); a = 5
        head = f'{x1 - a if right else x1 + a},{y - a} {x1 + 3 if right else x1 - 3},{y} {x1 - a if right else x1 + a},{y + a}'
        return f'<path class="ln thin s1" style="stroke-width:2.2" d="M{x0} {y}H{x1}"/><polygon points="{head}" style="fill:var(--c1)"/>'
    ya = LIQ + 58
    attack = (cu_layer + out(xi0 + 6, ya, True) + text(xi0 + 40, ya + 5, chem(ZN2), 'lb sm t1', 'start')
              + out(xi1 - 6, ya, False) + text(xi1 - 40, ya + 5, chem(ZN2), 'lb sm t1', 'end')
              + text(104, PY1 + 22, 'Zn dissolves', 'lb sm t1') + text(296, PY1 + 22, 'Cu deposits', 'lb sm t2'))
    # the data of the question, on the figure while the student works out E°cell; it leaves as 'attack' comes (the same row)
    e0 = text(104, PY1 + 22, chem(E_ZN), 'lb sm t1') + text(296, PY1 + 22, chem(E_CU), 'lb sm t2')
    b = part('pot', pot, True) + part('names', names) + part('same', same) + part('e0', e0) + part('attack', attack)
    return svg(PH, 'A zinc pot holding blue copper sulphate solution', b)


FIGS = {'cell': fig_cell, 'cell_a': fig_cell_a, 'cell_b': fig_cell_b, 'pot': fig_pot}


def check(name, s):
    assert 'viewBox="0 0 400 ' in s and not re.search(r'<script|\son\w+=|foreignObject|href', s), name
    assert not re.search(r'[\u0900-\u097F]', s), name
    for m in re.finditer(r'font-size:([\d.]+)px', s): assert float(m.group(1)) >= 12.5, (name, m.group(0))
    if name == 'cell':
        # nothing gives the first ask away: the flow and the names anode, cathode are separate parts, not there from the start
        assert 'data-on' not in s
        for p in ('flow', 'anode', 'cathode'): assert f'data-p="{p}"' in s
        assert 'data-pick' not in s
    if name == 'cell_a':
        assert s.count('data-pick=') == 3 and 'data-p="plus" data-on' not in s and 'data-p="minus" data-on' not in s
    for word in ('−0.76 V', '+0.34 V'):
        if name == 'cell': assert word in s, (name, word)


def main():
    for name, fn in FIGS.items():
        s = fn(); check(name, s)
        open(os.path.join(HERE, f'fig_{name}.svg'), 'w', encoding='utf8').write(s)
        print(f'fig_{name}.svg', len(s), 'bytes · parts:', ' '.join(dict.fromkeys(x for m in re.findall(r'data-p="([^"]+)"', s) for x in m.split())))


if __name__ == '__main__': main()
