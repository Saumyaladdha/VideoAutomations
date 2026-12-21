#!/usr/bin/env python3
"""The scene kit: people, places and things drawn in the board's style, for explainer-style lesson figures.

A figure script imports this file and composes a scene from the functions below, so every lesson looks drawn by the same hand
(pipeline/rules/visual-first.md, section 0b; pipeline/rules/figure-guide.md):

    import os, sys
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))   # pipeline/tools
    import scene as K
    parts = [K.road(0, 400, 200, part='road', on=True),
             K.car(150, 200, 210, colour=1, part='car'),
             K.bust(*K.car_seat(150, 200, 210), hair='long', top=8, mood='worried', part='riya'),
             K.cloud(150, 40, 150, kind='storm', part='cloud'),
             K.label('Riya', 150, 236, colour=8, part='lab_riya')]
    svg = K.scene(400, 240, parts, 'Riya in her car in a storm')     # prints a warning for every overlap or overflow

The style: flat shapes, rounded corners, soft fills, navy outlines 2 to 2.6 wide (in viewBox units, whatever the size of the item),
the player's eight palette colours (pipeline/player/blocks.css: 1 blue, 2 orange, 3 green, 4 crimson, 5 purple, 6 teal, 7 gold, 8 pink).
A colour argument is a palette number 1 to 8 (or a hex string).

Every function returns an SVG fragment (a string) and takes the same wrapping arguments:
    part='name'   wraps it in <g data-p="name">, so the lesson can show / hide / swap / pulse it
    on=True       the part is there from the start (data-on)
    pick='value'  the part can be tapped in a pick ask (data-pick; a transparent tap area is added)
    fx='pop'      how it comes in when shown: pop, left, right, drop, rise, flash, glare; or what it keeps doing: drift, bob, flicker; or both,
                  'drop drift' (see FX below)
    cls='dep'     extra classes on the wrapper (dep = depth shadow, glow = the part being taught)

Where an item sits:
    people and things that stand on something (person, car, house, shop, school, office, factory, desk, tree, street_light, phone,
    book, paper, money_bag, coins, flask, test_tube, tiffin, bar): (x, y) is the middle of the bottom edge; the size is h or w
    sky and marks (cloud, sun, tick, cross, magnifier, rupee_note, speech, thought): (x, y) is the centre
    lines and areas (ground, road, arrow, bolt, rain, backdrop): from one point to another, see each function
    label(text, x, y, colour): (x, y) is the middle of its baseline

Helpers:
    scene(width, height, parts, aria_label)   assembles the <svg viewBox> with role and aria-label, and prints the warnings of check()
    check(width, height, parts, states=…)     every label that overlaps another label or sits too near the edge, everything that leaves the viewBox
    group(a, b, …, part='name')               several fragments as one part · wrap(svg_text, box, part='name') for a drawing of your own
    car_points / car_seat / car_sides          where the car's roof, cabin, seat and outline are, for a passenger or for lines that run over the body
    smooth(points) · arrow_head(x, y, colour)  a rounded path through points · a loose arrowhead
    backdrop(x0, y0, x1, y1, kind)            a soft sky panel with far hills: the frame a scene is set in

The effects (fx) are CSS that scene() puts inside the figure, because the player has no such effects yet; they follow the player's
own rule for parts (a part animates when it is shown) and stop under prefers-reduced-motion.

usage: python3 pipeline/tools/scene.py --gallery out.svg              every item in a grid with its name (small: the overview)
       python3 pipeline/tools/scene.py --gallery out.svg --page 2     16 items at a time, large (pages 1 to 3)
       node pipeline/tools/render_svg.js out.svg out.png --width 380  then look at it
Standard library only."""
import math, re, sys

# ---------------------------------------------------------------- colours (the palette mirrors pipeline/player/blocks.css)
NAVY = '#1B2A4E'
C = {1: '#1F6FB2', 2: '#D97706', 3: '#1E8C5A', 4: '#C8384E', 5: '#7A4FB0', 6: '#0E8C8C', 7: '#B8860B', 8: '#C2459A'}     # the line colours
T = {1: '#DCEBF8', 2: '#FDEBD3', 3: '#DDF2E6', 4: '#FBE1E4', 5: '#ECE3F7', 6: '#D8F1F0', 7: '#FBF0CF', 8: '#F8DFEF'}     # the soft fills
WHITE, PAPER, GLASS = '#FFFFFF', '#FFFDF6', '#DCEFFA'
STEEL, STEEL_D, STEEL_L = '#C8D0DC', '#9AA6B8', '#EEF1F5'
SKIN = {'light': '#F8D5B4', 'medium': '#EDBE94', 'tan': '#D9A273', 'brown': '#B97F55'}
HAIR = {'black': '#2A2438', 'brown': '#6B4226', 'dark': '#44302A', 'grey': '#A3ABB8'}
SLATE, SHOE, WOOD, WOOD_D = '#4A5878', '#2A3350', '#E7BE8C', '#B98755'
SUNNY, GOLD, BLUSH, MOUTH = '#FFD54F', '#F5C445', '#F3A29C', '#8E3044'
SW = 2.2                                   # outline width in viewBox units


def _hex(c): c = c.lstrip('#'); return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
def mix(a, b, t):
    """Colour a moved towards colour b by t (0 to 1)."""
    A, B = _hex(a), _hex(b); return '#%02X%02X%02X' % tuple(round(A[i] + (B[i] - A[i]) * t) for i in range(3))
MID = {n: mix(C[n], WHITE, .42) for n in C}        # the flat colour of clothes, cars, roofs: between the line colour and the soft fill
def col(c, kind='mid'):
    """A palette number (1 to 8) or a hex string -> a hex colour. kind: mid (flat colour), line, soft."""
    if isinstance(c, int): return {'mid': MID, 'line': C, 'soft': T}[kind][(c - 1) % 8 + 1]
    return c


# ---------------------------------------------------------------- fragments
class Frag(str):
    """An SVG fragment that remembers where it is: box = (x0, y0, x1, y1) in viewBox units, labels = the boxes of its texts."""
    def __new__(cls, s, box=None, labels=(), name='', bleed=False, part=None):
        o = str.__new__(cls, s); o.box, o.labels, o.name, o.bleed, o.part = box, list(labels), name, bleed, part; return o


def n(v):
    """A number as short text."""
    return ('%.2f' % v).rstrip('0').rstrip('.') if abs(v) < 100 else ('%.1f' % v).rstrip('0').rstrip('.')


FX = {'pop': 'comes in with a small bounce', 'left': 'slides in from the left', 'right': 'slides in from the right', 'drop': 'drops in from above',
      'rise': 'rises from below', 'flash': 'flickers in like lightning', 'glare': 'a flash of light that fades away (for an overlay)',
      'drift': 'keeps drifting gently sideways', 'bob': 'keeps bobbing gently', 'flicker': 'keeps flickering now and then (a bolt, a lamp)'}
# These effects ride inside the figure (a <style> that scene() adds only when one is used). They belong in the player's blocks.css.
FX_CSS = ('svg [data-p].on>.sk-pop{transform-box:fill-box;transform-origin:50% 60%;animation:sk-pop .55s cubic-bezier(.2,1.5,.4,1) both}'
          '@keyframes sk-pop{from{opacity:0;transform:scale(.3)}}'
          'svg [data-p].on>.sk-left{animation:sk-left 1.1s cubic-bezier(.2,.8,.3,1) both}@keyframes sk-left{from{opacity:0;transform:translateX(-170px)}}'
          'svg [data-p].on>.sk-right{animation:sk-right 1.1s cubic-bezier(.2,.8,.3,1) both}@keyframes sk-right{from{opacity:0;transform:translateX(170px)}}'
          'svg [data-p].on>.sk-drop{animation:sk-drop .7s cubic-bezier(.3,1.3,.5,1) both}@keyframes sk-drop{from{opacity:0;transform:translateY(-46px)}}'
          'svg [data-p].on>.sk-rise{animation:sk-rise .7s cubic-bezier(.3,1.3,.5,1) both}@keyframes sk-rise{from{opacity:0;transform:translateY(30px)}}'
          'svg [data-p].on>.sk-flash{animation:sk-flash .9s linear both}'
          '@keyframes sk-flash{0%{opacity:0}8%{opacity:1}20%{opacity:.15}32%{opacity:1}46%{opacity:.3}60%{opacity:1}}'
          'svg .sk-glare{opacity:0;pointer-events:none}svg [data-p].on>.sk-glare{animation:sk-glare 1s ease-out}@keyframes sk-glare{10%{opacity:.75}24%{opacity:.1}36%{opacity:.6}}'
          'svg .sk-drift{animation:sk-drift 5s ease-in-out infinite alternate}@keyframes sk-drift{from{transform:translateX(-5px)}to{transform:translateX(5px)}}'
          'svg .sk-bob{animation:sk-bob 1.6s ease-in-out infinite alternate}@keyframes sk-bob{from{transform:translateY(-1.6px)}to{transform:translateY(1.6px)}}'
          'svg .sk-flicker{animation:sk-flicker 2.6s linear infinite}@keyframes sk-flicker{0%,86%,100%{opacity:1}89%{opacity:.35}92%{opacity:1}95%{opacity:.5}}'
          'svg .sk-rain{stroke-dasharray:7 13;animation:sk-rain .6s linear infinite}@keyframes sk-rain{to{stroke-dashoffset:-20}}'
          '@media (prefers-reduced-motion:reduce){svg .sk-drift,svg .sk-bob,svg .sk-flicker,svg .sk-rain,svg [data-p].on>[class^="sk-"]{animation:none}}')


def wrap(inner, box=None, name='', part=None, on=False, pick=None, fx=None, cls='', labels=(), bleed=False):
    """Wrap a drawing so the lesson can name it: <g data-p="part" [data-on] [data-pick="…"] class="…">. With pick, a transparent
    tap area over the box is added. With fx, the drawing sits in an inner group that carries the effect, so a pulse still works."""
    for f in reversed(str(fx or '').split()):                               # fx='drop drift': comes in with the first, keeps doing the second
        if f not in FX: raise ValueError(f'fx "{f}" is not one of {sorted(FX)}')
        inner = f'<g class="sk-{f}">{inner}</g>'
    if pick and box: inner += f'<rect x="{n(box[0])}" y="{n(box[1])}" width="{n(box[2] - box[0])}" height="{n(box[3] - box[1])}" fill="transparent"/>'
    at = (f' data-p="{part}"' if part else '') + (' data-on=""' if on and part else '') + (f' data-pick="{pick}"' if pick else '') + (f' class="{cls}"' if cls else '')
    return Frag(f'<g{at}>{inner}</g>' if (at or fx) else inner, box, labels, name or part or '', bleed, part)


def group(*frags, **kw):
    """Several fragments as one part (their boxes joined)."""
    bx = [f.box for f in frags if getattr(f, 'box', None)]
    box = (min(b[0] for b in bx), min(b[1] for b in bx), max(b[2] for b in bx), max(b[3] for b in bx)) if bx else None
    labels = [l for f in frags for l in getattr(f, 'labels', [])]
    return wrap(''.join(frags), box, labels=labels, **kw)


class Pen:
    """Draws one item in its own units and places it at (x, y) with scale s; outlines keep their width in viewBox units."""
    def __init__(self, s): self.s, self.o = s, []
    def w(self, v): return n(v / self.s)
    def _st(self, fill, stroke, sw, extra=''):
        a = f' fill="{fill}"'
        if stroke: a += f' stroke="{stroke}" stroke-width="{self.w(sw)}" stroke-linecap="round" stroke-linejoin="round"'
        return a + (' ' + extra if extra else '')
    def path(self, d, fill='none', stroke=NAVY, sw=SW, extra=''): self.o.append(f'<path d="{d}"{self._st(fill, stroke, sw, extra)}/>'); return self
    def rect(self, x, y, w, h, r=0, fill=WHITE, stroke=NAVY, sw=SW, extra=''):
        self.o.append(f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"' + (f' rx="{n(r)}"' if r else '') + self._st(fill, stroke, sw, extra) + '/>'); return self
    def circle(self, cx, cy, r, fill=WHITE, stroke=NAVY, sw=SW, extra=''):
        self.o.append(f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{n(r)}"{self._st(fill, stroke, sw, extra)}/>'); return self
    def ellipse(self, cx, cy, rx, ry, fill=WHITE, stroke=NAVY, sw=SW, extra=''):
        self.o.append(f'<ellipse cx="{n(cx)}" cy="{n(cy)}" rx="{n(rx)}" ry="{n(ry)}"{self._st(fill, stroke, sw, extra)}/>'); return self
    def line(self, d, stroke=NAVY, sw=SW, extra=''): return self.path(d, 'none', stroke, sw, extra)
    def tube(self, d, colour, width, sw=SW):
        """A thick rounded line with an outline (an arm, a leg, a pole): width in the item's own units."""
        ow = width + 2 * sw / self.s
        self.o.append(f'<path d="{d}" fill="none" stroke="{NAVY}" stroke-width="{n(ow)}" stroke-linecap="round" stroke-linejoin="round"/>'
                      f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{n(width)}" stroke-linecap="round" stroke-linejoin="round"/>'); return self
    def raw(self, s): self.o.append(s); return self
    def rupee(self, cx, cy, h, colour=NAVY, sw=1.8):
        """The rupee sign as strokes, h tall, centred."""
        k = h / 18
        d = (f'M{n(cx - 5 * k)},{n(cy - 9 * k)}H{n(cx + 5.5 * k)}M{n(cx - 5 * k)},{n(cy - 4.6 * k)}H{n(cx + 5.5 * k)}'
             f'M{n(cx - 5 * k)},{n(cy - 9 * k)}H{n(cx - 1.5 * k)}Q{n(cx + 3.4 * k)},{n(cy - 9 * k)} {n(cx + 3.4 * k)},{n(cy - 4.6 * k)}'
             f'Q{n(cx + 3.4 * k)},{n(cy - .2 * k)} {n(cx - 1.5 * k)},{n(cy - .2 * k)}H{n(cx - 5 * k)}L{n(cx + 3.6 * k)},{n(cy + 9 * k)}')
        return self.line(d, colour, sw)
    def out(self, x, y, mirror=False):
        return f'<g transform="translate({n(x)} {n(y)}) scale({n(-self.s if mirror else self.s)} {n(self.s)})">{"".join(self.o)}</g>'


def _box(x, y, s, x0, y0, x1, y1, mirror=False):
    if mirror: x0, x1 = -x1, -x0
    return (x + s * x0, y + s * y0, x + s * x1, y + s * y1)


# ---------------------------------------------------------------- people
POSES = ('standing', 'sitting', 'pointing', 'thinking', 'happy', 'worried')
MOODS = ('smile', 'happy', 'worried', 'thinking', 'surprised')
HAIRS = ('short', 'long', 'pony', 'bun', 'bob', 'none')


def _hair_back(p, cx, cy, k, hair, hc):
    """The hair that falls behind the head and shoulders (drawn before the body)."""
    q = lambda x, y: f'{n(cx + x * k)},{n(cy + y * k)}'
    if hair == 'long': p.path(f'M{q(-15.2, -5)}C{q(-18.5, 6)} {q(-19, 17)} {q(-15.5, 24)}Q{q(0, 27)} {q(15.5, 24)}C{q(19, 17)} {q(18.5, 6)} {q(15.2, -5)}Z', hc, NAVY, 1.8)
    elif hair == 'bob': p.path(f'M{q(-15.2, -5)}C{q(-18.5, 3)} {q(-18.5, 10)} {q(-14.5, 14.5)}L{q(14.5, 14.5)}C{q(18.5, 10)} {q(18.5, 3)} {q(15.2, -5)}Z', hc, NAVY, 1.8)
    elif hair == 'pony': p.path(f'M{q(-11, -9)}C{q(-22, -12)} {q(-27, 0)} {q(-22, 15)}C{q(-19.5, 9)} {q(-17, 4)} {q(-13, 1)}Z', hc, NAVY, 1.8)
    elif hair == 'bun': p.circle(cx - 6.5 * k, cy - 16.5 * k, 6 * k, hc, NAVY, 1.8)


def _head(p, cx, cy, k, hair, hc, skin, mood, look=1, glasses=False):
    """Head, front hair and face. k = head radius / 14; look = +1 when the item's own x axis is the facing direction."""
    q = lambda x, y: f'{n(cx + x * k)},{n(cy + y * k)}'
    p.circle(cx, cy, 14 * k, skin, NAVY, SW)
    if hair == 'short':
        p.path(f'M{q(-14.6, 1)}C{q(-17, -10)} {q(-9, -17.4)} {q(1, -17)}C{q(10, -16.8)} {q(16, -10)} {q(14.6, -1.5)}'
               f'C{q(11.5, -6)} {q(7, -9.6)} {q(2, -9.8)}C{q(-3, -9.5)} {q(-8, -8)} {q(-10.6, -4)}C{q(-12, -2)} {q(-13, 1.5)} {q(-14.6, 1)}Z', hc, NAVY, 1.8)
    elif hair != 'none':
        p.path(f'M{q(-14.8, 3)}C{q(-17.5, -10)} {q(-9, -17.4)} {q(1, -17)}C{q(10, -16.8)} {q(17.5, -10)} {q(14.8, 3)}'
               f'C{q(13.5, -3)} {q(10, -8)} {q(5, -10.4)}C{q(1, -6.5)} {q(-7, -5.5)} {q(-11, -3.5)}C{q(-12.5, -1.5)} {q(-13.6, 1.5)} {q(-14.8, 3)}Z', hc, NAVY, 1.8)
    fx = 2.2 * look
    e = lambda dx, dy=1.6: (cx + (fx + dx) * k, cy + dy * k)
    p.circle(*e(-8.4, 6), 2.7 * k, BLUSH, None, extra='opacity=".6"').circle(*e(8.4, 6), 2.7 * k, BLUSH, None, extra='opacity=".6"')
    eye = lambda dx, dy=1.6, r=1.75: p.circle(*e(dx, dy), r * k, NAVY, None)
    if mood == 'happy':
        for dx in (-4.8, 4.8): p.line(f'M{q(fx + dx - 2.1, 2.4)}Q{q(fx + dx, -1)} {q(fx + dx + 2.1, 2.4)}', NAVY, 1.7)
        p.path(f'M{q(fx - 4.6, 6.2)}Q{q(fx, 12.6)} {q(fx + 4.6, 6.2)}Z', MOUTH, NAVY, 1.5)
    elif mood == 'worried':
        eye(-4.8, 1.8, 1.9); eye(4.8, 1.8, 1.9)
        p.line(f'M{q(fx - 7.6, -2)}L{q(fx - 2.8, -4.2)}M{q(fx + 2.8, -4.2)}L{q(fx + 7.6, -2)}', NAVY, 1.6)
        p.line(f'M{q(fx - 3.4, 9)}Q{q(fx, 6)} {q(fx + 3.4, 9)}', NAVY, 1.7)
        sx = -17.5 * look                                                   # a sweat drop beside the forehead
        p.path(f'M{q(sx, -13)}q{n(3.1 * k)},{n(4.6 * k)} 0,{n(6.8 * k)}q{n(-3.1 * k)},{n(-2.2 * k)} 0,{n(-6.8 * k)}Z', '#9AD0F2', C[1], 1.3)
    elif mood == 'thinking':
        eye(-3.6, .6); eye(6, .6)
        p.line(f'M{q(fx - 7.2, -3)}L{q(fx - 3, -3.2)}M{q(fx + 3, -4.9)}Q{q(fx + 5.4, -6)} {q(fx + 7.6, -4.4)}', NAVY, 1.6)
        p.line(f'M{q(fx - .5, 8)}L{q(fx + 4.2, 7.4)}', NAVY, 1.7)
    elif mood == 'surprised':
        eye(-4.8, 1.4, 1.9); eye(4.8, 1.4, 1.9)
        p.line(f'M{q(fx - 7, -3.4)}Q{q(fx - 4.8, -5.2)} {q(fx - 2.8, -3.6)}M{q(fx + 2.8, -3.6)}Q{q(fx + 4.8, -5.2)} {q(fx + 7, -3.4)}', NAVY, 1.5)
        p.ellipse(cx + fx * k, cy + 8.2 * k, 2 * k, 2.5 * k, MOUTH, NAVY, 1.4)
    else:
        eye(-4.8); eye(4.8)
        p.line(f'M{q(fx - 3.8, 6.4)}Q{q(fx, 10)} {q(fx + 3.8, 6.4)}', NAVY, 1.7)
    if glasses:
        for dx in (-4.8, 4.8): p.circle(*e(dx, 1.6), 3.9 * k, 'rgba(255,255,255,.35)', NAVY, 1.4)
        p.line(f'M{q(fx - .9, 1.6)}H{n(cx + (fx + .9) * k)}', NAVY, 1.4)


def person(x, y, h, *, hair='short', top=1, pose='standing', facing='right', mood=None, hair_colour='black', skin='medium', bottom=None,
           skirt=False, long_dress=False, glasses=False, tie=False, collar=False, chair=True, part=None, on=False, pick=None, fx=None, cls=''):
    """A friendly character, h tall when standing, feet at (x, y).
    hair: short, long, pony, bun, bob, none · top: the colour of the shirt (palette 1 to 8 or hex) · bottom: trousers or skirt colour
    pose: standing, sitting, pointing, thinking, happy, worried · facing: right or left · mood: smile, happy, worried, thinking, surprised
    skirt / long_dress: instead of trousers · glasses, tie, collar: extras · chair: a small chair under a sitting person."""
    if pose not in POSES: raise ValueError(f'pose "{pose}" is not one of {POSES}')
    if hair not in HAIRS: raise ValueError(f'hair "{hair}" is not one of {HAIRS}')
    mood = mood or {'happy': 'happy', 'worried': 'worried', 'thinking': 'thinking'}.get(pose, 'smile')
    s = h / 100; p = Pen(s); tc = col(top); sk = SKIN.get(skin, skin); hc = HAIR.get(hair_colour, hair_colour)
    bc = col(bottom) if bottom is not None else (mix(tc, NAVY, .38) if (skirt or long_dress) else SLATE)
    sit = pose == 'sitting'; dy = 12 if sit else 0                       # a sitting body is lower
    Y = lambda v: n(v + dy)
    _hair_back(p, 0, -84 + dy, 1, hair, hc)
    def shoe(x0, yb=0): p.path(f'M{n(x0 - 4.6)},{n(yb - 1)}Q{n(x0 - 4.6)},{n(yb - 6.6)} {n(x0 + 1)},{n(yb - 6.6)}H{n(x0 + 3.6)}Q{n(x0 + 8.8)},{n(yb - 6)} {n(x0 + 8.8)},{n(yb - 1)}Z', SHOE, NAVY, 1.8)
    # legs
    if sit:
        if chair:                                                           # a small wooden chair, its back behind the person
            p.tube('M-14.5,-24V-60', WOOD, 3, 1.8).tube('M-12,-21L-13,-2M7,-21L8,-2', WOOD_D, 2.6, 1.8)
            p.rect(-17, -26.5, 27, 5.5, 2.6, WOOD, NAVY, 2)
        lc, lw = (sk, 5.4) if skirt else (bc, 8.2)
        for x0, y0 in ((13, -30), (18.5, -27.5)):
            p.tube(f'M{n(x0 - 15)},{n(y0)}H{n(x0)}V-7', lc, lw, 2); shoe(x0 + .5)
        if skirt: p.path('M-10,-34L-9,-22Q4,-19 17,-22.5L13,-35Z', bc, NAVY, 2)
    elif long_dress:
        shoe(-5.5); shoe(5.5)
        p.path('M-11,-42L-15,-9Q0,-5 15,-9L11,-42Z', bc, NAVY, SW)
    elif skirt:
        for x0 in (-5.2, 5.2): p.tube(f'M{n(x0)},-26V-7', sk, 5.2, 1.9); p.rect(x0 - 3.3, -13, 6.6, 6, 1.5, WHITE, NAVY, 1.6); shoe(x0 - .3)
        p.path('M-11,-42L-16,-22.5Q0,-18.5 16,-22.5L11,-42Z', bc, NAVY, SW)
    else:
        for x0 in (-5.4, 5.4): p.tube(f'M{n(x0 * .93)},-38L{n(x0)},-7', bc, 8.4, 2); shoe(x0 - .3)
    # arms: [shoulder, elbow, hand], back arm first
    A = {'standing': ([(-12, -66), (-15.5, -55), (-16.5, -44)], [(12, -66), (15.5, -55), (16.5, -44)]),
         'sitting':  ([(-12, -66), (-13.5, -56), (-3, -49)], [(12, -66), (15, -56), (22, -50)]),
         'pointing': ([(-12, -66), (-15.5, -55), (-16.5, -44)], [(12, -66), (22, -70.5), (33, -78)]),
         'thinking': ([(-12, -66), (-15, -55), (3.5, -53.5)], [(12, -66), (18.5, -55.5), (8.6, -70)]),
         'happy':    ([(-12, -66), (-21, -74), (-25, -90)], [(12, -66), (21, -74), (25, -90)]),
         'worried':  ([(-12, -66), (-20.5, -59), (-14, -75.5)], [(12, -66), (20.5, -59), (14, -75.5)])}[pose]
    def arm(pts):
        d = 'M' + 'L'.join(f'{n(a)},{Y(b)}' for a, b in pts); p.tube(d, tc, 6.6, 2)
        if pose == 'pointing' and pts[-1][0] > 20:                           # the pointing hand: a finger along the arm
            (ax, ay), (bx, by) = pts[-2], pts[-1]; l = math.hypot(bx - ax, by - ay); ux, uy = (bx - ax) / l, (by - ay) / l
            p.tube(f'M{n(bx)},{Y(by)}L{n(bx + ux * 6.4)},{Y(by + uy * 6.4)}', sk, 2.3, 1.7)
        p.circle(pts[-1][0], pts[-1][1] + dy, 3.7, sk, NAVY, 1.9)
    late = {'thinking': (0, 1), 'worried': (0, 1), 'sitting': (0, 1), 'pointing': (1,), 'happy': ()}.get(pose, ())    # arms drawn over the body
    for i in (0, 1):
        if i not in late: arm(A[i])
    # neck and torso
    p.rect(-3.4, -73 + dy, 6.8, 6, 0, sk, NAVY, 1.8)
    p.path(f'M-9,{Y(-71)}H9Q13,{Y(-71)} 13,{Y(-66)}L11.5,{Y(-40)}Q11.5,{Y(-38)} 9.5,{Y(-38)}H-9.5Q-11.5,{Y(-38)} -11.5,{Y(-40)}L-13,{Y(-66)}Q-13,{Y(-71)} -9,{Y(-71)}Z', tc, NAVY, SW)
    if collar or tie: p.path(f'M-5,{Y(-71)}L0,{Y(-62.5)}L5,{Y(-71)}Z', WHITE, NAVY, 1.6)
    if tie: p.path(f'M-1.6,{Y(-67.4)}H1.6L2.6,{Y(-55)}L0,{Y(-51.5)}L-2.6,{Y(-55)}Z', C[4], NAVY, 1.4)
    _head(p, 0, -84 + dy, 1, hair, hc, sk, mood, 1, glasses)
    for i in late: arm(A[i])
    left = facing == 'left'
    x0, x1 = {'pointing': (-21, 42), 'happy': (-30, 30), 'sitting': (-21, 29)}.get(pose, (-21, 21))
    if hair == 'pony': x0 = min(x0, -28)
    y0 = -103 + dy if hair != 'bun' else -108 + dy
    return wrap(p.out(x, y, left), _box(x, y, s, x0, y0, x1, 0, left), 'person', part, on, pick, fx, cls)


def bust(x, y, r, *, hair='short', top=1, mood='smile', facing='right', hair_colour='black', skin='medium', glasses=False,
         part=None, on=False, pick=None, fx=None, cls=''):
    """Head and shoulders, for a person seen through a window (a car, a house, a phone screen). (x, y) is the middle of the bottom
    edge of the shoulders, r the radius of the head. The whole thing is about 2.9 r tall and 2.3 r wide."""
    s = r / 14; p = Pen(s); sk = SKIN.get(skin, skin); hc = HAIR.get(hair_colour, hair_colour)
    _hair_back(p, 0, -25, 1, hair if hair != 'long' else 'bob', hc)
    if hair == 'long': p.path('M-15.2,-30C-18.5,-22 -18.8,-10 -16.5,0H16.5C18.8,-10 18.5,-22 15.2,-30Z', hc, NAVY, 1.8)
    p.rect(-3.4, -13.5, 6.8, 6, 0, sk, NAVY, 1.8)
    p.path('M-15.5,0Q-15.5,-10.5 -7,-10.5H7Q15.5,-10.5 15.5,0Z', col(top), NAVY, SW)
    _head(p, 0, -25, 1, hair, hc, sk, mood, 1, glasses)
    left = facing == 'left'
    return wrap(p.out(x, y, left), _box(x, y, s, -19, -43, 19, 0, left), 'bust', part, on, pick, fx, cls)


def student(x, y, h, gender='girl', **kw):
    """A school student: a girl (ponytail, skirt) or a boy (short hair, trousers), in a uniform shirt with a collar."""
    d = dict(hair='pony', top=8, skirt=True, collar=True) if gender == 'girl' else dict(hair='short', top=1, collar=True)
    d.update(kw); return person(x, y, h, **d)


def teacher(x, y, h, gender='woman', **kw):
    """A teacher: glasses; a woman in a long dress with her hair in a bun, or a man in shirt and trousers."""
    d = dict(hair='bun', top=6, long_dress=True, glasses=True) if gender == 'woman' else dict(hair='short', top=3, glasses=True, collar=True, hair_colour='dark')
    d.update(kw); return person(x, y, h, **d)


def office_worker(x, y, h, gender='man', **kw):
    """An adult in office clothes: shirt, collar and tie (a man) or a blazer over a collar (a woman, bob hair)."""
    d = dict(hair='short', top=1, tie=True, hair_colour='dark') if gender == 'man' else dict(hair='bob', top=5, collar=True, hair_colour='brown')
    d.update(kw); return person(x, y, h, **d)


# ---------------------------------------------------------------- the car (side view, a person can sit inside)
_CAR = dict(body='M-41,-9H-44Q-49.5,-9 -49.5,-14.5V-25Q-49.5,-32 -42.5,-33L-32,-34.5L-24.5,-57.5Q-22.5,-63 -16.5,-63H12.5Q18.5,-63 21.5,-58L33.5,-37'
                 'L44,-32.5Q50,-30.5 50,-24V-14.5Q50,-9 44.5,-9H39A11.5,11.5 0 0 0 16,-9H-15A11.5,11.5 0 0 0 -38,-9Z',
            rear_win='M-27,-36L-20.5,-55.5Q-19.5,-58.5 -16.5,-58.5H-5V-36Z', front_win='M-.5,-58.5H12Q15,-58.5 16.8,-55.8L28.5,-36H-.5Z',
            seat=(10.5, -36, 7.4), wheels=((-26.5, -9.5), (27.5, -9.5)), wheel_r=9.2,
            # the outline from the middle of the roof down each side to the bottom corners (for charge, air, rain running over the body)
            front=[(0, -63), (12.5, -63), (18.5, -61.5), (21.5, -58), (33.5, -37), (44, -32.5), (49, -29.5), (50, -24), (50, -12)],
            rear=[(0, -63), (-16.5, -63), (-22, -61.5), (-24.5, -57.5), (-32, -34.5), (-42.5, -33), (-48, -30.5), (-49.5, -25), (-49.5, -12)],
            cabin=[(-27, -36), (-20.5, -56.5), (-16.5, -58.5), (12, -58.5), (16.8, -55.8), (28.5, -36)])


def car_points(x, y, w, facing='right'):
    """Where the parts of car(x, y, w) are, in viewBox units: 'front' and 'rear' (the outline from the roof's middle down each end),
    'cabin' (the window area), 'seat' (x, y, r for bust()), 'wheels', 'roof' (the middle of the roof), 'box'."""
    s = w / 100; m = -1 if facing == 'left' else 1
    P = lambda pts: [(x + m * s * a, y + s * b) for a, b in pts]
    sx, sy, sr = _CAR['seat']
    return {'front': P(_CAR['front']), 'rear': P(_CAR['rear']), 'cabin': P(_CAR['cabin']), 'seat': (x + m * s * sx, y + s * sy, s * sr),
            'wheels': P(_CAR['wheels']), 'roof': (x, y - 63 * s), 'box': _box(x, y, s, -50, -64, 50.5, 0, m < 0)}


def car_sides(x, y, w, gap=5, from_x=None, facing='right'):
    """The two ways down the outside of car(x, y, w): {'rear': [points], 'front': [points]}, each from the roof (at from_x, default
    the middle) over the body to the road, kept `gap` outside the outline. For what runs over a car: charge, rain, air.
    Draw one with smooth(points); class "flow2" makes it run."""
    P = car_points(x, y, w, facing); mx, my = x, y - .3 * w; out = {}
    for k in ('rear', 'front'):
        pts = []
        for px, py in P[k][1:]:
            vx, vy = px - mx, py - my; l = math.hypot(vx, vy) or 1; pts.append((px + vx / l * gap, py + vy / l * gap))
        out[k] = [(P['roof'][0] if from_x is None else from_x, P['roof'][1] - gap)] + pts + [(pts[-1][0], y - 2)]
    return out


def smooth(pts):
    """Path data for a rounded line through the points (corners are cut by curves)."""
    d = f'M{n(pts[0][0])},{n(pts[0][1])}'
    for i in range(1, len(pts) - 1):
        d += f'Q{n(pts[i][0])},{n(pts[i][1])} {n((pts[i][0] + pts[i + 1][0]) / 2)},{n((pts[i][1] + pts[i + 1][1]) / 2)}'
    return d + f'L{n(pts[-1][0])},{n(pts[-1][1])}'


def arrow_head(x, y, colour=None, size=8, angle=90):
    """An arrowhead with its tip at (x, y); angle in degrees: 0 points right, 90 down, 180 left, 270 up."""
    c = NAVY if colour is None else col(colour, 'line')
    return Frag(f'<path transform="translate({n(x)} {n(y)}) rotate({n(angle)})" d="M0,0L{n(-size)},{n(-size * .55)}V{n(size * .55)}Z" fill="{c}" stroke="{c}" stroke-width="1.4" stroke-linejoin="round"/>',
                (x - size, y - size, x + size, y + size), name='arrow head')


def car_seat(x, y, w, facing='right'):
    """(x, y, r) for bust(): the driver seen through the front window of car(x, y, w)."""
    return car_points(x, y, w, facing)['seat']


def car(x, y, w, *, colour=1, facing='right', passenger=None, part=None, on=False, pick=None, fx=None, cls=''):
    """A small friendly car, side view, w long, wheels standing at (x, y). The cabin is tall, so a person shows through the front
    window: pass passenger=dict(hair='long', top=8, mood='smile') to seat one, or draw bust(*car_seat(x, y, w), …) as its own part."""
    s = w / 100; p = Pen(s); bc = col(colour); dk = mix(bc, NAVY, .3)
    p.path(_CAR['body'], bc, NAVY, 2.4)
    p.path(_CAR['rear_win'], GLASS, NAVY, 1.9).path(_CAR['front_win'], GLASS, NAVY, 1.9)
    p.line('M-2.8,-36V-12.5M-30,-36L-32.5,-28', dk, 1.7).line('M2.5,-29.5H8', dk, 2.2)                        # door line, handle
    p.path('M50,-27.5Q45.5,-27.5 45.5,-24T50,-20.5Z', SUNNY, NAVY, 1.7).path('M-49.5,-28.5Q-45.5,-28.5 -45.5,-25T-49.5,-21.5Z', C[4], NAVY, 1.7)
    p.line('M-49.5,-16H-41M41.5,-16H50', dk, 1.7)
    for cx, cy in _CAR['wheels']: p.circle(cx, cy, _CAR['wheel_r'], SHOE, NAVY, 2.2).circle(cx, cy, 3.9, STEEL_L, NAVY, 1.6)
    left = facing == 'left'; inner = p.out(x, y, left)
    if passenger:
        sx, sy, sr = car_seat(x, y, w, facing); inner += bust(sx, sy, sr, **dict(dict(facing=facing), **passenger))
    return wrap(inner, _box(x, y, s, -50, -64, 50.5, 0, left), 'car', part, on, pick, fx, cls)


# ---------------------------------------------------------------- places
def _sign(p, text, cx, cy, w, h, fill=WHITE, size=None):
    p.rect(cx - w / 2, cy - h / 2, w, h, 2.5, fill, NAVY, 1.8)
    fs = size or h * .72
    p.raw(f'<text x="{n(cx)}" y="{n(cy + fs * .34)}" text-anchor="middle" font-family="Outfit,Arial,sans-serif" font-weight="700" font-size="{n(fs)}" letter-spacing=".4" fill="{NAVY}">{esc(text)}</text>')


def house(x, y, w, *, colour=2, roof=4, part=None, on=False, pick=None, fx=None, cls=''):
    """A small house, w wide, standing at (x, y)."""
    s = w / 100; p = Pen(s)
    p.rect(22, -84, 11, 24, 1.5, col(roof), NAVY, 2)
    p.rect(-37, -48, 74, 48, 2, col(colour, 'soft'), NAVY, SW)
    p.path('M-47,-45.5L0,-82L47,-45.5Q48.5,-41.5 44,-41.5H-44Q-48.5,-41.5 -47,-45.5Z', col(roof), NAVY, SW)
    p.path('M-9,0V-24Q-9,-31 0,-31T9,-24V0Z', col(colour), NAVY, 2).circle(4.6, -13, 1.5, NAVY, None)
    for wx in (-30, 16): p.rect(wx, -33, 14, 14, 2, GLASS, NAVY, 1.9).line(f'M{wx + 7},-33V-19M{wx},-26H{wx + 14}', NAVY, 1.4)
    return wrap(p.out(x, y), _box(x, y, s, -48.5, -85, 48.5, 0), 'house', part, on, pick, fx, cls)


def shop(x, y, w, *, colour=6, sign='SHOP', part=None, on=False, pick=None, fx=None, cls=''):
    """A shop with a striped awning and a sign, w wide, standing at (x, y)."""
    s = w / 100; p = Pen(s); c = col(colour)
    p.rect(-40, -62, 80, 62, 2, col(colour, 'soft'), NAVY, SW)
    _sign(p, sign, 0, -70, 54, 15, WHITE, 10.5)
    for i in range(6):                                                    # the awning: six stripes with a scalloped edge
        x0 = -45 + i * 15
        p.path(f'M{x0},-57H{x0 + 15}V-45Q{x0 + 15},-38.5 {x0 + 7.5},-38.5T{x0},-45Z', c if i % 2 == 0 else WHITE, NAVY, 1.9)
    p.rect(-32, -31, 34, 21, 2, GLASS, NAVY, 1.9).line('M-27,-14L-17,-26M-19,-14L-13,-21', WHITE, 2)
    p.rect(11, -31, 19, 31, 2, c, NAVY, 2).circle(15.5, -15, 1.5, NAVY, None)
    return wrap(p.out(x, y), _box(x, y, s, -46, -78.5, 46, 0), 'shop', part, on, pick, fx, cls)


def school(x, y, w, *, colour=7, sign='SCHOOL', part=None, on=False, pick=None, fx=None, cls=''):
    """A school building with a flag, w wide, standing at (x, y)."""
    s = w / 100; p = Pen(s); c = col(colour)
    p.rect(-48, -40, 96, 40, 2, col(colour, 'soft'), NAVY, SW)
    p.line('M0,-73V-96', NAVY, 2).path('M0,-96L15,-91.5L0,-87Z', C[4], NAVY, 1.7)
    p.rect(-17, -58, 34, 58, 2, col(colour, 'soft'), NAVY, SW)
    p.path('M-21,-56L0,-75L21,-56Q22,-53 19,-53H-19Q-22,-53 -21,-56Z', c, NAVY, SW)
    _sign(p, sign, 0, -42, 30, 9.5, WHITE, 6.6)
    p.path('M-7.5,0V-19Q-7.5,-26.5 0,-26.5T7.5,-19V0Z', c, NAVY, 2).line('M0,-26V0', NAVY, 1.4)
    for wx in (-42, -30, 21, 33): p.rect(wx, -29, 9, 13, 1.5, GLASS, NAVY, 1.8)
    return wrap(p.out(x, y), _box(x, y, s, -49, -97, 49, 0), 'school', part, on, pick, fx, cls)


def office(x, y, h, *, colour=1, part=None, on=False, pick=None, fx=None, cls=''):
    """An office building, h tall, standing at (x, y): a tower of windows with a lower wing."""
    s = h / 100; p = Pen(s); c = col(colour)
    p.rect(20, -52, 26, 52, 2, col(colour, 'soft'), NAVY, SW)
    for r_ in range(3):
        for k in range(2): p.rect(24.5 + k * 9.5, -45 + r_ * 12, 6.5, 7.5, 1, GLASS, NAVY, 1.6)
    p.rect(-26, -97, 48, 97, 2.5, c, NAVY, SW).rect(-30, -100, 56, 6, 2, mix(c, NAVY, .25), NAVY, 2)
    for r_ in range(5):
        for k in range(3): p.rect(-20.5 + k * 13, -87 + r_ * 14, 9.5, 9, 1.2, GLASS, NAVY, 1.6)
    p.rect(-9, -15, 14, 15, 1.5, WHITE, NAVY, 1.9).line('M-2,-15V0', NAVY, 1.4)
    return wrap(p.out(x, y), _box(x, y, s, -31, -101, 47, 0), 'office', part, on, pick, fx, cls)


def factory(x, y, w, *, colour=5, part=None, on=False, pick=None, fx=None, cls=''):
    """A factory with a saw-tooth roof and a smoking chimney, w wide, standing at (x, y)."""
    s = w / 100; p = Pen(s); c = col(colour)
    for cx, cy, r in ((36, -84, 6), (43, -93, 7.5), (35, -101, 5.5)): p.circle(cx, cy, r, STEEL_L, NAVY, 1.7)
    p.path('M24,0L26,-74H38L40,0Z', mix(C[4], WHITE, .35), NAVY, SW).line('M25.6,-60H38.4', NAVY, 1.6)
    p.path('M-48,0V-36L-30,-50V-36L-12,-50V-36L6,-50V-36H22V0Z', col(colour, 'soft'), NAVY, SW)
    p.path('M-48,-36L-30,-50V-36ZM-30,-36L-12,-50V-36ZM-12,-36L6,-50V-36Z', c, NAVY, 1.9)
    p.rect(-9, -19, 17, 19, 1.5, c, NAVY, 2).line('M-9,-12.5H8M-9,-6.5H8', NAVY, 1.3)
    for wx in (-41, -27): p.rect(wx, -27, 10, 9, 1.2, GLASS, NAVY, 1.7)
    return wrap(p.out(x, y), _box(x, y, s, -49, -107, 51, 0), 'factory', part, on, pick, fx, cls)


def desk(x, y, w, *, laptop=True, colour=1, part=None, on=False, pick=None, fx=None, cls=''):
    """A desk, w wide, standing at (x, y), with an open laptop on it (the screen faces left: seat the person at the left)."""
    s = w / 100; p = Pen(s)
    p.line('M-38,-40V-1M38,-40V-1', NAVY, 3.2).rect(-46, -45, 92, 6.5, 2.5, WOOD, NAVY, SW)
    p.rect(12, -39, 26, 17, 1.5, mix(WOOD, WHITE, .35), NAVY, 1.9).line('M22,-30.5H28', NAVY, 2)
    if laptop:
        p.path('M-6,-47.5L1,-71Q1.8,-73.6 4.6,-73.6H27.5Q30.5,-73.6 29.6,-70.6L23,-47.5Z', col(colour), NAVY, 2)
        p.path('M-1.2,-50L4.2,-69.6H25.4L20,-50Z', GLASS, NAVY, 1.4)
        p.rect(-22, -48.6, 46, 3.6, 1.8, STEEL, NAVY, 1.9)
    return wrap(p.out(x, y), _box(x, y, s, -47, -75 if laptop else -46, 47, 0), 'desk', part, on, pick, fx, cls)


# ---------------------------------------------------------------- outdoors
def tree(x, y, h, *, colour=3, part=None, on=False, pick=None, fx=None, cls=''):
    """A round tree, h tall, standing at (x, y)."""
    s = h / 100; p = Pen(s); c = mix(C[3] if colour == 3 else col(colour, 'line'), WHITE, .5)
    p.path('M-5.5,0L-3.6,-44H3.6L5.5,0Z', WOOD_D, NAVY, 2).line('M0,-40L-9,-52M0,-34L8,-46', NAVY, 2)
    p.path('M-26,-36C-40,-38 -42,-58 -29,-64C-33,-82 -12,-97 4,-89C19,-100 39,-84 31,-66C43,-58 39,-38 26,-36C17,-28 -15,-28 -26,-36Z', c, NAVY, SW)
    p.line('M-16,-58Q-10,-64 -4,-58M8,-72Q14,-78 20,-72M6,-48Q11,-53 16,-48', mix(c, NAVY, .35), 1.7)
    return wrap(p.out(x, y), _box(x, y, s, -40, -97, 40, 0), 'tree', part, on, pick, fx, cls)


def backdrop(x0, y0, x1, y1, *, kind='day', hills=True, r=14, part=None, on=False, fx=None, cls=''):
    """A soft sky panel from (x0, y0) to (x1, y1) with far hills along its bottom edge: the frame a scene is set in.
    kind: day (light blue), storm (grey-blue), evening (warm)."""
    sky, hill, hill2 = {'day': ('#E3F2FD', '#CFE8D8', '#DDEFE2'), 'storm': ('#E3EAF4', '#CBD8D6', '#D6E0E3'), 'evening': ('#FDEFD9', '#E7D9C4', '#F1E3CC')}[kind]
    w, h = x1 - x0, y1 - y0
    o = f'<rect x="{n(x0)}" y="{n(y0)}" width="{n(w)}" height="{n(h)}" rx="{r}" fill="{sky}"/>'
    if hills:
        X = lambda t: n(x0 + w * t); Y = lambda t: n(y1 - h * t)
        o += (f'<path d="M{X(0)},{Y(0)}V{Y(.2)}Q{X(.1)},{Y(.36)} {X(.24)},{Y(.22)}T{X(.52)},{Y(.24)}Q{X(.72)},{Y(.44)} {X(1)},{Y(.2)}V{Y(0)}Z" fill="{hill2}"/>'
              f'<path d="M{X(0)},{Y(0)}V{Y(.1)}Q{X(.2)},{Y(.26)} {X(.4)},{Y(.13)}T{X(.74)},{Y(.12)}Q{X(.9)},{Y(.2)} {X(1)},{Y(.1)}V{Y(0)}Z" fill="{hill}"/>')
    return wrap(o, (x0, y0, x1, y1), 'backdrop', part, on, None, fx, cls, bleed=True)


def cloud(x, y, w, *, kind='white', part=None, on=False, pick=None, fx=None, cls=''):
    """A cloud centred at (x, y), w wide. kind: white (fair weather) or storm (dark)."""
    s = w / 100; p = Pen(s); f, sh = (('#A9B6CC', '#8C9BB5') if kind == 'storm' else (WHITE, T[1]))
    d = 'M-37,17Q-50,17 -50,5Q-50,-7 -37,-8Q-36,-24 -19,-24Q-9,-24 -3,-17Q4,-25 16,-24Q31,-23 33,-9Q50,-9 50,5Q50,17 37,17Z'
    p.path(d, f, NAVY, SW).line('M-30,9H24', sh, 3.2)
    return wrap(p.out(x, y), _box(x, y, s, -51, -25, 51, 18), 'cloud', part, on, pick, fx, cls)


def rain(x0, y0, x1, y1, *, gap=26, slant=.28, moving=True, part=None, on=False, fx=None, cls=''):
    """Rain over the box (x0, y0) to (x1, y1): slanted streaks that keep falling in the player (moving=True)."""
    o, i, dx = [], 0, (y1 - y0) * slant
    xs = x0 + dx + 4
    while xs < x1 + gap * .2:
        a, b = (xs, y0), (xs - dx, y1)
        if b[0] < x0: t = (a[0] - x0) / max(dx, 1e-6); b = (x0, y0 + (y1 - y0) * t)
        if a[0] > x1: t = (a[0] - x1) / max(dx, 1e-6); a = (x1, y0 + (y1 - y0) * t)
        if b[1] - a[1] > 14:
            o.append(f'<path d="M{n(a[0])},{n(a[1])}L{n(b[0])},{n(b[1])}"' + (f' class="sk-rain" style="animation-delay:-{n((i * 7 % 10) / 16)}s"' if moving else ' stroke-dasharray="7 13"')
                     + f' stroke-dashoffset="{(i * 7) % 20}"/>')
        xs += gap * (.8 if i % 2 else 1.15); i += 1
    inner = f'<g fill="none" stroke="#5B9BD5" stroke-width="2" stroke-linecap="round" opacity=".85">{"".join(o)}</g>'
    return wrap(inner, (x0, y0, x1, y1), 'rain', part, on, None, fx, cls, bleed=True)


def bolt(x, y, x2, y2, *, w=None, part=None, on=False, pick=None, fx=None, cls=''):
    """A lightning bolt from (x, y) down to its tip at (x2, y2)."""
    L = math.hypot(x2 - x, y2 - y); w = w or L * .3; ux, uy = (x2 - x) / L, (y2 - y) / L; px, py = -uy, ux
    P = lambda t, o: f'{n(x + ux * L * t + px * w * o)},{n(y + uy * L * t + py * w * o)}'
    d = f'M{P(0, -.42)}L{P(0, .34)}L{P(.4, .08)}L{P(.36, .5)}L{P(1, 0)}L{P(.5, -.12)}L{P(.56, -.52)}Z'
    inner = f'<path d="{d}" fill="{SUNNY}" stroke="{C[2]}" stroke-width="2" stroke-linejoin="round"/>'
    bx = [x - w * .55, x + w * .55, x2 - w * .55, x2 + w * .55]; by = [y, y2]
    return wrap(inner, (min(bx), min(by), max(bx), max(by)), 'bolt', part, on, pick, fx, cls)


def sun(x, y, r, *, face=True, part=None, on=False, pick=None, fx=None, cls=''):
    """The sun centred at (x, y); r is the radius of the disc (the rays reach 1.6 r)."""
    s = r / 20; p = Pen(s)
    rays = ''.join(f'M{n(27 * math.cos(a))},{n(27 * math.sin(a))}L{n(32.5 * math.cos(a))},{n(32.5 * math.sin(a))}' for a in [i * math.pi / 5 for i in range(10)])
    p.line(rays, C[2], 3).circle(0, 0, 20, SUNNY, C[2], 2.2)
    if face: p.circle(-6.5, -2.5, 1.9, NAVY, None).circle(6.5, -2.5, 1.9, NAVY, None).line('M-5.5,5Q0,10.5 5.5,5', NAVY, 1.8)
    return wrap(p.out(x, y), _box(x, y, s, -33.5, -33.5, 33.5, 33.5), 'sun', part, on, pick, fx, cls)


def ground(x0, x1, y, *, grass=True, part=None, on=False, fx=None, cls=''):
    """A ground line from x0 to x1 at height y, with a few tufts of grass."""
    o = f'<path d="M{n(x0)},{n(y)}H{n(x1)}" fill="none" stroke="{NAVY}" stroke-width="2.4" stroke-linecap="round"/>'
    if grass:
        k, xs = 0, x0 + 18
        while xs < x1 - 14:
            o += f'<path d="M{n(xs)},{n(y)}l-3,-6M{n(xs + 3)},{n(y)}l0,-8M{n(xs + 6)},{n(y)}l3,-6" fill="none" stroke="{C[3]}" stroke-width="1.8" stroke-linecap="round"/>'
            xs += 46 + (k * 29) % 34; k += 1
    return wrap(o, (x0, y - 8, x1, y + 1.5), 'ground', part, on, None, fx, cls, bleed=True)


def road(x0, x1, y, *, h=16, part=None, on=False, fx=None, cls=''):
    """A road from x0 to x1; y is its top edge (where wheels and feet stand), h its thickness."""
    o = (f'<rect x="{n(x0)}" y="{n(y)}" width="{n(x1 - x0)}" height="{n(h)}" rx="3" fill="#C9D0DB" stroke="{NAVY}" stroke-width="2.2"/>'
         f'<path d="M{n(x0 + 10)},{n(y + h / 2)}H{n(x1 - 8)}" fill="none" stroke="{WHITE}" stroke-width="2.4" stroke-dasharray="14 11" stroke-linecap="round"/>')
    return wrap(o, (x0, y, x1, y + h), 'road', part, on, None, fx, cls, bleed=True)


def street_light(x, y, h, *, lit=True, facing='right', part=None, on=False, pick=None, fx=None, cls=''):
    """A street light, h tall, standing at (x, y); the lamp hangs towards `facing`. lit=True adds its cone of light."""
    s = h / 100; p = Pen(s)
    if lit: p.path('M14,-88L1,-8H47L32,-88Z', SUNNY, None, extra='opacity=".3"')
    p.rect(-4.5, -5, 9, 5, 1.5, STEEL_D, NAVY, 2)
    p.tube('M0,-5V-84Q0,-96 12,-96H20', STEEL, 3.4, 2)
    p.path('M13,-96H33Q34,-88.5 23,-88.5T13,-96Z', SUNNY if lit else STEEL_L, NAVY, 2)
    left = facing == 'left'
    return wrap(p.out(x, y, left), _box(x, y, s, -6, -99, 47 if lit else 35, 0, left), 'street light', part, on, pick, fx, cls)


# ---------------------------------------------------------------- things
def phone(x, y, h, *, colour=1, part=None, on=False, pick=None, fx=None, cls=''):
    """A mobile phone, h tall, its bottom edge at (x, y), with a few lines on the screen."""
    s = h / 100; p = Pen(s)
    p.rect(-27, -100, 54, 100, 9, SLATE, NAVY, SW).rect(-21.5, -88, 43, 74, 3, col(colour, 'soft'), NAVY, 1.6)
    p.line('M-6,-94H6', STEEL_L, 2.4).circle(0, -7, 3, STEEL_L, None)
    p.rect(-15, -80, 30, 20, 3, col(colour), None).line('M-15,-50H15M-15,-40H15M-15,-30H4', mix(col(colour, 'line'), WHITE, .3), 3)
    return wrap(p.out(x, y), _box(x, y, s, -28, -101, 28, 0), 'phone', part, on, pick, fx, cls)


def book(x, y, w, *, colour=4, kind='book', part=None, on=False, pick=None, fx=None, cls=''):
    """A book seen from the front, w wide, its bottom edge at (x, y). kind: book (closed, with its title plate) or notebook (spiral-bound, with ruled lines)."""
    s = w / 100; p = Pen(s); c = col(colour)
    if kind == 'notebook':
        p.rect(-38, -118, 76, 118, 5, WHITE, NAVY, SW).rect(-38, -118, 76, 20, 5, c, NAVY, SW)
        p.line('M-26,-78H26M-26,-62H26M-26,-46H26M-26,-30H10', mix(C[1], WHITE, .45), 2.6)
        for i in range(6): p.line(f'M{-30 + i * 12},-123V-112', NAVY, 2.6)
        return wrap(p.out(x, y), _box(x, y, s, -39, -125, 39, 0), 'notebook', part, on, pick, fx, cls)
    p.path('M-36,-6Q-36,0 -30,0H38V-12H-30Q-36,-12 -36,-6Z', PAPER, NAVY, 2).line('M-28,-6H36', STEEL_D, 1.5)
    p.path('M-38,-112Q-38,-118 -32,-118H38V-12H-30Q-38,-12 -38,-6Z', c, NAVY, SW)
    p.line('M-27,-118V-12', mix(c, NAVY, .3), 2).rect(-16, -98, 42, 26, 3, PAPER, NAVY, 1.7).line('M-9,-89H19M-9,-81H10', mix(c, NAVY, .2), 2.4)
    return wrap(p.out(x, y), _box(x, y, s, -39, -119, 39, 0), 'book', part, on, pick, fx, cls)


def paper(x, y, w, *, lines=5, title=True, colour=1, part=None, on=False, pick=None, fx=None, cls=''):
    """A document: a sheet of paper with a folded corner and written lines, w wide, its bottom edge at (x, y)."""
    s = w / 100; p = Pen(s); H = 128
    p.path(f'M-46,{-H + 5}Q-46,{-H} -41,{-H}H24L46,{-H + 22}V-5Q46,0 41,0H-41Q-46,0 -46,-5Z', PAPER, NAVY, SW)
    p.path(f'M24,{-H}V{-H + 17}Q24,{-H + 22} 29,{-H + 22}H46Z', STEEL_L, NAVY, 1.9)
    y0 = -H + 20
    if title: p.line(f'M-33,{y0}H6', col(colour, 'line'), 4.6); y0 += 17
    gap = min(16, (-14 - y0) / max(1, lines - 1)) if lines > 1 else 0
    for i in range(lines): p.line(f'M-33,{n(y0 + i * gap)}H{33 if i < lines - 1 else 8}', STEEL_D, 2.6)
    return wrap(p.out(x, y), _box(x, y, s, -47, -H - 1, 47, 0), 'paper', part, on, pick, fx, cls)


def money_bag(x, y, h, *, colour=7, part=None, on=False, pick=None, fx=None, cls=''):
    """A money bag with the rupee sign, h tall, standing at (x, y)."""
    s = h / 100; p = Pen(s); c = mix(col(colour, 'line'), WHITE, .45)
    p.path('M-13,-74C-40,-56 -46,-8 -28,-2Q0,3 28,-2C46,-8 40,-56 13,-74Z', c, NAVY, SW)
    p.path('M-13,-74L-19,-93Q-10,-88 -5,-95Q0,-88 5,-95Q10,-88 19,-93L13,-74Z', c, NAVY, SW)
    p.rect(-15.5, -79, 31, 8, 4, mix(col(colour, 'line'), NAVY, .15), NAVY, 1.9)
    p.rupee(0, -36, 36, NAVY, 2.4)
    return wrap(p.out(x, y), _box(x, y, s, -42, -96, 42, 0), 'money bag', part, on, pick, fx, cls)


def coins(x, y, w, *, count=4, part=None, on=False, pick=None, fx=None, cls=''):
    """A stack of `count` coins, w wide, standing at (x, y); the rupee sign shows on the top coin."""
    s = w / 100; p = Pen(s); t = 15
    for i in range(count):
        yb = -i * t - 14
        p.path(f'M-48,{yb - t}V{yb}A48,14 0 0 0 48,{yb}V{yb - t}Z', mix(GOLD, C[2], .25), NAVY, 2)
    yt = -count * t - 14
    p.ellipse(0, yt, 48, 14, GOLD, NAVY, 2).ellipse(0, yt, 37, 9.5, mix(GOLD, WHITE, .35), mix(GOLD, C[2], .5), 1.5)
    p.raw(f'<g transform="translate(0 {n(yt)}) scale(1 .5)">'); p.rupee(0, 0, 27, mix(C[7], NAVY, .35), 2.2); p.raw('</g>')
    return wrap(p.out(x, y), _box(x, y, s, -49, yt - 15, 49, 0), 'coins', part, on, pick, fx, cls)


def rupee_note(x, y, w, *, colour=3, part=None, on=False, pick=None, fx=None, cls=''):
    """A rupee note centred at (x, y), w wide."""
    s = w / 100; p = Pen(s); c = col(colour, 'line')
    p.rect(-50, -25, 100, 50, 5, col(colour, 'soft'), NAVY, SW).rect(-43.5, -18.5, 87, 37, 3, 'none', mix(c, WHITE, .35), 1.5)
    p.circle(0, 0, 13.5, mix(c, WHITE, .62), c, 1.8).rupee(0, .5, 15, NAVY, 2)
    p.circle(-33, 0, 4.4, mix(c, WHITE, .62), None).circle(33, 0, 4.4, mix(c, WHITE, .62), None)
    return wrap(p.out(x, y), _box(x, y, s, -51, -26, 51, 26), 'rupee note', part, on, pick, fx, cls)


def bar(x, y, w, h, *, colour=1, value=None, name=None, part=None, on=False, pick=None, fx=None, cls=''):
    """One bar of a bar chart: w wide and h tall, standing at (x, y); value is written above it, name below."""
    r = min(5, w / 4, h / 2)
    o = (f'<path d="M{n(x - w / 2)},{n(y)}V{n(y - h + r)}Q{n(x - w / 2)},{n(y - h)} {n(x - w / 2 + r)},{n(y - h)}H{n(x + w / 2 - r)}Q{n(x + w / 2)},{n(y - h)} {n(x + w / 2)},{n(y - h + r)}V{n(y)}Z" '
         f'fill="{col(colour)}" stroke="{NAVY}" stroke-width="{SW}" stroke-linejoin="round"/>')
    labels, box = [], [x - w / 2 - 1, y - h - 1, x + w / 2 + 1, y + 1]
    for txt, ty, c_ in ((value, y - h - 7, colour), (name, y + 17, None)):
        if txt is None: continue
        t = label(str(txt), x, ty, colour=c_, size='sm'); o += t; labels += t.labels
        box = [min(box[0], t.box[0]), min(box[1], t.box[1]), max(box[2], t.box[2]), max(box[3], t.box[3])]
    return wrap(o, tuple(box), 'bar', part, on, pick, fx, cls, labels)


def arrow(x1, y1, x2, y2, *, colour=None, curve=0, width=2.6, head=9, dash=False, part=None, on=False, fx=None, cls=''):
    """An arrow from (x1, y1) to (x2, y2). curve bends it: the middle moves sideways by curve × its length (+ to the left of the
    direction of travel, − to the right). colour: palette number, hex, or None for navy."""
    c = NAVY if colour is None else col(colour, 'line')
    L = math.hypot(x2 - x1, y2 - y1) or 1; ux, uy = (x2 - x1) / L, (y2 - y1) / L
    cx, cy = (x1 + x2) / 2 + uy * curve * L * 2, (y1 + y2) / 2 - ux * curve * L * 2                  # control point of the curve
    tx, ty = x2 - cx, y2 - cy; tl = math.hypot(tx, ty) or 1; tx, ty = tx / tl, ty / tl                # direction at the tip
    bx, by = x2 - tx * head, y2 - ty * head
    d = f'M{n(x1)},{n(y1)}Q{n(cx)},{n(cy)} {n(bx + tx * 2)},{n(by + ty * 2)}' if curve else f'M{n(x1)},{n(y1)}L{n(bx + tx * 2)},{n(by + ty * 2)}'
    o = (f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{n(width)}" stroke-linecap="round"' + (' stroke-dasharray="6 6"' if dash else '') + '/>'
         f'<path d="M{n(x2)},{n(y2)}L{n(bx - ty * head * .48)},{n(by + tx * head * .48)}L{n(bx + ty * head * .48)},{n(by - tx * head * .48)}Z" fill="{c}" stroke="{c}" stroke-width="1.4" stroke-linejoin="round"/>')
    mx, my = (x1 + 2 * cx + x2) / 4, (y1 + 2 * cy + y2) / 4
    return wrap(o, (min(x1, x2, mx) - 4, min(y1, y2, my) - 4, max(x1, x2, mx) + 4, max(y1, y2, my) + 4), 'arrow', part, on, None, fx, cls)


def esc(t): return str(t).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
CHAR_W = .40                               # the width of one letter of the board's handwriting, as a part of the font size (measured: about .37)
SIZES = {'md': 19, 'sm': 15, 'lg': 23}


def label(text, x, y, colour=None, *, size='md', anchor='middle', part=None, on=False, fx=None, cls=''):
    """A label in the board's handwriting; (x, y) is where its baseline starts, ends or is centred (anchor: start, middle, end).
    colour: None (navy), a palette number 1 to 8, or 'blue' / 'red' / 'green' (the pens). size: md (19), sm (15, the smallest allowed), lg (23)."""
    fs = SIZES.get(size, size); pen = {'blue': ('b', '#1A56C4'), 'red': ('r', '#D7332F'), 'green': ('g', '#14833F')}
    k, fill = (f't{colour}', C[colour]) if isinstance(colour, int) else pen.get(colour, ('', NAVY))
    klass = ' '.join(x_ for x_ in ('lb', 'sm' if fs == 15 else '', k) if x_)
    st = f' style="font-size:{fs}px"' if fs not in (15, 19) else ''
    w = len(str(text)) * fs * CHAR_W
    x0 = x - w / 2 if anchor == 'middle' else x - w if anchor == 'end' else x
    box = (x0, y - fs * .74, x0 + w, y + fs * .24)
    o = f'<text class="{klass}" x="{n(x)}" y="{n(y)}" text-anchor="{anchor}" font-family="Caveat,\'Comic Sans MS\',cursive" font-size="{fs}" fill="{fill}"{st}>{esc(text)}</text>'
    return wrap(o, box, 'label "' + str(text) + '"', part, on, None, fx, cls, [box + (str(text),)])


def _bubble(x, y, text, tail, kind, colour, w, part, on, fx, cls):
    lines = str(text).split('\n'); fs, lh = 15, 17
    w = w or max(len(l) for l in lines) * fs * CHAR_W + 24; h = len(lines) * lh + 13
    x0, y0 = x - w / 2, y - h / 2; edge = NAVY if colour is None else col(colour, 'line'); fill = WHITE if colour is None else col(colour, 'soft')
    o, box = '', [x0 - 1, y0 - 1, x0 + w + 1, y0 + h + 1]
    if tail:
        tx, ty = tail
        if kind == 'speech':
            below = ty > y; by = y0 + h if below else y0; bx = max(x0 + 14, min(x0 + w - 14, x + (tx - x) * .35))
            o += f'<path d="M{n(bx - 7)},{n(by)}L{n(tx)},{n(ty)}L{n(bx + 7)},{n(by)}" fill="{fill}" stroke="{edge}" stroke-width="{SW}" stroke-linejoin="round"/>'
            seam = f'<path d="M{n(bx - 5.6)},{n(by)}H{n(bx + 5.6)}" stroke="{fill}" stroke-width="3.4" fill="none"/>'
        else:
            below = ty > y; by = y0 + h if below else y0; bx = max(x0 + 16, min(x0 + w - 16, x + (tx - x) * .3)); seam = ''
            for t, r in ((.3, 4.6), (.62, 3.3), (.9, 2.2)):
                o += f'<circle cx="{n(bx + (tx - bx) * t)}" cy="{n(by + (ty - by) * t)}" r="{r}" fill="{fill}" stroke="{edge}" stroke-width="1.9"/>'
        box = [min(box[0], tx - 3), min(box[1], ty - 3), max(box[2], tx + 3), max(box[3], ty + 3)]
    else: seam = ''
    o += f'<rect x="{n(x0)}" y="{n(y0)}" width="{n(w)}" height="{n(h)}" rx="{n(h / 2 if kind == "thought" else 9)}" fill="{fill}" stroke="{edge}" stroke-width="{SW}"/>' + seam
    labels = []
    for i, l in enumerate(lines):
        t = label(l, x, y0 + 6.5 + lh * (i + .72), colour=colour, size='sm'); o += t; labels += t.labels
    return wrap(o, tuple(box), kind + ' bubble', part, on, None, fx, cls, labels)


def speech(x, y, text, *, tail=None, colour=None, w=None, part=None, on=False, fx=None, cls=''):
    """A speech bubble centred at (x, y) with short text (a new line is \\n); tail=(tx, ty) is the mouth it points to."""
    return _bubble(x, y, text, tail, 'speech', colour, w, part, on, fx, cls)


def thought(x, y, text, *, tail=None, colour=None, w=None, part=None, on=False, fx=None, cls=''):
    """A thought bubble centred at (x, y) with short text; tail=(tx, ty) is the head it belongs to (small circles lead there)."""
    return _bubble(x, y, text, tail, 'thought', colour, w, part, on, fx, cls)


def tick(x, y, r=11, *, part=None, on=False, pick=None, fx=None, cls=''):
    """A green tick badge centred at (x, y)."""
    s = r / 11; p = Pen(s); p.circle(0, 0, 11, mix(C[3], WHITE, .15), NAVY, 2).line('M-5,.6L-1.4,4.4L5.4,-3.8', WHITE, 2.9)
    return wrap(p.out(x, y), _box(x, y, s, -12, -12, 12, 12), 'tick', part, on, pick, fx, cls)


def cross(x, y, r=11, *, part=None, on=False, pick=None, fx=None, cls=''):
    """A red cross badge centred at (x, y)."""
    s = r / 11; p = Pen(s); p.circle(0, 0, 11, mix(C[4], WHITE, .1), NAVY, 2).line('M-4.2,-4.2L4.2,4.2M4.2,-4.2L-4.2,4.2', WHITE, 2.9)
    return wrap(p.out(x, y), _box(x, y, s, -12, -12, 12, 12), 'cross', part, on, pick, fx, cls)


def magnifier(x, y, r, *, part=None, on=False, pick=None, fx=None, cls=''):
    """A magnifying glass; (x, y) is the centre of the lens and r its radius. The handle points down to the right."""
    s = r / 20; p = Pen(s)
    p.tube('M16,16L36,36', WOOD_D, 7, 2).circle(0, 0, 20, GLASS, NAVY, 2.4).circle(0, 0, 15, 'none', STEEL, 1.6)
    p.line('M-9,-5Q-6,-11 0,-11.5', WHITE, 2.6)
    return wrap(p.out(x, y), _box(x, y, s, -21.5, -21.5, 41, 41), 'magnifier', part, on, pick, fx, cls)


def flask(x, y, h, *, colour=6, level=.45, part=None, on=False, pick=None, fx=None, cls=''):
    """A conical flask, h tall, standing at (x, y), filled to `level` (0 to 1) with a liquid of the given colour."""
    s = h / 100; p = Pen(s); c = col(colour)
    yl = -4 - 62 * max(0.05, min(1, level))
    hw = 9 + 27 * (66 + yl) / 62 if yl > -66 else 9                         # the liquid's half-width at its surface
    p.path('M-9,-96V-66L-36,-9Q-38.5,-1.5 -30,-1.5H30Q38.5,-1.5 36,-9L9,-66V-96Z', WHITE, None)
    p.path(f'M{n(-hw)},{n(yl)}L-34.6,-9Q-36.6,-3.3 -30,-3.3H30Q36.6,-3.3 34.6,-9L{n(hw)},{n(yl)}Z', c, None)
    p.circle(-8, -13, 3, mix(c, WHITE, .5), None).circle(6, -22, 2.2, mix(c, WHITE, .5), None).circle(12, -10, 1.8, mix(c, WHITE, .5), None)
    p.path('M-9,-96V-66L-36,-9Q-38.5,-1.5 -30,-1.5H30Q38.5,-1.5 36,-9L9,-66V-96', 'none', NAVY, SW).rect(-12.5, -100, 25, 5.5, 2.7, STEEL_L, NAVY, 2)
    return wrap(p.out(x, y), _box(x, y, s, -39, -101, 39, 0), 'flask', part, on, pick, fx, cls)


def test_tube(x, y, h, *, colour=4, level=.5, part=None, on=False, pick=None, fx=None, cls=''):
    """A test tube, h tall, its round bottom at (x, y), filled to `level` (0 to 1)."""
    s = h / 100; p = Pen(s); c = col(colour); yl = -12 - 76 * max(0.05, min(1, level))
    p.path('M-11,-95V-12A11,11 0 0 0 11,-12V-95Z', WHITE, None)
    p.path(f'M-9.6,{n(yl)}V-12A9.6,9.6 0 0 0 9.6,-12V{n(yl)}Z', c, None).circle(-2, -16, 2.2, mix(c, WHITE, .5), None).circle(3.4, -27, 1.6, mix(c, WHITE, .5), None)
    p.path('M-11,-95V-12A11,11 0 0 0 11,-12V-95', 'none', NAVY, SW).rect(-14, -100, 28, 5.5, 2.7, STEEL_L, NAVY, 2)
    return wrap(p.out(x, y), _box(x, y, s, -15, -101, 15, 0), 'test tube', part, on, pick, fx, cls)


def tiffin(x, y, w, *, cutaway=True, part=None, on=False, pick=None, fx=None, cls=''):
    """A steel tiffin box (lunch box), w wide, standing at (x, y). cutaway=True shows the food inside the closed steel shell
    (two rotis and a sabzi); False shows the closed box with its clasp."""
    s = w / 100; p = Pen(s)
    p.path('M-17,-62Q-17,-76 0,-76T17,-62', 'none', NAVY, 6.2).path('M-17,-62Q-17,-76 0,-76T17,-62', 'none', STEEL, 2.6)       # the handle
    p.rect(-48, -64, 96, 64, 13, STEEL, NAVY, 2.4)
    if cutaway:
        p.rect(-40.5, -56.5, 81, 49, 8, PAPER, STEEL_D, 1.8)
        p.ellipse(-17, -16.5, 19, 6, '#E9C88F', NAVY, 1.6).ellipse(-17, -21.5, 19, 6, '#F2D7A6', NAVY, 1.6).ellipse(-17, -26.5, 19, 6, '#F6DFB4', NAVY, 1.6)
        p.line('M-26,-27.5l3,1.2M-14,-28.6l3,-.8M-10,-25.4l2.4,.4', WOOD_D, 1.3)
        p.path('M5,-12Q2.5,-28 15,-29.5Q18.5,-38 26,-31Q37,-30 35,-12Z', mix(C[2], WHITE, .3), NAVY, 1.6)
        p.circle(13, -19.5, 2.4, C[3], None).circle(22.5, -23.5, 2.4, C[4], None).circle(27.5, -17, 2.2, C[3], None).circle(19, -15.5, 2, SUNNY, None)
        p.line('M-33,-49H-14', STEEL_L, 2.6)
    else:
        p.line('M-48,-41H48', NAVY, 2.2).line('M-36,-52H-8', STEEL_L, 3).rect(-7, -47, 14, 12, 3, STEEL_L, NAVY, 1.9)
        p.line('M-36,-12H-20', STEEL_L, 3)
    return wrap(p.out(x, y), _box(x, y, s, -49.5, -80, 49.5, 0), 'tiffin', part, on, pick, fx, cls)


# ---------------------------------------------------------------- the scene and its checks
def check(width, height, parts, margin=8, states=None):
    """Warnings for a scene: a label that overlaps another label, a label closer than `margin` to the edge, anything outside the viewBox.
    states: {'name': [part names shown together]}; with it, two labels count as overlapping only when one state shows both
    (a name tag and the thought bubble that replaces it may share a place)."""
    out, labs = [], []
    for f in parts:
        b = getattr(f, 'box', None)
        for l in getattr(f, 'labels', []): labs.append(l + (getattr(f, 'part', None),))
        if b is None: continue
        if b[0] < -.5 or b[1] < -.5 or b[2] > width + .5 or b[3] > height + .5:
            out.append(f'{f.name or "a part"} leaves the viewBox: box ({n(b[0])}, {n(b[1])}) to ({n(b[2])}, {n(b[3])}) in {width} × {height}')
    for l in labs:
        if l[0] < margin or l[1] < margin - 4 or l[2] > width - margin or l[3] > height - margin + 4:
            out.append(f'label "{l[4]}" is closer than {margin} to the edge: box ({n(l[0])}, {n(l[1])}) to ({n(l[2])}, {n(l[3])})')
    def together(a, b):
        if states is None or a[5] is None or b[5] is None or a[5] == b[5]: return True
        return any(a[5] in st and b[5] in st for st in states.values())
    for i, a in enumerate(labs):
        for b in labs[i + 1:]:
            if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3] and together(a, b): out.append(f'labels "{a[4]}" and "{b[4]}" overlap')
    return out


def scene(width, height, parts, aria_label, *, defs='', quiet=False, extra='', states=None):
    """Assemble the figure: <svg viewBox="0 0 width height" role="img" aria-label="…">. Prints every warning of check() unless quiet
    (states: see check()). Adds the effects' <style> only when a part uses fx (or moving rain)."""
    body = ''.join(parts)
    if not quiet:
        for w in check(width, height, parts, states=states): print('scene warning:', w, file=sys.stderr)
    style = f'<style>{FX_CSS}</style>' if 'sk-' in body else ''
    return (f'<svg viewBox="0 0 {n(width)} {n(height)}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(aria_label)}"{extra}>'
            + (f'<defs>{defs}</defs>' if defs else '') + style + body + '</svg>')


def palette_matches_player(css_path):
    """True when the kit's colours equal the player's (pipeline/player/blocks.css)."""
    css = open(css_path, encoding='utf8').read()
    got = dict(re.findall(r'--(c[1-8]|t[1-8]):\s*(#[0-9A-Fa-f]{6})', css))
    return all(got.get(f'c{i}', '').upper() == C[i] and got.get(f't{i}', '').upper() == T[i] for i in C)


# ---------------------------------------------------------------- the gallery
def gallery(page=0):
    """Every item in a grid, each with its name. page=0: all of them, small (fits one render_svg.js picture); page 1 to 3: 16 items each, large."""
    CW, CH, COLS = 100, 104, 4
    items = [
        ('student (girl)', lambda x, y: student(x, y + 34, 66, 'girl')),
        ('student (boy), pointing', lambda x, y: student(x - 6, y + 34, 66, 'boy', pose='pointing')),
        ('thinking', lambda x, y: person(x, y + 34, 66, hair='long', top=5, pose='thinking', skirt=True)),
        ('happy', lambda x, y: person(x, y + 34, 66, hair='short', top=3, pose='happy')),
        ('worried', lambda x, y: person(x, y + 34, 66, hair='bob', top=2, pose='worried', hair_colour='brown')),
        ('sitting', lambda x, y: person(x - 4, y + 34, 66, hair='short', top=6, pose='sitting', skin='tan')),
        ('teacher', lambda x, y: teacher(x - 5, y + 34, 66, pose='pointing')),
        ('office worker', lambda x, y: office_worker(x, y + 34, 66)),
        ('teacher (man), left', lambda x, y: teacher(x + 5, y + 34, 66, 'man', pose='pointing', facing='left')),
        ('office worker (woman)', lambda x, y: office_worker(x, y + 34, 66, 'woman', skin='light')),
        ('bust', lambda x, y: bust(x, y + 30, 19, hair='long', top=8, mood='surprised')),
        ('car + passenger', lambda x, y: car(x, y + 26, 88, colour=1, passenger=dict(hair='long', top=8))),
        ('house', lambda x, y: house(x, y + 32, 78)),
        ('shop', lambda x, y: shop(x, y + 32, 80)),
        ('school', lambda x, y: school(x, y + 34, 76)),
        ('office building', lambda x, y: office(x - 4, y + 34, 70)),
        ('factory', lambda x, y: factory(x, y + 34, 72)),
        ('desk with laptop', lambda x, y: desk(x, y + 30, 84)),
        ('tree', lambda x, y: tree(x, y + 34, 68)),
        ('cloud', lambda x, y: cloud(x, y, 80)),
        ('storm cloud + rain', lambda x, y: group(rain(x - 34, y - 8, x + 34, y + 34, gap=15, moving=False), cloud(x, y - 14, 78, kind='storm'))),
        ('lightning bolt', lambda x, y: bolt(x + 8, y - 34, x - 6, y + 32)),
        ('sun', lambda x, y: sun(x, y, 19)),
        ('backdrop (sky, hills)', lambda x, y: group(backdrop(x - 42, y - 34, x + 42, y + 30, r=8), sun(x + 22, y - 14, 9, face=False), ground(x - 42, x + 42, y + 30, grass=False))),
        ('ground line', lambda x, y: group(ground(x - 42, x + 42, y + 14), tree(x + 20, y + 14, 34))),
        ('road', lambda x, y: group(road(x - 44, x + 44, y + 12, h=14), car(x - 4, y + 12, 52, colour=4))),
        ('street light', lambda x, y: street_light(x - 12, y + 34, 68)),
        ('mobile phone', lambda x, y: phone(x, y + 32, 62)),
        ('book + notebook', lambda x, y: group(book(x - 21, y + 28, 38), book(x + 23, y + 30, 38, kind='notebook', colour=5))),
        ('document', lambda x, y: paper(x, y + 32, 48)),
        ('money bag', lambda x, y: money_bag(x, y + 32, 62)),
        ('coin stack', lambda x, y: coins(x, y + 30, 50)),
        ('rupee note', lambda x, y: rupee_note(x, y, 78)),
        ('bars', lambda x, y: group(ground(x - 38, x + 38, y + 20, grass=False), bar(x - 24, y + 20, 18, 26, colour=1, value='20'), bar(x, y + 20, 18, 42, colour=2, value='35'), bar(x + 24, y + 20, 18, 34, colour=3, value='28'))),
        ('arrows', lambda x, y: group(arrow(x - 36, y - 16, x + 34, y - 16, colour=1), arrow(x - 36, y + 26, x + 34, y + 10, colour=2, curve=.22), arrow(x + 30, y + 30, x - 30, y + 32, colour=4, dash=True))),
        ('speech bubble', lambda x, y: speech(x, y - 8, 'Am I safe?', tail=(x - 22, y + 30))),
        ('thought bubble', lambda x, y: thought(x, y - 10, 'Hmm…', tail=(x - 24, y + 30), colour=5)),
        ('tick and cross', lambda x, y: group(tick(x - 18, y, 14), cross(x + 18, y, 14))),
        ('magnifying glass', lambda x, y: magnifier(x - 9, y - 8, 20)),
        ('flask + test tube', lambda x, y: group(flask(x - 14, y + 32, 62), test_tube(x + 26, y + 32, 58))),
        ('tiffin box', lambda x, y: tiffin(x, y + 28, 76)),
        ('tiffin (closed)', lambda x, y: tiffin(x, y + 28, 76, cutaway=False)),
    ]
    if page: items = items[(page - 1) * 16:page * 16]                       # a page: 16 items, large
    else: COLS = 6                                                          # the overview: everything, small enough for render_svg.js's window
    k = 400 / (COLS * CW); rows = math.ceil(len(items) / COLS); parts = []
    for i, (name, fn) in enumerate(items):
        cx, cy = (i % COLS) * CW + CW / 2, (i // COLS) * CH + 46
        parts.append(Frag(f'<rect x="{cx - CW / 2 + 2}" y="{cy - 44}" width="{CW - 4}" height="{CH - 4}" rx="8" fill="#FFFFFF" stroke="#E3E8EE"/>'))
        parts.append(fn(cx, cy))
        parts.append(Frag(f'<text x="{cx}" y="{cy + 51}" text-anchor="middle" font-family="Outfit,Arial,sans-serif" font-size="8.6" font-weight="600" fill="#44536A">{esc(name)}</text>'))
    body = [Frag(f'<g transform="scale({n(k)})">' + ''.join(parts) + '</g>')]
    return scene(400, math.ceil(rows * CH * k), body, 'The scene kit: every item with its name', quiet=True, extra=' style="max-height:none"')


PAGES = 3

if __name__ == '__main__':
    if '--gallery' in sys.argv:
        out = sys.argv[sys.argv.index('--gallery') + 1]
        page = int(sys.argv[sys.argv.index('--page') + 1]) if '--page' in sys.argv else 0
        open(out, 'w', encoding='utf8').write(gallery(page) + '\n')
        print('wrote', out, f'(page {page} of {PAGES})' if page else f'(all items, small; add --page 1 to {PAGES} for a closer look)')
    else:
        print(__doc__)
