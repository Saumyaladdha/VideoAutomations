#!/usr/bin/env python3
"""Figures for the deed-of-hire lesson (Ch 9 Q5), drawn part by part.
  deal  the opening: peasant and moneylender, the carts and bullocks sold one way and hired back, Rs 4 a month, a receipt
  same  (5.1) before / after: the very same cart and bullocks, first his own, then on hire
  year  (5.2) twelve months at Rs 4 = Rs 48 (a drawing in the copy)
  rcpt  (5.3) the receipt clause as a flow: paid, no receipt, "not paid", pay again, the court
Colours stay fixed across the lesson: peasant 2 orange, moneylender 5 purple, carts and bullocks 7 gold, money 3 green,
receipt 6 teal, the trap (denied, pay again) 4 crimson.
usage: python3 fig_deal.py   writes fig_<name>.svg for render_svg.js; make_lesson.py imports FIGS. Standard library only."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))


def svg(name, h, label, body, x0=0, w=400):
    return f'<svg viewBox="{x0} 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}">{body}</svg>'


def person(cx, top, c, hat):
    """a simple person: head, headwear, body. c = palette colour."""
    hy = top + 13
    head = f'<circle class="ln s{c} f{c}" cx="{cx}" cy="{hy}" r="12"/>'
    if hat == 'turban':
        hw = f'<path class="ln s{c} f{c}" d="M{cx-14} {hy-3}Q{cx} {hy-24} {cx+14} {hy-3}Q{cx} {hy-9} {cx-14} {hy-3}Z"/>'
    else:
        hw = f'<rect class="ln s{c} f{c}" x="{cx-11}" y="{hy-21}" width="22" height="9" rx="2"/>'
    body = f'<path class="ln s{c} f{c}" d="M{cx-20} {top+70}L{cx-16} {top+36}Q{cx} {top+28} {cx+16} {top+36}L{cx+20} {top+70}Z"/>'
    return head + hw + body


def cart(x, y):
    """a bullock pulling a cart, facing left; x, y = top-left of the group (about 84 x 40)."""
    c = 7
    return (f'<g class="dep">'
            f'<ellipse class="ln s{c} f{c}" cx="{x+20}" cy="{y+20}" rx="16" ry="9"/>'
            f'<circle class="ln s{c} f{c}" cx="{x+3}" cy="{y+14}" r="6"/>'
            f'<path class="ln s{c}" d="M{x-1} {y+9}l-4 -6M{x+7} {y+9}l4 -6M{x+10} {y+27}v8M{x+30} {y+27}v8M{x+36} {y+18}H{x+46}"/>'
            f'<rect class="ln s{c} f{c}" x="{x+46}" y="{y+6}" width="36" height="18" rx="2"/>'
            f'<circle class="ln s{c}" cx="{x+64}" cy="{y+30}" r="9" fill="#FBFAF6"/>'
            f'<path class="ln thin s{c}" d="M{x+64} {y+21}v18M{x+55} {y+30}h18"/></g>')


def receipt(x, y, c=6):
    return (f'<path class="ln s{c} f{c}" d="M{x} {y}h18l6 6v24h-24Z"/>'
            f'<path class="ln thin s{c}" d="M{x+4} {y+11}h14M{x+4} {y+17}h14M{x+4} {y+23}h10"/>')


def arrow(x1, y, x2, c, cls='ln'):
    d = 1 if x2 > x1 else -1
    return (f'<path class="{cls} s{c}" d="M{x1} {y}H{x2 - d*8}"/>'
            f'<path class="s{c} f{c}" style="stroke-width:2" d="M{x2} {y}l{-d*11} -6v12Z"/>')


def text(x, y, s, cls, anchor='middle'):
    return f'<text class="lb {cls}" x="{x}" y="{y}" text-anchor="{anchor}">{s}</text>'


def tap(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="transparent"/>'


# ---------------------------------------------------------------- deal (opening)
def deal():
    P, M = 58, 342                                       # centres of the peasant and the moneylender
    b = ''
    b += f'<g data-p="pz" data-pick="peasant">{person(P, 44, 2, "turban")}{text(P, 140, "Peasant", "t2")}{tap(14, 26, 92, 124)}</g>'
    b += f'<g data-p="ml" data-pick="ml">{person(M, 44, 5, "cap")}<rect class="ln s5 f5" x="{M+14}" y="86" width="16" height="20" rx="2"/>{text(M, 140, "Moneylender", "t5")}{tap(290, 26, 104, 124)}</g>'
    b += f'<g data-p="cart">{cart(158, 64)}{text(200, 126, "2 carriages, 4 bullocks", "t7")}</g>'
    b += f'<g data-p="sold">{text(200, 24, "“I have sold to you”", "t4")}{arrow(92, 38, 306, 4)}</g>'
    b += f'<g data-p="hire">{arrow(306, 160, 92, 1)}{text(200, 182, "on hire: “the very same”", "t1")}</g>'
    b += f'<g data-p="pay">{arrow(92, 202, 300, 3, "ln dash")}{text(196, 228, "Rupees four a month", "t3")}</g>'
    b += f'<g data-p="rc">{receipt(318, 192)}</g>'
    b += f'<g data-p="rcq">{text(352, 214, "?", "t6", "start")}</g>'                       # swapped for pen on the s01b answer
    b += f'<g data-p="pen" class="glow"><path class="ln s5" style="stroke-width:3.4" d="M354 182L336 204"/>{text(396, 242, "his handwriting", "t5", "end")}</g>'
    return svg('deal', 250, 'A peasant sells his carts and bullocks to a moneylender and hires them back at Rupees four a month, with a receipt', b)


# ---------------------------------------------------------------- same (5.1)
def same():
    b = '<g data-on><path class="ln thin" d="M200 30V118"/></g>'
    b += f'<g data-p="bef">{text(100, 22, "Before the debt", "")}{person(34, 40, 2, "turban")}{cart(72, 70)}{text(114, 136, "his own", "t2")}</g>'
    b += f'<g data-p="aft">{text(300, 22, "After the deed", "")}{person(234, 40, 2, "turban")}{cart(272, 70)}{text(314, 136, "on hire", "t1")}</g>'
    b += f'<g data-p="rent">{text(314, 160, "Rupees four a month", "t3")}</g>'
    b += f'<g data-p="vs"><path class="ln dash s7" d="M114 148C130 204 314 204 314 172"/>{text(222, 214, "“the very same”", "t7")}</g>'
    b += f'<g data-p="hl">{text(200, 240, "owner → hirer: debt made him helpless", "t4")}</g>'
    return svg('same', 250, 'Before the debt the cart and bullocks are his own; after the deed he hires the very same ones', b, 12, 380)


# ---------------------------------------------------------------- year (5.2), a drawing in the copy
def year():
    """twelve empty month boxes from the start (the year the question asks about); the 4s and the total appear after the answer"""
    months = 'JFMAMJJASOND'
    base, fill = '', ''
    x0, w, gap = 14, 28, 3.2
    for i, m in enumerate(months):
        x = x0 + i * (w + gap)
        base += f'{text(x + w/2, 22, m, "sm")}<rect class="ln s3" fill="#fff" x="{x:.1f}" y="30" width="{w}" height="32" rx="4"/>'
        fill += f'<rect class="f3" x="{x + 2:.1f}" y="32" width="{w - 4}" height="28" rx="3"/>{text(x + w/2, 52, "4", "sm t3")}'
    assert abs(x0 + 12 * (w + gap) - gap - 386) < 1, 'the strip must end 14 from the right edge'
    assert 12 * 4 == 48
    b = f'<g data-on>{base}</g><g data-p="fill">{fill}</g><g data-p="tot">{text(200, 92, "12 months × Rs 4 = Rs 48", "t3")}</g>'
    return svg('year', 104, 'Twelve months, Rs 4 in each, make Rs 48 in a year', b)


# ---------------------------------------------------------------- rcpt (5.3)
def rcpt():
    P, M = 44, 356
    b = f'<g data-on>{person(P, 8, 2, "turban")}{text(P, 100, "Peasant", "t2")}{person(M, 8, 5, "cap")}{text(M - 8, 100, "Moneylender", "t5")}</g>'
    b += f'<g data-p="pay">{arrow(76, 34, 318, 3)}{text(197, 24, "Rs 4 paid", "t3")}</g>'
    b += f'<g data-p="rq">{receipt(186, 46)}{text(214, 68, "?", "t6", "start")}</g>'
    b += f'<g data-p="ref">{receipt(186, 46)}<path class="ln s4" style="stroke-width:3" d="M180 44L216 80M216 44L180 80"/>{text(222, 70, "refused", "t4", "start")}</g>'
    b += f'<g data-p="den">{text(200, 124, "No receipt = “not paid”", "t4")}</g>'
    b += f'<g data-p="again">{arrow(250, 150, 76, 4)}{text(163, 172, "pay again!", "t4")}</g>'
    b += (f'<g data-p="court"><path class="ln" d="M280 150L310 134L340 150ZM284 152H336M290 154V176M310 154V176M330 154V176M280 178H340"/>'
          f'{text(310, 200, "deed enforced in court", "")}</g>')
    return svg('rcpt', 208, 'The peasant pays Rs 4, gets no receipt, the payment counts as not paid, he is asked to pay again and the court enforces the deed', b)


FIGS = {'deal': deal(), 'same': same(), 'year': year(), 'rcpt': rcpt()}

if __name__ == '__main__':
    for k, v in FIGS.items():
        assert 'script' not in v and 'on' + 'click' not in v
        open(os.path.join(HERE, f'fig_{k}.svg'), 'w').write(v)
        print('wrote', f'fig_{k}.svg')
