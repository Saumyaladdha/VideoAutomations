#!/usr/bin/env python3
"""Figures for c12-eco-national-income-03 (Higher GDP, more per head?), each drawn part by part.

  desk     the opening: you are the national income officer; three bills on your desk and a leader's claim
  chain    part (i): tyre maker -> car maker -> family (double counting) and govt -> teacher / old person (transfer)
  share    reason 1: GDP 100 -> 105 (+5%), people 100 -> 107 (+7%), each gets 1 -> 105/107 = 0.98
  village  reason 2: 100 homes, village income + Rs 10 lakh, average + Rs 10,000, 99 homes the same, one home got it all

usage: python3 fig_ni03.py           check the numbers and write fig_<name>.svg
       python3 fig_ni03.py --write   also put them into lesson.json as figures.<name>
Standard library only."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
W = 400


def svg(name, h, label, body):
    return (f'<svg viewBox="0 0 {W} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}">'
            + ''.join(body) + '</svg>')


def t(x, y, s, cls='lb', anchor=None):
    a = f' text-anchor="{anchor}"' if anchor else ''
    return f'<text class="{cls}" x="{x}" y="{y}"{a}>{s}</text>'


def arrow(x1, y1, x2, y2, cls='ln', head=9):
    """a straight arrow with its own head (a small filled triangle) in the line's colour class"""
    import math
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - head * math.cos(a), y2 - head * math.sin(a)
    px, py = -math.sin(a) * head * .55, math.cos(a) * head * .55
    col = next((c for c in cls.split() if c[:1] == 's' and c[1:].isdigit()), '')
    return f'<path class="{cls}" d="M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}"/>' + head_tri(x2, y2, bx, by, px, py, col)


def head_tri(x2, y2, bx, by, px, py, col):
    c = {'s1': 't1', 's2': 't2', 's3': 't3', 's4': 't4', 's5': 't5', 's6': 't6', 's7': 't7', 's8': 't8'}.get(col, 'lb')
    return f'<path class="{c}" d="M{x2:.1f} {y2:.1f}L{bx + px:.1f} {by + py:.1f}L{bx - px:.1f} {by - py:.1f}Z"/>'


# ------------------------------------------------------------------ desk (section 1: the opening)
def desk():
    b = []
    # you, the officer (blue)
    b.append('<g data-p="you">'
             '<circle class="ln s1 f1 dep" cx="74" cy="32" r="20"/>'
             '<path class="ln s1 f1" d="M36 100C36 70 52 58 74 58C96 58 112 70 112 100Z"/>'
             + t(74, 120, 'You: the officer', 'lb sm t1', 'middle') + '</g>')
    # the ledger: the year's total
    b.append('<g data-p="ledger">'
             '<rect class="ln s7 f7" x="10" y="130" width="130" height="54" rx="6"/>'
             + t(75, 152, 'Total spending', 'lb sm', 'middle') + t(75, 174, '(expenditure)', 'lb sm t7', 'middle') + '</g>')
    bills = [('car', 's6 f6', 't6', 6, 'Family buys a car', 'car'),   # neutral teal: green is kept for "correct"
             ('tyre', 's2 f2', 't2', 52, 'Car maker buys tyres', 'tyre'),
             ('pen', 's5 f5', 't5', 98, 'Old-age pension paid', 'pen')]
    for key, fc, tc, y, text, icon in bills:
        g = [f'<g data-p="b_{key}" data-pick="{key}">', f'<rect class="ln {fc}" x="166" y="{y}" width="226" height="40" rx="7"/>']
        if icon == 'car':
            g.append(f'<path class="ln s6" d="M176 {y + 30}V{y + 22}L182 {y + 14}H198L204 {y + 22}V{y + 30}Z"/>'
                     f'<circle class="ln s6" cx="182" cy="{y + 32}" r="3.5"/><circle class="ln s6" cx="198" cy="{y + 32}" r="3.5"/>')
        elif icon == 'tyre':
            g.append(f'<circle class="ln s2 bold" cx="190" cy="{y + 22}" r="12"/><circle class="ln s2" cx="190" cy="{y + 22}" r="4.5"/>')
        else:
            g.append(f'<rect class="ln s5" x="177" y="{y + 12}" width="26" height="20" rx="2"/><path class="ln s5 thin" d="M177 {y + 12}L190 {y + 24}L203 {y + 12}"/>')
        g.append(t(212, y + 27, text, f'lb {tc}'))
        g.append(f'<rect x="166" y="{y}" width="226" height="40" fill="transparent"/></g>')
        b.append(''.join(g))
    # the leader's claim
    b.append('<g data-p="claim">'
             '<circle class="ln s4 f4" cx="172" cy="152" r="10"/><path class="ln s4 f4" d="M157 186C157 170 162 164 172 164C182 164 187 170 187 186Z"/>'
             '<path class="ln s4 f8" d="M206 144H392V186H220L196 184L208 174Z" />'
             + t(299, 161, '“GDP is up, so everyone', 'lb sm', 'middle') + t(299, 179, 'has more goods!”', 'lb sm', 'middle') + '</g>')
    # after the pick: the car bill goes into the total
    b.append('<g data-p="added"><path class="ln flow3 bold" d="M166 26C146 26 150 110 132 128"/>'
             + t(146, 84, '✓', 'lb t3', 'middle') + '</g>')
    return svg('desk', 194, 'You, the officer, with three bills: a family buys a car, a car maker buys tyres, an old-age pension; a leader says GDP is up so everyone has more', b)


# ------------------------------------------------------------------ chain (part (i))
def chain():
    b = []
    boxes = [('tmaker', 8, 'Tyre maker', 's2 f2', 't2'), ('cmaker', 150, 'Car maker', 's6 f6', 't6'), ('family', 292, 'Family', 's3 f3', 't3')]
    for key, x, text, fc, tc in boxes:
        b.append(f'<g data-p="{key}"><rect class="ln {fc}" x="{x}" y="22" width="100" height="36" rx="7"/>' + t(x + 50, 46, text, f'lb {tc}', 'middle') + '</g>')
    b.append('<g data-p="a1">' + arrow(110, 40, 148, 40, 'ln s2') + t(129, 16, 'tyres', 'lb sm t2', 'middle') + '</g>')
    # the label "car" first; "car (tyres inside)" only after the student answers (no give-away before the ask)
    b.append('<g data-p="a2">' + arrow(252, 40, 290, 40, 'ln s6') + '<g data-p="a2lbl">' + t(271, 16, 'car', 'lb sm t6', 'middle') + '</g></g>')
    b.append('<g data-p="a2in">' + t(271, 16, 'car (tyres inside)', 'lb sm t6', 'middle') + '</g>')
    b.append('<g data-p="twice"><path class="ln s4 dash" d="M58 60V68H342V60"/>' + t(200, 86, 'Add the tyres too: counted twice ✗', 'lb r', 'middle') + '</g>')
    # transfer payments
    b.append('<g data-p="govt"><rect class="ln s1 f1" x="8" y="96" width="84" height="86" rx="8"/>' + t(50, 145, 'Govt', 'lb t1', 'middle') + '</g>')
    b.append('<g data-p="teacher"><rect class="ln s8 f8" x="292" y="96" width="100" height="36" rx="7"/>' + t(342, 120, 'Teacher', 'lb t8', 'middle') + '</g>')
    b.append('<g data-p="sal">' + arrow(94, 103, 290, 103, 'ln s1') + t(150, 120, '₹ salary', 'lb sm t1', 'middle') + '</g>')
    b.append('<g data-p="cls">' + arrow(290, 126, 94, 126, 'ln s8 dash') + t(240, 120, 'classes', 'lb sm t8', 'middle') + '</g>')
    b.append('<g data-p="old"><rect class="ln s5 f5" x="292" y="146" width="100" height="36" rx="7"/>' + t(342, 170, 'Old person', 'lb t5', 'middle') + '</g>')
    b.append('<g data-p="pen">' + arrow(94, 156, 290, 156, 'ln s5') + t(192, 150, '₹ old-age pension', 'lb sm t5', 'middle') + '</g>')
    b.append('<g data-p="none"><path class="ln s4 dash" d="M290 174H100"/>' + t(192, 192, 'nothing in return', 'lb sm r', 'middle') + '</g>')
    return svg('chain', 200, 'Tyre maker sells tyres to car maker, car maker sells car to family; government pays a teacher a salary for classes, and an old person a pension with nothing in return', b)


# ------------------------------------------------------------------ share (reason 1)
GDP0, POP0, GDP1, POP1 = 100, 100, 105, 107
EACH1 = GDP1 / POP1


def share():
    assert abs(GDP1 / GDP0 - 1.05) < 1e-9 and abs(POP1 / POP0 - 1.07) < 1e-9
    assert round(EACH1, 2) == 0.98 and EACH1 < 1            # per head falls by about 1.9%, "about two percent"
    base, k = 136, 0.85                                      # 100 -> 85 px
    b = []
    groups = [('0', 16, 'This year', GDP0, POP0, None, None), ('1', 214, 'Next year', GDP1, POP1, '+5%', '+7%')]
    for g, x0, title, gdp, pop, gp, pp in groups:
        b.append(f'<g data-p="y{g}">' + t(x0 + 82, 18, title, 'lb b', 'middle') + f'<path class="ln thin" d="M{x0} {base}H{x0 + 166}"/></g>')
        hg, hp = gdp * k, pop * k
        b.append(f'<g data-p="g{g}"><rect class="ln s7 f7" x="{x0 + 18}" y="{base - hg:.1f}" width="52" height="{hg:.1f}"/>'
                 + t(x0 + 44, base - hg - 6, str(gdp), 'lb t7', 'middle') + t(x0 + 44, base + 17, 'GDP', 'lb sm t7', 'middle')
                 + (t(x0 + 44, base - hg + 22, gp, 'lb sm t7', 'middle') if gp else '') + '</g>')
        b.append(f'<g data-p="p{g}"><rect class="ln s1 f1" x="{x0 + 96}" y="{base - hp:.1f}" width="52" height="{hp:.1f}"/>'
                 + t(x0 + 122, base - hp - 6, str(pop), 'lb t1', 'middle') + t(x0 + 122, base + 17, 'People', 'lb sm t1', 'middle')
                 + (t(x0 + 122, base - hp + 22, pp, 'lb sm t1', 'middle') if pp else '') + '</g>')
    b.append('<g data-p="h0">' + t(98, 178, 'Each gets 1', 'lb t3', 'middle') + '</g>')
    b.append('<g data-p="hq">' + t(296, 178, 'Each gets ?', 'lb', 'middle') + '</g>')
    b.append('<g data-p="h1">' + t(296, 178, f'105 ÷ 107 ≈ {EACH1:.2f} ↓', 'lb r', 'middle') + '</g>')
    return svg('share', 188, 'This year GDP 100 and people 100, each gets 1; next year GDP 105 and people 107, each gets about 0.98', b)


# ------------------------------------------------------------------ village (reason 2)
HOMES, RISE_LAKH = 100, 10
AVG = RISE_LAKH * 100000 // HOMES


def village():
    assert AVG == 10000
    b, cell, x0, y0 = [], 17, 10, 22
    homes = []
    rich = (0, 9)
    for r in range(10):
        for c in range(10):
            if (r, c) == rich: continue
            x, y = x0 + c * cell, y0 + r * cell
            homes.append(f'<path d="M{x + 2} {y + 15}V{y + 8}L{x + 8.5} {y + 2}L{x + 15} {y + 8}V{y + 15}Z"/>')
    b.append('<g data-p="homes" class="ln thin s1 f1">' + ''.join(homes) + '</g>')
    x, y = x0 + rich[1] * cell, y0 + rich[0] * cell
    b.append(f'<g data-p="home1"><path class="ln thin s1 f1" d="M{x + 2} {y + 15}V{y + 8}L{x + 8.5} {y + 2}L{x + 15} {y + 8}V{y + 15}Z"/></g>')
    b.append(f'<g data-p="rich"><circle class="glow" cx="{x + 8.5}" cy="{y + 9}" r="12" fill="none"/><path class="ln s7 f7 bold" d="M{x + 2} {y + 15}V{y + 8}L{x + 8.5} {y + 2}L{x + 15} {y + 8}V{y + 15}Z"/>'
             + t(290, 168, '1 home got', 'lb t7', 'middle') + t(290, 189, 'all ₹ 10 lakh', 'lb t7', 'middle') + '</g>')
    b.append('<g data-p="ttl">' + t(95, 15, '100 homes', 'lb sm', 'middle') + '</g>')
    b.append('<g data-p="inc">' + t(290, 22, 'Village income', 'lb', 'middle') + t(290, 43, '+ ₹ 10 lakh', 'lb', 'middle') + '</g>')
    b.append('<g data-p="same">' + t(290, 70, '99 homes:', 'lb t1', 'middle') + t(290, 91, 'income the same', 'lb t1', 'middle') + '</g>')
    b.append('<g data-p="avg">' + t(290, 119, 'Average per home', 'lb t3', 'middle') + t(290, 140, f'+ ₹ {AVG:,}', 'lb t3', 'middle') + '</g>')
    return svg('village', 198, 'A village of 100 homes; income rose by 10 lakh rupees, 99 homes the same, the average per home rose by 10,000 rupees, one home got all of it', b)


FIGS = {'desk': desk, 'chain': chain, 'share': share, 'village': village}

if __name__ == '__main__':
    out = {k: f() for k, f in FIGS.items()}
    for k, s in out.items():
        with open(os.path.join(HERE, f'fig_{k}.svg'), 'w') as fh: fh.write(s)
    print('ok:', ', '.join(f'{k} ({len(s)} chars)' for k, s in out.items()))
    if '--write' in sys.argv:
        p = os.path.join(HERE, 'lesson.json'); L = json.load(open(p))
        L.setdefault('figures', {}).update(out)
        with open(p, 'w') as fh: json.dump(L, fh, ensure_ascii=False, indent=1); fh.write('\n')
        print('written into lesson.json')
