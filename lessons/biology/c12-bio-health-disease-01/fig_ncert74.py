#!/usr/bin/env python3
"""Figure `ncert74` for c12-bio-health-disease-01: NCERT Class 12 Biology, Figure 7.4 "Structure of an antibody molecule" (page 135),
with our parts on top. The picture itself is NCERT's, unaltered, from

    python3 pipeline/tools/ncert.py svg BIO12L 7 7.4 --max 640       (an <svg viewBox="0 0 640 500"> holding the picture as part `art`)

and is only cropped with the viewBox: "0 38 640 380" (height 0.59 of the width). The crop drops the two letters C and the last part of
the stems; N and the s-s marks stay as printed and are never mentioned. The root <svg> carries style="overflow:hidden" because the
player's stylesheet sets `.tank svg{overflow:visible}`, which would otherwise draw the cropped-off picture outside the figure.

usage: python3 lessons/biology/c12-bio-health-disease-01/fig_ncert74.py            # checks, writes fig_ncert74.svg
       python3 lessons/biology/c12-bio-health-disease-01/fig_ncert74.py --write    # ... and puts the SVG into lesson.json → figures.ncert74

Coordinates (picture units, 640 x 500) were measured on the picture's pixels (colour masks of each chain, dark ink of each printed label):
  printed label ink: "Antigen binding site" left 32..221 x 55..74, right 390..580 x 51..69; "Light chain" 69..125 x 241..277;
  "Heavy chain" 96..209 x 368..387. Their pointers start at (81, 78), (532, 83), (120, 246) and (214, 377).
  NCERT's unlabelled pointer: the vertical line x = 400 from y = 275 to y = 365, under the right light chain.
  Chains (22 units wide): centre lines below. The stems are x = 270..291 and 331..351.

Parts, in the order Sir uses them:
  art              NCERT's picture (on)
  m1, m2, m3, m4   plates in the picture's own grey over NCERT's printed labels (on from the first frame; they stay), so a hidden
                   label leaves no visible box; each label part brings its own white card when it is shown
  tS               "Antigen-binding site" written on a card over m1 and over m2
  h1, h2           an outline on the left and on the right heavy chain
  tH               "Heavy chain" written on m4
  l1, l2           an outline on the left and on the right light chain
  tL               "Light chain" written on m3, and a second "Light chain" on its own card at the lower end of NCERT's unlabelled pointer
No tap targets. No P, Q, R.
Colour pass (figure-guide.md, "Colour"): only our layers are coloured, NCERT's picture is unchanged. The same colours as fig_antibody.py:
heavy chain colour 1 (blue: outline s1, card f1 + s1, label t1), light chain colour 5 (purple), antigen-binding site colour 3 (green).
The label cards carry the dep shadow so they stand off the picture; the grey plates m1..m4 stay as they are.
"""
import json, math, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
VB = (0, 38, 640, 380)                       # the crop
FS = 25                                      # label size, picture units (at least 15 x 640 / 400 = 24)
NAVY_EDGE = '#8a93a3'

# ---------------- measured geometry (picture units)
# heavy chains: top of the arm (end of the blue part), the bend, the foot of the stem (below the crop)
HL = [(135.4, 99.7), (280.5, 250.5), (280.5, 470.0)]
HR = [(485.6, 101.6), (341.0, 251.2), (341.0, 470.0)]
# light chains: outer end (the zigzag tip) and lower end of the red part
LL = [(96.3, 136.7), (227.1, 266.8)]
LR = [(523.0, 140.0), (392.0, 270.0)]
HALF = 11.0                                  # half the width of a chain
GAP = 3.5                                    # the outline runs this far outside the chain's edge
PRINTED = {'abs_l': (32, 55, 221, 74), 'abs_r': (390, 51, 580, 69), 'light': (69, 241, 125, 277), 'heavy': (96, 368, 209, 387)}
POINTER_STARTS = {'abs_l': (81, 78), 'abs_r': (532, 83), 'light': (120, 246), 'heavy': (214, 377)}
LOOSE = ((400.0, 275.0), (400.0, 365.0))     # NCERT's pointer with no label

# ---------------- cards (x0, y0, x1, y1): each covers the printed label and holds the large one
CARDS = {'m1': (28, 51, 225, 77), 'm2': (386, 47, 584, 73), 'm3': (54, 236, 127, 282), 'm4': (91, 363, 213, 391)}
# the picture's grey around each card, sampled on the PNG 3 to 4 units outside the card's edges (round review 1, screen fix 4)
GREY = {'m1': '#cacace', 'm2': '#c8c8cc', 'm3': '#d0d0d3', 'm4': '#d2d2d3'}
CARD2 = (370, 366, 478, 393)                 # the second "Light chain", at the lower end of the loose pointer (part of tL)

f1 = lambda x: f'{x:.1f}'
P = lambda p: f'{f1(p[0])} {f1(p[1])}'
def unit(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); return (dx / L, dy / L)
add = lambda p, d, s=1.0: (p[0] + s * d[0], p[1] + s * d[1])
nrm = lambda d: (-d[1], d[0])
def meet(p, d, q, e):
    den = d[0] * e[1] - d[1] * e[0]; t = ((q[0] - p[0]) * e[1] - (q[1] - p[1]) * e[0]) / den; return add(p, d, t)

def outline(pts, r):
    """closed outline at distance r around a polyline with square ends and mitred bends"""
    segs = [(pts[k], unit(pts[k], pts[k + 1])) for k in range(len(pts) - 1)]
    def side(sg):
        out = [add(add(pts[0], segs[0][1], -GAP), nrm(segs[0][1]), sg * r)]
        for k in range(len(segs) - 1):
            (a, d), (b, e) = segs[k], segs[k + 1]
            out.append(meet(add(a, nrm(d), sg * r), d, add(b, nrm(e), sg * r), e))
        out.append(add(add(pts[-1], segs[-1][1], GAP), nrm(segs[-1][1]), sg * r)); return out
    A, B = side(1), side(-1)
    return 'M' + 'L'.join(P(p) for p in A + B[::-1]) + 'Z'

def card(b, c):
    """a label card in the part's colour c: soft fill fc, edge sc, a soft depth shadow"""
    return f'<rect class="f{c} s{c} dep" x="{b[0]}" y="{b[1]}" width="{b[2] - b[0]}" height="{b[3] - b[1]}" rx="5" stroke-width="1.6"/>'
def plate(k):
    b = CARDS[k]; return f'<rect x="{b[0]}" y="{b[1]}" width="{b[2] - b[0]}" height="{b[3] - b[1]}" fill="{GREY[k]}"/>'
def text(lines, b, c, size=FS, lead=None):
    """lines of a label, centred in card b"""
    lead = lead or size * 0.9; cx = (b[0] + b[2]) / 2; cy = (b[1] + b[3]) / 2
    base0 = cy + (0.24 if len(lines) == 1 else 0.30) * size - lead * (len(lines) - 1) / 2   # one line: the descenders (g) need room below
    return ''.join(f'<text class="lb t{c}" style="font-size:{size}px" x="{f1(cx)}" y="{f1(base0 + k * lead)}" text-anchor="middle">{t}</text>' for k, t in enumerate(lines))

def picture():
    """NCERT's picture as the tool gives it: the <image> element with data-p="art" data-on"""
    out = subprocess.run([sys.executable, os.path.join(ROOT, 'pipeline', 'tools', 'ncert.py'), 'svg', 'BIO12L', '7', '7.4', '--max', '640'],
                         capture_output=True, text=True, cwd=ROOT, check=True).stdout
    assert out.startswith('<svg viewBox="0 0 640 500"'), 'ncert.py did not return the 640 x 500 picture'
    img = re.search(r'<image data-p="art" data-on[^>]*/>', out).group(0)
    return img

def build(img):
    R = HALF + GAP; hi = lambda c: f'class="s{c}" style="fill:none;stroke-width:4.5"'
    parts = [img]
    parts += [f'<g data-p="{k}" data-on>{plate(k)}</g>' for k in CARDS]
    parts.append(f'<g data-p="h1"><path {hi(1)} d="{outline(HL, R)}"/></g>')
    parts.append(f'<g data-p="h2"><path {hi(1)} d="{outline(HR, R)}"/></g>')
    parts.append(f'<g data-p="l1"><path {hi(5)} d="{outline(LL, R)}"/></g>')
    parts.append(f'<g data-p="l2"><path {hi(5)} d="{outline(LR, R)}"/></g>')
    parts.append(f'<g data-p="tS">{card(CARDS["m1"], 3)}{text(["Antigen-binding site"], CARDS["m1"], 3)}{card(CARDS["m2"], 3)}{text(["Antigen-binding site"], CARDS["m2"], 3)}</g>')
    parts.append(f'<g data-p="tH">{card(CARDS["m4"], 1)}{text(["Heavy chain"], CARDS["m4"], 1)}</g>')
    parts.append(f'<g data-p="tL">{card(CARDS["m3"], 5)}{text(["Light", "chain"], CARDS["m3"], 5, lead=21)}{card(CARD2, 5)}{text(["Light chain"], CARD2, 5)}</g>')
    return (f'<svg viewBox="{" ".join(str(v) for v in VB)}" style="overflow:hidden" xmlns="http://www.w3.org/2000/svg" role="img" '
            'aria-label="Figure 7.4 of the NCERT textbook: a Y-shaped molecule made of four coloured chains">' + ''.join(parts) + '</svg>')

def check(svg):
    bad = []; ok = lambda c, m: None if c else bad.append(m)
    x0, y0, w, h = VB; ok(h / w < 0.6, f'the crop is {h / w:.3f} of the width (must be under 0.6)')
    inner = lambda b, m=0: b[0] >= x0 + m and b[2] <= x0 + w - m and b[1] >= y0 + m and b[3] <= y0 + h - m
    pad = 1.5
    for k, name in (('m1', 'abs_l'), ('m2', 'abs_r'), ('m3', 'light'), ('m4', 'heavy')):
        c, t = CARDS[k], PRINTED[name]
        ok(c[0] <= t[0] - pad and c[1] <= t[1] - pad and c[2] >= t[2] + pad and c[3] >= t[3] + pad, f'{k} does not cover the printed label {name}')
        ok(inner(c, 4), f'{k} is outside the crop')
        sx, sy = POINTER_STARTS[name]
        inside = c[0] <= sx <= c[2] and c[1] <= sy <= c[3]
        ok(not inside or name == 'light', f'{k} hides the start of the pointer of {name}')
    # m3: the pointer of "Light chain" starts inside the printed word; the card may cover only its first few units
    sx, sy = POINTER_STARTS['light']; cover = (CARDS['m3'][2] - sx) * math.sqrt(2)
    ok(cover < 12, f'm3 hides {cover:.0f} units of the light-chain pointer'); print(f'm3 covers the first {cover:.0f} units of the light-chain pointer (it starts inside the printed word)')
    ok(CARD2[1] - LOOSE[1][1] >= 0 and CARD2[1] - LOOSE[1][1] <= 2 and CARD2[0] < LOOSE[0][0] < CARD2[2], 'the second "Light chain" card is not at the lower end of the loose pointer')
    ok(CARD2[0] - 351 >= 15 and inner(CARD2, 4), 'the second "Light chain" card is too near the right stem or outside the crop')
    # outlines must not run into the label cards
    for name, pts in (('h1', HL), ('h2', HR), ('l1', LL), ('l2', LR)):
        R = HALF + GAP
        for c in list(CARDS.values()) + [CARD2]:
            for k in range(len(pts) - 1):
                a, b = pts[k], pts[k + 1]
                for j in range(101):
                    q = (a[0] + (b[0] - a[0]) * j / 100, a[1] + (b[1] - a[1]) * j / 100)
                    dx = max(c[0] - q[0], 0, q[0] - c[2]); dy = max(c[1] - q[1], 0, q[1] - c[3])
                    if math.hypot(dx, dy) < R + 3: ok(False, f'outline {name} runs into a card {c}'); break
    # the two heavy outlines stay apart between the stems
    gap = (HR[1][0] - HL[1][0]) - 2 * (HALF + GAP); ok(gap >= 10, f'the two heavy outlines are only {gap:.1f} apart'); print(f'stem outlines {gap:.1f} units apart')
    ok(FS >= 24, 'labels under 24 units')
    ok(not re.search(r'>(P|Q|R)<', svg), 'no P, Q, R on this picture'); ok('data-pick' not in svg, 'no tap targets on this picture')
    ok(not re.search(r'<script|\son\w+\s*=|javascript:|<foreignObject|href\s*=\s*["\']https?:', svg, re.I), 'forbidden content in the SVG')
    names = [x for m in re.findall(r'data-p="([^"]+)"', svg) for x in m.split()]
    ok(names == ['art', 'm1', 'm2', 'm3', 'm4', 'h1', 'h2', 'l1', 'l2', 'tS', 'tH', 'tL'], f'parts: {names}')
    on = re.findall(r'data-p="([^"]+)" data-on', svg); ok(on == ['art', 'm1', 'm2', 'm3', 'm4'], f'parts on at the start: {on}')
    start = re.sub(r'<g data-p="t[SHL]">.*?</g>', '', svg); ok(not re.search(r'>[^<]*(chain|site)[^<]*<', start, re.I), 'a name is visible at the start')
    if bad:
        print('\nFAILED:'); [print('  ', b) for b in bad]; sys.exit(1)
    print('all checks passed')

if __name__ == '__main__':
    svg = build(picture()); check(svg)
    with open(os.path.join(HERE, 'fig_ncert74.svg'), 'w') as f: f.write(svg + '\n')
    print('wrote', os.path.join(HERE, 'fig_ncert74.svg'), f'({len(svg)} characters)')
    if '--write' in sys.argv:
        lp = os.path.join(HERE, 'lesson.json'); L = json.load(open(lp)); L.setdefault('figures', {})['ncert74'] = svg
        json.dump(L, open(lp, 'w'), ensure_ascii=False, indent=1); print('figures.ncert74 written into', lp)
