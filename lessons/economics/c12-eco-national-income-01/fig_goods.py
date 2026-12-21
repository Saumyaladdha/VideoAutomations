#!/usr/bin/env python3
"""The situation of the Assertion-Reason question, drawn part by part:
a household with its car and fridge, a firm with its van and fridge, and milk and bread.
Under each, a life bar (many years against a few days). Later labels: durable / non-durable,
consumer durable (household) and capital good (firm): R's point, the same durability, different end users.

usage: python3 fig_goods.py           check and write fig_goods.svg
       python3 fig_goods.py --write   also put it into lesson.json as figures.goods
Standard library only."""
import os, re, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 400, 236
COL = [(8, 130), (139, 261), (270, 392)]          # three columns: household, firm, milk and bread
CX = [(a + b) / 2 for a, b in COL]
CH = {19: 9.4, 15: 7.4}                            # rough width of one handwriting character at 19 and 15 px
bad = []
def ok(c, m):
    if not c: bad.append(m)

def text(x, y, s, cls='lb', size=19):
    w = len(s) * CH[size]
    ok(x - w / 2 >= 8 and x + w / 2 <= W - 8, f'label "{s}" leaves the figure ({x - w / 2:.0f} .. {x + w / 2:.0f})')
    ok(8 + size * 0.8 <= y <= H - 4, f'label "{s}" at y = {y} is outside the figure')
    return f'<text class="{cls}" x="{x:.0f}" y="{y}" text-anchor="middle">{s}</text>'

def car(x0, base, c):                              # a small family car, x0 .. x0 + 58, wheels on base
    body = f'M{x0} {base} v-10 l10 -2 l9 -10 h22 l9 10 l8 2 v10 z'
    win = f'M{x0 + 21} {base - 13} l6 -6 h14 l6 6 z'
    return (f'<path class="ln s{c} f{c}" d="{body}"/><path class="ln thin s{c}" d="{win}"/>'
            f'<circle class="ln s{c}" cx="{x0 + 12}" cy="{base + 1}" r="5" fill="#fff"/><circle class="ln s{c}" cx="{x0 + 46}" cy="{base + 1}" r="5" fill="#fff"/>')

def van(x0, base, c):                              # a delivery van, x0 .. x0 + 66
    body = f'M{x0} {base} V{base - 24} h42 v8 h12 l10 9 v7 z'
    return (f'<path class="ln s{c} f{c}" d="{body}"/><path class="ln thin s{c}" d="M{x0 + 44} {base - 14} h9 l7 6 h-16 z"/>'
            f'<circle class="ln s{c}" cx="{x0 + 12}" cy="{base + 1}" r="5" fill="#fff"/><circle class="ln s{c}" cx="{x0 + 52}" cy="{base + 1}" r="5" fill="#fff"/>')

def fridge(x0, y0, w, h, c):
    return (f'<rect class="ln s{c} f{c}" x="{x0}" y="{y0}" width="{w}" height="{h}" rx="3"/>'
            f'<path class="ln thin s{c}" d="M{x0} {y0 + 16}H{x0 + w}M{x0 + w - 5} {y0 + 5}v7M{x0 + w - 5} {y0 + 21}v10"/>')

B = 112                                            # the floor line of the drawings
parts = []
# household (blue)
parts.append(f'<g data-p="house">{text(CX[0], 26, "Household", "lb t1")}'
             f'<path class="ln s1 f1" d="M14 62 L69 34 L124 62 Z"/><path class="ln s1" d="M20 62 V{B + 4} H118 V62"/></g>')
parts.append(f'<g data-p="hcar">{car(25, B - 2, 1)}</g>')
parts.append(f'<g data-p="hfridge">{fridge(92, 66, 20, B - 66, 1)}</g>')
# firm (orange)
saw = 'M145 66 ' + ' '.join(f'L{145 + 18 * k + 18} 50 L{145 + 18 * k + 18} 66' for k in range(4)) + ' L255 66 Z'
parts.append(f'<g data-p="firm">{text(CX[1], 26, "Firm", "lb t2")}'
             f'<path class="ln s2 f2" d="{saw}"/><rect class="ln s2 f2" x="236" y="34" width="12" height="32"/>'
             f'<path class="ln s2" d="M145 66 V{B + 4} H255 V66"/></g>')
parts.append(f'<g data-p="fvan">{van(150, B - 2, 2)}</g>')
parts.append(f'<g data-p="ffridge">{fridge(226, 66, 22, B - 66, 2)}</g>')
# milk and bread (green)
parts.append(f'<g data-p="milk">{text(CX[2], 26, "Milk, bread", "lb t3")}'
             f'<path class="ln s3 f3" d="M284 {B + 2} V72 l8 -10 h20 l8 10 V{B + 2} Z"/><path class="ln thin s3" d="M284 72 H320"/>'
             f'<path class="ln s3 f3" d="M326 {B + 2} V96 a12 12 0 0 1 12 -12 h30 a12 12 0 0 1 12 12 V{B + 2} Z"/>'
             f'<path class="ln thin s3" d="M341 92 v14 M353 90 v16 M365 92 v14"/></g>')
# life bars: many years against a few days (the same track length in every column)
TR = 110
def bar(i, frac, c, label):
    x0 = COL[i][0] + 6
    return (f'<g data-p="bar{i + 1}"><rect class="ln thin dash" x="{x0}" y="126" width="{TR}" height="10" rx="5" fill="none"/>'
            f'<rect class="ln s{c} f{c}" x="{x0}" y="126" width="{TR * frac:.0f}" height="10" rx="5"/>{text(CX[i], 156, label, f"lb sm t{c}", 15)}</g>')
parts.append(bar(0, 1.0, 1, 'lasts many years'))
parts.append(bar(1, 1.0, 2, 'lasts many years'))
parts.append(bar(2, 0.12, 3, 'lasts a few days'))
# the verdict labels (after the student has judged A)
parts.append(f'<g data-p="dlab"><path class="ln s5" d="M14 166 v6 H255 v-6"/>{text(134.5, 192, "both durable", "lb t5")}</g>')
parts.append(f'<g data-p="ndlab">{text(CX[2], 192, "non-durable", "lb t3")}</g>')
# R: who finally uses them (the end users)
parts.append(f'<g data-p="lblcd">{text(CX[0], 224, "Consumer durable", "lb sm t1", 15)}</g>')
parts.append(f'<g data-p="lblcap">{text(CX[1], 224, "Capital good", "lb sm t2", 15)}</g>')

svg = (f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
       f'aria-label="A household with a car and a fridge, a firm with a van and a fridge, and milk and bread, each with a bar for how long it lasts">'
       + ''.join(parts) + '</svg>')

names = re.findall(r'data-p="([^"]+)"', svg)
ok(names == ['house', 'hcar', 'hfridge', 'firm', 'fvan', 'ffridge', 'milk', 'bar1', 'bar2', 'bar3', 'dlab', 'ndlab', 'lblcd', 'lblcap'], f'parts changed: {names}')
ok(not re.search(r'<script|\son\w+\s*=|javascript:|<foreignObject|href', svg, re.I), 'forbidden content')
ok(not re.search(r'[ऀ-ॿ]', svg), 'Devanagari in the figure')
ok(len(set(re.findall(r'[stf]([1-8])\b', ' '.join(re.findall(r'class="([^"]+)"', svg))))) <= 5, 'more than five colours')

if __name__ == '__main__':
    open(os.path.join(HERE, 'fig_goods.svg'), 'w').write(svg + '\n')
    print('wrote fig_goods.svg', len(svg), 'characters')
    if bad: print('CHECKS FAILED:', *bad, sep='\n  '); sys.exit(1)
    print('all checks passed')
    if '--write' in sys.argv:
        lp = os.path.join(HERE, 'lesson.json'); L = json.load(open(lp)); L.setdefault('figures', {})['goods'] = svg
        json.dump(L, open(lp, 'w'), ensure_ascii=False, indent=1); print('figures.goods written into lesson.json')
