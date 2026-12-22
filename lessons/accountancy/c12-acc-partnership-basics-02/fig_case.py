#!/usr/bin/env python3
"""Figures for c12-acc-partnership-basics-02 (Abha and Babita: interest on capital against profit), rules version 2.

  due   part (i): the interest due (₹ 1,50,000) and the profit (₹ 90,000) as two bars to one scale (no tap boxes: ask
        review 1 removed the pick; part (i) is asked on the paper's own options).
        After the answer: the shortfall, the limit line and the ₹ 90,000 divided 1 : 2 under the profit bar.
        Nothing covers anything else: whatever appears later appears in space that was empty.
  flow  part (ii): the profit ₹ 90,000 as a bar; interest on capital comes out of it first and takes all of it; left to share: Nil
  big   part (iii): profit ₹ 2,40,000 -> full interest ₹ 1,50,000 first -> the remaining ₹ 90,000 shared 2 : 1

Colours kept through the lesson: Abha blue (1), Babita orange (2), profit green (3), interest purple (5),
the remaining profit gold (7); red only for the shortfall and the limit. Every bar is to scale; the numbers are checked below.

usage: python3 fig_case.py           check and write fig_<name>.svg
       python3 fig_case.py --write   also put them into lesson.json as figures.<name>
Standard library only."""
import os, sys, json
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
R = '₹ '                          # the rupee sign never parts from its amount

# ---------------------------------------------------------------- the numbers (all from the case)
capA, capB, rate, profit = 500000, 1000000, Fr(10, 100), 90000
dueA, dueB = capA * rate, capB * rate
assert (dueA, dueB) == (50000, 100000)
due = dueA + dueB; assert due == 150000 and profit < due
assert Fr(dueA, dueB) == Fr(1, 2)                               # ratio of interest due 1 : 2
allowA, allowB = profit * Fr(dueA, due), profit * Fr(dueB, due)
assert (allowA, allowB) == (30000, 60000)                       # part (i): (D) ₹ 30,000
left2 = profit - allowA - allowB; assert left2 == 0             # part (ii): (C) Nil
big = 240000; rem = big - due; assert rem == 90000
remA, remB = rem * Fr(2, 3), rem * Fr(1, 3); assert (remA, remB) == (60000, 30000)   # part (iii): (B) ₹ 30,000


def inr(n):
    s = str(int(n)); head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
    if head: parts.insert(0, head)
    return ','.join(parts + [tail]) if parts else tail
assert inr(1000000) == '10,00,000' and inr(90000) == '90,000'


def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(h, label, body):
    return f'<svg viewBox="0 0 400 {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}">' + ''.join(body) + '</svg>'
def text(x, y, s, cls='lb sm', anchor='middle'):
    return f'<text class="{cls}" x="{f(x)}" y="{f(y)}" text-anchor="{anchor}">{s}</text>'
def part(name, inner, on=False):
    return f'<g data-p="{name}"{" data-on" if on else ""}>' + ''.join(inner) + '</g>'
def bar(x0, x1, y, h, n, label='', dash=False, lcls=None):
    cls = f'ln s{n} f{n}' + (' dash' if dash else '')
    out = [f'<rect class="{cls}" x="{f(x0)}" y="{f(y)}" width="{f(x1 - x0)}" height="{h}"/>']
    if label: out.append(text((x0 + x1) / 2, y + h / 2 + 5.5, label, lcls or f'lb sm t{n}'))
    return out


# ---------------------------------------------------------------- due: part (i)
def fig_due():
    H, x0, k = 130, 20, 300 / due                   # ₹ 1,50,000 -> 300 units; the split labels sit at y 123
    X = lambda v: x0 + v * k
    b = []
    # the interest due, to scale, the two partners inside it
    b.append(part('dueT', [text(x0, 14, f'Interest due {R}{inr(due)}', 'lb sm t5', 'start')]))
    b.append(part('dueA', bar(X(0), X(dueA), 20, 26, 1, 'Abha')))
    b.append(part('dueB', bar(X(dueA), X(due), 20, 26, 2, 'Babita')))
    # the profit, to the same scale, its amount inside it
    b.append(part('prof', bar(X(0), X(profit), 74, 26, 3, f'Profit {R}{inr(profit)}')))
    # after the first ask: the shortfall beside the profit, and the limit line (both in space that was empty)
    b.append(part('short', [f'<rect class="ln dash bad" x="{f(X(profit))}" y="74" width="{f(X(due) - X(profit))}" height="26" fill="none"/>',
                            text((X(profit) + X(due)) / 2, 92.5, f'short {R}{inr(due - profit)}', 'lb sm r')]))
    b.append(part('limit', [f'<path class="ray dash" d="M{f(X(profit))} 52V106"/>', text(X(profit) + 7, 67, 'the limit', 'lb sm r', 'start')]))
    # after part (i): the ₹ 90,000 divided in the ratio of interest due, 1 : 2, marked under the profit bar
    tick = lambda v: f'<path class="ln thin" d="M{f(X(v))} 102V108"/>'
    b.append(part('split', [tick(0), tick(allowA), tick(profit),
                            text((X(0) + X(allowA)) / 2 - 2, 123, f'Abha {inr(allowA)}', 'lb sm t1'),
                            text((X(allowA) + X(profit)) / 2 + 4, 123, f'Babita {inr(allowB)}', 'lb sm t2'),
                            text(X(profit) + 14, 123, 'allowed, in 1 : 2', 'lb sm', 'start')]))
    assert abs((X(profit) - X(allowA)) - 2 * (X(allowA) - X(0))) < 1e-9          # 1 : 2 to scale
    # (ask review 1, fix 1: the pick on three boxes is gone; part (i) is asked on the paper's own options, so the figure
    #  carries only the two dues and the profit before the ask, and the limit and the 1 : 2 split after it)
    return svg(H, 'Interest due ₹ 1,50,000 against a profit of ₹ 90,000, and how the ₹ 90,000 is divided 1 : 2', b)


# ---------------------------------------------------------------- flow: part (ii)
def fig_flow():
    """The same picture as `big`, for the year's own profit: the profit bar, then interest on capital taken out of it first.
    Here the interest takes the whole bar, so nothing remains to share."""
    H, x0, k = 100, 20, 230 / profit                # ₹ 90,000 -> 230 units; the space to its right is kept for "Left to share: Nil"
    X = lambda v: x0 + v * k
    b = []
    b.append(part('pT', bar(X(0), X(profit), 6, 26, 3, f'Profit {R}{inr(profit)}')))
    b.append(part('iT', [text(x0, 58, f'Interest on capital first: all {R}{inr(allowA + allowB)}', 'lb sm t5', 'start')]
                  + bar(X(0), X(allowA), 64, 26, 1, 'Abha') + bar(X(allowA), X(profit), 64, 26, 2, 'Babita')))
    b.append(part('nil', [text(X(profit) + 14, 82.5, 'Left to share: Nil', 'lb sm g', 'start')]))
    assert allowA + allowB == profit and left2 == 0
    return svg(H, 'Profit ₹ 90,000: interest on capital takes all of it first, so nothing is left to share', b)


# ---------------------------------------------------------------- big: part (iii)
def fig_big():
    H, x0, k = 124, 20, 300 / big                   # ₹ 2,40,000 -> 300 units
    X = lambda v: x0 + v * k
    b = []
    b.append(part('pT', bar(X(0), X(big), 6, 26, 3, f'Profit {R}{inr(big)}')))
    b.append(part('iT', [text(x0, 58, f'Full interest {R}{inr(due)} first', 'lb sm t5', 'start')] + bar(X(0), X(dueA), 64, 26, 1, 'Abha') + bar(X(dueA), X(due), 64, 26, 2, 'Babita')))
    b.append(part('rem', bar(X(due), X(big), 64, 26, 7, 'Remaining', dash=True)))
    b.append(part('remAmt', [text((X(due) + X(big)) / 2, 58, R + inr(rem), 'lb sm t7')]))
    # the remaining profit shared 2 : 1: a bracket under the remaining piece and the two amounts in a line of their own
    b.append(part('split', [f'<path class="ln thin" d="M{f(X(due))} 94V100H{f(X(big))}V94"/>',
                            f'<text class="lb sm" x="{f(X(big))}" y="117" text-anchor="end">shared 2 : 1 → <tspan class="t1">Abha {inr(remA)}</tspan>, <tspan class="t2">Babita {inr(remB)}</tspan></text>']))
    assert rem == big - due and remA + remB == rem and Fr(remA, remB) == 2
    return svg(H, 'Profit ₹ 2,40,000: full interest ₹ 1,50,000 first, the remaining ₹ 90,000 shared 2 : 1', b)


FIGS = {'due': fig_due, 'flow': fig_flow, 'big': fig_big}

if __name__ == '__main__':
    out = {}
    for name, fn in FIGS.items():
        s = fn(); out[name] = s
        open(os.path.join(HERE, f'fig_{name}.svg'), 'w', encoding='utf8').write(s)
        print(f'fig_{name}.svg', len(s), 'chars')
    if '--write' in sys.argv:
        p = os.path.join(HERE, 'lesson.json'); L = json.load(open(p, encoding='utf8'))
        L['figures'] = out
        open(p, 'w', encoding='utf8').write(json.dumps(L, ensure_ascii=False, indent=1) + '\n')
        print('lesson.json: figures', ', '.join(out))
