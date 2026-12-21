#!/usr/bin/env python3
"""The three pictures of c12-math-integrals-01, built part by part (data-p names are what lesson.json shows / pulses).

  desk     Riya's desk in the exam hall, seen as she sees it (s01): the wooden desk top with her pencil (there from the start), the
           question paper with the claim, her wristwatch showing one minute to the hour, and the answer sheet with bubbles A B C D
  mirror   a wooden scale from a = 2 to b = 8 with two pins: x and its mirror 10 - x about 5, where a small mirror stands (the
           Reason's property; shown only after the two ask), and below it the tray of the common denominator, which the two
           numerator blocks fill only after the tiles ask (sum = 1)
  verdict  a pin board: the Assertion note and the Reason note, each stamped true, a thread with a tag "R gives A", and the answer
           strip with bubble A filled

Every coordinate is computed here. usage: python3 fig_integrals.py          writes fig_*.svg next to this file
                                          (make_lesson.py imports FIGS)"""
import math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
NAVY = '#1B2A4E'
C = {1: '#1F6FB2', 2: '#D97706', 3: '#1E8C5A', 4: '#C8384E', 5: '#7A4FB0', 6: '#0E8C8C', 7: '#B8860B', 8: '#C2459A'}   # the player's palette
def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(h, label, body, defs=''):
    return (f'<svg viewBox="0 0 400 {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}">'
            + (f'<defs>{defs}</defs>' if defs else '') + ''.join(body) + '</svg>')
def T(x, y, s, cls='lb', anchor='middle', extra=''): return f'<text class="{cls}" x="{f(x)}" y="{f(y)}" text-anchor="{anchor}"{extra}>{s}</text>'
def lin(i, stops, x2=0, y2=1):
    return (f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
            + ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>')
def rad(i, stops, cx=.35, cy=.3, r=.8):
    return (f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}">'
            + ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</radialGradient>')
def sheet(x0, y0, x1, y1, fold, fill, cls='ln thin', r=5):
    """A sheet of paper with its bottom right corner folded up."""
    return (f'<path class="{cls} dep" style="fill:{fill}" d="M{x0 + r} {y0}H{x1 - r}Q{x1} {y0} {x1} {y0 + r}V{y1 - fold}L{x1 - fold} {y1}H{x0 + r}'
            f'Q{x0} {y1} {x0} {y1 - r}V{y0 + r}Q{x0} {y0} {x0 + r} {y0}Z"/>'
            f'<path class="{cls}" style="fill:#D9E0EA" d="M{x1} {y1 - fold}L{x1 - fold} {y1}V{y1 - fold + 3}Q{x1 - fold} {y1 - fold} {x1 - fold + 3} {y1 - fold}Z"/>')

# ---------------------------------------------------------------- desk (opening, s01)
def desk():
    H = 104; b = []
    defs = (lin('desk-wood', [(0, '#FBEFCB'), (.55, '#F5E1AE'), (1, '#EBCD90')])
            + rad('desk-dial', [(0, '#FFFFFF'), (1, '#DDEFF0')], .4, .35, .75)
            + lin('desk-strap', [(0, '#3DB5B5'), (.5, '#0E8C8C'), (1, '#0A6B6B')], 1, 0)
            + lin('desk-pencil', [(0, '#FBD966'), (.5, '#F2B822'), (1, '#D99A06')], 1, 0))
    # the desk top: light wood with its grain and a knot; the pencil lies on it from the start
    rnd = random.Random(5); grain = ''
    for k in range(7):
        y = 12 + k * 13.5 + rnd.uniform(-2, 2); a = rnd.uniform(1.5, 4); x = 10
        d = f'M{x} {f(y)}'
        while x < 390:
            x2 = min(390, x + rnd.uniform(60, 95)); a = -a
            d += f'Q{f((x + x2) / 2)} {f(y + a)} {f(x2)} {f(y)}'; x = x2
        grain += f'<path fill="none" stroke="#C0902F" stroke-opacity=".42" stroke-width="1.1" stroke-linecap="round" d="{d}"/>'
    knot = ''.join(f'<ellipse cx="318" cy="36" rx="{f(rx)}" ry="{f(rx * .42)}" fill="none" stroke="#C99A3A" stroke-opacity=".38" stroke-width="1"/>' for rx in (3, 7, 11.5))
    px = 238
    pencil = (f'<g transform="rotate(-6 {px} 50)" class="dep">'
              f'<rect x="{px - 4}" y="12" width="8" height="7" rx="2.2" fill="#F29BB2" stroke="{NAVY}" stroke-width="1.2"/>'
              f'<rect x="{px - 4}" y="18" width="8" height="5.5" fill="#C3CBD6" stroke="{NAVY}" stroke-width="1.2"/>'
              f'<path d="M{px - 4} 23.5H{px + 4}V76L{px} 88L{px - 4} 76Z" fill="url(#desk-pencil)" stroke="{NAVY}" stroke-width="1.2" stroke-linejoin="round"/>'
              f'<path d="M{px - 4} 76Q{px - 2} 73.5 {px} 76Q{px + 2} 73.5 {px + 4} 76L{px} 88Z" fill="#F4D9B4" stroke="{NAVY}" stroke-width="1.2" stroke-linejoin="round"/>'
              f'<path d="M{px - 1.5} 83.5H{px + 1.5}L{px} 88Z" fill="{NAVY}"/>'
              f'<path d="M{px - 1.3} 26V73" fill="none" stroke="#FFF3B8" stroke-opacity=".8" stroke-width="1.3"/></g>')
    b.append('<g data-p="desk" data-on><rect class="ln thin s7" style="fill:url(#desk-wood)" x="3" y="3" width="394" height="98" rx="14"/>'
             + grain + knot
             + '<path fill="none" stroke="#A8740A" stroke-opacity=".3" stroke-width="3" stroke-linecap="round" d="M16 98.5H384"/>'
             + '<path fill="none" stroke="#FFFFFF" stroke-opacity=".65" stroke-width="2" stroke-linecap="round" d="M16 6H384"/>'
             + pencil + '</g>')
    # the question paper, slightly turned, stapled at the corner
    b.append('<g data-p="paper"><g transform="rotate(-3 78 52)">' + sheet(12, 13, 144, 91, 13, '#fff')
             + '<path fill="none" stroke="#8A94A6" stroke-width="1.8" stroke-linecap="round" d="M19 19.5l7 -2.5"/>'
             + '<path fill="none" stroke="#C9D3E0" stroke-width="1.2" d="M30 37H126"/>'
             + T(80, 31, 'Q · 1 mark', 'lb sm') + T(34, 77, '∫', 'lb', 'middle', ' style="font-size:34px"') + T(46, 52, '8', 'lb sm', 'start')
             + T(42, 87, '2', 'lb sm', 'start') + T(94, 64, '(…) dx', 'lb') + T(92, 84, '= 3 ?', 'lb t4') + '</g></g>')
    # her wristwatch: one minute to the hour (12:59), the last minute as a crimson sliver before 12
    cx, cy, r = 190, 37, 22
    def P(a, rr): return f'{f(cx + rr * math.sin(math.radians(a)))} {f(cy - rr * math.cos(math.radians(a)))}'
    ticks = ''.join(f'<path class="ln thin" d="M{P(a, r - (8 if a % 90 == 0 else 6))}L{P(a, r - 3)}"/>' for a in range(0, 360, 30))
    am = -6                                   # the minute hand: 59 minutes = 354 degrees
    ah = 30 * (12 + 59 / 60) % 360            # the hour hand at 12:59
    assert abs(ah - 29.5) < 1e-9 and (360 + am) / 6 == 59
    wedge = f'<path style="fill:{C[4]}" fill-opacity=".8" d="M{cx} {cy}L{P(am, r - 4)}A{r - 4} {r - 4} 0 0 1 {P(0, r - 4)}Z"/>'
    hands = (f'<path class="ln" d="M{cx} {cy}L{P(ah, 10)}"/><path class="ln" style="stroke-width:2.2" d="M{cx} {cy}L{P(am, 15.5)}"/>')
    strap = (f'<path class="ln thin" style="fill:url(#desk-strap)" d="M{cx - 11} {cy - 17}L{cx - 9} 7.5Q{cx - 9} 5 {cx - 6.5} 5H{cx + 6.5}Q{cx + 9} 5 {cx + 9} 7.5L{cx + 11} {cy - 17}Z"/>'
             f'<path class="ln thin" style="fill:url(#desk-strap)" d="M{cx - 11} {cy + 17}L{cx - 9} 73Q{cx - 9} 75.5 {cx - 6.5} 75.5H{cx + 6.5}Q{cx + 9} 75.5 {cx + 9} 73L{cx + 11} {cy + 17}Z"/>'
             f'<rect x="{cx - 6}" y="7.5" width="12" height="4.5" rx="1.5" fill="#E3E8EF" stroke="{NAVY}" stroke-width="1.1"/>'
             + ''.join(f'<circle cx="{cx}" cy="{yy}" r="1.3" fill="{NAVY}" fill-opacity=".65"/>' for yy in (64.5, 70)))
    b.append('<g data-p="clock"><g class="dep">' + strap
             + f'<rect x="{cx + r - .5}" y="{cy - 3.5}" width="5" height="7" rx="1.6" fill="#C3CBD6" stroke="{NAVY}" stroke-width="1.2"/>'
             + f'<circle class="ln s6" style="fill:url(#desk-dial);stroke-width:3.4" cx="{cx}" cy="{cy}" r="{r}"/></g>'
             + f'<circle fill="none" stroke="#9FC9C9" stroke-width="1" cx="{cx}" cy="{cy}" r="{r - 2.6}"/>'
             + ticks + wedge + hands + f'<circle class="t6" cx="{cx}" cy="{cy}" r="2.8"/>'
             + f'<path fill="none" stroke="#fff" stroke-opacity=".9" stroke-width="2.4" stroke-linecap="round" d="M{P(-68, r - 6.5)}A{r - 6.5} {r - 6.5} 0 0 1 {P(-36, r - 6.5)}"/>'
             + f'<rect x="{cx - 39}" y="80.5" width="78" height="16.5" rx="8" fill="#fff" fill-opacity=".85"/>'
             + T(cx, 93.5, '1 min left', 'lb sm t6') + '</g>')
    # the answer sheet: timing marks down its edge, the four bubbles; one letter = 1 mark
    xs = [290, 315, 340, 365]
    marks = ''.join(f'<rect x="257" y="{f(19 + k * 9.4)}" width="6" height="3.6" fill="{NAVY}"/>' for k in range(8))
    b.append('<g data-p="omr"><g transform="rotate(2 322 52)">' + sheet(251, 12, 392, 92, 11, '#fff') + marks
             + f'<path fill="none" stroke="{C[5]}" stroke-opacity=".35" stroke-width="1.2" d="M270 33H386M270 66H386"/>'
             + T(328, 28, 'Answer', 'lb sm t5')
             + ''.join(f'<circle class="ln thin s5 f5" cx="{x}" cy="49.5" r="10.5"/><circle fill="#fff" cx="{x}" cy="49.5" r="8"/>' + T(x, 55, L, 'lb sm t5') for x, L in zip(xs, 'ABCD'))
             + T(326, 82, '1 letter = 1 mark', 'lb sm t5') + '</g></g>')
    return svg(H, 'Riya&#39;s exam desk: the question paper with the claim that the integral equals 3, her wristwatch with one minute left, '
                  'and the answer sheet with bubbles A to D', b, defs)

# ---------------------------------------------------------------- mirror (Test the claim, s02 to s05)
A, B = 2, 8
X0, X1 = 40, 360
def X(v): return X0 + (v - A) * (X1 - X0) / (B - A)
XS = 3                                       # the sample point drawn on the line
assert A + B - XS == 7 and A + B - (A + B - XS) == XS
# the two integrands at x = 3: their widths in the common-denominator box
BOX0, BOXW = 30, 300
r1 = math.sqrt(10 - XS) / (math.sqrt(XS) + math.sqrt(10 - XS)); r2 = math.sqrt(XS) / (math.sqrt(XS) + math.sqrt(10 - XS))
assert abs(r1 + r2 - 1) < 1e-12              # the whole point of the lesson: (1) + (2) = 1
W1, W2 = BOXW * r1, BOXW * r2

def pin(x, y, n, gid):
    """A round-headed pin standing on the edge of the scale at (x, y), in palette colour n."""
    return (f'<path fill="none" stroke="{NAVY}" stroke-width="1.8" stroke-linecap="round" d="M{f(x)} {y}V{y - 9}"/>'
            f'<ellipse cx="{f(x + 2.5)}" cy="{y + 1.2}" rx="5" ry="1.6" fill="{NAVY}" fill-opacity=".18"/>'
            f'<circle cx="{f(x)}" cy="{y - 14}" r="7" fill="url(#{gid})" stroke="{C[n]}" stroke-width="1.6"/>'
            f'<ellipse cx="{f(x - 2.4)}" cy="{y - 16.6}" rx="2.2" ry="1.5" fill="#fff" fill-opacity=".85"/>')

def mirror():
    H = 170; b = []; y = 48                   # y = the top edge of the scale: the number line itself
    defs = (lin('mirror-wood', [(0, '#FBEBC0'), (.6, '#F3DDA4'), (1, '#E6C783')])
            + lin('mirror-glass', [(0, '#A9D6EE'), (.45, '#EEF8FD'), (.7, '#CDE8F6'), (1, '#9CCBE6')], 1, 1)
            + rad('mirror-b1', [(0, '#8CC2EC'), (.6, C[1]), (1, '#17568C')]) + rad('mirror-b2', [(0, '#FFC773'), (.6, C[2]), (1, '#A85B04')])
            + lin('mirror-g3', [(0, '#EAF8F0'), (1, '#C9EAD7')]) + lin('mirror-g5', [(0, '#F4EEFB'), (1, '#DCCDF1')])
            + lin('mirror-tray', [(0, '#E9EDF3'), (.35, '#F8FAFC'), (1, '#FFFFFF')]))
    # the number line as a wooden scale: a long tick and a number at every integer, short ticks at the tenths
    small = ''.join(f'<path stroke="{NAVY}" stroke-opacity=".55" stroke-width="{1.2 if k % 5 == 0 else .8}" d="M{f(X(A + k / 10))} {y + .8}v{7 if k % 5 == 0 else 4}"/>'
                    for k in range(0, (B - A) * 10 + 1) if k % 10)
    ticks = ''.join(f'<path class="ln thin" d="M{f(X(v))} {y}V{y + 11}"/>' + T(X(v), y + 29, str(v), 'lb') for v in range(A, B + 1))
    grain = ''.join(f'<path fill="none" stroke="#C99A3A" stroke-opacity=".28" stroke-width="1" d="M{X0 - 10} {y + dy}Q{X(4)} {y + dy + s} {X(5.5)} {y + dy}T{X1 + 10} {y + dy}"/>' for dy, s in ((17, 2.5), (27, -2)))
    b.append(f'<g data-p="nl"><rect class="ln thin dep" style="fill:url(#mirror-wood)" x="{X0 - 18}" y="{y}" width="{X1 - X0 + 36}" height="36" rx="5"/>'
             + grain + f'<path fill="none" stroke="#A8740A" stroke-opacity=".3" stroke-width="2.4" stroke-linecap="round" d="M{X0 - 14} {y + 34.4}H{X1 + 14}"/>'
             + small + ticks + f'<path class="ln" d="M{X0 - 16} {y}H{X1 + 16}"/></g>')
    b.append('<g data-p="ab">' + T(X(A), 106, 'a = 2', 'lb b') + T(X(B), 106, 'b = 8', 'lb b') + T(X(5), 106, 'a + b = 10', 'lb t7') + '</g>')
    # the mirror stands across the scale at 5 = (a + b)/2, seen a little from the side
    m = X(5)
    b.append(f'<g data-p="mid"><ellipse cx="{f(m + 4)}" cy="{y + 1}" rx="9" ry="2" fill="{NAVY}" fill-opacity=".16"/>'
             f'<path class="ln thin s7 dep" style="fill:url(#mirror-glass)" stroke-linejoin="round" d="M{f(m - 4.5)} {y}V13L{f(m + 4.5)} 5V{y - 8}Z"/>'
             f'<path fill="none" stroke="#fff" stroke-opacity=".9" stroke-width="1.5" stroke-linecap="round" d="M{f(m - 2)} 21L{f(m + 2)} 15M{f(m - 2)} 31L{f(m + 2)} 25"/>'
             f'<path class="ln dash s7" d="M{f(m)} {y}V{y + 11}"/></g>')
    x0 = X(XS); mx = X(A + B - XS)
    b.append(f'<g data-p="x">' + pin(x0, y, 1, 'mirror-b1') + T(x0 - 17, y - 9, 'x', 'lb t1 mth') + '</g>')
    tip = (mx - 7, y - 22)
    b.append(f'<g data-p="mx">' + pin(mx, y, 2, 'mirror-b2') + T(mx + 13, y - 9, '10 − x', 'lb t2', 'start')
             + f'<path class="ln s2 dash" fill="none" d="M{f(x0 + 6)} {y - 22}Q{f(m)} {y - 62} {f(tip[0])} {f(tip[1])}"/>'
             + f'<path class="t2" d="M{f(tip[0] + 1.5)} {f(tip[1] + 1)}l-12.5 -8l3.5 11.5Z"/></g>')
    # the shared denominator: an empty tray until the tiles ask is answered (no blocks before: they would show "= 1")
    yd = 120
    b.append(f'<g data-p="den"><rect class="ln thin dash" style="fill:url(#mirror-tray)" x="{BOX0}" y="{yd}" width="{BOXW}" height="40" rx="6"/>'
             + T(BOX0 + BOXW / 2, yd + 27, 'same denominator: √x + √(10−x)', 'lb') + '</g>')
    # after the answer: the two numerator blocks fill the tray exactly
    def block(x, w, n):
        return (f'<rect class="ln thin s{n} dep" style="fill:url(#mirror-g{n})" x="{f(x)}" y="{yd}" width="{f(w)}" height="40" rx="6"/>'
                f'<path fill="none" stroke="#fff" stroke-opacity=".9" stroke-width="2" stroke-linecap="round" d="M{f(x + 7)} {yd + 4.5}H{f(x + w - 7)}"/>'
                f'<path fill="none" stroke="{C[n]}" stroke-opacity=".28" stroke-width="2.6" stroke-linecap="round" d="M{f(x + 7)} {yd + 36.6}H{f(x + w - 7)}"/>')
    b.append('<g data-p="j1">' + block(BOX0, W1, 3) + T(BOX0 + W1 / 2, yd + 27, '√(10−x)', 'lb t3') + '</g>')
    b.append('<g data-p="j2">' + block(BOX0 + W1, W2, 5) + T(BOX0 + W1 + W2 / 2, yd + 27, '√x', 'lb t5') + '</g>')
    b.append(T(BOX0 + BOXW + 10, yd + 28, '= 1', 'lb g', 'start', ' data-p="one"'))
    return svg(H, 'A wooden scale from 2 to 8 with two pins: x and its mirror 10 minus x about 5, where a mirror stands. Below, the common denominator, '
                  'which the numerators of (1) and (2) fill exactly, so they add up to 1', b, defs)

# ---------------------------------------------------------------- verdict (The letter, s06)
def note(x0, y0, x1, y1, n, gid, rot, inner):
    """A paper note pinned at the middle of its top edge, turned a little; colour n."""
    cx = (x0 + x1) / 2
    return (f'<g transform="rotate({rot} {f(cx)} {y0 + 5})">' + sheet(x0, y0, x1, y1, 12, f'url(#{gid})', f'ln thin s{n}', 4) + inner
            + f'<ellipse cx="{f(cx + 2)}" cy="{y0 + 8.5}" rx="5" ry="2" fill="{NAVY}" fill-opacity=".22"/>'
            + f'<circle cx="{f(cx)}" cy="{y0 + 5}" r="5.2" fill="url(#verdict-p{n})" stroke="{NAVY}" stroke-width="1"/>'
            + f'<ellipse cx="{f(cx - 1.7)}" cy="{y0 + 3.2}" rx="1.7" ry="1.2" fill="#fff" fill-opacity=".9"/></g>')
def stamp(x, y, w, part):
    """'true' pressed on with a green rubber stamp."""
    return (f'<g data-p="{part}"><g transform="rotate(-7 {x} {y - 6})">'
            f'<rect x="{f(x - w / 2)}" y="{y - 19}" width="{w}" height="26" rx="6" fill="#E3F4EA" fill-opacity=".85" stroke="#14833F" stroke-width="2"/>'
            f'<rect x="{f(x - w / 2 + 3)}" y="{y - 16}" width="{w - 6}" height="20" rx="4" fill="none" stroke="#14833F" stroke-opacity=".45" stroke-width="1"/>'
            + T(x, y, '✓ true', 'lb g') + '</g></g>')

def verdict():
    H = 150; b = []
    defs = (lin('verdict-frame', [(0, '#D8A868'), (1, '#B98244')]) + lin('verdict-cork', [(0, '#F6E8CC'), (1, '#ECD7AE')], 1, 1)
            + lin('verdict-n6', [(0, '#EAF9F8'), (1, '#C5E9E7')]) + lin('verdict-n7', [(0, '#FFF8DF'), (1, '#F5E2A6')])
            + rad('verdict-p6', [(0, '#7ED3D3'), (.6, C[6]), (1, '#075A5A')]) + rad('verdict-p7', [(0, '#F3CF6A'), (.6, C[7]), (1, '#7A5905')])
            + rad('verdict-a8', [(0, '#E58CC8'), (.7, C[8]), (1, '#98307A')]))
    # the pin board: a wooden frame round cork (there from the start)
    rnd = random.Random(11)
    specks = ''.join(f'<circle cx="{f(rnd.uniform(12, 388))}" cy="{f(rnd.uniform(11, 139))}" r="{f(rnd.uniform(.6, 1.5))}" fill="{rnd.choice(["#B88E52", "#C9A46A", "#FFFFFF"])}" fill-opacity=".62"/>'
                     for _ in range(120))
    b.append('<g data-p="board" data-on><rect x="2" y="2" width="396" height="146" rx="10" fill="url(#verdict-frame)" stroke="#8B5E2B" stroke-width="1.6"/>'
             '<path fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="1.4" stroke-linecap="round" d="M12 4.6H388"/>'
             '<rect x="8" y="8" width="384" height="134" rx="5" fill="url(#verdict-cork)" stroke="#9C7240" stroke-width="1.2"/>' + specks + '</g>')
    b.append('<g data-p="ca">' + note(14, 14, 182, 86, 6, 'verdict-n6', -2, T(98, 41, 'Assertion (A)', 'lb sm t6') + T(60, 71, 'I = 3', 'lb t6')) + '</g>')
    b.append(stamp(136, 71, 66, 'ta'))
    b.append('<g data-p="cr">' + note(200, 14, 388, 86, 7, 'verdict-n7', 2, T(294, 41, 'Reason (R)', 'lb sm t7') + T(252, 71, 'a+b−x rule', 'lb t7')) + '</g>')
    b.append(stamp(343, 72, 66, 'tr'))
    # a thread from the Reason to the Assertion, with a tag tied to it
    b.append('<g data-p="link"><path class="ln s8" fill="none" d="M262 90Q190 128 124 97"/><path class="t8" d="M117 93.5l15 .5l-7.5 11Z"/>'
             '<path fill="none" stroke="#C2459A" stroke-width="1.4" d="M191 110V118"/>'
             '<path class="ln thin s8 dep" style="fill:#fff" d="M158 117H224Q230 117 230 123V136Q230 142 224 142H158Q152 142 152 136V123Q152 117 158 117Z"/>'
             + T(191, 136, 'R gives A', 'lb t8') + '</g>')
    # the answer strip: bubble A filled in
    xs = [314, 337, 358, 379]
    b.append('<g data-p="ans"><rect class="ln thin dep" style="fill:#fff" x="242" y="108" width="150" height="34" rx="6"/>'
             + T(249, 130.5, 'Answer', 'lb sm', 'start')
             + f'<circle cx="{xs[0]}" cy="125" r="11.5" fill="url(#verdict-a8)" stroke="{C[8]}" stroke-width="1.6"/>'
             + T(xs[0], 131, 'A', 'lb', 'middle', ' style="fill:#fff"')
             + ''.join(f'<circle class="ln thin" style="fill:#fff;stroke-opacity:.5" cx="{x}" cy="125" r="8.5"/>' + T(x, 130, L, 'lb sm', 'middle', ' style="fill-opacity:.5"') for x, L in zip(xs[1:], 'BCD'))
             + '</g>')
    return svg(H, 'A pin board with two notes: the Assertion, I = 3, stamped true; the Reason, the a+b−x rule, stamped true; a thread from R to A '
                  'with the tag R gives A; and the answer strip with bubble A filled: Answer (A)', b, defs)

FIGS = {'desk': desk(), 'mirror': mirror(), 'verdict': verdict()}

if __name__ == '__main__':
    for k, v in FIGS.items():
        p = os.path.join(HERE, f'fig_{k}.svg'); open(p, 'w', encoding='utf-8').write(v); print('wrote', p)
    print(f'x = {XS}: (1) = {r1:.3f}, (2) = {r2:.3f}, sum = {r1 + r2:.3f}')
