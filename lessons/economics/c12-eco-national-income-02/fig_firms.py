#!/usr/bin/env python3
"""Figures for c12-eco-national-income-02 (two firms X and Y, equal GVA, domestic sales).

  firms  the situation: firm X (blue) and firm Y (orange); goods Y -> X ₹ 200 crore, X -> Y ₹ 150 crore (purple, the same
         colour for both so the colour does not tell whose purchase is whose); X's exports ₹ 100 crore (teal) and X's
         additions to stock ₹ 50 crore (gold). The two arrows are tappable (pick "yx" and "xy").
  bars   Step 2: Output = GVA + Intermediate consumption as stacked bars, drawn to scale (0.16 px per ₹ crore).
         Y: 550 GVA + 150 IC = 700; X: 550 GVA (equal, dashed line) + 200 IC = 750 (the total is hidden until the ask).
  split  Step 3: where the output went, to scale. X: 750 = 600 at home + 100 exports + 50 stock;
         Y: 700, all at home (shown only after the ask).

usage: python3 fig_firms.py            check the numbers and write fig_*.svg
       python3 fig_firms.py --write    also put them into lesson.json as figures.firms / .bars / .split
Standard library only."""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))

# ---- the numbers of the question and the copy (checked against each other)
OUT_Y, X_FROM_Y, EXP_X, Y_FROM_X, STK_X = 700, 200, 100, 150, 50
GVA_Y = OUT_Y - Y_FROM_X                   # 550
GVA_X = GVA_Y                              # equal GVA
OUT_X = GVA_X + X_FROM_Y                   # 750
DS_X = OUT_X - EXP_X - STK_X               # 600
DS_Y = OUT_Y                               # 700: no exports, no change in stock for Y
assert (GVA_Y, OUT_X, DS_X, DS_Y) == (550, 750, 600, 700)


def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')


def svg(name, h, label, body):
    return (f'<svg viewBox="0 0 400 {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}">' + body + '</svg>')


def factory(x, y, w, h, c, name):
    """A simple factory: walls, a saw-tooth roof, a chimney and a door, in colour c."""
    teeth, tw = 3, w / 3
    roof = f'M{f(x)} {f(y)}' + ''.join(f'L{f(x + i * tw)} {f(y - 16)}L{f(x + (i + 1) * tw)} {f(y)}' for i in range(teeth))
    cx = x + w - 16
    return (f'<rect class="ln s{c} f{c}" x="{f(x + w - 22)}" y="{f(y - 34)}" width="12" height="30"/>'
            f'<path class="ln s{c} f{c}" d="{roof}Z"/>'
            f'<rect class="ln s{c} f{c}" x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}"/>'
            f'<rect class="ln s{c}" x="{f(x + w / 2 - 9)}" y="{f(y + h - 22)}" width="18" height="22" fill="#fff"/>'
            f'<text class="lb t{c}" x="{f(x + w / 2)}" y="{f(y + 26)}" text-anchor="middle">{name}</text>')


def arrow(x1, y1, x2, y2, c, flow=True):
    """A straight arrow from (x1, y1) to (x2, y2) with a solid head in colour c."""
    import math
    dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
    bx, by = x2 - 12 * ux, y2 - 12 * uy; px, py = -uy * 7, ux * 7
    cls = f'ln s{c} bold' + (f' flow{c}' if flow else '')
    return (f'<path class="{cls}" d="M{f(x1)} {f(y1)}L{f(bx)} {f(by)}"/>'
            f'<path class="t{c}" d="M{f(x2)} {f(y2)}L{f(bx + px)} {f(by + py)}L{f(bx - px)} {f(by - py)}Z"/>')


# ---------------------------------------------------------------- firms: the situation
def fig_firms():
    H = 222
    X0, Y0, BW, BH, TOP = 92, 262, 70, 78, 72          # X walls 92..162, Y walls 262..332
    b = []
    b.append(f'<g data-p="fx" class="dep">{factory(X0, TOP, BW, BH, 1, "Firm X")}</g>')
    b.append(f'<g data-p="fy" class="dep">{factory(Y0, TOP, BW, BH, 2, "Firm Y")}</g>')
    b.append(f'<g data-p="yout"><text class="lb t2" x="{Y0 + BW / 2}" y="24" text-anchor="middle">Output ₹ {OUT_Y} cr</text></g>')
    # goods from Y to X (X buys from Y) on top, from X to Y (Y buys from X) below
    b.append(f'<g data-p="ayx" data-pick="yx">{arrow(Y0 - 6, 92, X0 + BW + 6, 92, 5)}'
             f'<text class="lb t5" x="212" y="82" text-anchor="middle">₹ {X_FROM_Y} cr</text>'
             f'<rect x="166" y="60" width="92" height="44" fill="transparent"/></g>')
    b.append(f'<g data-p="axy" data-pick="xy">{arrow(X0 + BW + 6, 128, Y0 - 6, 128, 5)}'
             f'<text class="lb t5" x="212" y="152" text-anchor="middle">₹ {Y_FROM_X} cr</text>'
             f'<rect x="166" y="110" width="92" height="48" fill="transparent"/></g>')
    b.append('<g data-p="gxy"><rect class="hi glow" x="168" y="113" width="88" height="44" rx="8" opacity=".55"/></g>')
    # exports out of X to the left, a small ship
    b.append(f'<g data-p="exp">{arrow(X0 - 4, 112, 16, 112, 6)}'
             f'<text class="lb t6" x="48" y="100" text-anchor="middle">Exports</text>'
             f'<text class="lb t6" x="48" y="136" text-anchor="middle">₹ {EXP_X} cr</text></g>')
    # additions to stock under X: a box of crates
    b.append(f'<g data-p="stk">{arrow(X0 + 20, TOP + BH + 2, X0 + 20, 176, 7, flow=False)}'
             f'<rect class="ln s7 f7" x="{X0 - 6}" y="178" width="58" height="34" rx="4"/>'
             f'<text class="lb sm t7" x="{X0 + 23}" y="200" text-anchor="middle">Stock</text>'
             f'<text class="lb t7" x="{X0 + 60}" y="203">+ ₹ {STK_X} cr</text></g>')
    return svg('firms', H, f'Firm X and firm Y: Y makes output of 700 crore; Y sells 200 crore of goods to X; X sells 150 crore to Y, exports 100 crore and adds 50 crore to stock', ''.join(b))


# ---------------------------------------------------------------- bars: Output = GVA + IC, to scale
def fig_bars():
    H, BASE, K = 190, 162, 0.16                 # 0.16 px per crore: 750 -> 120 px
    XB, YB, W = 78, 242, 84
    def seg(x, v0, v1, c, text, part):
        y0, y1 = BASE - v1 * K, BASE - v0 * K
        inner = (f'<rect class="ln s{c} f{c}" x="{x}" y="{f(y0)}" width="{W}" height="{f(y1 - y0)}"/>'
                 f'<text class="lb t{c}" x="{x + W / 2}" y="{f((y0 + y1) / 2 + 6)}" text-anchor="middle">{text}</text>')
        return f'<g data-p="{part}">{inner}</g>' if part else inner
    b = [f'<g data-p="base" data-on><path class="ln" d="M40 {BASE}H360"/>'
         f'<text class="lb t1" x="{XB + W / 2}" y="{BASE + 22}" text-anchor="middle">Firm X</text>'
         f'<text class="lb t2" x="{YB + W / 2}" y="{BASE + 22}" text-anchor="middle">Firm Y</text></g>']
    b.append(f'<g data-p="ybar">' + seg(YB, 0, GVA_Y, 3, f'GVA {GVA_Y}', None) + seg(YB, GVA_Y, OUT_Y, 4, f'IC {Y_FROM_X}', None)
             + f'<text class="lb t2" x="{YB + W / 2}" y="{f(BASE - OUT_Y * K - 8)}" text-anchor="middle">Output {OUT_Y}</text></g>')
    ye = BASE - GVA_Y * K
    b.append(f'<g data-p="eq"><path class="ln dash s3" d="M{XB} {f(ye)}H{YB + W}"/>'
             f'<text class="lb sm t3" x="{(XB + W + YB) / 2}" y="{f(ye - 6)}" text-anchor="middle">equal GVA</text></g>')
    b.append(seg(XB, 0, GVA_X, 3, f'GVA {GVA_X}', 'xg'))
    b.append(seg(XB, GVA_X, OUT_X, 4, f'IC {X_FROM_Y}', 'xic'))
    top = BASE - OUT_X * K
    b.append(f'<g data-p="xq"><text class="lb t1" x="{XB + W / 2}" y="{f(top - 8)}" text-anchor="middle">Output ?</text></g>')
    b.append(f'<g data-p="xt"><text class="lb t1" x="{XB + W / 2}" y="{f(top - 8)}" text-anchor="middle">Output {OUT_X}</text></g>')
    assert top - 8 - 19 >= 4, 'the top label leaves the figure'
    assert K == 0.16 and (OUT_X - GVA_X) * K >= 22 and (OUT_Y - GVA_Y) * K >= 22, 'scale changed or an IC segment too thin for its label'
    return svg('bars', H, 'Stacked bars: Output equals GVA plus intermediate consumption, for firm Y and firm X, drawn to scale', ''.join(b))


# ---------------------------------------------------------------- split: where the output went, to scale
def fig_split():
    H, X0, K = 190, 20, 360 / OUT_X              # 750 -> 360 px
    def box(y, v0, v1, c, part, text=None, extra='', big=False):
        x0, x1 = X0 + v0 * K, X0 + v1 * K
        t = f'<text class="lb{"" if big else " sm"} t{c}" x="{f((x0 + x1) / 2)}" y="{y + (26 if big else 24)}" text-anchor="middle">{text}</text>' if text else ''
        return f'<g data-p="{part}"{extra}><rect class="ln s{c} f{c}" x="{f(x0)}" y="{y}" width="{f(x1 - x0)}" height="36"/>{t}</g>'
    RX, RY = 34, 140
    b = []
    b.append(f'<g data-p="xrow"><text class="lb t1" x="{X0}" y="{RX - 10}">Firm X: output {OUT_X}</text>'
             f'<rect class="ln" x="{X0}" y="{RX}" width="{f(OUT_X * K)}" height="36" fill="#fff"/></g>')
    b.append(box(RX, DS_X, DS_X + EXP_X, 6, 'xexp', f'{EXP_X}'))
    b.append(f'<g data-p="xexp"><text class="lb sm t6" x="{f(X0 + (DS_X + EXP_X / 2) * K)}" y="{RX + 56}" text-anchor="middle">exports</text></g>')
    b.append(box(RX, DS_X + EXP_X, OUT_X, 7, 'xstk', f'{STK_X}'))
    b.append(f'<g data-p="xstk"><text class="lb sm t7" x="{f(X0 + OUT_X * K)}" y="{RX + 74}" text-anchor="end">stock</text></g>')
    b.append(box(RX, 0, DS_X, 8, 'xhome', 'sold at home: ?', big=True))
    b.append(box(RX, 0, DS_X, 8, 'xans', f'sold at home: {DS_X}', big=True))
    b.append(f'<g data-p="yrow"><text class="lb t2" x="{X0}" y="{RY - 10}">Firm Y: output {OUT_Y}</text>'
             f'<rect class="ln" x="{X0}" y="{RY}" width="{f(OUT_Y * K)}" height="36" fill="#fff"/>'
             f'<text class="lb" x="{f(X0 + OUT_Y * K / 2)}" y="{RY + 26}" text-anchor="middle">?</text></g>')
    b.append(box(RY, 0, DS_Y, 8, 'yhome', f'sold at home: {DS_Y}', big=True))
    # the small boxes must hold their numbers (about 9 px a digit at 15 px)
    assert EXP_X * K >= 3 * 9 + 6 and STK_X * K >= 2 * 9 + 4, 'a box is too small for its number'
    return svg('split', H, 'Where the output went, drawn to scale: firm X 750 = sold at home + 100 exports + 50 stock; firm Y 700', ''.join(b))


FIGS = {'firms': fig_firms(), 'bars': fig_bars(), 'split': fig_split()}

if __name__ == '__main__':
    for k, v in FIGS.items():
        open(os.path.join(HERE, f'fig_{k}.svg'), 'w').write(v)
        print(f'fig_{k}.svg', len(v), 'chars')
    if '--write' in sys.argv:
        lp = os.path.join(HERE, 'lesson.json'); L = json.load(open(lp))
        L.setdefault('figures', {}).update(FIGS)
        json.dump(L, open(lp, 'w'), ensure_ascii=False, indent=1); open(lp, 'a').write('\n')
        print('figures written into lesson.json')
