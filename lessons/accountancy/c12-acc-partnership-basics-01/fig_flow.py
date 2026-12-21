#!/usr/bin/env python3
"""Where a firm's money goes, drawn as the firm's own office: coins of income on a shelf -> the P&L A/c ledger -> charges paid out
(a bill, even in a loss) | net profit -> the P&L Appropriation A/c ledger -> the two partners at their desk.
Drawn part by part for the lesson board, with a 'loss year' state (no net profit, so nothing to appropriate).

Parts, in the order Sir names them (the names and their meaning are the lesson's: do not rename):
  bg         the office wall, a window and the shelf: there from the start (data-on)
  inc        the income: two stacks of rupee coins · inflow: it goes into the P&L Account
  pl         the Profit and Loss Account, a ledger sheet on a blue board
  chg        charges leave the P&L Account whatever happens (a bill) · chgitems: "Rent · Loan interest" (only after the sort ask)
  np         net profit goes on, in a year with profit
  app        the P&L Appropriation Account, a ledger sheet on a green board · appitems: the two items written on it (only after the ask)
  share      the shares that go down to the partners · partners: two people at their desk
  loss       the loss year: no net profit, the way to the Appropriation Account is crossed out

Colours (kept for the whole lesson): 7 gold income · 1 blue P&L A/c · 2 orange charges · 3 green net profit and the
Appropriation A/c · 5 purple the partners and what they take · 4 crimson the loss year.

usage: python3 fig_flow.py            check the drawing and write fig_flow.svg
       python3 fig_flow.py --state NAME out.svg   one moment of the lesson (see STATES), for a look with render_svg.js
       python3 fig_flow.py --write    also put it into lesson.json as figures.flow
Standard library only (the scene kit is pipeline/tools/scene.py)."""
import math, os, re, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'pipeline', 'tools'))
import scene as K

W, H = 400, 228
NAVY, C, T, MID = K.NAVY, K.C, K.T, K.MID
PAPER, RULE, MARGIN = '#FFFEF8', '#C9D6EA', '#F2B4BD'
WOOD_L, WOOD, WOOD_D = '#EFD3A6', '#DDB57E', '#B98A55'


def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')


def head(x, y, dx, dy, col, s=8):
    """filled arrowhead with its tip at (x, y), pointing along (dx, dy)"""
    l = math.hypot(dx, dy); dx, dy = dx / l, dy / l; nx, ny = -dy, dx
    bx, by = x - dx * s, y - dy * s
    return f'<path class="t{col}" d="M{f(x)} {f(y)}L{f(bx + nx * s * .6)} {f(by + ny * s * .6)}L{f(bx - nx * s * .6)} {f(by - ny * s * .6)}Z"/>'


def text(x, y, s, cls, anchor='middle'):
    return f'<text class="{cls}" x="{f(x)}" y="{f(y)}" text-anchor="{anchor}">{s}</text>'


def shadow(cx, y, rx, ry=3.2, o=.17):
    """the soft shadow a thing throws on the shelf it stands on"""
    return f'<ellipse cx="{f(cx)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{NAVY}" opacity="{o}"/>'


# ---------------------------------------------------------------- geometry
SHELF = 138                        # the top of the shelf: the coins and the two ledgers stand on it
PL = (88, 52, 174, SHELF)          # x0 y0 x1 y1 of the P&L A/c board
AP = (226, 34, 390, SHELF)         # taller, so its name and the two items fit at full label size
COINS = ((27, 5), (49, 3))         # (x, how many coins): a tall stack behind, a short one in front
ARROW_Y = 110                      # the net profit arrow
P1, P2 = 252, 364                  # the two partners
DESK = (226, 213, 390, 224)        # the partners' desk
TITLE_Y = 22                       # "A year with profit" / "A year of loss: no profit"

DEFS = (f'<linearGradient id="flow-wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFAEE"/><stop offset="1" stop-color="#FBEED6"/></linearGradient>'
        f'<linearGradient id="flow-wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{WOOD_L}"/><stop offset="1" stop-color="{WOOD}"/></linearGradient>'
        f'<linearGradient id="flow-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CFE8FA"/><stop offset="1" stop-color="#F1F9FE"/></linearGradient>'
        f'<linearGradient id="flow-steel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F4F7FB"/><stop offset="1" stop-color="#AEB9C9"/></linearGradient>'
        + ''.join(f'<linearGradient id="flow-b{n}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{K.mix(MID[n], "#FFFFFF", .30)}"/>'
                  f'<stop offset="1" stop-color="{K.mix(C[n], "#FFFFFF", .22)}"/></linearGradient>' for n in (1, 3)))


def backdrop():
    """The office: a warm wall, a window, and the wooden shelf with its brackets and the shadow under it."""
    o = [f'<rect x="2" y="2" width="396" height="224" rx="14" fill="url(#flow-wall) #FDF4E2"/>']
    # the window (soft, without a dark outline, so it stays behind)
    wx, wy, ww, wh = 14, 12, 50, 44
    o.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="5" fill="url(#flow-sky) #DDEFFB" stroke="#D9C29A" stroke-width="3"/>'
             f'<circle cx="{wx + 37}" cy="{wy + 14}" r="6" fill="#FCE39A"/>'
             f'<path d="M{wx + 7} {wy + 31}q-1-7 6-7q3-6 9-2q7-1 6 6q4 3-1 6h-18q-5-1-2-3z" fill="#FFFFFF" opacity=".9"/>'
             f'<path d="M{wx + ww / 2} {wy}v{wh}M{wx} {wy + wh / 2}h{ww}" stroke="#D9C29A" stroke-width="2.2"/>'
             f'<rect x="{wx - 4}" y="{wy + wh - 1}" width="{ww + 8}" height="5" rx="2" fill="#E3CBA0"/>')
    # the shelf: the shadow under it, the brackets, the plank with its grain and a light top edge
    o.append(f'<rect x="12" y="{SHELF + 8}" width="376" height="6" rx="3" fill="{NAVY}" opacity=".09"/>')
    for bx in (40, 204, 302):
        o.append(f'<path d="M{bx} {SHELF + 7}h11v3l-9 11q-2 1-2-2z" fill="{WOOD_D}" stroke="{NAVY}" stroke-width="1.3" stroke-linejoin="round"/>')
    o.append(f'<rect x="9" y="{SHELF}" width="382" height="8.5" rx="2.6" fill="url(#flow-wood) {WOOD}" stroke="{NAVY}" stroke-width="1.6"/>'
             f'<path d="M12 {SHELF + 2.2}H388" stroke="#FFF3DA" stroke-width="1.4" stroke-linecap="round" opacity=".9"/>'
             f'<path d="M30 {SHELF + 5.6}h46M112 {SHELF + 5.2}q30 1.6 62 0M210 {SHELF + 5.8}h28M270 {SHELF + 5.3}q40 1.4 84 0" fill="none" stroke="{WOOD_D}" stroke-width=".9" stroke-linecap="round" opacity=".75"/>')
    return f'<g data-p="bg" data-on="">{"".join(o)}</g>'


def ledger(box, n, head_h, rules, entries=False):
    """An account as a real thing: a ruled ledger sheet held by a clip on a coloured board that stands on the shelf.
    box: the board · n: its palette colour · head_h: the height of the coloured band that holds the account's name ·
    rules: the y of each ruled line · entries: small pen strokes on the lines, as if amounts were already written."""
    x0, y0, x1, y1 = box; cx = (x0 + x1) / 2; c = C[n]
    px0, py0, px1, py1 = x0 + 6, y0 + 9, x1 - 6, y1 - 4; k = 9          # the sheet; k = its folded corner
    o = [shadow(cx, y1 + 1.6, (x1 - x0) / 2 + 3)]
    o.append(f'<rect class="dep" x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" rx="7" fill="url(#flow-b{n}) {MID[n]}" stroke="{c}" stroke-width="2.4"/>')
    o.append(f'<path d="M{x0 + 3.2} {y0 + 8}V{y1 - 8}" stroke="#FFFFFF" stroke-width="1.6" stroke-linecap="round" opacity=".55"/>')      # light on the board's edge
    o.append(f'<path d="M{px0 + 2.5} {py0 + 2.5}H{px1 + 2}V{py1 - k + 2}L{px1 - k + 2} {py1 + 1.6}H{px0 + 2.5}Z" fill="{NAVY}" opacity=".16"/>')   # the sheet's shadow
    o.append(f'<path d="M{px0 + 3} {py0}H{px1 - 3}Q{px1} {py0} {px1} {py0 + 3}V{py1 - k}L{px1 - k} {py1}H{px0 + 3}Q{px0} {py1} {px0} {py1 - 3}V{py0 + 3}Q{px0} {py0} {px0 + 3} {py0}Z" '
             f'fill="{PAPER}" stroke="{NAVY}" stroke-width="1.3" stroke-linejoin="round"/>')
    o.append(f'<path d="M{px0 + .8} {py0 + head_h}V{py0 + 3.4}Q{px0 + .8} {py0 + .8} {px0 + 3.4} {py0 + .8}H{px1 - 3.4}Q{px1 - .8} {py0 + .8} {px1 - .8} {py0 + 3.4}V{py0 + head_h}Z" fill="{T[n]}"/>'
             f'<path d="M{px0 + .8} {py0 + head_h}H{px1 - .8}" stroke="{c}" stroke-width="1.6"/>')
    o.append(f'<path d="M{px0 + 9} {py0 + head_h + 1}V{py1 - 1}" stroke="{MARGIN}" stroke-width="1.1"/>')
    for i, y in enumerate(rules):
        last = y > py1 - k - 1
        o.append(f'<path d="M{px0 + 2} {y}H{px1 - (k + 1 if last else 2)}" stroke="{RULE}" stroke-width="1"/>')
        if entries:
            l = (30, 22, 34, 26)[i % 4]
            o.append(f'<path d="M{px0 + 14} {y - 3.6}h{l}M{px1 - 21 - (k - 3 if last else 0)} {y - 3.6}h13" stroke="#8FA1BF" stroke-width="1.9" stroke-linecap="round" opacity=".85"/>')
    o.append(f'<path d="M{px1} {py1 - k}L{px1 - k} {py1}V{py1 - k + 2.5}Q{px1 - k} {py1 - k} {px1 - k + 2.5} {py1 - k}Z" fill="#DDE5F0" stroke="{NAVY}" stroke-width="1.1" stroke-linejoin="round"/>')
    # the clip that holds the sheet
    o.append(f'<path d="M{cx - 6} {y0 - 1}V{y0 - 5.5}Q{cx - 6} {y0 - 8.5} {cx} {y0 - 8.5}Q{cx + 6} {y0 - 8.5} {cx + 6} {y0 - 5.5}V{y0 - 1}" fill="none" stroke="{NAVY}" stroke-width="1.7"/>'
             f'<rect x="{cx - 14}" y="{y0 - 3.5}" width="28" height="10.5" rx="3.2" fill="url(#flow-steel) #C9D2DF" stroke="{NAVY}" stroke-width="1.6"/>'
             f'<path d="M{cx - 10} {y0 - .4}H{cx + 10}" stroke="#FFFFFF" stroke-width="1.3" stroke-linecap="round" opacity=".9"/>')
    return ''.join(o)


def coin_stacks():
    """Two stacks of rupee coins on the shelf, each with its shadow and a line of light down its side; a sparkle above."""
    o = []
    for x, cnt in COINS:
        w = 34; s = w / 100; top = SHELF - (cnt * 15 + 14) * s
        o.append(shadow(x + 2, SHELF + 1, w / 2 + 2, 2.8))
        o.append(K.coins(x, SHELF + .6, w, count=cnt))
        o.append(f'<path d="M{f(x - w * .33)} {f(top + 4)}V{f(SHELF - 6.5)}" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round" opacity=".6"/>')
    sx, sy = 64, 96                                                        # the sparkle
    o.append(f'<path d="M{sx} {sy - 6}q.8 5.2 6 6q-5.2.8-6 6q-.8-5.2-6-6q5.2-.8 6-6z" fill="#F7C948" stroke="{C[7]}" stroke-width=".9" stroke-linejoin="round"/>')
    return ''.join(o)


def bill(x, y):
    """A paid bill: a slip of paper with a torn lower edge, an orange band and the rupee sign. (x, y) is its top left corner."""
    p = K.Pen(1); p.rupee(x + 17.5, y + 22, 9, C[2], 1.6)
    return (f'<g transform="rotate(-8 {x + 12} {y + 16})">'
            f'<path d="M{x + 2} {y + 2}h24v30l-4-3l-4 3l-4-3l-4 3l-4-3l-4 3z" fill="{NAVY}" opacity=".14"/>'
            f'<path d="M{x} {y}h24v30l-4-3l-4 3l-4-3l-4 3l-4-3l-4 3z" fill="{PAPER}" stroke="{NAVY}" stroke-width="1.4" stroke-linejoin="round"/>'
            f'<path d="M{x + .8} {y + .8}h22.4v6.2h-22.4z" fill="{MID[2]}"/>'
            f'<path d="M{x + 4} {y + 12.5}h16M{x + 4} {y + 17.5}h7M{x + 4} {y + 22.5}h6" stroke="#C9B49A" stroke-width="1.5" stroke-linecap="round"/>'
            f'{p.out(0, 0)}</g>')


def note(x, y, w, n, turn):
    """A small rupee note in colour n, turned a little, with its shadow."""
    return (f'<g transform="rotate({turn} {x} {y})"><rect x="{f(x - w / 2 + 1.5)}" y="{f(y - w / 4 + 1.8)}" width="{w}" height="{f(w / 2)}" rx="2" fill="{NAVY}" opacity=".15"/>'
            f'{K.rupee_note(x, y, w, colour=n)}</g>')


def build(only=None):
    """only: the parts to draw (one moment of the lesson, for a look); None draws them all."""
    o = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Where the firm\'s money goes: '
         'income into the P and L Account, charges paid out, net profit into the Appropriation Account, shared by the partners">',
         f'<defs>{DEFS}</defs>', backdrop()]
    # income: stacks of coins on the shelf
    o.append(f'<g data-p="inc">{coin_stacks()}{text(37, 86, "Income", "lb t7")}</g>')
    o.append(f'<g data-p="inflow"><path class="flow7" d="M68 {ARROW_Y}H{PL[0] - 8}"/>{head(PL[0] - 3, ARROW_Y, 1, 0, 7)}</g>')
    # the P&L Account
    x0, y0, x1, y1 = PL; cx = (x0 + x1) / 2
    o.append(f'<g data-p="pl">{ledger(PL, 1, 28, (101, 112, 123), entries=True)}{text(cx, y0 + 30, "P&amp;L A/c", "lb t1")}</g>')
    # charges leave the P&L Account whatever happens: a bill that has to be paid
    o.append(f'<g data-p="chg"><path class="flow2" d="M{cx} {y1 + 1}V{y1 + 26}"/>{head(cx, y1 + 32, 0, 1, 2)}'
             f'{bill(68, 160)}{text(cx + 4, y1 + 52, "Charges", "lb t2")}</g>')
    o.append(f'<g data-p="chgitems">{text(cx + 2, y1 + 74, "Rent · Loan interest", "lb t2")}</g>')
    # net profit to the Appropriation Account (a year with profit)
    mx = (x1 + AP[0]) / 2
    o.append(f'<g data-p="np"><path class="flow3" d="M{x1 + 4} {ARROW_Y}H{AP[0] - 7}"/>{head(AP[0] - 2, ARROW_Y, 1, 0, 3)}'
             f'{text(mx, 76, "Net", "lb t3")}{text(mx, 94, "profit", "lb t3")}'
             f'{text(200, TITLE_Y, "A year with profit", "lb t3")}</g>')
    # the Appropriation Account
    a0, b0, a1, b1 = AP; ac = (a0 + a1) / 2
    o.append(f'<g data-p="app">{ledger(AP, 3, 45, (110.5, 130.5))}'
             f'{text(ac, b0 + 28, "P&amp;L", "lb t3")}{text(ac, b0 + 48, "Appropriation A/c", "lb t3")}</g>')
    # the two items, written on the sheet's ruled lines
    o.append(f'<g data-p="appitems">{text(a0 + 21, 107, "Partners\' salary", "lb t5", "start")}{text(a0 + 21, 127, "Int. on capital", "lb t5", "start")}</g>')
    # the shares going down to the partners, a note with each
    o.append('<g data-p="share">' + ''.join(f'<path class="flow5" d="M{px} {b1 + 3}V{b1 + 21}"/>{head(px, b1 + 27, 0, 1, 5)}' for px in (P1, P2))
             + note(P1 + 26, b1 + 22, 24, 5, -14) + note(P2 - 26, b1 + 22, 24, 5, 12) + '</g>')
    # the partners at their desk
    d0, e0, d1, e1 = DESK
    g = ['<g data-p="partners">',
         K.bust(P1, e0 + 2, 15, hair='short', top=5, mood='smile', facing='right', hair_colour='dark', glasses=True),
         K.bust(P2, e0 + 2, 15, hair='bob', top=K.mix(C[5], '#FFFFFF', .62), mood='happy', facing='left', hair_colour='black', skin='tan'),
         f'<rect x="{d0 + 3}" y="{e1 - 1}" width="{d1 - d0 - 6}" height="3.2" rx="1.6" fill="{NAVY}" opacity=".12"/>',
         f'<rect x="{d0}" y="{e0}" width="{d1 - d0}" height="{e1 - e0}" rx="3" fill="url(#flow-wood) {WOOD}" stroke="{NAVY}" stroke-width="1.6"/>',
         f'<path d="M{d0 + 4} {e0 + 2.6}H{d1 - 4}" stroke="#FFF3DA" stroke-width="1.4" stroke-linecap="round" opacity=".9"/>',
         f'<path d="M{d0 + 20} {e0 + 7}h50M{d0 + 96} {e0 + 7.4}q24 1.2 48 0" fill="none" stroke="{WOOD_D}" stroke-width=".9" stroke-linecap="round" opacity=".75"/>',
         text((P1 + P2) / 2, 203, 'Partners', 'lb t5'), '</g>']
    o.append(''.join(str(x) for x in g))
    # the loss year: no net profit, nothing reaches the Appropriation Account
    o.append(f'<g data-p="loss"><path class="ln thin dash" d="M{x1 + 4} {ARROW_Y}H{AP[0] - 4}"/>'
             f'<path class="ray" d="M{mx - 10} {ARROW_Y - 10}l20 20M{mx + 10} {ARROW_Y - 10}l-20 20"/>'
             f'{text(200, TITLE_Y, "A year of loss: no profit", "lb t4")}</g>')
    o.append('</svg>')
    if only is not None: o = [x for x in o if not str(x).startswith('<g data-p="') or re.match(r'<g data-p="([^"]+)"', str(x)).group(1) in only]
    return ''.join(str(x) for x in o)


svg = build()
ALL = ['bg', 'inc', 'inflow', 'pl', 'chg', 'chgitems', 'np', 'app', 'appitems', 'share', 'partners', 'loss']
STATES = {'start': ['bg', 'partners'],                                                              # s01: the two partners
          'profit': ['bg', 'inc', 'inflow', 'pl', 'chg', 'np', 'app', 'share', 'partners'],         # s03, before the ask
          'loss': ['bg', 'inc', 'inflow', 'pl', 'chg', 'app', 'partners', 'loss'],                  # s03, the ask
          'full': [x for x in ALL if x != 'loss']}                                                  # s05: the two checks


def check():
    bad = []
    def ok(c, m):
        if not c: bad.append(m)
    names = [x for m in re.findall(r'data-p="([^"]+)"', svg) for x in m.split()]
    ok(names == ALL, f'parts changed: {names}')
    ok(re.findall(r'data-p="([^"]+)" data-on', svg) == ['bg'], 'only the backdrop is there from the start')
    for cls, x, y, anchor, s in re.findall(r'<text class="([^"]+)" x="([\d.]+)" y="([\d.]+)" text-anchor="(\w+)">([^<]*)</text>', svg):
        x, y = float(x), float(y); w = len(s.replace('&amp;', '&')) * 19 * K.CHAR_W
        xa, xb = (x - w / 2, x + w / 2) if anchor == 'middle' else (x, x + w)
        ok(8 <= y - 14 and y <= H - 6, f'label "{s}" at y={y} is too close to the edge')
        ok(xa >= 4 and xb <= W - 4, f'label "{s}" runs from {xa:.0f} to {xb:.0f}: outside the figure')
        if 'Partners\'' in s or 'Int.' in s: ok(xb <= AP[2] - 8, f'"{s}" runs off the Appropriation sheet ({xb:.0f})')
    ok(len(re.findall(r'<text', svg)) == 13, 'a label was added or lost')
    ok(not re.search(r'<script|\son\w+\s*=|javascript:|<foreignObject|href', svg, re.I), 'forbidden content in the SVG')
    ok(not re.search(r'[ऀ-ॿ]', svg), 'Devanagari in the figure')
    ok(AP[0] - PL[2] >= 44, 'the net profit arrow is too short to read')
    ok(PL[3] == AP[3] == SHELF, 'both ledgers stand on the shelf')
    if bad:
        print('CHECKS FAILED:'); [print('  ', b) for b in bad]; return False
    print('all checks passed'); return True


if __name__ == '__main__':
    if '--state' in sys.argv:
        i = sys.argv.index('--state'); open(sys.argv[i + 2], 'w').write(build(set(STATES[sys.argv[i + 1]])) + '\n'); sys.exit(0)
    good = check()
    with open(os.path.join(HERE, 'fig_flow.svg'), 'w') as fh: fh.write(svg + '\n')
    print('wrote', os.path.join(HERE, 'fig_flow.svg'), f'({len(svg)} characters)')
    if '--write' in sys.argv:
        lp = os.path.join(HERE, 'lesson.json'); L = json.load(open(lp)); L.setdefault('figures', {})['flow'] = svg
        json.dump(L, open(lp, 'w'), ensure_ascii=False, indent=1); print('figures.flow written into', lp)
    sys.exit(0 if good else 1)
