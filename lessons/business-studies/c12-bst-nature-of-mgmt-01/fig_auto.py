#!/usr/bin/env python3
"""The daily-life analogy for s05, drawn beside the real case: an auto-rickshaw that reached on time (tick: effective)
and its fare meter that ran over the planned fare (cross: not efficient). Shown as a `draw` block after L5.

Colours: auto orange (2), meter teal (6); neither colour names a part of figures.project, so nothing is confused.

usage: python3 fig_auto.py           write fig_auto.svg (scene-kit warnings for overlaps or overflow go to stderr)
       python3 fig_auto.py --write   also put it into lesson.json as figures.auto
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'pipeline', 'tools'))
import scene as K

W, H = 400, 120
GROUND = 86


def auto(x, y, s=1.15):
    """A side-view auto-rickshaw facing right, wheels standing on (x, y)."""
    p = K.Pen(s)
    p.path('M-56,-12V-46Q-56,-66 -36,-66H20Q36,-66 43,-50L56,-22V-12Z', K.col(2), K.NAVY, 2.4)          # body and canopy
    p.path('M-46,-56H16Q27,-56 32,-46L38,-32H-46Z', K.GLASS, K.NAVY, 1.9)                               # open side
    p.line('M-10,-56V-32', K.NAVY, 1.7)                                                                  # pillar
    p.path('M-56,-56V-50Q-56,-66 -36,-66H20Q31,-66 37,-56Z', K.SLATE, K.NAVY, 2.2)                         # the black canopy
    p.path('M56,-30Q50,-30 50,-26T56,-22Z', K.SUNNY, K.NAVY, 1.7)                                        # headlight
    for cx, r in ((-36, 11), (38, 9)):                                                                  # two rear wheels seen as one, one front
        p.circle(cx, -r, r, K.SHOE, K.NAVY, 2.2).circle(cx, -r, 3.6, K.STEEL_L, K.NAVY, 1.6)
    return K.wrap(p.out(x, y), K._box(x, y, s, -56, -66, 56, 0), 'auto')


def meter(x, y, s=1.0):
    """A fare meter on its stand, bottom at (x, y): a teal box, a display with rupee signs, the flag on top."""
    p = K.Pen(s)
    p.line('M0,0V-14', K.NAVY, 2.4)
    p.rect(-34, -76, 68, 62, 9, K.col(6), K.NAVY, 2.4)
    p.rect(-26, -66, 52, 26, 4, K.WHITE, K.NAVY, 1.9)
    for cx in (-14, 0, 14): p.rupee(cx, -53, 16, K.C[4], 1.8)
    p.circle(-14, -27, 5, K.WHITE, K.NAVY, 1.6).circle(14, -27, 5, K.WHITE, K.NAVY, 1.6)
    p.line('M22,-76V-96', K.NAVY, 2.2).rect(22, -96, 20, 12, 2, K.col(4), K.NAVY, 1.7)                   # the flag
    return K.wrap(p.out(x, y), K._box(x, y, s, -34, -96, 42, 0), 'meter')


def svg():
    parts = [K.ground(14, 386, GROUND, grass=False),
             auto(105, GROUND, .95), K.tick(172, 24, 12),
             meter(290, GROUND, .78), K.cross(340, 24, 12),
             K.label('Reached on time', 105, 109, colour=3),
             K.label('Fare over the plan', 296, 109, colour=4)]
    return K.scene(W, H, parts, 'An auto that reached on time, and its fare meter that ran over the planned fare')


if __name__ == '__main__':
    s = svg()
    open(os.path.join(HERE, 'fig_auto.svg'), 'w').write(s)
    if '--write' in sys.argv:
        fn = os.path.join(HERE, 'lesson.json'); L = json.load(open(fn))
        L.setdefault('figures', {})['auto'] = s
        json.dump(L, open(fn, 'w'), ensure_ascii=False, indent=1); open(fn, 'a').write('\n')
        print('figures.auto written into lesson.json')
    print(f'fig_auto.svg: {len(s)} chars')
