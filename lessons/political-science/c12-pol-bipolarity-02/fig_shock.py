#!/usr/bin/env python3
"""The pictures for c12-pol-bipolarity-02 (Shock Therapy: the best way?), each drawn part by part.

  region   section 1, where and when: an accurate map (pipeline/tools/map.py, Natural Earth boundaries) of the Soviet Union
           as one block, which then breaks into its fifteen republics, coloured by group; Russia is named.
  switch   section 1, the situation: the socialist system (state industries, welfare) on the left, the capitalist system
           (private ownership, free trade) on the right, and Shock Therapy, the bolt that switched all at once.
  verdict  section 2, the verdict split in two: Shock Therapy -> ruin to the economies / disaster upon the people.
  gradual  section 3, the closing judgement as a daily-life picture: jumping down all at once, or taking the stairs.
  result   section 3, what actually happened: Economy (industries sold cheap, the ruble, real GDP 1989 vs 1999) and
           People (welfare destroyed, subsidies withdrawn, pushed into poverty).

Colours, kept the same in all three: state industries blue (1), market orange (2), welfare green (3), real GDP crimson (4),
people purple (5), ruble teal (6), Shock Therapy gold (7), sale tag pink (8).
The two GDP bars are a shape, not a scale: NCERT says only that Russia's real GDP in 1999 was below 1989; the lower bar is
drawn at 0.6 of the higher one (Russia's 1999 real GDP was a little under 60% of 1989's), and no number is written.

usage: python3 fig_shock.py            write fig_region.svg, fig_switch.svg, fig_verdict.svg, fig_result.svg, fig_gradual.svg
       python3 fig_shock.py --write    also put them into lesson.json as figures.region / switch / verdict / result / gradual
Standard library only (the map is drawn by pipeline/tools/map.py, never by hand)."""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PX = 7.1          # average width of one character of an 19-unit "lb" label (Caveat Brush), a little generous
PXS = 5.9         # the same for an "lb sm" (15-unit) label


def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')


class Fig:
    def __init__(self, name, h, aria):
        self.name, self.h, self.aria, self.out, self.labels = name, h, aria, [], []

    def add(self, s): self.out.append(s)

    def text(self, x, y, s, cls='lb', anchor='middle'):
        w = len(s) * (PXS if 'sm' in cls.split() else PX)
        x0 = x - w / 2 if anchor == 'middle' else (x - w if anchor == 'end' else x)
        self.labels.append((s, x0, x0 + w, y))
        return f'<text class="{cls}" x="{f(x)}" y="{f(y)}" text-anchor="{anchor}">{s}</text>'

    def svg(self):
        for s, a, b, y in self.labels:      # 8-unit margin for every label
            assert a >= 8 and b <= 392 and 16 <= y <= self.h - 8, (self.name, s, round(a), round(b), y)
        return (f'<svg viewBox="0 0 400 {self.h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{self.aria}">'
                + ''.join(self.out) + '</svg>')


def factory(x, y, w, h):
    """A factory: a sawtooth roof of three teeth, a chimney, two windows. (x, y) = top-left of the walls."""
    t = w / 3; tooth = h * 0.32
    roof = f'M{f(x)} {f(y)}' + ''.join(f'L{f(x + i * t)} {f(y - tooth)}L{f(x + (i + 1) * t)} {f(y)}' for i in range(3))
    walls = f'M{f(x)} {f(y)}V{f(y + h)}H{f(x + w)}V{f(y)}'
    cx = x + w - t * 0.55
    chim = f'M{f(cx)} {f(y - tooth * 0.4)}V{f(y - tooth * 1.9)}H{f(cx + t * 0.3)}V{f(y - tooth * 0.15)}'
    win = ''.join(f'<path class="ln thin s1" d="M{f(x + w * k)} {f(y + h * .3)}h{f(w * .16)}v{f(h * .28)}h{f(-w * .16)}Z"/>'
                  for k in (.14, .42))
    door = f'<path class="ln thin s1" d="M{f(x + w * .7)} {f(y + h)}v{f(-h * .45)}h{f(w * .16)}v{f(h * .45)}"/>'
    return (f'<path class="ln s1 f1 dep dr" pathLength="1" d="{walls}{roof}Z"/>'
            f'<path class="ln s1 f1 dr" pathLength="1" d="{chim}"/>' + win + door)


def person(x, y, k=1.0, cls='s5'):
    """A stick figure; (x, y) = centre of the head."""
    r = 5.5 * k
    return (f'<circle class="ln {cls} f5" cx="{f(x)}" cy="{f(y)}" r="{f(r)}"/>'
            f'<path class="ln {cls}" d="M{f(x)} {f(y + r)}v{f(17 * k)}M{f(x - 9 * k)} {f(y + r + 7 * k)}h{f(18 * k)}'
            f'M{f(x)} {f(y + r + 17 * k)}l{f(-7 * k)} {f(13 * k)}M{f(x)} {f(y + r + 17 * k)}l{f(7 * k)} {f(13 * k)}"/>')


def bolt(cx, cy, k=1.0):
    pts = [(9, -48), (-13, 0), (3, 0), (-7, 48), (19, -10), (3, -10), (17, -48)]
    d = 'M' + 'L'.join(f'{f(cx + k * px)} {f(cy + k * py)}' for px, py in pts) + 'Z'
    return f'<path class="ln s7 f7 dep" d="{d}"/>'


def arrow(x1, y1, x2, y2, cls='ln s7', head=9):
    import math
    a = math.atan2(y2 - y1, x2 - x1); L = head
    p1 = (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)); p2 = (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))
    return (f'<path class="{cls} dr" pathLength="1" d="M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}"/>'
            f'<path class="{cls}" d="M{f(p1[0])} {f(p1[1])}L{f(x2)} {f(y2)}L{f(p2[0])} {f(p2[1])}"/>')


# ---------------------------------------------------------------- 1. the situation
def fig_switch():
    F = Fig('switch', 226, 'The switch: the socialist system on the left, the capitalist system on the right, Shock Therapy in between')
    F.add('<g data-p="left">' + F.text(70, 24, 'Socialist system', 'lb') + factory(24, 62, 92, 40)
          + F.text(70, 124, 'State industries', 'lb t1') + '</g>')
    roof = '<path class="ln s3 f3 dr" pathLength="1" d="M20 158L70 132L120 158Z"/>'
    fam = person(46, 168, .8) + person(70, 166, .9) + person(94, 168, .8)
    F.add('<g data-p="wel">' + roof + fam + F.text(70, 218, 'Welfare', 'lb t3') + '</g>')
    F.add('<g data-p="bolt">' + arrow(132, 96, 266, 96, 'ln s7 bold', 11) + bolt(197, 104, .95)
          + F.text(197, 178, 'Shock Therapy', 'lb t7') + F.text(197, 200, 'all at once', 'lb t7') + '</g>')
    stall = ('<path class="ln s2 f2 dep dr" pathLength="1" d="M280 50H376L384 68H272Z"/>'
             + ''.join(f'<path class="ln thin s2" d="M{f(288 + 16 * i)} 50L{f(284 + 18 * i)} 68"/>' for i in range(6))
             + '<path class="ln s2" d="M282 68V104M374 68V104"/><path class="ln s2 f2" d="M286 86H370V104H286Z"/>')
    F.add('<g data-p="right">' + F.text(328, 24, 'Capitalist system', 'lb') + stall
          + F.text(328, 124, 'Private ownership', 'lb t2') + '</g>')
    crates = ''.join(f'<path class="ln s2 f2" d="M{f(x)} 164h28v26h-28Z M{f(x)} 164l28 26M{f(x + 28)} 164l-28 26"/>' for x in (292, 336))
    F.add('<g data-p="trade">' + crates + arrow(300, 152, 262, 152, 'ln s2', 7) + arrow(356, 152, 390, 152, 'ln s2', 7)
          + F.text(328, 218, 'Free trade', 'lb t2') + '</g>')
    return F.svg()


# ---------------------------------------------------------------- 2. the verdict, split in two
def fig_verdict():
    F = Fig('verdict', 156, 'Shock Therapy led to ruin to the economies and disaster upon the people')
    F.add('<g data-p="st">' + bolt(60, 70, .9) + F.text(62, 142, 'Shock Therapy', 'lb t7') + '</g>')
    F.add('<g data-p="eco">' + arrow(96, 62, 184, 40, 'ln s1', 9)
          + '<path class="ln s1 f1 dep dr" pathLength="1" d="M190 16H390V62H190Z"/>' + F.text(290, 46, 'Ruin to the economies', 'lb t1') + '</g>')
    F.add('<g data-p="ppl">' + arrow(96, 84, 184, 108, 'ln s5', 9)
          + '<path class="ln s5 f5 dep dr" pathLength="1" d="M190 86H390V132H190Z"/>' + F.text(290, 116, 'Disaster upon the people', 'lb t5') + '</g>')
    return F.svg()


# ---------------------------------------------------------------- 3. what actually happened
GDP_1989, GDP_1999 = 40.0, 40.0 * 0.6       # bar heights (shape only): 1999 below 1989


def fig_result():
    F = Fig('result', 200, 'What happened: industries sold cheap, the ruble fell, real GDP in 1999 below 1989; welfare destroyed, subsidies withdrawn, people pushed into poverty')
    F.add('<g data-on="">' + F.text(100, 22, 'Economy', 'lb t1') + F.text(300, 22, 'People', 'lb t5')
          + '<path class="ln thin dash" d="M200 10V192"/></g>')
    tag = ('<path class="ln s8 f8" d="M86 50l9 -8h32v20h-32Z"/><circle class="ln thin s8" cx="93" cy="52" r="2.5"/>'
           '<path class="ln thin s8" d="M78 40Q84 46 90 52"/>')
    F.add('<g data-p="fac">' + factory(16, 56, 60, 32) + tag + F.text(56, 104, 'Sold cheap', 'lb t8') + '</g>')
    coin = ('<circle class="ln s6 f6 dep" cx="156" cy="70" r="19"/><circle class="ln thin s6" cx="156" cy="70" r="13"/>')
    F.add('<g data-p="rub">' + coin + arrow(186, 52, 186, 92, 'ln s6 bold', 9) + F.text(160, 104, 'Ruble', 'lb t6') + '</g>')
    base = 172
    bars = (f'<path class="ln s4 f4 dr" pathLength="1" d="M46 {base}V{f(base - GDP_1989)}H84V{base}"/>'
            f'<path class="ln s4 f4 dr" pathLength="1" d="M118 {base}V{f(base - GDP_1999)}H156V{base}"/>'
            f'<path class="ln" d="M30 {base}H176"/>')
    F.add('<g data-p="gdp">' + F.text(100, 124, 'Real GDP', 'lb t4') + bars
          + F.text(65, 192, '1989', 'lb') + F.text(137, 192, '1999', 'lb') + '</g>')
    F.add('<g data-p="fam">' + person(262, 70, 1.05) + person(300, 66, 1.15) + person(338, 70, 1.05) + '</g>')
    broken = ('<path class="ln s3 f3 dash" d="M238 54L292 32L296 40L246 60Z"/>'
              '<path class="ln s3 f3 dash" d="M362 54L308 32L304 40L354 60Z"/>')
    F.add('<g data-p="wel">' + broken + F.text(300, 124, 'Welfare destroyed', 'lb t3')
          + F.text(300, 146, 'Subsidies withdrawn', 'lb t3') + '</g>')
    F.add('<g data-p="pov">' + arrow(300, 152, 300, 174, 'ln s5 bold', 10) + F.text(300, 192, 'Pushed into poverty', 'lb t5') + '</g>')
    return F.svg()


# ---------------------------------------------------------------- 4. the closing judgement, as a daily-life picture
def fig_gradual():
    """Jumping down in one go (Shock Therapy, gold) or taking the stairs (a gradual change, green)."""
    F = Fig('gradual', 140, 'Two ways down: jumping all at once from a ledge, or step by step down a staircase')
    F.add('<path class="ln" d="M16 110H384"/>')
    F.add('<g><path class="ln f7 dep" d="M24 110V44H112V110"/>' + person(60, 18, .75)
          + arrow(128, 44, 128, 104, 'ln s7 bold', 10) + F.text(96, 132, 'All at once', 'lb t7') + '</g>')
    steps, x, y = 'M216 44', 216, 44
    for i in range(4):
        x += 34; steps += f'H{f(x)}V{f(y + 16.5)}'; y += 16.5
    F.add('<g><path class="ln s3 f3 dep" d="' + steps + 'H216Z"/>' + person(232, 18, .75)
          + arrow(262, 36, 352, 86, 'ln s3', 8) + F.text(290, 132, 'Step by step', 'lb t3') + '</g>')
    return F.svg()


# A `draw` sits in the copy, outside the pinned figure box, where the player's figure classes (ln, lb, sN, fN, tN ...) do not
# reach: write the same styles inline so it looks like the pinned figures (as in accountancy c12-acc-partnership-basics-03).
C = {1: '#1F6FB2', 2: '#D97706', 3: '#1E8C5A', 4: '#C8384E', 5: '#7A4FB0', 6: '#0E8C8C', 7: '#B8860B', 8: '#C2459A'}
TINT = {1: '#DCEBF8', 2: '#FDEBD3', 3: '#DDF2E6', 4: '#FBE1E4', 5: '#ECE3F7', 6: '#D8F1F0', 7: '#FBF0CF', 8: '#F8DFEF'}
def inline(svg):
    import re
    def style(m):
        cl = m.group(1).split(); st = []
        if 'ln' in cl: st.append('fill:none;stroke:#1B2A4E;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round')
        if 'lb' in cl: st.append('font:400 19px var(--chalkf);fill:#1B2A4E')
        if 'sm' in cl: st.append('font-size:15px')
        if 'thin' in cl: st.append('stroke-width:1.6')
        if 'dash' in cl: st.append('stroke-dasharray:5 5;stroke-width:1.6;stroke-opacity:.7')
        for c in cl:
            if re.fullmatch(r'[sft][1-8]', c):
                n = int(c[1]); st.append({'s': f'stroke:{C[n]}', 'f': f'fill:{TINT[n]}', 't': f'fill:{C[n]}'}[c[0]])
        if 'bold' in cl: st.append('stroke-width:4')
        if 'dep' in cl: st.append('filter:drop-shadow(0 2px 2.5px rgba(27,42,78,.22))')
        return f'class="{m.group(1)}"' + (f' style="{";".join(st)}"' if st else '')
    return re.sub(r'class="([^"]*)"', style, svg)


# ---------------------------------------------------------------- 0. where and when: the map
# The fifteen republics of the USSR (NCERT: "Russia was only one of the fifteen republics that together constituted the USSR").
# Present-day borders of the fifteen countries are the borders of the republics. No pins: only whole countries are shaded.
REPUBLICS = {                                # group on the map: (colour, members)
    'Russia': (1, ['Russia']),
    'Central Asia': (2, ['Kazakhstan', 'Uzbekistan', 'Turkmenistan', 'Kyrgyzstan', 'Tajikistan']),
    'Baltic': (6, ['Estonia', 'Latvia', 'Lithuania']),
    'West': (7, ['Ukraine', 'Belarus', 'Moldova']),
    'Caucasus': (5, ['Georgia', 'Armenia', 'Azerbaijan']),
}
MAP_BBOX = '17,34,180,79'                    # west, south, east, north: the Baltic coast to the Bering Sea, wide and short
MAP_TEXT = '20'                              # size of the two names shown (Soviet Union, Russia), large enough for a small phone


def fig_region():
    """The map. Parts: c_soviet_union + lab_c_soviet_union (the union as one crimson block), then c_russia, c_central_asia,
    c_baltic, c_west, c_caucasus (the fifteen republics in five colours) and lab_c_russia. The other names
    (lab_c_central_asia ...) are in the file but the lesson never shows them: Sir names only the Soviet Union and Russia."""
    every = [m for _, mem in REPUBLICS.values() for m in mem]
    assert len(every) == len(set(every)) == 15, every
    spec = [f'Soviet Union={"+".join(every)}:4']
    spec += [(name if mem == [name] else f'{name}={"+".join(mem)}') + f':{col}' for name, (col, mem) in REPUBLICS.items()]
    root = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
    out = os.path.join(HERE, 'fig_region.svg')
    r = subprocess.run([sys.executable, os.path.join(root, 'pipeline', 'tools', 'map.py'), '--bbox', MAP_BBOX, '--countries', ','.join(spec),
                        '--shade', '--labels', '--pick', 'none', '--max-height', '240', '--text', MAP_TEXT, '--out', out], cwd=root, capture_output=True, text=True)
    print(r.stdout.strip()); sys.stderr.write(r.stderr)
    assert r.returncode == 0 and 'all checks passed' in r.stdout + r.stderr, 'map.py failed its checks'
    return open(out, encoding='utf-8').read().strip()


def main():
    figs = {'region': fig_region(), 'switch': fig_switch(), 'verdict': fig_verdict(), 'result': fig_result(), 'gradual': inline(fig_gradual())}
    assert GDP_1999 < GDP_1989        # the copy: Russia's real GDP in 1999 was below what it was in 1989
    for k, s in figs.items():
        open(os.path.join(HERE, f'fig_{k}.svg'), 'w').write(s)
        print(f'fig_{k}.svg', len(s), 'chars')
    if '--write' in sys.argv:
        p = os.path.join(HERE, 'lesson.json'); L = json.load(open(p))
        L['figures'] = figs
        json.dump(L, open(p, 'w'), ensure_ascii=False, indent=1); open(p, 'a').write('\n')
        print('figures written into lesson.json')


if __name__ == '__main__':
    main()
