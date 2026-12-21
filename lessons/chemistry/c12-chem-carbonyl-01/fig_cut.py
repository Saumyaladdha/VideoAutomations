"""Visual review v1, fix 3: the break mark on r3 (drastic oxidation).

usage (from the project root, after fig_r3.sh): python3 lessons/chemistry/c12-chem-carbonyl-01/fig_cut.py lessons/chemistry/c12-chem-carbonyl-01/fig_r3.svg
  Finds the C(=O)–CH3 bond of acetophenone (m1, bond-0 between atom 0 = CH3 and atom 1 = the C=O carbon) and adds two parts:
    cut   a short crimson break mark (two parallel strokes) across the middle of that bond: KMnO4 breaks it here;
    cutg  a soft glow on the same bond, shown with the mark and hidden when benzoic acid (m2) appears.
  Run again safely: an old cut/cutg is removed first. Standard library only."""
import math, re, sys

path = sys.argv[1]
svg = open(path, encoding='utf8').read()
svg = re.sub(r'<g data-p="cutg?">.*?</g>', '', svg, flags=re.S)
m = re.search(r'<g data-p="m1" transform="translate\(([-\d.]+) ([-\d.]+)\)">(.*?)</g>', svg, re.S)
tx, ty, body = float(m.group(1)), float(m.group(2)), m.group(3)
d = re.search(r"class='bond-0 atom-0 atom-1[^']*' d='M ([-\d.]+),([-\d.]+) L ([-\d.]+),([-\d.]+)'", body)
x0, y0, x1, y1 = (float(v) for v in d.groups())
x0, x1, y0, y1 = x0 + tx, x1 + tx, y0 + ty, y1 + ty
mx, my = (x0 + x1) / 2, (y0 + y1) / 2
L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L   # along the bond
px, py = -uy, ux                                                           # across the bond
h, g = 11, 3.2                                                             # half length of a stroke, half gap between the two
strokes = ''.join(
    f'<path class="ln s4" d="M{mx + s * g * ux - h * px:.1f} {my + s * g * uy - h * py:.1f}L{mx + s * g * ux + h * px:.1f} {my + s * g * uy + h * py:.1f}" '
    f'stroke="#C8384E" stroke-width="2.6" stroke-linecap="round" fill="none"/>' for s in (-1, 1))
glow = (f'<g data-p="cutg"><path class="glow" d="M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}" stroke="#FFD24A" stroke-width="7" '
        f'stroke-linecap="round" stroke-opacity=".7" fill="none"/></g>')
cut = f'<g data-p="cut">{strokes}</g>'
# the glow sits under the molecule, the mark on top
svg = svg.replace(m.group(0), glow + m.group(0), 1).replace('</svg>', cut + '</svg>')
open(path, 'w', encoding='utf8').write(svg)
print(f'cut {path} · bond ({x0:.1f},{y0:.1f})–({x1:.1f},{y1:.1f}) · mark at ({mx:.1f},{my:.1f})')
