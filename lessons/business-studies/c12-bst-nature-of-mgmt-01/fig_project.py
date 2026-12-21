#!/usr/bin/env python3
"""The manager's project board for CARO Tech, drawn part by part.

Parts (data-p), in the order Sir names them:
  team   the software team: two developers at their laptops (blue)
  cal    the deadline: six month cells (green)
  bud    the budget bar, ₹ 12,00,000 (gold), drawn to scale: 7 px per lakh
  out    the outside firm a part of the work went to (purple), with the hand-over arrow
  flag   "Delivered on time" badge on month 6
  extra  the overflow: + ₹ 2,00,000 above the budget bar (crimson), 14 px = 2 lakh on the same scale
  stE    stamp EFFECTIVE over the calendar      stN   stamp NOT EFFICIENT over the bar
Pick targets (data-pick): time (calendar and the delivered-on-time tick), bud (budget bar), out (outside firm).
The tap areas do not overlap: calendar y 4 to 60, outside firm y 66 to 174.

usage: python3 fig_project.py           write fig_project.svg
       python3 fig_project.py --write   also put it into lesson.json as figures.project
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 400, 174
BUDGET_LAKH, EXTRA_LAKH, PX_PER_LAKH = 12, 2, 7
BAR_X, BAR_W, BAR_BOTTOM = 300, 90, 150
bar_top = BAR_BOTTOM - BUDGET_LAKH * PX_PER_LAKH          # 86
extra_top = bar_top - EXTRA_LAKH * PX_PER_LAKH            # 66
assert (bar_top, extra_top) == (66, 52)
assert 1200000 + 200000 == 1400000                         # what was spent (a check only: never written on the board)

CELL_X0, CELL_W, CELL_Y, CELL_H = 22, 42, 26, 28
cells = [(CELL_X0 + i * CELL_W, CELL_Y) for i in range(6)]
assert cells[-1][0] + CELL_W <= 280                        # clear of the budget column


def person(cx, head_y, col=1, laptop=True):
    """A simple seated person: head, shoulders; a laptop on the desk in front."""
    s = [f'<circle class="ln s{col} f{col}" cx="{cx}" cy="{head_y}" r="11"/>',
         f'<path class="ln s{col} f{col}" d="M{cx-20} {head_y+48}C{cx-20} {head_y+22} {cx-12} {head_y+15} {cx} {head_y+15}'
         f'C{cx+12} {head_y+15} {cx+20} {head_y+22} {cx+20} {head_y+48}Z"/>']
    if laptop:
        s.append(f'<path class="ln" style="fill:#fff" d="M{cx-22} {head_y+30}H{cx+22}L{cx+19} {head_y+52}H{cx-19}Z"/>')
        s.append(f'<path class="ln" d="M{cx-28} {head_y+54}H{cx+28}"/>')
        s.append(f'<circle class="f{col}" cx="{cx}" cy="{head_y+41}" r="4"/>')
    return ''.join(s)


def svg():
    p = []
    p.append(f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
             f'aria-label="The project board: the software team, a six-month calendar, an outside firm and the budget bar">')
    # team (blue)
    p.append('<g data-p="team" data-on class="dep">' + person(58, 84) + person(128, 84)
             + '<path class="ln" d="M20 138H168"/>'
             + '<text class="lb t1" x="94" y="162" text-anchor="middle">Software team</text></g>')
    # calendar (green): six months
    c = ['<g data-p="cal" data-pick="time">',
         f'<text class="lb sm t3" x="{CELL_X0}" y="22">Deadline: 6 months</text>']
    for i, (x, y) in enumerate(cells):
        c.append(f'<rect class="ln s3 f3" x="{x}" y="{y}" width="{CELL_W - 4}" height="{CELL_H}" rx="5"/>')
        c.append(f'<text class="lb sm t3" x="{x + (CELL_W - 4) / 2}" y="{y + 20}" text-anchor="middle">{i + 1}</text>')
    # tap area ends at y 60, above the outside firm's tap area (y 66): no point lies in two pick rects
    c.append(f'<rect x="{CELL_X0 - 6}" y="4" width="{6 * CELL_W + 8}" height="56" fill="transparent"/></g>')
    p.append(''.join(c))
    # budget bar (gold), to scale
    p.append(f'<g data-p="bud" data-pick="bud">'
             f'<rect class="ln s7 f7" x="{BAR_X}" y="{bar_top}" width="{BAR_W}" height="{BAR_BOTTOM - bar_top}" rx="4"/>'
             f'<text class="lb sm t7" x="{BAR_X + BAR_W / 2}" y="{bar_top + 64}" text-anchor="middle">₹ 12,00,000</text>'
             f'<text class="lb t7" x="{BAR_X + BAR_W / 2}" y="{BAR_BOTTOM + 19}" text-anchor="middle">Budget</text>'
             f'<rect x="{BAR_X - 4}" y="{bar_top - 4}" width="{BAR_W + 8}" height="{BAR_BOTTOM - bar_top + 30}" fill="transparent"/></g>')
    # outside firm (purple) with the hand-over arrow
    p.append('<g data-p="out" data-pick="out">'
             '<path class="flow5" d="M172 108H196"/><path class="ln s5" style="fill:var(--c5, #7b4fc9)" d="M204 108l-9 -5v10z"/>'
             '<rect class="ln s5 f5" x="206" y="72" width="78" height="72" rx="8"/>'
             + person(245, 84, col=5, laptop=False) +
             '<text class="lb t5" x="245" y="164" text-anchor="middle">Outside firm</text>'
             '<rect x="194" y="66" width="96" height="108" fill="transparent"/></g>')
    # delivered on time (green tick on month 6)
    x6 = cells[-1][0] + (CELL_W - 4) / 2
    p.append(f'<g data-p="flag" data-pick="time"><circle class="ln s3" style="fill:#fff" cx="{x6}" cy="{CELL_Y + CELL_H / 2}" r="12"/>'
             f'<path class="ln s3 bold dr" pathLength="1" d="M{x6 - 6} {CELL_Y + 15}l4 5l8 -10"/>'
             f'<text class="lb sm t3" x="{x6 + 16}" y="{CELL_Y + CELL_H + 16}" text-anchor="end">Delivered on time</text></g>')
    # the overflow above the bar (crimson)
    p.append(f'<g data-p="extra"><rect class="ln s4 f4" x="{BAR_X}" y="{extra_top}" width="{BAR_W}" height="{bar_top - extra_top}" rx="3"/>'
             f'<path class="ln dash" d="M{BAR_X - 8} {bar_top}H{BAR_X + BAR_W + 6}"/>'
             f'<text class="lb sm t4" x="{BAR_X + BAR_W / 2}" y="{extra_top - 8}" text-anchor="middle">+ ₹ 2,00,000</text></g>')
    # stamps
    p.append('<g data-p="stE" transform="rotate(-6 98 44)"><rect class="ln good" style="fill:#fff;fill-opacity:.9" x="40" y="29" width="116" height="30" rx="5"/>'
             '<text class="lb g" x="98" y="51" text-anchor="middle">EFFECTIVE ✓</text></g>')
    p.append('<g data-p="stN" transform="rotate(-8 337 88)"><rect class="ln bad" style="fill:#fff;fill-opacity:.9" x="281" y="73" width="112" height="30" rx="5"/>'
             '<text class="lb sm r" x="337" y="94" text-anchor="middle">NOT EFFICIENT ✗</text></g>')
    p.append('</svg>')
    return ''.join(p)


def check_taps():
    import re
    rects = {'time': (16, 4, 276, 60), 'bud': (BAR_X - 4, bar_top - 4, BAR_X + BAR_W + 4, BAR_BOTTOM + 26), 'out': (194, 66, 290, 174)}
    ks = list(rects)
    for i, a in enumerate(ks):
        for b in ks[i + 1:]:
            A, B = rects[a], rects[b]
            assert not (A[0] < B[2] and B[0] < A[2] and A[1] < B[3] and B[1] < A[3]), f'tap areas {a} and {b} overlap'


if __name__ == '__main__':
    check_taps()
    s = svg()
    open(os.path.join(HERE, 'fig_project.svg'), 'w').write(s)
    if '--write' in sys.argv:
        fn = os.path.join(HERE, 'lesson.json'); L = json.load(open(fn))
        L.setdefault('figures', {})['project'] = s
        json.dump(L, open(fn, 'w'), ensure_ascii=False, indent=1); open(fn, 'a').write('\n')
        print('figures.project written into lesson.json')
    print(f'fig_project.svg: {len(s)} chars, bar top {bar_top}, overflow top {extra_top}')
