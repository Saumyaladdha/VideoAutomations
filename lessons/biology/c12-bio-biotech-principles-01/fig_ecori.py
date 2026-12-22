#!/usr/bin/env python3
"""The two figures of the lesson, computed from the question's own sequence.

  strands   part (a): 5'-GAATTC-3' over 3'-CTTAAG-5', base under base, each base a coloured tile, the sugar-phosphate
            backbone along each strand, the four ends, and two reading arrows (upper: left to right, lower: right to left).
            The words "read 5'->3'" are parts of their own: they appear only after the student has read the lower strand.
  cut       part (b): the same site inside a longer DNA (the backbones run on past the six base pairs). The enzyme inspects
            the length (a running dashed line) and binds (an outline round the six base pairs, labelled EcoRI). Two
            students' cuts are drawn as dashed lines: Riya's, straight down after the first base pair, and Aman's,
            straight down the centre. Then the real cuts (between G and A on each strand), and the two pieces move apart
            and show their sticky ends.

Every position is computed from the sequence. The cut sites and the overhangs are checked before anything is drawn, and so
is the layout: no label, arrow or cut mark may lie on a base, on another label or outside the figure, in any state.

usage: python3 fig_ecori.py            check, write fig_strands.svg and fig_cut.svg
Standard library only."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
TOP = "GAATTC"                                     # 5' -> 3', left to right, as the paper prints it
LOW = "CTTAAG"                                     # 3' -> 5', left to right, as the paper prints it
COMP = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}
COL = {'G': 1, 'A': 3, 'T': 4, 'C': 7}             # palette numbers (figure-guide.md): G blue, A green, T crimson, C gold
W = 400
P, TW, TH = 40, 30, 32                             # pitch of the bases, tile width and height: a 10-unit gap between bases, room for a cut mark
ROW = 14                                           # the gap between the two strands: room for the path of the cut
BB = 7                                             # a backbone runs this far outside its row of bases
N = len(TOP)
X0 = (W - ((N - 1) * P + TW)) / 2                  # left edge of the first base: the six bases sit in the middle

# ---- the biology, checked
assert ''.join(COMP[b] for b in TOP) == LOW, 'the lower strand must be the complement, base under base'
assert LOW[::-1] == TOP, 'palindrome: the lower strand read 5\'->3\' equals the upper strand'
CUT_U = TOP.index('GA') + 1                        # the upper strand is cut after this many bases from the left (between G and A)
CUT_L = N - (LOW[::-1].index('GA') + 1)            # the lower strand, as printed: after this many bases from the left
assert (CUT_U, CUT_L) == (1, 5) and LOW[CUT_L - 1] + LOW[CUT_L] == 'AG'
OVER_U = TOP[CUT_U:CUT_L]                          # the single-stranded stretch of the right piece (upper strand), 5'->3'
OVER_L = LOW[CUT_U:CUT_L]                          # the single-stranded stretch of the left piece (lower strand), printed 3'->5'
assert OVER_U == 'AATT' and OVER_L[::-1] == 'AATT' and ''.join(COMP[b] for b in OVER_U) == OVER_L
# the two wrong cuts of the lesson: straight down after the first base pair, and straight down the centre
assert LOW[CUT_U - 1] + LOW[CUT_U] == 'CT', 'Riya: her lower cut lies between C and T'
assert TOP[N // 2 - 1] + TOP[N // 2] == 'AT' and LOW[N // 2 - 1] + LOW[N // 2] == 'TA', 'Aman: the centre of the palindrome'

bad = []
def ok(c, m):
    if not c: bad.append(m)

def tx(i): return X0 + P * i                       # left edge of base i (0 to 5)
def gap(i): return tx(i) + TW + (P - TW) / 2       # the middle of the gap after base i

# ---- the layout, checked: every label, arrow and cut mark registers the box it needs, with the states it is seen in
BOXES = {}                                         # figure -> [(name, x1, y1, x2, y2, states, kind)]
def box(fig, name, x1, y1, x2, y2, states, H, kind='mark'):
    ok(x1 >= 8 and x2 <= W - 8 and y1 >= 4 and y2 <= H - 4, f'{fig}: "{name}" leaves the figure ({x1:.0f},{y1:.0f} to {x2:.0f},{y2:.0f})')
    BOXES.setdefault(fig, []).append((name, x1, y1, x2, y2, set(states), kind))
def no_overlaps(fig, pad=7):
    """A label keeps `pad` units (6 px on a 360 px phone is about 7 units) from every other label, from every arrow or cut
    mark and from the DNA itself, in every state it is seen in. Two marks are kept apart the same way. (An arrow may touch
    the DNA: that is where it points.)"""
    B = BOXES.get(fig, [])
    for i, a in enumerate(B):
        for b in B[i + 1:]:
            if not (a[5] & b[5]) or 'text' not in (a[6], b[6]) and 'body' in (a[6], b[6]): continue
            if a[1] < b[3] + pad and b[1] < a[3] + pad and a[2] < b[4] + pad and b[2] < a[4] + pad:
                ok(False, f'{fig}: "{a[0]}" and "{b[0]}" touch in state {sorted(a[5] & b[5])}')

def tile(i, y, b, dx=0, dy=0):
    x = tx(i) + dx; y = y + dy; c = COL[b]
    return (f'<rect class="ln thin s{c} f{c}" x="{x:.1f}" y="{y:.1f}" width="{TW}" height="{TH}" rx="6"/>'
            f'<text class="lb t{c}" style="font-size:23px" x="{x + TW / 2:.1f}" y="{y + TH / 2 + 8:.1f}" text-anchor="middle">{b}</text>')

def label(fig, H, states, x, y, s, cls='lb', anchor='middle', size=19):
    w = len(s) * (9.4 if size >= 19 else 7.4)
    left = x - w / 2 if anchor == 'middle' else x if anchor == 'start' else x - w
    box(fig, s, left, y - size * 0.8, left + w, y + size * 0.25, states, H, 'text')
    return f'<text class="{cls}" x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}">{s}</text>'

def arrow(x1, x2, y, cls, head=9):
    """A straight reading arrow from x1 to x2 at height y, with its head at x2."""
    s = 1 if x2 > x1 else -1
    return (f'<path class="{cls} dr" pathLength="1" style="fill:none;stroke-width:3;stroke-linecap:round" d="M{x1:.1f} {y}H{x2 - s * 3:.1f}"/>'
            f'<path class="{cls}" style="fill:none;stroke-width:3;stroke-linecap:round;stroke-linejoin:round" d="M{x2 - s * head:.1f} {y - 6}L{x2:.1f} {y}L{x2 - s * head:.1f} {y + 6}"/>')

# ================================================================= figure 1: the two strands, as printed
def strands():
    F = 'strands'; H = 194; yu = 56; yl = yu + TH + ROW              # top of the upper and of the lower row of bases
    xa, xb = tx(0), tx(N - 1) + TW
    ALL = ('start', 'upper', 'both')                                 # as it starts · the upper arrow · both arrows and their words
    o = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="The two strands of the DNA sequence in the question, base under base, with their 5 prime and 3 prime ends">']
    # a soft glow behind the lower strand's 5' end, shown with the answer. It is drawn first, so it lies under the label, never on it
    o.append(f'<circle data-p="end5" cx="{xb + 30:.1f}" cy="{yl + TH / 2:.1f}" r="15" fill="rgba(255,213,79,.45)" stroke="#E0A800" stroke-width="2"/>')
    g = ['<g data-p="dna" data-on>']
    g.append(f'<path class="ln" d="M{xa - 10:.1f} {yu - BB}H{xb + 10:.1f}"/><path class="ln" d="M{xa - 10:.1f} {yl + TH + BB}H{xb + 10:.1f}"/>')   # the two sugar-phosphate backbones
    for i in range(N):
        cx = tx(i) + TW / 2
        g.append(f'<path class="ln thin dash" d="M{cx:.1f} {yu + TH}V{yl}"/>')                                                             # the hydrogen bonds of the base pair
        g.append(tile(i, yu, TOP[i])); g.append(tile(i, yl, LOW[i]))
    box(F, 'the DNA', xa - 10, yu - BB, xb + 10, yl + TH + BB, ALL, H, 'body')
    g.append(label(F, H, ALL, xa - 30, yu + TH / 2 + 7, '5′') + label(F, H, ALL, xb + 30, yu + TH / 2 + 7, '3′'))
    g.append(label(F, H, ALL, xa - 30, yl + TH / 2 + 7, '3′') + label(F, H, ALL, xb + 30, yl + TH / 2 + 7, '5′'))
    g.append('</g>'); o += g
    # the reading arrows: both run from the strand's own 5' end to its 3' end. Their words are separate parts.
    yA, yB = yu - BB - 16, yl + TH + BB + 16
    o.append(f'<g data-p="arrU">{arrow(xa, xb, yA, "s5")}</g>'); box(F, 'upper arrow', xa, yA - 6, xb, yA + 6, ('upper', 'both'), H)
    o.append(f'<g data-p="labU">{label(F, H, ("both",), (xa + xb) / 2, yA - 17, "read 5′→3′", "lb sm t5", size=15)}</g>')
    o.append(f'<g data-p="arrL">{arrow(xb, xa, yB, "s5")}{label(F, H, ("both",), (xa + xb) / 2, yB + 27, "read 5′→3′", "lb sm t5", size=15)}</g>')
    box(F, 'lower arrow', xa, yB - 6, xb, yB + 6, ('both',), H)
    o.append('</svg>'); no_overlaps(F)
    return ''.join(o)

# ================================================================= figure 2: the enzyme binds, cuts, the pieces part
EXT = 30                                           # the DNA runs on this far past the six base pairs: the site lies inside a longer DNA
def backbone(x1, x2, y): return f'<path class="ln" d="M{x1:.1f} {y}H{x2:.1f}"/>'

def piece(side, dx, dy, yu, yl):
    """One side of the cut DNA: 'L' = upper G, lower CTTAA · 'R' = upper AATTC, lower G. Returns (svg, the box it fills)."""
    up = [(i, TOP[i]) for i in (range(0, CUT_U) if side == 'L' else range(CUT_U, N))]
    lo = [(i, LOW[i]) for i in (range(0, CUT_L) if side == 'L' else range(CUT_L, N))]
    out = []
    ux1, ux2 = tx(up[0][0]) - 3, tx(up[-1][0]) + TW + 3
    lx1, lx2 = tx(lo[0][0]) - 3, tx(lo[-1][0]) + TW + 3
    if side == 'L': ux1 = lx1 = tx(0) - EXT
    else: ux2 = lx2 = tx(N - 1) + TW + EXT
    out.append(backbone(ux1 + dx, ux2 + dx, yu - BB + dy) + backbone(lx1 + dx, lx2 + dx, yl + TH + BB + dy))
    for i in sorted({i for i, _ in up} & {i for i, _ in lo}):
        cx = tx(i) + TW / 2 + dx
        out.append(f'<path class="ln thin dash" d="M{cx:.1f} {yu + TH + dy}V{yl + dy}"/>')
    for i, b in up: out.append(tile(i, yu, b, dx, dy))
    for i, b in lo: out.append(tile(i, yl, b, dx, dy))
    return ''.join(out), (ux1 + dx, yu - BB + dy, ux2 + dx, yu + TH + dy), (lx1 + dx, yl + dy, lx2 + dx, yl + TH + BB + dy)

def cut():
    F = 'cut'; H = 192; yu = 58; yl = yu + TH + ROW
    xa, xb = tx(0), tx(N - 1) + TW; fa, fb = xa - EXT, xb + EXT
    ym = (yu + TH + yl) / 2                         # between the two strands
    JOINED = ('scan', 'bound', 'students', 'cuts')  # the states in which the DNA is in one piece
    o = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="EcoRI binds its recognition sequence and cuts each strand between G and A, leaving sticky ends">']
    # the enzyme, behind the bases: an outline round its recognition sequence
    ey1, ey2 = yu - BB - 8, yl + TH + BB + 8
    o.append(f'<g data-p="enz"><rect class="s5 f5" style="stroke-width:2.4;fill-opacity:.55" x="{xa - 7:.1f}" y="{ey1}" width="{xb - xa + 14:.1f}" height="{ey2 - ey1}" rx="14"/>'
             + label(F, H, ('bound', 'students', 'cuts'), xb + 7, ey1 - 8, 'EcoRI', 'lb t5', 'end') + '</g>')
    # the DNA, joined
    g = ['<g data-p="joined" data-on>']
    g.append(backbone(fa, fb, yu - BB) + backbone(fa, fb, yl + TH + BB))
    for i in range(N):
        cx = tx(i) + TW / 2
        g.append(f'<path class="ln thin dash" d="M{cx:.1f} {yu + TH}V{yl}"/>')
        g.append(tile(i, yu, TOP[i])); g.append(tile(i, yl, LOW[i]))
    box(F, 'the DNA', fa, yu - BB, fb, yl + TH + BB, JOINED, H, 'body')
    g.append(label(F, H, JOINED, fa - 20, yu + TH / 2 + 7, '5′') + label(F, H, JOINED, fb + 20, yu + TH / 2 + 7, '3′')
             + label(F, H, JOINED, fa - 20, yl + TH / 2 + 7, '3′') + label(F, H, JOINED, fb + 20, yl + TH / 2 + 7, '5′'))
    g.append('</g>'); o += g
    # the enzyme inspecting the length of the DNA: a dashed line that runs along it
    o.append(f'<g data-p="scan"><path class="flow5" d="M{fa:.1f} {ey1 - 8}H{fb:.1f}"/></g>')
    # where the marks go: every cut mark runs down the middle of a gap between two bases, 3 units clear of both
    xu, xl, xc = gap(CUT_U - 1), gap(CUT_L - 1), gap(N // 2 - 1)
    for x in (xu, xl, xc): ok(all(not (tx(i) - 3 < x < tx(i) + TW + 3) for i in range(N)), 'a cut mark lies on a base')
    # two students' cuts, each a straight dashed line through both strands: Riya's after the first base pair (her upper cut
    # is right, her lower cut lies between C and T), Aman's down the centre of the palindrome
    for part, x, name in (('cutR', xu, 'Riya'), ('cutA', xc, 'Aman')):
        o.append(f'<g data-p="{part}"><path class="ln s2 dash" style="stroke-width:3" d="M{x:.1f} {ey1 - 6}V{ey2 + 6}"/>'
                 + label(F, H, ('students',), x, ey2 + 26, name, 'lb t2') + '</g>')
    # the real cut in the upper strand: between G and A. The arrow stands in the free space above the DNA.
    o.append(f'<g data-p="cutU"><path class="ray" d="M{xu:.1f} {ey1 - 24}V{ey1 - 8}"/><path class="arrow" d="M{xu - 7:.1f} {ey1 - 10}L{xu:.1f} {ey1 + 1}L{xu + 7:.1f} {ey1 - 10}Z"/>'
             f'<path class="ray dash" d="M{xu:.1f} {ey1 + 1}V{ym}"/></g>')
    box(F, 'upper cut arrow', xu - 7, ey1 - 24, xu + 7, ey1, ('cuts',), H)
    # the real cut in the lower strand, and the path of the whole cut between the two strands
    o.append(f'<g data-p="cutL"><path class="ray" d="M{xl:.1f} {ey2 + 24}V{ey2 + 8}"/><path class="arrow" d="M{xl - 7:.1f} {ey2 + 10}L{xl:.1f} {ey2 - 1}L{xl + 7:.1f} {ey2 + 10}Z"/>'
             f'<path class="ray dash" d="M{xl:.1f} {ey2 - 1}V{ym}H{xu:.1f}"/></g>')
    box(F, 'lower cut arrow', xl - 7, ey2, xl + 7, ey2 + 24, ('cuts',), H)
    # the two pieces, apart: the left one moves down and left, the right one up and right
    DX, DY = 8, 10
    pl, lu, ll = piece('L', -DX, DY, yu, yl); pr, ru, rl = piece('R', DX, -DY, yu, yl)
    for name, b in (('left piece, upper strand', lu), ('left piece, lower strand', ll), ('right piece, upper strand', ru), ('right piece, lower strand', rl)): box(F, name, *b, ('apart',), H, 'body')
    a = ['<g data-p="apart">', pl, pr]
    a.append(label(F, H, ('apart',), fa - 20 - DX, yu + TH / 2 + 7 + DY, '5′') + label(F, H, ('apart',), fa - 20 - DX, yl + TH / 2 + 7 + DY, '3′'))
    a.append(label(F, H, ('apart',), fb + 20 + DX, yu + TH / 2 + 7 - DY, '3′') + label(F, H, ('apart',), fb + 20 + DX, yl + TH / 2 + 7 - DY, '5′'))
    a.append('</g>'); o += a
    # the sticky ends: a bracket and a label on each single-stranded stretch, in the free space above and below it
    ox1, ox2 = tx(CUT_U), tx(CUT_L - 1) + TW       # the four unpaired bases, before the pieces move
    yb = yu - BB - DY - 9
    o.append(f'<g data-p="st1"><path class="ln thin s3" d="M{ox1 + DX:.1f} {yb + 5}V{yb}H{ox2 + DX:.1f}V{yb + 5}"/>' + label(F, H, ('apart',), (ox1 + ox2) / 2 + DX, yb - 8, 'sticky end', 'lb g') + '</g>')
    yb = yl + TH + BB + DY + 9
    o.append(f'<g data-p="st2"><path class="ln thin s3" d="M{ox1 - DX:.1f} {yb - 5}V{yb}H{ox2 - DX:.1f}V{yb - 5}"/>' + label(F, H, ('apart',), (ox1 + ox2) / 2 - DX, yb + 21, 'sticky end', 'lb g') + '</g>')
    o.append('</svg>'); no_overlaps(F)
    return ''.join(o)

FIGS = {'strands': strands(), 'cut': cut()}
assert not bad, bad

if __name__ == '__main__':
    for k, v in FIGS.items():
        open(os.path.join(HERE, f'fig_{k}.svg'), 'w', encoding='utf8').write(v)
        print(f'fig_{k}.svg', len(v), 'bytes')
    print('upper cut after base', CUT_U, '· lower cut after base', CUT_L, '· overhangs', OVER_U, '/', OVER_L)
    print('layout:', ', '.join(f'{k} {len(v)} boxes' for k, v in BOXES.items()), '· none touch, none leave the figure')
