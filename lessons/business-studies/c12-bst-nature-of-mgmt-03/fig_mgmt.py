#!/usr/bin/env python3
"""The five board figures of c12-bst-nature-of-mgmt-03, each built part by part (data-p) in the order Sir names things.

  meera  the opening picture: Meera the manager, her team of four, the heaters her company sells
  copy   one point on the exam copy: heading, two or three sentences, example; the 2-mark bracket (built by Sir; the bracket is the surprise)
  goal   four people pulling in their own directions, the target (the goals), then all arrows on the target; a success meter
  day    the five functions as chips, the "again and again, together" loop, a manager's day (pick: when is he controlling?)
  orgs   a school, a hospital, a party office and a business firm (sort: economic, social, political); one neutral gold so no colour hints at a bin
  world  India and Japan with the same five functions, the way differs in a line vs a circle (a draw in the copy, after the answer)

Colours (figure-guide.md): the five functions keep 1 blue, 2 orange, 3 green, 5 purple, 6 teal in `day` and `world`.
usage: python3 fig_mgmt.py          write fig_<name>.svg for the render check
       imported by make_lesson.py   FIGS = {name: svg}
Standard library only."""
import math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
W = 400


def svg(h, label, body):
    return f'<svg viewBox="0 0 {W} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}">' + ''.join(body) + '</svg>'


def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')


def arrow(x1, y1, x2, y2, cls, head=9):
    """A line from (x1, y1) to (x2, y2) with a filled head at the end, in the stroke class cls (s1..s8)."""
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - head * math.cos(a), y2 - head * math.sin(a)
    lx, ly = bx + head * .5 * math.sin(a), by - head * .5 * math.cos(a)
    rx, ry = bx - head * .5 * math.sin(a), by + head * .5 * math.cos(a)
    fill = cls.replace('s', 't', 1)
    return (f'<path class="ln {cls}" d="M{f(x1)} {f(y1)}L{f(bx)} {f(by)}"/>'
            f'<path class="{fill}" d="M{f(x2)} {f(y2)}L{f(lx)} {f(ly)}L{f(rx)} {f(ry)}Z"/>')


# ------------------------------------------------------------ copy: one point of the exam copy
def fig_copy():
    H = 176; b = []
    b.append('<g data-p="pg" data-on><rect class="ln thin" x="20" y="8" width="268" height="160" rx="6" style="fill:#fff"/>'
             '<path class="ln thin s4" d="M46 8V168"/></g>')
    # the heading (printed in the question)
    b.append('<g data-p="head"><rect class="ln s1 f1" x="56" y="18" width="220" height="30" rx="5"/>'
             '<text class="lb t1" x="66" y="39">(i) Heading</text><text class="lb sm t1" x="170" y="39">printed</text>'
             '</g>')
    # what is written under it: the sentences and the example (one tappable area)
    b.append('<g data-p="sent">' + ''.join(f'<path class="ln s3 dr" pathLength="1" d="M60 {y}H{x}"/>' for y, x in ((66, 270), (82, 262), (98, 214)))
             + '<text class="lb sm t3" x="222" y="103">2–3 lines</text></g>')
    b.append('<g data-p="ex"><rect class="ln s2 f2" x="56" y="114" width="220" height="44" rx="5"/>'
             '<text class="lb t2" x="66" y="142">Example</text></g>')
    # the bracket: the 2 marks sit under the heading
    b.append('<g data-p="mk"><path class="ln s7 bold" d="M296 58H306V158H296"/>'
             '<text class="lb t7" x="314" y="104">2 marks</text><text class="lb sm t7" x="314" y="126">× 3 = 6</text></g>')
    return svg(H, 'One point on the exam copy: heading, two or three lines, an example', b)


# ------------------------------------------------------------ goal: many people, one target
PEOPLE = [(40, 40, 1), (40, 120, 3), (110, 166, 5), (150, 22, 6)]   # x, y of the head, colour
SCAT = [(96, 16), (30, 196), (184, 204), (214, 12)]                # where each one pulls on his own


def person(x, y, c):
    return (f'<circle class="ln s{c} f{c}" cx="{x}" cy="{y}" r="9"/>'
            f'<path class="ln s{c} f{c}" d="M{x - 13} {y + 30}Q{x - 13} {y + 12} {x} {y + 12}Q{x + 13} {y + 12} {x + 13} {y + 30}Z"/>')


def fig_meera():
    """The opening picture: Meera (pink), her team of four (the colours of `goal`), and what the company sells: heaters (crimson, as the target)."""
    H = 170; b = []
    b.append('<g data-p="mee" class="dep"><g transform="translate(62 34) scale(1.6)">' + person(0, 0, 8) + '</g>'
             '<text class="lb t8" x="62" y="112" text-anchor="middle">Meera</text>'
             '<text class="lb sm t8" x="62" y="132" text-anchor="middle">manager</text></g>')
    team = [(140, 1), (180, 3), (220, 5), (260, 6)]
    b.append('<g data-p="team" class="dep">' + ''.join(person(x, 56, c) for x, c in team)
             + '<text class="lb sm" x="200" y="112" text-anchor="middle">her team</text></g>')
    hx, hy = 312, 40
    fins = ''.join(f'<path class="ln thin s4" d="M{hx + 13 + j * 12} {hy + 8}V{hy + 52}"/>' for j in range(5))
    b.append(f'<g data-p="heat" class="dep"><rect class="ln s4 f4" x="{hx}" y="{hy}" width="74" height="60" rx="8"/>{fins}'
             f'<path class="ln s4" d="M{hx + 10} {hy + 60}V{hy + 68}M{hx + 64} {hy + 60}V{hy + 68}"/>'
             f'<text class="lb t4" x="{hx + 37}" y="{hy + 92}" text-anchor="middle">heaters</text></g>')
    b.append('<path data-p="team" class="ln thin" d="M20 150H380"/>')
    return svg(H, 'Meera, a manager, her team of four, and the heaters her company sells', b)


def fig_goal():
    H = 214; TX, TY = 318, 96; b = []
    b.append('<g data-p="ppl" class="dep">' + ''.join(person(x, y, c) for x, y, c in PEOPLE) + '</g>')
    # each one in his own direction (dashed)
    sc = []
    for (x, y, c), (ex, ey) in zip(PEOPLE, SCAT):
        sc.append(arrow(x + 18, y + 14, ex, ey, f's{c}').replace('class="ln ', 'class="ln dash ', 1))
    b.append('<g data-p="sc">' + ''.join(sc) + '</g>')
    # the target: the organisation's basic goals
    b.append(f'<g data-p="tgt" class="dep"><circle class="ln s4 f4" cx="{TX}" cy="{TY}" r="42"/><circle class="ln s4" cx="{TX}" cy="{TY}" r="27" style="fill:#fff"/>'
             f'<circle class="ln s4 f4" cx="{TX}" cy="{TY}" r="12"/><text class="lb t4" x="{TX}" y="{TY - 50}" text-anchor="middle">Goals</text></g>')
    b.append(f'<text data-p="hx" class="lb sm t4" x="{TX}" y="{TY + 62}" text-anchor="middle">5,000 heaters</text>')
    # all efforts on the target
    un = []
    for x, y, c in PEOPLE:
        x1, y1 = x + 18, y + 14; a = math.atan2(TY - y1, TX - x1)
        un.append(arrow(x1, y1, TX - 44 * math.cos(a), TY - 44 * math.sin(a), f's{c}'))
    b.append('<g data-p="un">' + ''.join(un) + '</g>')
    # success = how far the goals are achieved: a meter under the target
    MX, MY, MW = 236, 186, 156
    b.append(f'<g data-p="bar"><rect class="ln thin" x="{MX}" y="{MY}" width="{MW}" height="16" rx="8" style="fill:#fff"/>'
             f'<rect class="f3" x="{MX + 2}" y="{MY + 2}" width="{round(MW * .72)}" height="12" rx="6"/>'
             f'<text class="lb sm t3" x="{MX - 6}" y="{MY + 14}" text-anchor="end">success</text></g>')
    return svg(H, 'Four people working towards the organisation\'s goals', b)


# ------------------------------------------------------------ day: the five functions and a manager's day
FUN = [('Plan', 1), ('Organise', 2), ('Staff', 3), ('Direct', 5), ('Control', 6)]


def fig_day():
    H = 228; b = []; cw, gap, x0, y0 = 70, 6, 13, 10
    for i, (t, c) in enumerate(FUN):
        x = x0 + i * (cw + gap)
        b.append(f'<g data-p="c{i + 1}"><rect class="ln s{c} f{c}" x="{x}" y="{y0}" width="{cw}" height="32" rx="7"/>'
                 f'<text class="lb sm t{c}" x="{x + cw / 2}" y="{y0 + 22}" text-anchor="middle">{t}</text></g>')
    # again and again, all together: the loop back from Control to Plan
    xr, xl = x0 + 4 * (cw + gap) + cw / 2, x0 + cw / 2
    b.append(f'<g data-p="loop"><path class="ln s7 bold dr" pathLength="1" d="M{f(xr)} 46C{f(xr)} 80 {f(xl)} 80 {f(xl)} 52"/>'
             f'<path class="t7" d="M{f(xl)} 44L{f(xl - 6)} 55L{f(xl + 6)} 55Z"/>'
             f'<text class="lb t7" x="200" y="96" text-anchor="middle">together, again and again</text></g>')
    # one day of a manager
    b.append('<g data-p="tl"><path class="ln" d="M30 148H370"/><text class="lb sm" x="200" y="126" text-anchor="middle">One day of a manager</text></g>')
    T = [('m', 70, 'Morning', 'plans next month', 'Planning', 1), ('a', 200, 'Afternoon', 'recruits staff', 'Staffing', 3), ('e', 330, 'Evening', "checks output", 'Controlling', 6)]
    for k, x, t, what, fn, c in T:
        icon = {'m': f'<path class="ln s7 f7" d="M{x - 13} 148A13 13 0 0 1 {x + 13} 148Z"/>',
                'a': f'<circle class="ln s7 f7" cx="{x}" cy="148" r="11"/>',
                'e': f'<circle class="ln s1 f1" cx="{x}" cy="148" r="11"/><circle cx="{x + 6}" cy="143" r="9" style="fill:#fff"/>'}[k]
        b.append(f'<g data-p="{k}" data-pick="{k}">{icon}<text class="lb sm" x="{x}" y="178" text-anchor="middle">{t}</text>'
                 f'<text class="lb sm" x="{x}" y="196" text-anchor="middle">{what}</text>'
                 f'<rect x="{x - 60}" y="132" width="120" height="70" fill="transparent"/></g>')
        b.append(f'<text data-p="k{k}" class="lb sm t{c}" x="{x}" y="218" text-anchor="middle">= {fn}</text>')
    return svg(H, 'The five functions of management and one day of a manager', b)


# ------------------------------------------------------------ orgs: every organisation, India and Japan
def building(k, x, c, name, roof):
    """A small building 70 wide, base at y 96; roof: 'tri', 'flat', 'flag' or 'chim'."""
    y0, w, h = 62, 70, 52
    top = {'tri': f'<path class="ln s{c} f{c}" d="M{x - 6} {y0}L{x + w / 2} {y0 - 24}L{x + w + 6} {y0}Z"/>',
           'flat': f'<rect class="ln s{c}" x="{x + 26}" y="{y0 - 22}" width="18" height="18" style="fill:#fff"/><path class="ln s{c}" d="M{x + 35} {y0 - 19}V{y0 - 7}M{x + 29} {y0 - 13}H{x + 41}"/>',
           'flag': f'<path class="ln s{c}" d="M{x + 35} {y0}V{y0 - 30}"/><path class="ln s{c} f{c}" d="M{x + 35} {y0 - 30}H{x + 55}L{x + 50} {y0 - 24}L{x + 55} {y0 - 18}H{x + 35}"/>',
           'chim': f'<rect class="ln s{c} f{c}" x="{x + 48}" y="{y0 - 22}" width="12" height="22"/><path class="ln s{c} dash" d="M{x + 54} {y0 - 26}Q{x + 62} {y0 - 34} {x + 56} {y0 - 40}"/>'}[roof]
    win = ''.join(f'<rect class="ln thin s{c}" x="{x + 10 + j * 20}" y="{y0 + 10}" width="12" height="12" style="fill:#fff"/>' for j in range(3))
    return (f'<g data-p="{k}" class="dep">{top}<rect class="ln s{c} f{c}" x="{x}" y="{y0}" width="{w}" height="{h}" rx="3"/>{win}'
            f'<rect class="ln s{c}" x="{x + 28}" y="{y0 + 30}" width="14" height="22" style="fill:#fff"/>'
            f'<text class="lb t{c}" x="{x + w / 2}" y="{y0 + h + 26}" text-anchor="middle">{name}</text></g>')


def fig_orgs():
    H = 156; b = []   # all four in one neutral gold: a colour must not hint at the sort's bins (Economic / Social / Political)
    for k, x, c, name, roof in (('sch', 16, 7, 'School', 'tri'), ('hos', 114, 7, 'Hospital', 'flat'), ('par', 212, 7, 'Party', 'flag'), ('firm', 310, 7, 'Firm', 'chim')):
        b.append(building(k, x, c, name, roof))
    return svg(H, 'A school, a hospital, a party office and a business firm', b)


C = {1: '#1F6FB2', 2: '#D97706', 3: '#1E8C5A', 5: '#7A4FB0', 6: '#0E8C8C'}          # the player's palette, written out:
T = {1: '#DCEBF8', 2: '#FDEBD3', 3: '#DDF2E6', 5: '#ECE3F7', 6: '#D8F1F0'}          # a `draw` sits outside the figure styles
NAVY, HAND = '#1B2A4E', "font-family:'Caveat Brush',cursive"


def fig_world():
    """India and Japan: the same five functions (the colours and letters of `day`), arranged differently: in a line in one,
    round a circle in the other, so the picture itself says "the way differs". Drawn in the copy after the answer: a `draw`
    sits outside `.tank`, where the palette classes (ln, s1, lb...) are styled, so every style here is inline, in the palette's values."""
    H = 180

    def tx(x, y, t, size=17, col=NAVY, mid=True):
        return f'<text x="{f(x)}" y="{f(y)}" style="{HAND};font-size:{size}px;fill:{col}"{" text-anchor=\"middle\"" if mid else ""}>{t}</text>'

    def dot(x, y, t, c):
        return (f'<circle cx="{f(x)}" cy="{f(y)}" r="12" style="fill:{T[c]};stroke:{C[c]};stroke-width:2"/>'
                + tx(x, y + 5, t[0], 15, C[c]))
    b = [tx(200, 20, 'same 5 functions', 17)]
    for x, name in ((14, 'India'), (210, 'Japan')):
        b.append(f'<rect x="{x}" y="30" width="176" height="118" rx="8" style="fill:#fff;stroke:{NAVY};stroke-width:1.6"/>'
                 + tx(x + 12, 54, name, 20, mid=False))
    # India: one after the other, along a line
    b.append(f'<path d="M38 108H166" style="fill:none;stroke:{NAVY};stroke-width:1.6"/>')
    b += [dot(38 + 32 * j, 108, t, c) for j, (t, c) in enumerate(FUN)]
    # Japan: the same five, round a circle
    cx, cy, r = 326, 100, 30
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:none;stroke:{NAVY};stroke-width:1.6"/>')
    b += [dot(cx + r * math.sin(2 * math.pi * j / 5), cy - r * math.cos(2 * math.pi * j / 5), t, c) for j, (t, c) in enumerate(FUN)]
    b.append(tx(200, 170, 'different way: culture, conditions', 17, C[2]))
    return svg(H, 'Managers in India and Japan: the same five functions, arranged a different way', b)


FIGS = {'meera': fig_meera(), 'copy': fig_copy(), 'goal': fig_goal(), 'day': fig_day(), 'orgs': fig_orgs(), 'world': fig_world()}

if __name__ == '__main__':
    for k, v in FIGS.items():
        assert 'script' not in v.lower() and not re.search(r'\son\w+=', v)
        open(os.path.join(HERE, f'fig_{k}.svg'), 'w', encoding='utf8').write(v)
        print('wrote', f'fig_{k}.svg', len(v), 'chars')
