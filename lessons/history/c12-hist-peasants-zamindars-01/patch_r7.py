#!/usr/bin/env python3
"""21 December 2026: the outsider test (rules v2, R7) and the figure rule, applied to this lesson.

- The second ask (the paper's four options) is removed: with "Check (R): true" and "Check (A): false" on the board,
  the option could be read off the screen. Sir now writes the link and the option line himself.
- The hook and the intro no longer say which statement is false.
- The stamp and the picture swap are gone: the figure (fig_flight.py) has its own line for the verdict.
Run once, then: python3 fig_flight.py --write"""
import os, json
HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, 'lesson.json'); L = json.load(open(path))

def S(hi, dev, en): return {'hi': hi, 'dev': dev, 'en': en}

L['hook']['text'] = 'Two statements on peasants who left their village. Judge each one from the chapter before you look at the options.'
L['intro'] = [S('Ek mark ka Assertion-Reason: pehle dono statements check honge, phir option.',
                'एक मार्क का असर्शन-रीज़न, पहले दोनों स्टेटमेंट्स चेक होंगे, फिर ऑप्शन।',
                'A 1-mark Assertion-Reason: first both statements are checked, then the option.')]
sc = {s['id']: s for sec in L['sections'] for s in sec['scenes']}

# s02: the one ask. The figure's verdict line replaces the swap and the stamp.
b = [x for x in sc['s02']['board'] if x['type'] not in ('swap', 'stamp')]
for x in b:
    if x['type'] == 'show' and x['ids'] == ['want', 'wantlb']: x['ids'] = ['want']
b.insert([i for i, x in enumerate(b) if x.get('at') == 'ok:0.6'][0], {'type': 'show', 'ids': ['res'], 'at': 'ok:0.4'})
sc['s02']['board'] = b
# ask review 1 (review/ask-review-1.md): the prompt says what to do; each card names its statement, in the paper's words
ask = sc['s02']['ask']; ask['prompt'] = 'Put each of the 3 statements under True or False.'
for c, t in zip(ask['cards'], ('(R) Easy land', '(R) Labour competition', '(A) Desertion ineffective')): c['t'] = t
n2 = ask['cards'][1]['say'][0]
n2['hi'] = n2['hi'].replace('kheti ke liye', 'cultivation ke liye'); n2['dev'] = n2['dev'].replace('खेती के लिए', 'कल्टिवेशन के लिए')
s1 = sc['s01']['say'][0]
s1['hi'] = s1['hi'].replace('gaon chhodne par', 'village chhodne par'); s1['dev'] = s1['dev'].replace('गाँव छोड़ने पर', 'विलेज छोड़ने पर')

# s03: no ask. Sir writes the link and the option line.
s3 = sc['s03']; s3.pop('ask', None); s3['title'] = 'The link and the option'
s3['say'] = [
    S('Peasants ye weapon tab use karte the jab panchayat compromise nahi kara paati thi.',
      'पीज़ेंट्स ये वेपन तब यूज़ करते थे जब पंचायत कॉम्प्रोमाइज़ नहीं करा पाती थी।',
      'Peasants used this weapon when the panchayat failed to bring about a compromise.'),
    S('Link dekho: (R) true hai, aur wahi dikhata hai ki (A) false kyun hai.',
      'लिंक देखो, आर ट्रू है, और वही दिखाता है कि ए फ़ॉल्स क्यों है।',
      'See the link: (R) is true, and it is what shows why (A) is false.'),
    S('Isliye answer line par option D: (A) is false, but (R) is true.',
      'इसलिए आंसर लाइन पर ऑप्शन डी, ए इज़ फ़ॉल्स, बट आर इज़ ट्रू।',
      'So on the answer line, option D: (A) is false, but (R) is true.')]
s3['board'] = [
    {'type': 'show', 'ids': ['tax'], 'at': 0.3},
    {'type': 'show', 'ids': ['pan'], 'at': 0.6},
    {'type': 'pulse', 'ids': ['land', 'want'], 'at': 1.3},
    {'type': 'point', 'head': 'Link', 'text': '(R) is true, and it shows why (A) is false.', 'at': 1.5},
    {'type': 'write', 'text': 'Ans. D. (A) is false, but (R) is true.', 'color': 'green', 'mark': '1', 'at': 2.4}]
L['sections'][0]['title'] = 'Two checks, then the option'
L['end']['card'] = 'Check each statement. Then the option.'
L['remember'] = ['Judge (A) and (R) one by one, from the chapter', 'A true (R) can show why (A) is false: D']
open(path, 'w').write(json.dumps(L, ensure_ascii=False, indent=1) + '\n')
print('patched', path)
