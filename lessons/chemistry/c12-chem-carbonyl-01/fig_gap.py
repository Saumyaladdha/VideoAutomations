#!/usr/bin/env python3
"""Lesson-local last step for the reaction figures (21 Dec 2026, figures rule): the conditions written over the arrow sit
8 px clear of the arrow and its head at 360 wide (a subscript used to touch the arrowhead).
usage (from the project root): python3 lessons/chemistry/c12-chem-carbonyl-01/fig_gap.py <fig.svg> [<fig.svg>…]
Moves the last line over the arrow so that its baseline is LIFT units above the arrow; lines above it move by the same amount. Safe to run twice."""
import re, sys
LIFT = 15.0
for path in sys.argv[1:]:
    svg = open(path, encoding='utf8').read()
    m = re.search(r'<g data-p="a1">(.*?)</g>', svg, re.S); g = m.group(1)
    ay = float(re.search(r'<path d="M[\d.]+ ([\d.]+)H', g).group(1))
    ys = [float(y) for y in re.findall(r'<text class="t8" x="[\d.]+" y="([\d.]+)"', g)]
    over = [y for y in ys if y < ay]
    if not over: continue
    d = (ay - LIFT) - max(over)
    if abs(d) > 0.05:
        assert min(over) + d - 14 >= 2, 'the conditions would leave the figure at the top'
        g2 = re.sub(r'(<text class="t8" x="[\d.]+" y=")([\d.]+)(")', lambda k: k.group(1) + (f'{float(k.group(2)) + d:.1f}' if float(k.group(2)) < ay else k.group(2)) + k.group(3), g)
        svg = svg[:m.start(1)] + g2 + svg[m.end(1):]; open(path, 'w', encoding='utf8').write(svg)
    print(path.split('/')[-1], 'conditions', LIFT, 'above the arrow')
