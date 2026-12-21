#!/usr/bin/env python3
"""The story scene of the explainer demo: Riya in her car on a highway when a storm starts, built from the scene kit
(pipeline/tools/scene.py) part by part, in the order Sir tells the story.

  sky, road            there from the start
  car + riya_s         the car drives in with Riya smiling at the wheel · tag: her name
  cloud, rain          the storm starts · riya_w: she is worried · think: "Am I safe?"
  bolt + glare         the lightning strikes the roof
  pathA / pathB        the two paths the student chooses between (pick: body / cabin)
  flow, lab_charge     the charge runs over the outer surface to the ground (orange flow lines)
  e0                   "E = 0" inside the cabin: appears only after the student has decided · riya_h: she is happy
  tiffin               the daily-life analogy, beside the car
  sunny                the storm has passed (the last scene)

usage: python3 fig_storm.py                    check the scene and write fig_storm.svg
       python3 fig_storm.py --state NAME out   write one moment of the story (see STATES) for a look with render_svg.js
Standard library only."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))          # pipeline/tools
import scene as K

W, H = 400, 310
ROAD = 268                                 # the top of the road
CX, CW = 134, 232                          # the car: middle of its wheels, length
P = K.car_points(CX, ROAD, CW)
SEAT = P['seat']
STRIKE = (CX + 8, P['roof'][1])            # where the bolt meets the roof
f = K.n


SIDES = lambda gap: K.car_sides(CX, ROAD, CW, gap, STRIKE[0])       # the two ways down the outside of the body, from the strike point


def parts():
    o = []
    # ---- there from the start: the sky and the road
    o.append(K.backdrop(3, 3, 397, ROAD + 8, kind='storm', part='sky', on=True))
    o.append(K.group(K.backdrop(3, 3, 397, ROAD + 8, kind='day'), K.sun(44, 44, 17), K.cloud(196, 40, 62), part='sunny'))
    o.append(K.road(3, 397, ROAD, h=14, part='road', on=True))
    o.append(K.rain(12, 72, 390, ROAD - 3, gap=31, part='rain'))
    o.append(K.cloud(CX + 6, 42, 150, kind='storm', part='cloud', fx='drop drift'))
    # ---- the car, the cabin's glow of "no field", Riya (three faces), the bolt
    o.append(K.car(CX, ROAD, CW, colour=1, part='car', fx='left'))
    cab = 'M' + 'L'.join(f'{f(x)},{f(y)}' for x, y in P['cabin']) + 'Z'
    o.append(K.wrap(f'<path d="{cab}" fill="#BDEBCF" opacity=".75"/>', None, part='e0'))
    for name, mood, fx in (('riya_s', 'smile', 'left'), ('riya_w', 'worried', None), ('riya_h', 'happy', 'pop')):
        o.append(K.bust(*SEAT, hair='pony', top=8, mood=mood, part=name, fx=fx))
    o.append(K.bolt(STRIKE[0] + 11, 66, STRIKE[0], STRIKE[1] - 1, w=26, part='bolt', fx='flash flicker'))
    o.append(K.wrap(f'<rect x="3" y="3" width="394" height="{ROAD + 5}" rx="14" fill="#FFF4B8" pointer-events="none"/>', None, part='bolt', fx='glare'))
    # ---- her name, then her thought
    o.append(K.speech(258, 124, 'Riya', tail=(SEAT[0] + 14, SEAT[1] - 40), colour=8, part='tag', fx='pop'))
    o.append(K.thought(268, 120, 'Am I safe?', tail=(SEAT[0] + 14, SEAT[1] - 44), part='think', fx='pop'))
    # ---- the two paths to choose between
    a = ''.join(f'<path d="{K.smooth(pts[1:])}" fill="none" stroke="{K.C[6]}" stroke-width="2.6" stroke-dasharray="3 7" stroke-linecap="round"/>'
                f'<path d="{K.smooth(pts[2:])}" fill="none" stroke="transparent" stroke-width="26"/>' + K.arrow_head(pts[-1][0], ROAD - 1, 6) for pts in SIDES(9).values())
    la = K.label('over the body?', 64, ROAD + 32, colour=6, size='sm')
    o.append(K.wrap(a + la + f'<rect x="14" y="{ROAD + 16}" width="100" height="22" fill="transparent"/>', None, part='pathA', pick='body', labels=la.labels))
    bx0, bx1 = STRIKE[0] + 1, STRIKE[0] + 5
    b = (f'<path d="M{f(bx0)},{f(STRIKE[1] + 5)}L{f(bx1)},{ROAD - 9}" fill="none" stroke="{K.C[5]}" stroke-width="2.6" stroke-dasharray="3 7" stroke-linecap="round"/>'
         + K.arrow_head(bx1 + .3, ROAD - 1, 5) + f'<rect x="{f(bx0 - 17)}" y="{f(STRIKE[1] + 12)}" width="40" height="{f(ROAD - STRIKE[1] - 12)}" fill="transparent"/>')
    lb = K.label('through the cabin?', 192, ROAD + 32, colour=5, size='sm')
    o.append(K.wrap(b + lb + f'<rect x="132" y="{ROAD + 16}" width="122" height="22" fill="transparent"/>', None, part='pathB', pick='cabin', labels=lb.labels))
    # ---- what really happens: the charge runs over the outer surface to the ground
    fl = ''.join(f'<path class="flow2" d="{K.smooth(pts)}"/>' + K.arrow_head(pts[-1][0], ROAD - .5, 2, 9) for pts in SIDES(5.5).values())
    o.append(K.wrap(fl, None, part='flow'))
    o.append(K.label('charge', 265, 186, colour=2, anchor='start', part='lab_charge'))
    o.append(K.label('to the ground', 306, ROAD + 32, colour=2, size='sm', part='lab_charge'))
    o.append(K.label('E = 0', P['cabin'][0][0] + 27, SEAT[1] - 15, colour=3, part='e0', fx='pop'))
    # ---- the analogy, beside the car: a steel tiffin around the food
    panel = K.Frag(f'<rect x="244" y="8" width="149" height="150" rx="13" fill="#FFFFFF" stroke="{K.C[7]}" stroke-width="2.2"/>', (244, 8, 393, 158))
    o.append(K.group(panel, K.label('a steel tiffin', 318.5, 31, colour=7), K.tiffin(318.5, 129, 112), K.label('food stays safe', 318.5, 149, colour=3, size='sm'),
                     part='tiffin', fx='pop', cls='dep'))
    return o


STATES = {'start': ['sky', 'road'],
          'drive': ['sky', 'road', 'car', 'riya_s', 'tag'],
          'storm': ['sky', 'road', 'car', 'riya_w', 'cloud', 'rain', 'bolt', 'think'],
          'pick': ['sky', 'road', 'car', 'riya_w', 'cloud', 'rain', 'bolt', 'pathA', 'pathB'],
          'flow': ['sky', 'road', 'car', 'riya_h', 'cloud', 'rain', 'bolt', 'flow', 'lab_charge', 'e0'],
          'tiffin': ['sky', 'road', 'car', 'riya_h', 'cloud', 'rain', 'bolt', 'flow', 'lab_charge', 'e0', 'tiffin'],
          'sunny': ['sky', 'sunny', 'road', 'car', 'riya_h', 'e0', 'tiffin']}
ARIA = 'Riya in her car on a highway in a storm: lightning strikes the car and the charge runs over its metal body to the ground'


def build(only=None):
    ps = parts()
    if only is not None:
        import re
        ps = [p for p in ps if set(re.findall(r'^<g data-p="([^"]+)"', p)) & set(only)]
    svg = K.scene(W, H, ps, ARIA, quiet=only is not None, states=STATES)
    if only is not None: svg = svg.replace('</style>', 'svg *{animation:none!important}</style>')     # a still picture of that moment
    return svg


if __name__ == '__main__':
    if '--state' in sys.argv:
        i = sys.argv.index('--state'); open(sys.argv[i + 2], 'w', encoding='utf8').write(build(STATES[sys.argv[i + 1]]) + '\n'); print('wrote', sys.argv[i + 2])
    else:
        svg = build()
        bad = K.check(W, H, parts(), states=STATES)
        open(os.path.join(HERE, 'fig_storm.svg'), 'w', encoding='utf8').write(svg + '\n')
        print('wrote', os.path.join(HERE, 'fig_storm.svg'), f'({len(svg)} characters)', 'all checks passed' if not bad else f'{len(bad)} warnings')
        sys.exit(1 if bad else 0)
