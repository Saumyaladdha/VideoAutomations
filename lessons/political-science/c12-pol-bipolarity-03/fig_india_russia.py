#!/usr/bin/env python3
"""Figures for c12-pol-bipolarity-03 (India and Russia after 1991), one per section, each built part by part.

  split    section 1: Riya and Aman (scene-kit busts) with the cards of their first facts, from the first scene; then a time
           line cut at December 1991 under them: Riya's card falls on the USSR side, Aman's on the Russia side
  worlds   section 2: the copy skeleton (opening line, 3 points of 2 marks, closing line); then three world orders to tap; then
           the multipolar world grows its parts: collective security (ring), talks not force (bubble), the UN (centre)
  gains    section 3: India and Russia, the agreements between them, India's gains from point 2
  twoway   section 4: the two-way street of point 3: what flows to India, what Russia gains

Colours kept through the lesson: India 1 (blue), Russia 2 (orange), as the sort bins of s09; USSR 5 (purple), India's gains 3 (green).
usage: python3 fig_india_russia.py          check and write fig_*.svg
       python3 fig_india_russia.py --write  also put them into lesson.json → figures
Standard library only."""
import json, math, os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'pipeline', 'tools'))
import scene as K   # the shared scene kit (busts for Riya and Aman)

HERE = os.path.dirname(os.path.abspath(__file__))
CW = {19: 8.0, 15: 6.4}          # generous width per character of the handwriting font (Caveat Brush), in viewBox units
MARGIN = 8


def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')


class Fig:
    def __init__(self, name, h, label):
        self.name, self.h, self.label, self.parts, self.boxes = name, h, label, [], []

    def text(self, x, y, s, cls='lb', anchor='middle', size=None, alt=False):
        """alt=True: a label that replaces another in the same place (swap), so it is not checked for overlap"""
        size = size or (15 if 'sm' in cls.split() else 19)
        w = len(s) * CW[size]
        x0 = x - w / 2 if anchor == 'middle' else (x if anchor == 'start' else x - w)
        self.boxes.append((s, x0, x0 + w, y - size * .8, y + size * .25, alt))
        a = '' if anchor == 'start' else f' text-anchor="{anchor}"'
        return f'<text class="{cls}" x="{f(x)}" y="{f(y)}"{a}>{s}</text>'

    def part(self, p, body, on=False, pick=None, extra=''):
        attrs = f' data-p="{p}"' + (' data-on' if on else '') + (f' data-pick="{pick}"' if pick else '') + extra
        self.parts.append(f'<g{attrs}>{body}</g>')

    def svg(self):
        return (f'<svg viewBox="0 0 400 {self.h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{self.label}">'
                + ''.join(self.parts) + '</svg>')

    def check(self):
        for s, x0, x1, y0, y1, _ in self.boxes:
            assert x0 >= MARGIN - .5 and x1 <= 400 - MARGIN + .5, f'{self.name}: "{s}" runs off the sides ({x0:.0f}..{x1:.0f})'
            assert y0 >= MARGIN - 4 and y1 <= self.h - MARGIN + 2, f'{self.name}: "{s}" runs off the top or bottom ({y0:.0f}..{y1:.0f})'
        for i, a in enumerate(self.boxes):          # no two labels overlap
            for b in self.boxes[i + 1:]:
                if not (a[5] or b[5]) and a[1] < b[2] and b[1] < a[2] and a[3] < b[4] and b[3] < a[4]:
                    raise AssertionError(f'{self.name}: labels "{a[0]}" and "{b[0]}" overlap')


def _head(x1, y1, x2, y2, cls='arrow', size=11):
    """an arrowhead at (x2, y2) pointing along (x1, y1) -> (x2, y2)"""
    a = math.atan2(y2 - y1, x2 - x1)
    p = [(x2, y2), (x2 - size * math.cos(a - .42), y2 - size * math.sin(a - .42)), (x2 - size * math.cos(a + .42), y2 - size * math.sin(a + .42))]
    return f'<path class="{cls}" d="M{f(p[0][0])} {f(p[0][1])}L{f(p[1][0])} {f(p[1][1])}L{f(p[2][0])} {f(p[2][1])}Z"/>'


def tick(x, y, s=1.0):
    return f'<path class="ln good" style="stroke-width:4" d="M{f(x)} {f(y)}l{f(7 * s)} {f(8 * s)}l{f(14 * s)} {f(-18 * s)}"/>'


# ------------------------------------------------------------------ split: Riya and Aman with their cards, then the time line
def split():
    F = Fig('split', 204, 'Riya and Aman with their first facts; then a time line cut at December 1991: India and the USSR before it, India and Russia after it')
    AX, CUT = 122, 200
    card = '<rect class="ln" style="fill:#FFFDF6" x="{x}" y="22" width="136" height="48" rx="8"/>'
    # the two students (scene kit busts), each with the note card of their first fact (neutral ink: no hint before the ask)
    F.part('riya', K.bust(34, 70, 16, hair='long', top=8, mood='smile') + card.format(x=60)
           + F.text(128, 42, 'Soviet aid:', 'lb sm') + F.text(128, 62, 'Bhilai plant', 'lb sm') + F.text(34, 88, 'Riya', 'lb sm t8'))
    F.part('aman', K.bust(226, 70, 16, hair='short', top=6, mood='smile') + card.format(x=252)
           + F.text(320, 42, 'More than 80', 'lb sm') + F.text(320, 62, 'agreements', 'lb sm') + F.text(226, 88, 'Aman', 'lb sm t6'))
    F.part('yes', tick(362, 30))
    # the two eras (soft bands), each with its name under the line: USSR purple, Russia orange (the sort bin's colour)
    F.part('before', f'<rect class="f5" x="18" y="98" width="{CUT - 24}" height="74" rx="10"/>' + F.text(106, 166, 'India + USSR', 'lb t5'))
    F.part('after', f'<rect class="f2" x="{CUT + 6}" y="98" width="{394 - CUT - 18}" height="74" rx="10"/>' + F.text(294, 166, 'India + Russia', 'lb t2'))
    F.part('axis', f'<path class="ln" d="M16 {AX}H378"/>'
           + f'<path class="ln" style="fill:var(--navy)" d="M386 {AX}l-12 -6v12z"/>')
    F.part('cut', f'<path class="ln s4 bold" d="M{CUT} 92l-6 12l12 12l-12 12l12 12l-12 12l12 12l-6 6"/>'
           + F.text(CUT, 192, 'December 1991', 'lb sm t4'))
    # each card drops onto its side of the cut (no year for Riya's fact: NCERT gives none; Aman's agreement is of 2001)
    F.part('rdot', f'<path class="ln thin s5" d="M128 72V{AX - 6}"/><circle class="ln s5 f5" cx="128" cy="{AX}" r="6"/>')
    F.part('adot', f'<path class="ln thin s2" d="M320 72V{AX - 6}"/><circle class="ln s2 f2" cx="320" cy="{AX}" r="6"/>' + F.text(320, 144, '2001', 'lb sm t2'))
    F.part('no', '<path class="ray" d="M62 24L194 68M62 68L194 24"/>' + F.text(128, 144, 'no marks here', 'lb sm r'))
    F.check(); return F


# ------------------------------------------------------------------ skeleton (section 2, first state of `worlds`) + worlds
def skeleton(F):
    """(labels alt=True: this state is swapped out before the world orders come in, so they never share the board)
    the shape of the copy, drawn as Sir starts it: opening line, three headed points of 2 marks, closing line"""
    F.part('sk1', '<rect class="ln" style="fill:#fff" x="40" y="8" width="320" height="30" rx="8"/>' + F.text(200, 28, 'Opening line', 'lb sm', alt=True))
    body = ''
    for i, x in enumerate((40, 150, 260)):
        body += (f'<rect class="ln s7 f7" x="{x}" y="50" width="100" height="50" rx="8"/>'
                 + F.text(x + 50, 70, f'Point {i + 1}', 'lb sm t7', alt=True) + F.text(x + 50, 90, '2 marks', 'lb sm t7', alt=True))
    F.part('sk2', body)
    F.part('sk3', '<rect class="ln" style="fill:#fff" x="40" y="112" width="320" height="30" rx="8"/>' + F.text(200, 132, 'Closing line', 'lb sm', alt=True))
    F.part('skg', '<rect class="glow" x="34" y="4" width="332" height="38" rx="10" style="fill:none;stroke:#F2C200;stroke-width:3"/>')


def worlds():
    F = Fig('worlds', 150, 'The shape of the copy; then three world orders: one superpower, two blocs, several powers; then the multipolar world with collective security, talks and the UN')
    skeleton(F)
    F.part('frame', '<path class="ln dash" d="M134 22V124M266 22V124"/>')
    # one superpower (pink): a big circle over four small ones
    body = '<circle class="ln s8 f8 dep" cx="68" cy="44" r="20"/>'
    for x in (30, 56, 82, 108):
        body += f'<path class="ln thin s8" d="M68 64L{x} 90"/><circle class="ln thin s8 f8" cx="{x}" cy="98" r="8"/>'
    body += F.text(68, 136, 'One superpower', 'lb sm t8') + '<rect x="4" y="18" width="126" height="126" fill="transparent"/>'
    F.part('w1', body, pick='one')
    # two blocs (crimson): two big circles facing each other, each leading two small ones
    body = ''
    for cx, kids in ((168, (148, 182)), (232, (218, 252))):
        body += f'<circle class="ln s4 f4 dep" cx="{cx}" cy="46" r="16"/>'
        for x in kids:
            body += f'<path class="ln thin s4" d="M{cx} 62L{x} 90"/><circle class="ln thin s4 f4" cx="{x}" cy="98" r="8"/>'
    body += '<path class="ln s4" d="M192 40l8 6l-8 6M208 40l-8 6l8 6"/>'
    body += F.text(200, 136, 'Two blocs', 'lb sm t4') + '<rect x="138" y="18" width="124" height="126" fill="transparent"/>'
    F.part('w2', body, pick='two')
    # several powers (teal): five equal circles in a ring
    body = ''
    for k in range(5):
        a = math.radians(-90 + 72 * k); x, y = 332 + 32 * math.cos(a), 72 + 32 * math.sin(a)
        body += f'<circle class="ln s6 f6 dep" cx="{f(x)}" cy="{f(y)}" r="11"/>'
    body += F.text(332, 136, 'Several powers', 'lb sm t6') + '<rect x="270" y="18" width="126" height="126" fill="transparent"/>'
    F.part('w3', body, pick='multi')
    F.part('g3', '<rect class="glow" x="276" y="20" width="114" height="126" rx="14" style="fill:none;stroke:#F2C200;stroke-width:3"/>')
    # the multipolar world, large, in place of the three small ones (shorter, so the copy below stays in view on a small phone)
    C, R = (200, 72), 48
    pts = [(C[0] + R * math.cos(math.radians(-90 + 72 * k)), C[1] + R * math.sin(math.radians(-90 + 72 * k))) for k in range(5)]
    body = ''.join(f'<circle class="ln s6 f6 dep" cx="{f(x)}" cy="{f(y)}" r="14"/>' for x, y in pts)
    F.part('big', body)
    F.part('mlab', F.text(322, 138, 'Multipolar world', 'lb t6', alt=True))
    F.part('ring', f'<circle class="flow7" cx="{C[0]}" cy="{C[1]}" r="{R}"/><path class="ln thin s7" d="M92 {C[1]}H{C[0] - R - 4}"/>'
           + F.text(14, 66, 'Collective', 'lb sm t7', 'start') + F.text(14, 84, 'security', 'lb sm t7', 'start'))
    F.part('talk', '<ellipse class="ln s1 f1" cx="322" cy="30" rx="64" ry="18"/><path class="ln s1 f1" d="M282 42l-16 14l26 -9z"/>'
           + F.text(322, 35, 'Talks, not force', 'lb sm t1'))
    F.part('un', f'<rect class="ln" style="fill:#fff" x="{C[0] - 22}" y="{C[1] - 14}" width="44" height="28" rx="6"/>' + F.text(C[0], C[1] + 6, 'UN', 'lb'))
    F.check(); return F


# ------------------------------------------------------------------ gains: India, Russia, the agreements, India's gains
# India blue (1) and Russia orange (2), the colours of the "India benefits" and "Russia benefits" boxes of the sort in s09
def pair(F, ind, rus, r):
    F.part('ind', f'<circle class="ln s1 f1 dep" cx="{ind[0]}" cy="{ind[1]}" r="{r}"/>' + F.text(ind[0], ind[1] + 6, 'India', 'lb t1'))
    F.part('rus', f'<circle class="ln s2 f2 dep" cx="{rus[0]}" cy="{rus[1]}" r="{r}"/>' + F.text(rus[0], rus[1] + 6, 'Russia', 'lb t2'))


def gains():
    F = Fig('gains', 142, 'India and Russia joined by more than 80 agreements; India gains on Kashmir, energy, terrorism information, Central Asia and China')
    ind, rus, r = (64, 40), (336, 40), 28
    pair(F, ind, rus, r)
    F.part('deal', f'<path class="ln bold" d="M{ind[0] + r + 2} {ind[1]}H{rus[0] - r - 2}"/>'
           + F.text(200, 30, 'More than 80 agreements', 'lb sm') + F.text(200, 60, 'Strategic Agreement, 2001', 'lb sm'))
    F.part('glab', '<path class="flow3" d="M46 110C38 96 42 84 54 74"/>'
           + '<path class="ln s3" style="fill:var(--c3)" d="M58 68l-11 6l9 7z"/>' + F.text(14, 128, 'India benefits', 'lb sm t3', 'start'))
    # s07: Aman's and Zoya's headings for the fact sit in the band the gains take later (swapped out in s08; alt: never shown together)
    for part, y, name, tc, top, hair, head in (('hA', 96, 'Aman:', 't6', 6, 'short', 'Strategic and political cooperation'),
                                               ('hZ', 126, 'Zoya:', 't8', 5, 'pony', 'Cooperation in defence, energy and science')):
        F.part(part, K.bust(24, y + 5, 9, hair=hair, top=top, mood='smile') + F.text(40, y, name, f'lb sm {tc}', 'start', alt=True)
               + F.text(78, y, head, 'lb sm', 'start', alt=True))
    F.part('xz', '<path class="ray" d="M76 121L296 126"/>')
    F.part('ta', tick(266, 94, .8))
    # the five gains in two rows, tight under the line (no empty band below them)
    rows = [(['Kashmir', 'Energy', 'Terrorism info'], 92), (['Central Asia', 'China balance'], 124)]
    k = 0
    for names, y in rows:
        x = 128
        for s in names:
            w = len(s) * CW[15] + 14; k += 1
            F.part(f'c{k}', f'<rect class="ln thin s3 f3" x="{f(x)}" y="{y - 15}" width="{f(w)}" height="26" rx="13"/>' + F.text(x + w / 2, y + 3, s, 'lb sm t3'))
            x += w + 8
        assert x - 8 <= 392, f'chip row at {y} runs off the side'
    F.check(); return F


# ------------------------------------------------------------------ twoway: what flows each way in point 3
def twoway():
    F = Fig('twoway', 206, 'A two-way street: oil, nuclear energy and the cryogenic rocket go to India; Russia gains a market for its arms')
    pair(F, (64, 104), (336, 104), 32)
    F.part('to_in', '<path class="flow1" d="M300 84C250 38 150 38 100 84"/>' + '<path class="ln s1" style="fill:var(--c1)" d="M98 86l4 -13l8 9z"/>')
    F.part('to_ru', '<path class="flow2" d="M100 124C150 170 250 170 300 124"/>' + '<path class="ln s2" style="fill:var(--c2)" d="M302 122l-4 13l-8 -9z"/>')
    F.part('q', F.text(200, 30, '?', 'lb t1', alt=True) + F.text(200, 192, '?', 'lb t2', alt=True))
    F.part('both', F.text(200, 110, 'Both sides gain', 'lb t3'))
    F.part('l_in', F.text(200, 26, 'Oil, nuclear energy, cryogenic rocket', 'lb sm t1'))
    F.part('l_ru', F.text(200, 192, 'Russia: a market for its arms', 'lb sm t2'))
    F.check(); return F


def main():
    figs = [split(), worlds(), gains(), twoway()]
    for F in figs:
        with open(os.path.join(HERE, f'fig_{F.name}.svg'), 'w') as fh: fh.write(F.svg())
        print('ok', F.name, len(F.svg()), 'bytes')
    if '--write' in sys.argv:
        p = os.path.join(HERE, 'lesson.json'); L = json.load(open(p))
        L['figures'] = {F.name: F.svg() for F in figs}
        json.dump(L, open(p, 'w'), ensure_ascii=False, indent=1); print('wrote figures into lesson.json')


if __name__ == '__main__':
    main()
