#!/usr/bin/env python3
"""Figures for c12-pol-bipolarity-03, rules version 2 (after the teachers' review of 21 December 2026).
Simplified from fig_india_russia.py: no student faces, no copy skeleton, no enlarged multipolar world.

  time     section 1: the three facts of the first ask as cards (none says whose aid or trade it was); then a time line cut
           at December 1991: two cards fall on the India + USSR side (no marks), one on the India + Russia side (marks)
  worlds   section 3: three world orders to tap: one superpower, two blocs, several powers
  gains    section 4: India and Russia joined by the agreements; then the five issues on which India benefits
  twoway   section 5: what goes to India, what Russia gains (unchanged)

Colours as before: India 1 (blue), Russia 2 (orange), the sort bins of s09; USSR 5 (purple), India's gains 3 (green).
usage: python3 fig_v2.py     check the labels and write fig_time.svg, fig_worlds.svg, fig_gains.svg, fig_twoway.svg
Standard library only."""
import math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fig_india_russia import Fig, CW, f, pair, twoway   # the same drawing helpers and the two-way figure


def time():
    # packed (178 high) so that at 360x640 the question and the three facts are both whole above the ask card
    F = Fig('time', 178, 'Three facts of the friendship; then a time line cut at December 1991: two facts fall on the India and USSR side, one on the India and Russia side')
    AX, CUT = 96, 250
    card = '<rect style="fill:#EEF1F6;stroke:none" x="{x}" y="10" width="104" height="48" rx="8"/>'
    # the three facts of the first ask: plain labels (no outline, so they do not look like buttons), equal gaps, no hint before the answer
    F.part('f1', card.format(x=12) + F.text(64, 30, 'Aid for Bhilai', 'lb sm') + F.text(64, 50, 'steel plant', 'lb sm'))
    F.part('f2', card.format(x=141) + F.text(193, 30, 'Trade in Indian', 'lb sm') + F.text(193, 50, 'currency', 'lb sm'))
    F.part('f3', card.format(x=270) + F.text(322, 30, 'More than 80', 'lb sm') + F.text(322, 50, 'agreements', 'lb sm'))
    # the two eras (soft bands), each with its name under the line: USSR purple, Russia orange
    F.part('before', f'<rect class="f5" x="12" y="78" width="{CUT - 20}" height="68" rx="10"/>' + F.text(127, 138, 'India + USSR', 'lb t5'))
    F.part('after', f'<rect class="f2" x="{CUT + 8}" y="78" width="{388 - CUT - 8}" height="68" rx="10"/>' + F.text(323, 138, 'India + Russia', 'lb t2'))
    F.part('axis', f'<path class="ln" d="M12 {AX}H376"/>' + f'<path class="ln" style="fill:var(--navy)" d="M386 {AX}l-12 -6v12z"/>')
    F.part('cut', f'<path class="ln s4 bold" d="M{CUT} 72l-6 12l12 12l-12 12l12 12l-12 12l12 12l-6 6"/>'
           + F.text(CUT, 164, 'December 1991', 'lb sm t4'))
    # each fact drops onto its side of the cut; the result labels have their own free space under the line
    F.part('d12', ''.join(f'<path class="ln thin s5" d="M{x} 60V{AX - 6}"/><circle class="ln s5 f5" cx="{x}" cy="{AX}" r="6"/>' for x in (64, 193)))
    F.part('no', F.text(128, 117, 'no marks here', 'lb sm r'))
    F.part('d3', f'<path class="ln thin s3" d="M322 60V{AX - 6}"/><circle class="ln s3 f3" cx="322" cy="{AX}" r="6"/>')
    F.part('yes', F.text(323, 117, 'marks here', 'lb sm t3'))
    F.check(); return F


def worlds():
    # shown after the answer of the terms ask: each picture explains one term of the book (the term, then what it means)
    F = Fig('worlds', 170, 'Three world orders: unipolar, one superpower; bipolar, two blocs; multipolar, several powers')
    F.part('frame', '<path class="ln dash" d="M134 22V150M266 22V150"/>')
    # one superpower (pink): a big circle over four small ones
    body = '<circle class="ln s8 f8 dep" cx="68" cy="44" r="20"/>'
    for x in (30, 56, 82, 108):
        body += f'<path class="ln thin s8" d="M68 64L{x} 90"/><circle class="ln thin s8 f8" cx="{x}" cy="98" r="8"/>'
    body += F.text(68, 132, 'Unipolar', 'lb t8') + F.text(68, 152, 'one superpower', 'lb sm t8')
    F.part('w1', body)
    # two blocs (crimson): two big circles facing each other, each leading two small ones
    body = ''
    for cx, kids in ((168, (148, 182)), (232, (218, 252))):
        body += f'<circle class="ln s4 f4 dep" cx="{cx}" cy="46" r="16"/>'
        for x in kids:
            body += f'<path class="ln thin s4" d="M{cx} 62L{x} 90"/><circle class="ln thin s4 f4" cx="{x}" cy="98" r="8"/>'
    body += '<path class="ln s4" d="M192 40l8 6l-8 6M208 40l-8 6l8 6"/>'
    body += F.text(200, 132, 'Bipolar', 'lb t4') + F.text(200, 152, 'two blocs', 'lb sm t4')
    F.part('w2', body)
    # several powers (teal): five equal circles in a ring
    body = ''
    for k in range(5):
        a = math.radians(-90 + 72 * k); x, y = 332 + 30 * math.cos(a), 66 + 30 * math.sin(a)
        body += f'<circle class="ln s6 f6 dep" cx="{f(x)}" cy="{f(y)}" r="11"/>'
    body += F.text(332, 132, 'Multipolar', 'lb t6') + F.text(332, 152, 'several powers', 'lb sm t6')
    F.part('w3', body)
    F.part('g3', '<rect class="glow" x="274" y="18" width="116" height="146" rx="14" style="fill:none;stroke:#F2C200;stroke-width:3"/>')
    F.check(); return F


def gains():
    F = Fig('gains', 174, 'India and Russia joined by more than 80 agreements; India benefits on Kashmir, energy, terrorism information, Central Asia and China')
    ind, rus, r = (64, 40), (336, 40), 28
    pair(F, ind, rus, r)
    F.part('deal', f'<path class="ln bold" d="M{ind[0] + r + 2} {ind[1]}H{rus[0] - r - 2}"/>'
           + F.text(200, 30, 'More than 80 agreements', 'lb sm') + F.text(200, 60, 'Strategic Agreement, 2001', 'lb sm'))
    F.part('glab', '<path class="flow3" d="M46 110C38 96 42 84 54 74"/>'
           + '<path class="ln s3" style="fill:var(--c3)" d="M58 68l-11 6l9 7z"/>' + F.text(14, 128, 'India benefits', 'lb sm t3', 'start'))
    rows = [(['Kashmir', 'Energy'], 92), (['Terrorism information'], 124), (['Central Asia', 'Balance with China'], 156)]
    k = 0
    for names, y in rows:
        x = 128
        for s in names:
            w = len(s) * CW[15] + 14; k += 1
            F.part(f'c{k}', f'<rect class="ln thin s3 f3" x="{f(x)}" y="{y - 15}" width="{f(w)}" height="26" rx="13"/>' + F.text(x + w / 2, y + 3, s, 'lb sm t3'))
            x += w + 8
        assert x - 8 <= 392, f'chip row at {y} runs off the side'
    F.check(); return F


def figures():
    return [time(), worlds(), gains(), twoway()]


if __name__ == '__main__':
    for F in figures():
        with open(os.path.join(HERE, f'fig_{F.name}.svg'), 'w') as fh: fh.write(F.svg())
        print('ok', F.name, len(F.svg()), 'bytes')
