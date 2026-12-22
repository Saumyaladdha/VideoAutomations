#!/usr/bin/env python3
"""The case as a three-stage strip: 'Quick Solutions' since its inception, slowly, and within two years.
A plain Class 12 figure: three boxes headed with the case's own time words, no people, nothing drawn over anything.

  stage 1  Since inception    Revenue bar = Costs bar (a dashed line shows the two ends meet)
  stage 2  Slowly             Revenue bar longer than the Costs bar; the extra part is gold
  stage 3  Within two years   three things that went up: customers, employees, product line
Under each box an empty space is kept for the objective's name (Survival / Profit / Growth); the lesson shows a name only
after the student has given it. Each box is a tap area (data-pick p1, p2, p3).

Parts (the names the lesson uses): f1 f2 f3 (the boxes with their headings; f2 and f3 also carry the small arrows between the boxes),
bars1, bars2, cust3, team3, prod3, gl1 gl2 gl3 (a ring round the stage being taught), lab1 lab2 lab3 (the objective names).

usage: python3 fig_story.py            check the drawing and write fig_story.svg
       python3 fig_story.py --write    also put it into lesson.json as figures.story
Standard library only."""
import os, re, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 400, 146
TOP_PAD = 18                                      # empty space above the box titles: the "Earlier boards" tab sits there at 360x640
PW, GAP, X0, TOP, PH = 120, 12, 8, 6, 100         # box width, gap, first x, top, box height
XS = [X0 + i * (PW + GAP) for i in range(3)]      # 8, 140, 272 -> right edge 392 (8 px margin)
BOT = TOP + PH                                    # 106
CW15 = 6.6                                        # about one character of the handwriting font at 15 px
TITLES = ['Since inception', 'Slowly', 'Within two years']
NAMES = ['Survival', 'Profit', 'Growth']
LAB_Y, LAB_H = 114, 26                            # the reserved space under each box

def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')

parts, checks = [], []

# the three boxes with their headings; a see-through tap area over each
for i, X in enumerate(XS):
    n, title = i + 1, TITLES[i]
    arrow = ''
    if i:                                         # a small arrow in the gap before this box: time moves on
        xa = X - GAP / 2 - 1
        arrow = f'<path class="ln thin" d="M{f(xa - 3)} {f(TOP + PH / 2 - 5)}l5 5l-5 5"/>'
    parts.append(f'<g data-p="f{n}" data-pick="p{n}">{arrow}'
                 f'<rect class="ln thin" x="{X}" y="{TOP}" width="{PW}" height="{PH}" rx="8"/>'
                 f'<text class="lb sm b" x="{f(X + PW / 2)}" y="{TOP + 20}" text-anchor="middle">{title}</text>'
                 f'<path class="ln thin" d="M{X + 8} {TOP + 28}H{X + PW - 8}" opacity=".45"/>'
                 f'<rect x="{X}" y="{TOP}" width="{PW}" height="{PH}" fill="transparent"/></g>')
    half = len(title) * CW15 / 2
    checks.append((title, X + PW / 2 - half, X + PW / 2 + half, X, X + PW))

def bars(X, rev, cost, key):
    """Revenue and Costs as two bars that start at the same x; the revenue above the costs is gold"""
    bx, yr, yc, h = X + 60, TOP + 42, TOP + 68, 14
    o = [f'<g data-p="{key}">',
         f'<text class="lb sm t3" x="{X + 8}" y="{yr + 12}">Revenue</text>',
         f'<rect class="ln s3" style="fill:#CFEFDD" x="{bx}" y="{yr}" width="{min(rev, cost)}" height="{h}" rx="3"/>']
    if rev > cost:
        o.append(f'<rect class="ln s7" style="fill:#FFE28A" x="{bx + cost}" y="{yr}" width="{rev - cost}" height="{h}" rx="3"/>')
    o += [f'<text class="lb sm t4" x="{X + 8}" y="{yc + 12}">Costs</text>',
          f'<rect class="ln s4" style="fill:#FBD9DE" x="{bx}" y="{yc}" width="{cost}" height="{h}" rx="3"/>',
          f'<path class="ln thin dash" d="M{bx + cost} {yr - 6}V{yc + h + 6}"/>', '</g>']
    return ''.join(o), bx + max(rev, cost)

g, e1 = bars(XS[0], 36, 36, 'bars1'); parts.append(g); checks.append(('bars1', XS[0] + 8, e1, XS[0], XS[0] + PW))
g, e2 = bars(XS[1], 52, 36, 'bars2'); parts.append(g); checks.append(('bars2', XS[1] + 8, e2, XS[1], XS[1] + PW))

# stage 3: three things that increased, each an up arrow and the case's word
X = XS[2]
for k, (key, word) in enumerate([('cust3', 'customers'), ('team3', 'employees'), ('prod3', 'product line')]):
    y = TOP + 50 + k * 21
    parts.append(f'<g data-p="{key}"><path class="ln s5" d="M{X + 16} {y}v-12m-4.5 5l4.5-5l4.5 5"/>'
                 f'<text class="lb sm t5" x="{X + 30}" y="{y - 1}">{word}</text></g>')
    checks.append((word, X + 30, X + 30 + len(word) * CW15, X, X + PW))

# the stage being taught: a gold ring just outside the box (a ring only: it covers nothing)
for i, X in enumerate(XS):
    parts.append(f'<g data-p="gl{i + 1}" pointer-events="none"><rect class="glow" x="{X - 3}" y="{TOP - 3}" width="{PW + 6}" height="{PH + 6}" rx="10" '
                 f'fill="none" stroke="#E0A800" stroke-width="3"/></g>')

# the objective names in the space kept under the boxes: hidden until the student has named each one
for i, (X, word) in enumerate(zip(XS, NAMES)):
    wdt = len(word) * 9.2 + 18
    parts.append(f'<g data-p="lab{i + 1}"><rect class="hi" x="{f(X + PW / 2 - wdt / 2)}" y="{LAB_Y}" width="{f(wdt)}" height="{LAB_H}" rx="6"/>'
                 f'<text class="lb b" x="{f(X + PW / 2)}" y="{LAB_Y + 19}" text-anchor="middle">{word}</text></g>')

svg = (f'<svg viewBox="0 {-TOP_PAD} {W} {H + TOP_PAD}" xmlns="http://www.w3.org/2000/svg" role="img" '
       f'aria-label="Three stages of Quick Solutions: since inception revenue equals costs; slowly revenue rises above costs; '
       f'within two years customers, employees and the product line increase">' + ''.join(parts) + '</svg>')

NEED = ['f1', 'f2', 'f3', 'bars1', 'bars2', 'cust3', 'team3', 'prod3', 'gl1', 'gl2', 'gl3', 'lab1', 'lab2', 'lab3']

def check():
    ok = True
    for name, a, b, lo, hi in checks:
        if a < lo + 6 or b > hi - 4: print('  label too near the edge of its box:', name, round(a), round(b), lo, hi); ok = False
    if XS[-1] + PW > W - 8: print('  boxes exceed the 8 px margin'); ok = False
    if LAB_Y < BOT + 6 or LAB_Y + LAB_H > H - 4: print('  the name space touches a box or the edge'); ok = False
    have = set(x for m in re.findall(r'data-p="([^"]+)"', svg) for x in m.split())
    if have != set(NEED): print('  parts differ from the lesson\'s:', sorted(have ^ set(NEED))); ok = False
    if set(re.findall(r'data-pick="([^"]+)"', svg)) != {'p1', 'p2', 'p3'}: print('  pick values differ'); ok = False
    if re.search(r'<script|\son\w+\s*=|javascript:|<foreignObject|href\s*=', svg, re.I): print('  forbidden content'); ok = False
    print('check:', 'OK' if ok else 'FAILED'); return ok

if __name__ == '__main__':
    good = check()
    with open(os.path.join(HERE, 'fig_story.svg'), 'w') as fh: fh.write(svg + '\n')
    print('wrote fig_story.svg', len(svg), 'characters')
    if '--write' in sys.argv and good:
        lp = os.path.join(HERE, 'lesson.json'); L = json.load(open(lp)); L.setdefault('figures', {})['story'] = svg
        json.dump(L, open(lp, 'w'), ensure_ascii=False, indent=1); print('figures.story written into', lp)
    sys.exit(0 if good else 1)
