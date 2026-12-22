#!/usr/bin/env python3
"""Where a firm's profit goes, as a plain flow diagram (rules version 2: no office scene, no people, no icons; every
shape is an account or a flow the question is about, and nothing covers anything else).

    Income -> P&L A/c --Net profit--> P&L Appropriation A/c -> Partners
                 |                          (Partners' salary)
              Charges
        (Rent · Loan interest)

Charges leave the P&L Account before the net profit is struck; appropriations are made out of the net profit.

Parts, in the order Sir names them (the lesson's board items use these names):
  inc       the Income box · inflow: its arrow into the P&L Account
  pl        the Profit and Loss Account
  np        the net profit arrow to the Appropriation Account, with its label
  app       the P&L Appropriation Account · share: its arrow down to the partners · partners: the label "Partners"
  chg       charges leave the P&L Account whatever happens · chgitems: "Rent · Loan interest" (only after the sort ask)
  appitems  "Partners' salary" written in the Appropriation Account, in the line kept empty for it (only in the last
            scene, after the paper's MCQ: before it, the Assertion could be read off the figure)

Colours (kept for the whole lesson): 7 gold income · 1 blue P&L A/c · 2 orange charges · 3 green net profit and the
Appropriation A/c · 5 purple the partners and what they take.

usage: python3 fig_flow.py            check the drawing and write fig_flow.svg
       python3 fig_flow.py --state NAME out.svg   one moment of the lesson (see STATES), for a look with render_svg.js
       python3 fig_flow.py --write    also put it into lesson.json as figures.flow
Standard library only."""
import os, re, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 400, 140
CH = {'lb': 8.0, 'sm': 6.4}        # about how wide one letter of a label is, in figure units (for the checks)


def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')
def text(x, y, s, cls, anchor='middle'):
    return f'<text class="{cls}" x="{f(x)}" y="{f(y)}" text-anchor="{anchor}">{s}</text>'
def box(x0, y0, x1, y1, n):
    return f'<rect class="ln s{n} f{n}" x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" rx="8"/>'
def right(x0, x1, y, n):
    """an arrow to the right, its tip at x1"""
    return f'<path class="ln s{n}" d="M{x0} {y}H{x1}"/><path class="ln s{n}" d="M{x1 - 6} {y - 6}l6 6l-6 6"/>'
def down(x, y0, y1, n):
    """an arrow downward, its tip at y1"""
    return f'<path class="ln s{n}" d="M{x} {y0}V{y1}"/><path class="ln s{n}" d="M{x - 6} {y1 - 6}l6 6l6-6"/>'


# ---------------------------------------------------------------- geometry
ROW = 46                           # the height of the main flow
INC = (8, 24, 72, 68)              # x0 y0 x1 y1
PL = (102, 24, 184, 68)
AP = (268, 8, 392, 84)            # taller: two lines for its name and one line kept empty for the item
MX = (PL[2] + AP[0]) / 2           # the middle of the net profit arrow


def build(only=None):
    """only: the parts to draw (one moment of the lesson, for a look); None draws them all."""
    o = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Where the firm\'s profit goes: '
         'income into the P and L Account, charges paid out, net profit into the P and L Appropriation Account, then to the partners">']
    part = lambda name, *inner: o.append(f'<g data-p="{name}">' + ''.join(inner) + '</g>')
    part('inc', box(*INC, 7), text((INC[0] + INC[2]) / 2, ROW + 6, 'Income', 'lb sm t7'))
    part('inflow', right(INC[2] + 5, PL[0] - 5, ROW, 7))
    part('pl', box(*PL, 1), text((PL[0] + PL[2]) / 2, ROW + 6, 'P&amp;L A/c', 'lb sm t1'))
    part('np', right(PL[2] + 6, AP[0] - 6, ROW, 3), text(MX, ROW + 24, 'Net profit', 'lb sm t3'))
    ac = (AP[0] + AP[2]) / 2
    part('app', box(*AP, 3), text(ac, AP[1] + 20, 'P&amp;L', 'lb sm t3'), text(ac, AP[1] + 38, 'Appropriation A/c', 'lb sm t3'))
    part('appitems', f'<path class="ln thin s3" d="M{AP[0] + 10} {AP[1] + 47}H{AP[2] - 10}"/>', text(ac, AP[1] + 65, "Partners' salary", 'lb sm t5'))
    part('share', down(ac, AP[3] + 5, AP[3] + 26, 5))
    part('partners', text(ac, AP[3] + 46, 'Partners', 'lb sm t5'))
    # charges leave the P&L Account whatever happens
    pc = (PL[0] + PL[2]) / 2
    part('chg', down(pc, PL[3] + 5, PL[3] + 26, 2), text(pc, PL[3] + 46, 'Charges', 'lb sm t2'))
    part('chgitems', text(pc, PL[3] + 66, 'Rent · Loan interest', 'lb sm t2'))
    o.append('</svg>')
    if only is not None: o = [x for x in o if not x.startswith('<g data-p="') or re.match(r'<g data-p="([^"]+)"', x).group(1) in only]
    return ''.join(o)


svg = build()
ALL = ['inc', 'inflow', 'pl', 'np', 'app', 'appitems', 'share', 'partners', 'chg', 'chgitems']
STATES = {'ask': ['inc', 'inflow', 'pl', 'np', 'app', 'share', 'partners', 'chg'],         # the two definitions and the sort ask
          'mcq': ['inc', 'inflow', 'pl', 'np', 'app', 'share', 'partners', 'chg', 'chgitems'],  # after the sort, at the paper's MCQ
          'full': ALL}                                                                     # the last scene


def check():
    bad = []
    def ok(c, m):
        if not c: bad.append(m)
    ok(re.findall(r'data-p="([^"]+)"', svg) == ALL, 'parts changed')
    ok('data-on' not in svg, 'nothing is there from the start: the lesson shows each part')
    # every label inside the figure, and no two labels closer than 8 units (about 6 px at 360 wide)
    boxes = []
    for cls, x, y, anchor, s in re.findall(r'<text class="([^"]+)" x="([\d.]+)" y="([\d.]+)" text-anchor="(\w+)">([^<]*)</text>', svg):
        x, y = float(x), float(y); w = len(s.replace('&amp;', '&')) * CH['sm' if ' sm' in cls else 'lb']
        xa, xb = (x - w / 2, x + w / 2) if anchor == 'middle' else (x, x + w)
        ok(xa >= 4 and xb <= W - 4 and y - 12 >= 2 and y + 4 <= H - 2, f'label "{s}" is too close to the edge ({xa:.0f} to {xb:.0f}, y {y})')
        boxes.append((xa, y - 12, xb, y + 4, s))
    for i, a in enumerate(boxes):
        for b in boxes[i + 1:]:
            if a[0] - 8 < b[2] and b[0] - 8 < a[2] and a[1] - 2 < b[3] and b[1] - 2 < a[3]: ok(False, f'labels too close: "{a[4]}" and "{b[4]}"')
    ok(len(boxes) == 9, 'a label was added or lost')
    ok(not re.search(r'<script|\son\w+\s*=|javascript:|<foreignObject|href|<image', svg, re.I), 'forbidden content in the SVG')
    ok(not re.search(r'[ऀ-ॿ]', svg), 'Devanagari in the figure')
    if bad:
        print('CHECKS FAILED:'); [print('  ', b) for b in bad]; return False
    print('all checks passed'); return True


if __name__ == '__main__':
    if '--state' in sys.argv:
        i = sys.argv.index('--state'); open(sys.argv[i + 2], 'w').write(build(set(STATES[sys.argv[i + 1]])) + '\n'); sys.exit(0)
    good = check()
    with open(os.path.join(HERE, 'fig_flow.svg'), 'w') as fh: fh.write(svg + '\n')
    print('wrote', os.path.join(HERE, 'fig_flow.svg'), f'({len(svg)} characters)')
    if '--write' in sys.argv:
        lp = os.path.join(HERE, 'lesson.json'); L = json.load(open(lp)); L.setdefault('figures', {})['flow'] = svg
        json.dump(L, open(lp, 'w'), ensure_ascii=False, indent=1); print('figures.flow written into', lp)
    sys.exit(0 if good else 1)
