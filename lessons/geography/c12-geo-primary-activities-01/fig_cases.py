#!/usr/bin/env python3
"""The two cases as one schematic: what moves in each case (rules version 2: no clip-art, every shape carries the question's words).

Row 1 · Case 1 · Tenzin: plains <-> mountain pastures, the family and its sheep go up in summer and come back in winter.
Row 2 · Case 2 · Peter: a permanent farm of fenced parcels with only cattle; only the meat moves, to other countries.
The two names ("= nomadic herding", "= commercial livestock rearing") are separate parts with their own free space at the right of
each heading; they are shown only after the student has named the types.

parts: c1 (row 1, on from the start) · c2 (row 2, with the divider) · name1 · name2
usage: python3 fig_cases.py     writes fig_cases.svg (make_lesson.py reads it into figures.cases)
Colours: orange (2) Case 1, crimson (4) Case 2. Standard library only."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 400, 166
CH = 6.4            # width of one character of a small label (15 units), a safe upper estimate
GAP = 7.5           # 6 px on a 360 px phone, in units (the figure is about 330 px wide there)

boxes = []          # (name, x0, y0, x1, y1) of every label and box, to check that nothing touches
def label(name, x, y, text, cls, anchor='start'):
    w = len(text) * CH
    x0 = x if anchor == 'start' else x - w if anchor == 'end' else x - w / 2
    boxes.append((name, x0, y - 12, x0 + w, y + 4))
    return f'<text class="lb sm {cls}" x="{x}" y="{y}"' + (f' text-anchor="{anchor}"' if anchor != 'start' else '') + f'>{text}</text>'

def node(name, x0, y0, x1, y1, lines, c):
    """a box with one or two lines of the question's words inside"""
    out = f'<rect class="ln thin s{c} f{c}" x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" rx="6"/>'
    cx = (x0 + x1) / 2; n = len(lines); ys = [(y0 + y1) / 2 + 5] if n == 1 else [(y0 + y1) / 2 - 3, (y0 + y1) / 2 + 13]
    for t, y in zip(lines, ys):
        assert len(t) * CH + 8 <= x1 - x0, (name, t, 'does not fit in its box')
        out += f'<text class="lb sm" x="{cx:g}" y="{y:g}" text-anchor="middle">{t}</text>'
    boxes.append((name, x0, y0, x1, y1))
    return out

def arrow(xa, xb, y, c, dash=False):
    d = 1 if xb > xa else -1
    return (f'<path class="ln s{c}{" dash" if dash else ""}" d="M{xa} {y}H{xb - 8 * d}"/>'
            f'<path class="t{c}" d="M{xb} {y}l{-10 * d} -5v10z"/>')

P = []
# ---------- Case 1
c1 = label('head1', 10, 18, 'Case 1 · Tenzin', 'b')
c1 += node('plains', 10, 30, 84, 66, ['plains'], 2)
c1 += node('pastures', 262, 30, 390, 66, ['mountain pastures'], 2)
c1 += label('summer', 94, 45, 'summer', 't2') + arrow(142, 256, 40, 2)
c1 += label('winter', 94, 63, 'winter', 'b') + arrow(256, 142, 58, 2, dash=True)
c1 += label('sheep', 10, 84, 'the family moves with its sheep: food, clothing, shelter', 't2')
P.append(f'<g data-p="c1" data-on="">{c1}</g>')                # on from the start: the figure is never an empty frame
P.append(f'<g data-p="name1">{label("name1", 390, 18, "= nomadic herding", "g", "end")}</g>')
# ---------- Case 2
c2 = '<path class="ln thin dash" d="M10 94H390"/>' + label('head2', 10, 112, 'Case 2 · Peter', 'b')   # the divider comes with Case 2
c2 += node('farm', 10, 122, 202, 162, ['permanent farm · only cattle', 'divided into fenced parcels'], 4)
c2 += label('meat', 255, 136, 'meat, packed', 't4', 'middle') + arrow(208, 302, 144, 4)
c2 += node('abroad', 308, 122, 390, 162, ['other', 'countries'], 4)
P.append(f'<g data-p="c2">{c2}</g>')
P.append(f'<g data-p="name2">{label("name2", 390, 112, "= commercial livestock rearing", "g", "end")}</g>')

# ---------- nothing touches anything else: every pair of labels and boxes keeps the gap, and all stay inside the figure
for i, a in enumerate(boxes):
    assert a[1] >= 2 and a[3] <= W - 2 and a[2] >= 2 and a[4] <= H - 2, (a[0], 'leaves the figure')
    for b in boxes[i + 1:]:
        apart = a[3] + GAP <= b[1] or b[3] + GAP <= a[1] or a[4] + 2 <= b[2] or b[4] + 2 <= a[2]
        assert apart, (a[0], b[0], 'touch or overlap')
# the arrows run in the free lanes between the boxes and clear of the labels beside them
assert 94 + 6 * CH + GAP <= 142 and 84 + GAP <= 94 and 256 + 6 <= 262
assert 202 + 6 <= 208 and 302 + 6 <= 308 and 136 + 4 < 144 - 3

svg = (f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
       f'aria-label="Case 1: Tenzin\'s family moves with its sheep from the plains to the mountain pastures in summer and back in winter. '
       f'Case 2: Peter\'s permanent farm of fenced parcels has only cattle; its meat is packed and sent to other countries.">'
       + ''.join(P) + '</svg>')
open(os.path.join(HERE, 'fig_cases.svg'), 'w').write(svg)
print('fig_cases.svg', len(svg), 'chars · all checks pass')
