#!/usr/bin/env python3
"""Plain figures for c12-acc-partnership-basics-03, rules version 2 (21 Dec 2026): no people, houses or money bags;
every shape is something the question gives, and nothing covers anything else. They replace `firm` and `charge` of
fig_story.py and redraw the fourth row of its `ladder` (timeline and split are kept as they are in lesson.json).

  firm    the firm GreenLeaf Organics (profits shared 2 : 2 : 1) and its three partners, each a box with the capital
          brought in (parts firm, pA, pK, pZ); then Aarav's loan of ₹ 1,00,000 on 1st October (part loan)
  charge  a `draw` in the copy after Working Note 1 (its styles are inline): the profit given, ₹ 3,23,000, splits into
          ₹ 3,000 interest on loan (a charge, taken off first) and ₹ 3,20,000 (the Appropriation A/c). It does not name
          the Loan A/c: where the loan interest goes is the s11 ask (final check, 22 Dec)

  ladder  the profit ladder of Working Note 4, redrawn: see fig_ladder() below

usage: python3 fig_plain.py           check and write fig_firm.svg, fig_charge.svg, fig_ladder.svg
       python3 fig_plain.py --write   also put the two into lesson.json -> figures
Standard library only."""
import json, os, re, sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
P = [('Aarav', 1, 600000, 'pA'), ('Kabir', 2, 400000, 'pK'), ('Zoya', 5, 200000, 'pZ')]
LOAN, NP_BEFORE = 100000, 323000
LOAN_INT = LOAN * Fr(6, 100) * Fr(6, 12); assert LOAN_INT == 3000
NP = NP_BEFORE - LOAN_INT; assert NP == 320000


def inr(n):
    s = str(int(n)); head, tail = s[:-3], s[-3:]; parts = []
    while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
    if head: parts.insert(0, head)
    return ','.join(parts + [tail]) if parts else tail
assert inr(600000) == '6,00,000' and inr(3000) == '3,000'

def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')
def text(x, y, s, cls, anchor='middle'): return f'<text class="{cls}" x="{f(x)}" y="{f(y)}" text-anchor="{anchor}">{s}</text>'
def arrow(x0, y0, x1, y1, n, dash=False):
    """a line from (x0, y0) with an open arrowhead at (x1, y1)"""
    import math
    l = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / l, (y1 - y0) / l; nx, ny = -uy, ux; s = 6
    a = (x1 - ux * s + nx * s, y1 - uy * s + ny * s); b = (x1 - ux * s - nx * s, y1 - uy * s - ny * s)
    return (f'<path class="ln s{n}{" dash" if dash else ""}" d="M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}"/>'
            f'<path class="ln s{n}" d="M{f(a[0])} {f(a[1])}L{f(x1)} {f(y1)}L{f(b[0])} {f(b[1])}"/>')


def fig_firm():
    H = 152                                                   # 152 and not 150: at 340 px wide 150 gives 127.5 px, which the browser rounds either way (the size check saw 127 then 128)
    FX0, FX1, FY0, FY1 = 150, 290, 8, 52                      # the firm
    o = [f'<svg viewBox="0 0 400 {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="GreenLeaf Organics: three partners and their capitals, and Aarav\'s loan to the firm">']
    o.append(f'<g data-p="firm"><rect class="ln s3 f3" x="{FX0}" y="{FY0}" width="{FX1 - FX0}" height="{FY1 - FY0}" rx="8"/>'
             + text((FX0 + FX1) / 2, FY0 + 19, 'GreenLeaf Organics', 'lb sm t3') + text((FX0 + FX1) / 2, FY0 + 37, 'profits 2 : 2 : 1', 'lb sm t3') + '</g>')
    BY0, BY1, BW = 100, 144, 120
    for i, (name, n, cap, part) in enumerate(P):
        x = 8 + i * (BW + 12); cx = x + BW / 2
        tx = (FX0 + 14, (FX0 + FX1) / 2, FX1 - 14)[i]                    # where its capital arrow meets the firm
        o.append(f'<g data-p="{part}"><rect class="ln s{n} f{n}" x="{x}" y="{BY0}" width="{BW}" height="{BY1 - BY0}" rx="8"/>'
                 + text(cx, BY0 + 19, name, f'lb sm t{n}') + text(cx, BY0 + 37, f'capital ₹ {inr(cap)}', f'lb sm t{n}')
                 + arrow(cx, BY0 - 5, tx, FY1 + 6, n) + '</g>')
    # the loan: a box of its own beside the firm, from Aarav (dashed) to the firm
    o.append(f'<g data-p="loan"><rect class="ln s7 f7" x="8" y="{FY0}" width="112" height="{FY1 - FY0}" rx="8"/>'
             + text(64, FY0 + 19, 'Loan · 1st Oct', 'lb sm t7') + text(64, FY0 + 37, f'₹ {inr(LOAN)}', 'lb sm t7')
             + arrow(124, 30, FX0 - 6, 30, 7) + f'<path class="ln s7 dash" d="M24 {BY0 - 5}V{FY1 + 6}"/></g>')
    o.append('</svg>')
    return ''.join(o)


# the styles of a `draw` are written inline (a figure drawn in the copy does not get the pinned figure's style sheet)
C = {1: '#1F6FB2', 2: '#D97706', 3: '#1E8C5A', 5: '#7A4FB0', 7: '#B8860B'}
TINT = {1: '#DCEBF8', 2: '#FDEBD3', 3: '#DDF2E6', 5: '#ECE3F7', 7: '#FBF0CF'}
LN = 'fill:none;stroke:#1B2A4E;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round'
def box_i(x, y, w, h, n): return f'<rect class="ln s{n} f{n}" style="{LN};stroke:{C[n]};fill:{TINT[n]}" x="{x}" y="{y}" width="{w}" height="{h}" rx="5"/>'
def line_i(d, n, bold=False): return f'<path class="ln s{n}" style="{LN};stroke:{C[n]}{";stroke-width:4" if bold else ""}" d="{d}"/>'
def text_i(x, y, s, n): return f'<text class="lb sm t{n}" style="font:400 19px var(--chalkf);fill:#1B2A4E;font-size:15px;fill:{C[n]}" x="{x}" y="{y}" text-anchor="middle">{s}</text>'

def fig_charge():
    o = ['<svg viewBox="0 0 400 126" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="The profit given, Rs 3,23,000, splits: Rs 3,000 interest on loan, a charge taken off first, and Rs 3,20,000 to the Appropriation A/c">']
    o.append(box_i(8, 41, 104, 44, 3) + text_i(60, 59, 'Profit given', 3) + text_i(60, 78, f'₹ {inr(NP_BEFORE)}', 3))
    o.append(line_i('M116 54C140 42 160 34 204 34', 7) + line_i('M198 28L204 34L198 40', 7) + text_i(160, 22, 'charge', 7))
    o.append(box_i(212, 12, 180, 44, 7) + text_i(302, 30, 'Interest on loan', 7) + text_i(302, 49, f'₹ {inr(LOAN_INT)}', 7))
    o.append(line_i('M116 72C140 84 160 92 204 92', 3, bold=True) + line_i('M198 86L204 92L198 98', 3))
    o.append(box_i(212, 70, 180, 44, 3) + text_i(302, 88, 'Appropriation A/c', 3) + text_i(302, 107, f'₹ {inr(NP)}', 3))
    o.append('</svg>')
    return ''.join(o)


IOC, IOD, SAL, COM = 96000, 4500, 36000, 16000
assert IOC == sum(c * Fr(8, 100) for _, _, c, _ in P) and IOD == 120000 * Fr(6, 100) * Fr(11, 2) / 12 + 40000 * Fr(6, 100) * Fr(6, 12)
assert SAL == 3000 * 12 and COM == NP * Fr(5, 100)
AFTER = NP + IOD - IOC - SAL; assert AFTER == 192500          # the wrong base for the commission: after the other appropriations
DIV = NP + IOD - IOC - SAL - COM; assert DIV == 176500

def fig_ladder():
    """The profit ladder of Working Note 4, every bar to one scale (as in fig_story.py), redrawn for rules version 2:
    no label sits between two bars where a highlight could touch it, the tag of the answer (part pl) is written inside
    its own bar in space kept empty for it, and the fourth row has no empty outline box: a measure line shows its length
    and the four pieces are drawn under it, each label on a line of its own, 18.5 units apart (6 px at 360 wide).
    Parts: r1 given · chg the charge · r2 after loan interest · pl the tag (after the answer) ·
    iod, base4 the sum to divide · sIoc, sSal, sCom, sDiv its four pieces.
    (Ask review 1: the row "₹ 1,92,500 after other appropriations" is gone: it showed an amount before it was worked out.)"""
    H, x0, k, BH = 196, 14, 340 / NP_BEFORE, 22
    X = lambda v: x0 + float(v) * k
    Y1, Y2, Y4 = 4, 56, 112
    def row(part, y, v, note, nx):
        return (f'<g data-p="{part}"><rect class="ln s3 f3" x="{x0}" y="{y}" width="{f(X(v) - x0)}" height="{BH}" rx="3"/>'
                + text(22, y + 17, f'₹ {inr(v)}', 'lb t3', 'start') + text(nx, y + 16, note, 'lb sm', 'start') + '</g>')
    o = [f'<svg viewBox="0 0 400 {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Two profits to scale: Rs 3,23,000 given, Rs 3,20,000 after loan interest; then Rs 3,24,500 cut into interest on capital, salary, commission and the divisible profit">']
    o.append(row('r1', Y1, NP_BEFORE, '· given in the question', 114))
    o.append(row('r2', Y2, NP, '· after loan interest', 114))
    o.append(f'<g data-p="pl"><rect class="ln s3 bold glow" x="{x0 - 3}" y="{Y2 - 3}" width="{f(X(NP) - x0 + 2)}" height="{BH + 6}" rx="5" fill="none"/>'
             + text(X(NP) - 8, Y2 + 16, 'as per P&amp;L A/c', 'lb sm t3', 'end') + '</g>')
    o.append(f'<g data-p="chg"><rect class="ln s7 f7" x="{f(X(NP))}" y="{Y2}" width="{f(X(NP_BEFORE) - X(NP))}" height="{BH}"/>'
             f'<path class="ln thin s7" d="M{f((X(NP) + X(NP_BEFORE)) / 2)} {Y1 + BH + 5}V{Y2 - 5}"/>'
             + text(X(NP) - 6, Y1 + BH + 18, f'− ₹ {inr(LOAN_INT)} loan interest (a charge)', 'lb sm t7', 'end') + '</g>')
    top = NP + IOD
    o.append('<g data-p="iod">' + text(392, Y4 - 14, f'₹ {inr(NP)} + ₹ {inr(IOD)} interest on drawings', 'lb sm', 'end') + '</g>')
    o.append(f'<g data-p="base4"><path class="ln thin" d="M{x0} {Y4 - 9}V{Y4 - 3}M{x0} {Y4 - 6}H{f(X(top))}M{f(X(top))} {Y4 - 9}V{Y4 - 3}"/></g>')
    a, b, c = DIV, DIV + IOC, DIV + IOC + SAL
    assert c + COM == top
    o.append(f'<g data-p="sIoc"><rect class="ln s6 f6" x="{f(X(a))}" y="{Y4}" width="{f(X(b) - X(a))}" height="{BH}"/>'
             + text(X(b) - 4, Y4 + BH + 16, f'− {inr(IOC)} interest on capital', 'lb sm t6', 'end') + '</g>')
    o.append(f'<g data-p="sSal"><rect class="ln s5 f5" x="{f(X(b))}" y="{Y4}" width="{f(X(c) - X(b))}" height="{BH}"/>'
             f'<path class="ln thin s5" d="M{f((X(b) + X(c)) / 2)} {Y4 + BH}V{Y4 + BH + 22}"/>'
             + text(X(c) - 4, Y4 + BH + 34.5, f"− {inr(SAL)} Zoya's salary", 'lb sm t5', 'end') + '</g>')
    o.append(f'<g data-p="sCom"><rect class="ln s2 f2" x="{f(X(c))}" y="{Y4}" width="{f(X(top) - X(c))}" height="{BH}"/>'
             f'<path class="ln thin s2" d="M{f((X(c) + X(top)) / 2)} {Y4 + BH}V{Y4 + BH + 40}"/>'
             + text(392, Y4 + BH + 53, f"− {inr(COM)} Kabir's commission", 'lb sm t2', 'end') + '</g>')
    o.append(f'<g data-p="sDiv"><rect class="ln s3 f3 bold" x="{x0}" y="{Y4}" width="{f(X(a) - x0)}" height="{BH}" rx="3"/>'
             + text((x0 + X(a)) / 2, Y4 + 16, f'left: ₹ {inr(DIV)}', 'lb sm t3') + '</g>')
    o.append('</svg>')
    return ''.join(o)


FIGS = {'firm': fig_firm, 'charge': fig_charge, 'ladder': fig_ladder}

if __name__ == '__main__':
    out = {}
    for name, fn in FIGS.items():
        svg = fn(); out[name] = svg
        assert not re.search(r'<script|\son\w+\s*=|javascript:|<foreignObject|href|<image', svg, re.I) and not re.search(r'[ऀ-ॿ]', svg)
        open(os.path.join(HERE, f'fig_{name}.svg'), 'w', encoding='utf8').write(svg)
        print(f'fig_{name}.svg', len(svg), 'chars')
    if '--write' in sys.argv:
        path = os.path.join(HERE, 'lesson.json'); raw = open(path, encoding='utf8').read(); L = json.loads(raw)
        L['figures'].update(out)
        open(path, 'w', encoding='utf8').write(json.dumps(L, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
        print('figures written into lesson.json:', ', '.join(out))
