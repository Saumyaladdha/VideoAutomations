#!/usr/bin/env python3
"""21 December 2026: the outsider test (rules v2, R7), the figure rule, the tap rule and ask review 1 (review/ask-review-1.md), applied to this lesson.

It rewrites the sections and the figures of lesson.json (the question, the model answer's sentences and the end stay).
make_lesson.py in this folder is the generator of the FIRST version (before rules 2): do not run it.

The lesson now has one ask (final check, 21 December 2026): (5.3) (II), which complaint about receipts the ryots' petitions made,
asked first as a prediction and proved in (5.3) (every option is about receipts, so the word cannot decide). The year's hire of (5.2)
was an ask until the final check failed it on the outsider test (4 x 12 once the rate is read out): Sir now writes the whole of (5.2).
With one ask at 19 s, everything after it is one stretch of talk, so the lines after the ask were trimmed of repetition to keep it
inside 45 s (R7): one sentence each in s06 and s08, two short ones in s02 and s05, one exam tip at the end.
Removed after the review: the sort on (5.1) (a reading ask), the catch on (5.2) (read off the source), the examine on (5.3) (I),
the pick "who enforces the deed" (common sense says court), the map scene (no mark, and a year the question does not have).
Figures are plain boxes and lines of words: no people, no icons, no empty boxes; every result line has its own free space.

usage: python3 reshape_r7.py     (standard library only)"""
import os, json, re
HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, 'lesson.json'); L = json.load(open(path))
Q = json.load(open(os.path.join(HERE, 'question.json')))


def S(hi, dev, en): return {'hi': hi, 'dev': dev, 'en': en}


def t(x, y, s, cls='lb sm', anchor='middle'):
    return f'<text class="{cls}" x="{x:g}" y="{y:g}" text-anchor="{anchor}">{s}</text>'


def svg_open(h, label):
    return f'<svg viewBox="0 0 400 {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}">'


def arrow(x0, x1, y, cls='ln'):
    return f'<path class="{cls}" d="M{x0} {y}H{x1}"/><path class="{cls}" d="M{x1 - 8} {y - 6}l9 6l-9 6"/>'


# ---------------------------------------------------------------- figures
def fig_same():
    """(5.1) sold, then hired back: two boxes of words from the deed, and a line for what they reveal."""
    p = [svg_open(132, 'Before the debt the carriages and bullocks are his own; after the deed he has the very same ones on hire')]
    p.append('<g data-p="bef"><rect class="ln s2 f2" x="12" y="12" width="172" height="76" rx="6"/>'
             + t(98, 32, 'Before the debt') + t(98, 55, 'his own carriages', 'lb t2') + t(98, 78, 'and bullocks', 'lb t2') + '</g>')
    p.append('<g data-p="vs">' + t(200, 40, 'sold') + arrow(189, 211, 52) + '</g>')
    p.append('<g data-p="aft"><rect class="ln s3 f3" x="216" y="12" width="172" height="76" rx="6"/>'
             + t(302, 32, 'After the deed') + t(302, 55, 'the very same,', 'lb t3') + t(302, 78, 'hired: Rs 4 a month', 'lb t3') + '</g>')
    p.append('<g data-p="hl">' + t(200, 116, 'owner → hirer: debt made him helpless', 'lb t4') + '</g>')
    return ''.join(p) + '</svg>'


def fig_year():
    """(5.2) twelve months, Rs 4 in each: the working of the first ask, kept beside the answer. Each box comes with its 4 (no empty boxes)."""
    months = 'JFMAMJJASOND'; step = 31.2; x0 = 28
    p = [svg_open(100, 'Twelve months, Rs 4 in each, make Rs 48 in a year')]
    p.append('<g data-p="mon" data-on>' + ''.join(t(x0 + i * step, 22, m) for i, m in enumerate(months)) + '</g>')
    p.append('<g data-p="fill">' + ''.join(
        f'<rect class="ln thin s3 f3" x="{x0 + i * step - 12:g}" y="30" width="24" height="28" rx="3"/>' + t(x0 + i * step, 50, '4', 'lb sm t3')
        for i in range(12)) + '</g>')
    p.append('<g data-p="tot">' + t(200, 86, '12 months × Rs 4 = Rs 48', 'lb t3') + '</g>')
    return ''.join(p) + '</svg>'


def fig_rcpt():
    """(5.3) the clause: the peasant pays, the receipt is the moneylender's to write, and without it there is no claim.
    Two free lines below: the ryots' complaint (after the ask) and what it led to."""
    p = [svg_open(172, 'The peasant pays the hire; the receipt is written by the moneylender; with no receipt he cannot claim that the hire was paid')]
    p.append('<g data-p="pay"><rect class="ln s2 f2" x="12" y="12" width="140" height="60" rx="6"/>'
             + t(82, 37, 'Peasant pays', 'lb t2') + t(82, 60, 'hire: Rs 4', 'lb t2') + arrow(158, 190, 42) + '</g>')
    p.append('<g data-p="rq"><rect class="ln s5 f5" x="198" y="12" width="190" height="60" rx="6"/>'
             + t(293, 37, 'Receipt: written', 'lb t5') + t(293, 60, 'by the moneylender', 'lb t5') + '</g>')
    p.append('<g data-p="den">' + t(200, 100, 'No receipt = no claim that hire was paid', 'lb t4') + '</g>')
    p.append('<g data-p="ref">' + t(200, 128, 'Ryots’ complaint: receipts were refused', 'lb t1') + '</g>')
    p.append('<g data-p="court">' + t(200, 156, 'Pay again: the court enforces the deed', 'lb t4') + '</g>')
    return ''.join(p) + '</svg>'


FIGS = {'same': fig_same(), 'year': fig_year(), 'rcpt': fig_rcpt()}
for name, svg in FIGS.items():
    assert 'script' not in svg.lower()
    h = float(re.search(r'viewBox="0 0 400 (\d+)"', svg).group(1))
    for y in re.findall(r'<text[^>]* y="([\d.]+)"', svg):
        assert 8 <= float(y) <= h - 8, (name, y)
    open(os.path.join(HERE, f'fig_{name}.svg'), 'w').write(svg)

# ---------------------------------------------------------------- the model answer, word for word
ANS = ' '.join(x.get('line', '') for x in Q['model_answer']) if isinstance(Q.get('model_answer'), list) else str(Q.get('model_answer'))
P51 = ('They reveal how helpless debt had made the peasant,', 'who now had to pay hire for the same carts and bullocks that the peasant had once owned.')
P52 = ('The peasant would pay Rs 48 in a year.', 'Refusing was not possible, because the peasant could not continue to cultivate the land without animals.')
P53a = ('The peasant had agreed not to claim', 'that the hire was paid if there was no receipt, so even a real payment could be denied.')
P53b = ('Ryots complained that moneylenders', 'refused to give receipts. The peasant could thus be asked to pay again, and such deeds could be enforced through the court.')
for head, text in (P51, P52, P53a, P53b):
    assert (head + ' ' + text) in ANS, (head, 'is not the bank’s sentence')


def point(n, ht, at, mark='1'): return {'type': 'point', 'n': n, 'head': ht[0], 'text': ht[1], 'mark': mark, 'at': at}
def show(at, *ids): return {'type': 'show', 'ids': list(ids), 'at': at}
def mark(at, target, style='underline'): return {'type': 'mark', 'target': target, 'style': style, 'at': at}


PHIR = 'phir socho.'


# the one ask: (5.3) (II), the ryots' complaint about receipts (the only step of this question that needs the chapter), asked as the
# opening prediction and proved in (5.3). Every option is about receipts, so the word cannot decide; the wrong ones are real confusions.
RECEIPT_ASK = {'kind': 'mcq', 'device': 'why', 'prompt': 'The ryots’ petitions made one complaint about receipts. Which?', 'xp': 10,
               'options': [
                   {'v': 'small', 't': 'Receipts showed a smaller sum than was paid', 'say': [
                       S('Fictitious figures bonds me likhe jaate the, receipts me nahi; ' + PHIR,
                         'फ़िक्टिशस फ़िगर्स बॉन्ड्स में लिखे जाते थे, रिसीट्स में नहीं, फिर सोचो।',
                         'Fictitious figures were entered in bonds, not in receipts; think again.')]},
                   {'v': 'rcpt', 't': 'Moneylenders refused to give receipts', 'ok': True, 'say': [
                       S('Bilkul, loan repay hone par bhi receipt nahi di jaati thi.',
                         'बिल्कुल, लोन रीपे होने पर भी रिसीट नहीं दी जाती थी।',
                         'Exactly: even when a loan was repaid, no receipt was given.')]},
                   {'v': 'read', 't': 'Receipts were in a script the ryot could not read', 'say': [
                       S('Ryots bina samjhe bonds sign karte the; receipts ki complaint alag thi, ' + PHIR,
                         'रैयत बिना समझे बॉन्ड्स साइन करते थे, रिसीट्स की कंप्लेंट अलग थी, फिर सोचो।',
                         'Ryots signed bonds without knowing what was in them; the complaint about receipts was a different one; think again.')]}],
               'hint': [S('Wo complaint yaad karo jo loan repay hone ke time ki thi.', 'वो कंप्लेंट याद करो जो लोन रीपे होने के टाइम की थी।',
                          'Recall the complaint that was about the time a loan was repaid.')]}

sections = []

# ---- the deed, and the first ask: the receipt prediction
sections.append({'id': 'deed', 'title': 'The deed: a prediction', 'scenes': [
    {'id': 's01', 'title': 'Sold, then hired', 'say': [
        S('November 1873 ki deed: peasant debt me dooba hai.', 'नवंबर अट्ठारह सौ तिहत्तर की डीड, पीज़ेंट डेट में डूबा है।', 'A deed of November 1873: the peasant is deep in debt.'),
        S('Usne carriages aur bullocks moneylender ko bech diye, phir wahi hire par liye.', 'उसने कैरिजेज़ और बुलक्स मनीलेंडर को बेच दिए, फिर वही हायर पर लिए।',
          'He sold his carriages and bullocks to the moneylender, then took the very same on hire.')],
     # no figure here: with the source card alone on the board, its last line (the clue of the first ask) stays in view above the
     # ask card at 360x640; a figure above or below it pushed that line out of view (final-check fix 1 kept a one-line figure)
     'board': [{'type': 'question', 'label': 'The deed', 'at': 0.1}, mark(1.4, 'sold'), mark(1.8, 'same', 'highlight')]},
    {'id': 's01b', 'title': 'Receipts', 'say': [
        S('Last line receipts par hai: ryots ki petitions me receipts par kaunsi complaint thi?',
          'लास्ट लाइन रिसीट्स पर है, रैयतों की पेटिशन्स में रिसीट्स पर कौनसी कंप्लेंट थी?',
          'The last line is about receipts: which complaint did the ryots’ petitions make about receipts?')],
     'board': [mark(0.3, 'rcpt')],
     'ask': RECEIPT_ASK}]})

# ---- (5.1): Sir writes it, and says why it earns the mark
sections.append({'id': 'p51', 'part': '5.1', 'title': '(5.1) The very same', 'scenes': [
    {'id': 's02', 'title': '(5.1) What the words reveal', 'say': [
        S('(5.1): the very same dikhata hai, debt ne use helpless banaya.', 'फ़ाइव पॉइंट वन, द वेरी सेम दिखाता है, डेट ने उसे हेल्पलेस बनाया।',
          '(5.1): the very same shows that debt had made him helpless.'),
        S('Mark condition ka hai, quotation ka nahi.', 'मार्क कंडीशन का है, कोटेशन का नहीं।',
          'The mark is for his condition, not for the quotation.')],
     'board': [{'type': 'fig', 'fig': 'same', 'at': 0}, {'type': 'question', 'label': 'The deed, for (5.1)', 'at': 0.05},
               show(0.15, 'bef'), show(0.25, 'vs'), show(0.35, 'aft'), mark(0.45, 'cond', 'highlight'), show(0.7, 'hl'),
               point('(5.1)', P51, 0.8)]}]})

# ---- (5.2): Sir writes the whole part: the rate, the year, one hire for the set, the reason from the source
sections.append({'id': 'p52', 'part': '5.2', 'title': '(5.2) Two questions, one mark', 'scenes': [
    {'id': 's03', 'title': '(5.2) The amount and the reason', 'say': [
        S('(5.2) me do sawaal, mark ek: Rs 48, aur reason.', 'फ़ाइव पॉइंट टू में दो सवाल, मार्क एक, रुपीज़ फ़ोर्टी एट, और रीज़न।',
          '(5.2) has two questions and one mark: Rs 48, and the reason.'),
        S('Reason source me hai: animals ke bina cultivation continue nahi ho sakti thi.',
          'रीज़न सोर्स में है, एनिमल्स के बिना कल्टिवेशन कंटिन्यू नहीं हो सकती थी।',
          'The reason is in the source itself: without animals he could not continue to cultivate.')],
     'board': [{'type': 'fig', 'fig': 'year', 'size': 's', 'at': 0}, {'type': 'question', 'label': 'The deed, for (5.2)', 'at': 0.05},
               mark(0.3, 'rate'), mark(0.4, 'yr', 'highlight'),
               {'type': 'write', 'text': '“the hire thereof”: one hire for the set', 'size': 'sm', 'color': 'blue', 'at': 0.45},
               show(0.5, 'fill'), show(0.7, 'tot'), mark(1.1, 'rfs', 'highlight'),
               {'type': 'status', 'text': '1-mark source part: answer from the source', 'tone': 'blue', 'at': 1.25},
               mark(1.4, 'need'), point('(5.2)', P52, 1.6)]}]})

# ---- (5.3): (I) from the source, (II) from the chapter (the prediction of the opening)
sections.append({'id': 'p53', 'part': '5.3', 'title': '(5.3) Source, then chapter', 'scenes': [
    {'id': 's05', 'title': '(5.3) Point (I): the receipt clause', 'say': [
        S('(5.3) ka pehla point source se: contend yaani claim karna.', 'फ़ाइव पॉइंट थ्री का पहला पॉइंट सोर्स से, कंटेंड यानी क्लेम करना।',
          '(5.3)’s first point is from the source: contend means to claim.'),
        S('Receipt moneylender likhta hai; receipt nahi, to real payment bhi deny ho sakta tha.',
          'रिसीट मनीलेंडर लिखता है, रिसीट नहीं, तो रियल पेमेंट भी डिनाई हो सकता था।',
          'The moneylender writes the receipt; with no receipt, even a real payment could be denied.')],
     'board': [{'type': 'fig', 'fig': 'rcpt', 'at': 0}, {'type': 'write', 'text': 'Sample split: (I) 1 + (II) 1', 'size': 'sm', 'color': 'blue', 'at': 0.15},
               {'type': 'question', 'label': 'The deed, for (5.3)', 'at': 0.25}, show(0.4, 'pay'), mark(0.7, 'rcpt'),
               mark(1.1, 'own'), show(1.2, 'rq'), show(1.5, 'den'),
               {'type': 'heading', 'text': '(5.3) From the source', 'at': 1.6}, point('(5.3) (I)', P53a, 1.75)]},
    {'id': 's06', 'title': '(5.3) Point (II): from the chapter', 'say': [
        S('Doosra point chapter se: tumhara prediction, moneylenders receipts dene se refuse karte the.',
          'दूसरा पॉइंट चैप्टर से, तुम्हारा प्रेडिक्शन, मनीलेंडर्स रिसीट्स देने से रिफ़्यूज़ करते थे।',
          'The second point comes from the chapter: your prediction, moneylenders refused to give receipts.')],
     'board': [{'type': 'heading', 'text': '(5.3) From the chapter', 'at': 0.2}, {'type': 'pulse', 'ids': ['den'], 'at': 0.45}, show(0.7, 'ref')]},
    {'id': 's08', 'title': '(5.3) Point (II): pay again', 'say': [
        S('To hire dobara maanga ja sakta tha, aur deed court se enforce ho sakti thi.',
          'तो हायर दोबारा माँगा जा सकता था, और डीड कोर्ट से एनफ़ोर्स हो सकती थी।',
          'So the hire could be demanded again, and the deed enforced through the court.')],
     'board': [point('(II)', P53b, 0.2), show(0.75, 'court')]}]})

L['sections'] = sections
L['style']['opening'] = 'predict-first'                # the first thing the student does is the receipts prediction (s01b); no figure opens the lesson any more
L['figures'] = FIGS
L['hook']['text'] = 'Four marks in three parts: 1 + 1 + 2. Two answers come from the source; the last one needs the chapter too.'
L['end']['say'] = [S('Exam tip: two-mark part me ek point chapter se zaroor do.', 'एग्ज़ाम टिप, टू-मार्क पार्ट में एक पॉइंट चैप्टर से ज़रूर दो।',
                      'Exam tip: in a two-mark part, always give one point from the chapter.')]
L['end']['remember_at'] = [0.15, 0.6]
L['words'] = [w if w[0] != 'deed' else ['deed', 'A signed legal paper that records an agreement.', 'The peasant signed one in November 1873.'] for w in L['words']]
open(path, 'w').write(json.dumps(L, ensure_ascii=False, indent=1) + '\n')
print('rewrote', path, '·', sum(len(s['scenes']) for s in sections), 'scenes ·', sum(1 for s in sections for c in s['scenes'] if c.get('ask')), 'asks')
