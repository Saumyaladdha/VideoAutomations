#!/usr/bin/env python3
"""The project of 'CARO Tech Solutions' as two rows, Time and Cost, drawn part by part. No people, no stamps on top of anything:
every part that appears later has its own empty space from the start (redrawn 21 December 2026 after the user's review).

Row "Time":  Planned: 6 months · six month cells · "Done in 6 months: on time" · the verdict EFFECTIVE ✓ in its own space at the end
Row "Cost":  Budget · the budget bar ₹ 12,00,000 (gold) · the extra part + ₹ 2,00,000 (solid crimson, amount centred under it) · "part outsourced" · NOT EFFICIENT ✗ at the end
The bar is to scale: 14 px per lakh (12 lakh = 168 px, 2 lakh = 28 px). The two amounts are never added on the figure: they are clues, not a sum.

Parts (data-p), in the order Sir names them:
  cal    the Time row: its label, "Planned: 6 months" and the six month cells (there from the start)
  flag   "Done in 6 months: on time" under the cells
  stE    the verdict EFFECTIVE ✓ (its own box at the end of the Time row)
  bud    the Cost row: its label, "Budget" and the budget bar
  out    "part outsourced" under the bar
  extra  the extra part of the bar and "+ ₹ 2,00,000"
  stN    the verdict NOT EFFICIENT ✗ (its own box at the end of the Cost row)

usage: python3 fig_project.py           write fig_project.svg
       python3 fig_project.py --write   also put it into lesson.json as figures.project
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 400, 150
TOP_PAD = 18                              # empty space above "Planned: 6 months": the "Earlier boards" tab sits there at 360x640
X0 = 64                                   # where both rows start, after the row labels
BUDGET_LAKH, EXTRA_LAKH, PX_PER_LAKH = 12, 2, 14
BAR_W, EXTRA_W = BUDGET_LAKH * PX_PER_LAKH, EXTRA_LAKH * PX_PER_LAKH
assert (BAR_W, EXTRA_W) == (168, 28)
CELL_W, CELL_GAP, ROW_H = 30, 4, 26
TIME_Y, COST_Y = 24, 94                   # top of the cells, top of the bar
VX0, VX1 = 284, 392                       # the verdict column: reserved, empty until a verdict appears
cells = [X0 + i * (CELL_W + CELL_GAP) for i in range(6)]
ROW_END = cells[-1] + CELL_W              # 264
assert ROW_END == 264 and X0 + BAR_W + EXTRA_W <= ROW_END and ROW_END + 12 <= VX0


def svg():
    p = [f'<svg viewBox="0 {-TOP_PAD} {W} {H + TOP_PAD}" xmlns="http://www.w3.org/2000/svg" role="img" '
         f'aria-label="The project in two rows: time, planned six months and done in six months; cost, a budget of 12 lakh rupees and 2 lakh rupees extra">']
    # ---- Time row (green): there from the start
    c = ['<g data-p="cal" data-on>',
         f'<text class="lb" x="10" y="{TIME_Y + 19}">Time</text>',
         f'<text class="lb sm t3" x="{X0}" y="{TIME_Y - 7}">Planned: 6 months</text>']
    for i, x in enumerate(cells):
        c.append(f'<rect class="ln s3 f3" x="{x}" y="{TIME_Y}" width="{CELL_W}" height="{ROW_H}" rx="5"/>')
        c.append(f'<text class="lb sm t3" x="{x + CELL_W / 2}" y="{TIME_Y + 18}" text-anchor="middle">{i + 1}</text>')
    c.append('</g>')
    p.append(''.join(c))
    p.append(f'<g data-p="flag"><text class="lb sm t3" x="{ROW_END}" y="{TIME_Y + ROW_H + 18}" text-anchor="end">Done in 6 months: on time</text></g>')
    p.append(f'<g data-p="stE"><rect class="ln good" style="fill:none" x="{VX0}" y="{TIME_Y - 2}" width="{VX1 - VX0}" height="{ROW_H + 4}" rx="6"/>'
             f'<text class="lb sm g" x="{(VX0 + VX1) / 2}" y="{TIME_Y + 18}" text-anchor="middle">EFFECTIVE ✓</text></g>')
    # ---- Cost row (gold, then crimson): empty until Sir reaches it
    p.append(f'<g data-p="bud"><text class="lb" x="10" y="{COST_Y + 19}">Cost</text>'
             f'<text class="lb sm t7" x="{X0}" y="{COST_Y - 7}">Budget</text>'
             f'<rect class="ln s7 f7" x="{X0}" y="{COST_Y}" width="{BAR_W}" height="{ROW_H}" rx="5"/>'
             f'<text class="lb sm t7" x="{X0 + BAR_W / 2}" y="{COST_Y + 18}" text-anchor="middle">₹ 12,00,000</text></g>')
    p.append(f'<g data-p="out"><text class="lb sm t5" x="{X0}" y="{COST_Y + ROW_H + 18}">part outsourced</text></g>')
    # the extra part is filled solid in the crimson of its border (an over-run of the bar, not an empty box); its amount is centred under it
    p.append(f'<g data-p="extra"><rect class="ln s4 t4" x="{X0 + BAR_W}" y="{COST_Y}" width="{EXTRA_W}" height="{ROW_H}" rx="5"/>'
             f'<text class="lb sm t4" x="{X0 + BAR_W + EXTRA_W / 2}" y="{COST_Y + ROW_H + 18}" text-anchor="middle">+ ₹ 2,00,000</text></g>')
    p.append(f'<g data-p="stN"><rect class="ln bad" style="fill:none" x="{VX0}" y="{COST_Y - 2}" width="{VX1 - VX0}" height="{ROW_H + 4}" rx="6"/>'
             f'<text class="lb sm r" x="{(VX0 + VX1) / 2}" y="{COST_Y + 18}" text-anchor="middle">NOT EFFICIENT ✗</text></g>')
    p.append('</svg>')
    return ''.join(p)


if __name__ == '__main__':
    s = svg()
    open(os.path.join(HERE, 'fig_project.svg'), 'w', encoding='utf8').write(s)
    if '--write' in sys.argv:
        fn = os.path.join(HERE, 'lesson.json'); L = json.load(open(fn, encoding='utf8'))
        L.setdefault('figures', {})['project'] = s
        open(fn, 'w', encoding='utf8').write(json.dumps(L, ensure_ascii=False, indent=1))
        print('figures.project written into lesson.json')
    print(f'fig_project.svg: {len(s)} chars, {W} x {H}, bar {BAR_W} + {EXTRA_W} px')
