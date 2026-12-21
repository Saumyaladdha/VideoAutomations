#!/usr/bin/env python3
"""Writes lesson.json for c12-phy-moving-charges-01 (5 marks: field on the axis of a loop, then a coil of 100 turns).
usage: python3 lessons/physics/c12-phy-moving-charges-01/make_lesson.py
The figure comes from fig_loop-axis.svg (made and checked by fig_loop-axis.py). The copy on the board is the teachers'
model answer, in their order and words (asserted below against question.json), with the analyst's small corrections.
Standard library only."""
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
Q = json.load(open(os.path.join(HERE, 'question.json'), encoding='utf8'))
SVG = open(os.path.join(HERE, 'fig_loop-axis.svg'), encoding='utf8').read().strip()
FIG = 'loop-axis'
GRAPH = 'field-graph'                                               # part (b): the coil and B along the axis (fig_field-graph.py)
SVG2 = open(os.path.join(HERE, 'fig_field-graph.svg'), encoding='utf8').read().strip()


def s(hi, dev, en):
    return {'hi': hi, 'dev': dev, 'en': en}


def w(at, text, color='blue', eq=True, **k):
    it = {'at': at, 'type': 'write', 'text': text, 'color': color}
    if eq: it['eq'] = True
    it.update(k)
    return it


# ---- the copy (bank lines; split lines and the analyst's corrections noted)
L3 = 'By the Biot–Savart law, the element dl at the top of the loop gives at P'
L4 = 'dB = {μ_{0}/4π} · {I dl sin 90°/r^2}'                    # bank line, first half
L5 = 'r^2 = x^2 + R^2'                                          # bank line, second half
L6 = 'dB = {μ_{0}/4π} · {I dl/x^2 + R^2}'
L7 = '(dl is perpendicular to r for every element of the loop.)'
L8 = ('dB has a component dB_x = dB cos θ along the axis and dB_{⊥} = dB sin θ perpendicular to it. '
      'For diametrically opposite elements the perpendicular components are **equal and opposite**, so they **cancel**.')
L9 = 'Add the axial components: from the figure,'
L10 = 'cos θ = {R/r} = {R/(x^2 + R^2)^{1/2}}'
L11 = 'B = ∮dB cos θ'                                            # bank line split at its second "="
L12 = '= {μ_{0}I/4π(x^2 + R^2)} · {R/(x^2 + R^2)^{1/2}} ∮dl'
L13 = 'Use ∮dl = 2πR:'
L14 = 'B = {μ_{0}IR/4π(x^2 + R^2)^{3/2}} × 2πR'
L15 = 'B = {μ_{0}IR^{2}/2(x^2 + R^2)^{3/2}}'
L16 = 'The field is along the axis, in the direction given by the right-hand thumb rule.'
L19 = 'Field at the centre (x = 0):'
L20 = 'B_0 = {μ_{0}NI/2R}'
L20a = 'N turns: N × the field of one loop'                       # analyst finding 3 (round 1: above B_0, so the "=" lines follow B_0)
L21 = '= {4π × 10^{−7} × 100 × 2/2 × 0.1}'
L21a = '= 4π × 10^{−4} T'                                         # added: the exact value
L22 = 'B_0 ≈ 1.26 × 10^{−3} T'                                    # analyst finding 2: ≈ (rounded)
L23 = 'Point where B = {B_0/8}:'
L24 = '{B/B_0} = {R^3/(x^2 + R^2)^{3/2}} = {1/8}'
L24a = '{R/(x^2 + R^2)^{1/2}} = {1/2}'                          # added round 1: the cube-root step
L25 = '(x^2 + R^2)^{1/2} = 2R'
TRAP = '2R is r (dl to P), not x'
L25a = 'x^2 + R^2 = 4R^2'                                         # added: the squaring step
L26 = 'x^2 = 3R^2 ⇒ x = √{3} R'
L27 = '= 1.732 × 10 cm'                                           # analyst finding 1: unit
L28 = 'x ≈ 17.3 cm'

bank = [re.sub(r'\*\*', '', l['line']) for l in Q['model_answer']]
for t in (L3, L6, L7, L10, L14, L15.replace('R^{2}', 'R^2'), L16, L20, L23.replace('{B_0/8}', 'B_0/8'), L24, L25, L28):
    assert any(t.replace('**', '') in b for b in bank), t
assert L8.replace('**', '') in ' '.join(bank)
assert L4 + ', ' + L5 in bank
assert any((L11 + ' ' + L12) in b for b in bank)
assert any(L26 + ' = 1.732 × 10' in b for b in bank)

QTEXT = ('(a) Using the [[bs|Biot–Savart law]], [[derive|derive the magnetic field]] at a point [[axis|on the axis]] of a circular loop '
         'of radius R carrying current I, [[x|at a distance x from its centre]]. (3)\n'
         '(b) A coil of [[n|100 turns]] and [[rad|radius 10 cm]] carries [[cur|2 A]]. Find the [[b0|field at its centre]], and '
         '[[dist|the distance along the axis]] at which the field falls to [[eighth|one-eighth of this value]]. (2)')
assert re.sub(r'\[\[[^|\]]+\|([^\]]*)\]\]', r'\1', QTEXT) == Q['question']['text']

NO = 'phir socho.'

sections = []

# ---------- 1 · the opening: two students disagree (a "two" ask); the lesson finds out why
RIYA = ['B = ∮dB', 'B = {μ_{0}IR/2(x^2 + R^2)}']                           # adds the sizes of all dB: the trap
AMAN = ['B = ∮dB cos θ', 'B = {μ_{0}IR^2/2(x^2 + R^2)^{3/2}}']            # adds only the axial parts: right
sections.append({'id': 'read', 'title': 'Riya or Aman?', 'scenes': [
    {'id': 's01', 'title': 'A loop and a point P',
     'say': [
         s('Dekho, is loop me current ghoom raha hai, aur ye point P uske axis par hai: yahan field kitna hoga?',
           'देखो, इस लूप में करंट घूम रहा है, और ये पॉइंट पी उसके एक्सिस पर है, यहाँ फ़ील्ड कितना होगा?',
           'Look, a current flows round this loop, and this point P is on its axis: how strong is the field here?'),
         s('Tool hai Biot-Savart law, aur P centre se x door hai.',
           'टूल है बायो सावर्ट लॉ, और पी सेंटर से एक्स दूर है।',
           'The tool is the Biot–Savart law, and P is a distance x from the centre.'),
     ],
     'board': [
         {'at': 0, 'type': 'fig', 'fig': FIG, 'size': 's'},
         {'at': 0, 'type': 'question', 'label': 'Competency-based question', 'sub': '5 marks'},
         {'at': 0.2, 'type': 'show', 'ids': ['loop']},
         {'at': 0.5, 'type': 'show', 'ids': ['axis']},
         {'at': 0.7, 'type': 'show', 'ids': ['P']},
         {'at': 0.75, 'type': 'mark', 'target': 'axis', 'style': 'highlight'},
         {'at': 1.3, 'type': 'mark', 'target': 'bs', 'style': 'underline'},
         {'at': 1.75, 'type': 'mark', 'target': 'x', 'style': 'highlight'},
     ]},
    {'id': 's02', 'title': 'Who is right?',
     'say': [
         s('Riya ne saare dB seedhe add kar diye, aur Aman ne sirf dB cos theta.',
           'रिया ने सारे डी बी सीधे ऐड कर दिए, और अमन ने सिर्फ़ डी बी कॉस थीटा।',
           'Riya simply added all the dB, and Aman added only dB cos θ.'),
         s('Answers alag hain: kaun sahi hai?',
           'आंसर्स अलग हैं, कौन सही है?',
           'The answers differ: who is right?'),
     ],
     'board': [
         {'at': 0, 'type': 'heading', 'text': 'Two copies'},          # visual review: the board moves on, so both copies sit under the figure at the ask (360x640)
         {'at': 0.05, 'type': 'students', 'students': [{'name': 'Riya', 'lines': RIYA}, {'name': 'Aman', 'lines': AMAN}]},
     ],
     'ask': {'kind': 'two', 'device': 'compare-answers', 'prompt': 'Same loop, two answers. Who is right?', 'xp': 10,
             'options': [
                 {'v': 'riya', 't': 'Riya', 'say': [
                     s('Riya ne sizes aise jode jaise saare dB ek hi direction me hon.',
                       'रिया ने साइज़ेस ऐसे जोड़े जैसे सारे डी बी एक ही डायरेक्शन में हों।',
                       'Riya added the sizes as if every dB pointed the same way.'),
                     s('Kya har element ka dB ek hi taraf hai, ' + NO,
                       'क्या हर एलिमेंट का डी बी एक ही तरफ़ है, फिर सोचो।',
                       "Ask whether every element's dB points the same way; think again."),
                 ]},
                 {'v': 'aman', 't': 'Aman', 'ok': True, 'say': [
                     s('Bilkul, Aman!', 'बिल्कुल, अमन!', 'Yes, Aman!'),
                     s('Par sirf cos theta kyun, aur baaki part kahan gaya?',
                       'पर सिर्फ़ कॉस थीटा क्यों, और बाकी पार्ट कहाँ गया?',
                       'But why only cos θ, and where did the rest go?'),
                     s('Yahi figure par dhoondhte hain.',
                       'यही फ़िगर पर ढूँढते हैं।',
                       "Let's find that on the figure."),
                 ]},
                 {'v': 'both', 't': 'Both are right', 'say': [
                     s('Ek hi point ka field do alag values nahi ho sakta.',
                       'एक ही पॉइंट का फ़ील्ड दो अलग वैल्यूज़ नहीं हो सकता।',
                       'The field at one point cannot have two different values.'),
                     s('Inme se ek hi sahi hai, ' + NO,
                       'इनमें से एक ही सही है, फिर सोचो।',
                       'Only one of them is right; think again.'),
                 ]},
             ]}},
]})

# ---------- 2 · (a) the figure and one element
sections.append({'id': 'element', 'title': '(a) Field on the axis of a loop', 'scenes': [
    {'id': 's03', 'title': 'Draw the figure',
     'say': [
         s('Pehle figure: loop thoda angle se dikh raha hai, centre O, radius R, current I.',
           'पहले फ़िगर, लूप थोड़ा एंगल से दिख रहा है, सेंटर ओ, रेडियस आर, करंट आई।',
           'First the figure: the loop is seen at a slight angle, with centre O, radius R and current I.'),
         s('O se axis, uspar point P, aur O se P tak x.',
           'ओ से एक्सिस, उस पर पॉइंट पी, और ओ से पी तक एक्स।',
           'The axis through O, the point P on it, and x from O to P.'),
         s('Top par ek small element dl, current page se bahar; aur dl se P tak line r.',
           'टॉप पर एक स्मॉल एलिमेंट डी एल, करंट पेज से बाहर, और डी एल से पी तक लाइन आर।',
           'At the top, a small element dl, with the current coming out of the page; and the line r from dl to P.'),
     ],
     'board': [
         {'at': 0, 'type': 'fig', 'fig': FIG},
         {'at': 0.2, 'type': 'pulse', 'ids': ['loop']},
         {'at': 0.62, 'type': 'show', 'ids': ['O', 'R']},
         {'at': 0.9, 'type': 'show', 'ids': ['I']},
         {'at': 1.12, 'type': 'pulse', 'ids': ['axis']},
         {'at': 1.45, 'type': 'pulse', 'ids': ['P']},
         {'at': 1.8, 'type': 'show', 'ids': ['xdim']},
         {'at': 2.25, 'type': 'show', 'ids': ['dl']},
         {'at': 2.82, 'type': 'show', 'ids': ['r']},
         {'at': 2.95, 'type': 'status', 'text': 'x: from the centre O · r: from the element dl', 'tone': 'blue'},
     ]},
    {'id': 's04', 'title': '',
     'say': [
         s('dl page se bahar hai aur r page me, to angle 90 degree: dB equal to mu naught by 4 pi, I dl sin 90 degree upon r square.',
           'डी एल पेज से बाहर है और आर पेज में, तो एंगल नाइंटी डिग्री, डी बी इक्वल टू म्यू नॉट बाय फ़ोर पाई, आई डी एल साइन नाइंटी डिग्री अपॉन आर स्क्वेयर।',
           'dl points out of the page and r lies in the page, so the angle is 90 degrees: dB = μ₀/4π · I dl sin 90° / r².'),
         s('Par question ne r nahi diya, sirf x aur radius R; to r square kya hoga?',
           'पर क्वेश्चन ने आर नहीं दिया, सिर्फ़ एक्स और रेडियस आर, तो आर स्क्वेयर क्या होगा?',
           'But the question does not give r, only x and the radius R; so what is r squared?'),
     ],
     'board': [
         {'at': 0.1, 'type': 'point', 'head': 'Field of one element', 'text': L3},
         {'at': 0.2, 'type': 'pulse', 'ids': ['dl']},
         {'at': 0.55, 'type': 'write', 'text': L4, 'color': 'blue', 'eq': True},
         {'at': 1.3, 'type': 'pulse', 'ids': ['xdim']},
         {'at': 1.5, 'type': 'pulse', 'ids': ['R']},
         {'at': 'ans', 'type': 'show', 'ids': ['ra_O', 'tri']},
         {'at': 'ans', 'type': 'status', 'text': 'dl ⊥ r, so sin 90° = 1', 'tone': 'blue'},   # after the ask: at 360x640 it pushed the dB line under the card
         w('ans', L5),
         w('ok:1.9', L6, mark='½'),
         w('ok:2.5', L7, eq=False, size='sm', wrap=True),
     ],
     'ask': {'kind': 'tiles', 'device': 'choose-formula', 'prompt': 'The law needs r. In x and R, r^2 is…', 'xp': 10,
             'options': [
                 {'v': 'x2', 't': 'x^2', 'say': [
                     s('x to centre se P tak hai, element se nahi; ise lo to centre par field infinite ho jaayega.',
                       'एक्स तो सेंटर से पी तक है, एलिमेंट से नहीं, इसे लो तो सेंटर पर फ़ील्ड इनफ़िनिट हो जाएगा।',
                       'x runs from the centre to P, not from the element; with it, the field at the centre would be infinite.'),
                     s('Law ki distance element se shuru hoti hai, ' + NO,
                       'लॉ की डिस्टेंस एलिमेंट से शुरू होती है, फिर सोचो।',
                       "The law's distance starts at the element; think again."),
                 ]},
                 {'v': 'sum', 't': '(x + R)^2', 'say': [
                     s('Tumne dono lengths simply add kar di, par x aur R ek line me nahi hain.',
                       'तुमने दोनों लेंथ्स सिम्पली ऐड कर दीं, पर एक्स और आर एक लाइन में नहीं हैं।',
                       'You simply added the two lengths, but x and R do not lie on one line.'),
                     s('O par inke beech ka angle dekho, ' + NO,
                       'ओ पर इनके बीच का एंगल देखो, फिर सोचो।',
                       'Look at the angle between them at O; think again.'),
                 ]},
                 {'v': 'ok', 't': 'x^2 + R^2', 'ok': True, 'say': [
                     s('Sahi socha!', 'सही सोचा!', 'Rightly thought!'),
                     s('O par right angle hai, to r square equal to x square plus R square; ise law me rakho.',
                       'ओ पर राइट एंगल है, तो आर स्क्वेयर इक्वल टू एक्स स्क्वेयर प्लस आर स्क्वेयर, इसे लॉ में रखो।',
                       'There is a right angle at O, so r² = x² + R²; put it into the law.'),
                     s('Ye har element ke liye sach hai, kyunki har dl apne r ke perpendicular hai.',
                       'ये हर एलिमेंट के लिए सच है, क्योंकि हर डी एल अपने आर के परपेंडिकुलर है।',
                       'This holds for every element, because every dl is perpendicular to its own r.'),
                 ]},
             ]}},
]})

# ---------- 3 · (a) which part of dB survives (the special ask)
sections.append({'id': 'resolve', 'title': '(a) Which part survives?', 'scenes': [
    {'id': 's05', 'title': 'Resolve dB',
     'say': [
         s('Ab dB dekho: wo r ke perpendicular hai, axis ke along nahi.',
           'अब डी बी देखो, वो आर के परपेंडिकुलर है, एक्सिस के अलॉन्ग नहीं।',
           'Now look at dB: it is perpendicular to r, not along the axis.'),
         s('Ise do parts me todo: axis ke along dB x, axis ke perpendicular dB perpendicular, aur beech me theta.',
           'इसे दो पार्ट्स में तोड़ो, एक्सिस के अलॉन्ग डी बी एक्स, एक्सिस के परपेंडिकुलर डी बी परपेंडिकुलर, और बीच में थीटा।',
           'Break it into two parts: dB_x along the axis, dB⊥ perpendicular to the axis, and θ between them.'),
         s('Ab bilkul opposite, bottom wala element dl dash lo: r dash utna hi, to dB dash bhi utna hi bada.',
           'अब बिल्कुल ऑपोज़िट, बॉटम वाला एलिमेंट डी एल डैश लो, आर डैश उतना ही, तो डी बी डैश भी उतना ही बड़ा।',
           "Now take the element exactly opposite, dl′ at the bottom: r′ is just as long, so dB′ is just as big."),
         s('Socho, dB ka kaunsa part cancel hoga?',
           'सोचो, डी बी का कौनसा पार्ट कैंसल होगा?',
           'Think: which part of dB will cancel?'),
     ],
     'board': [
         {'at': 0, 'type': 'fig', 'fig': FIG},
         {'at': 0.3, 'type': 'show', 'ids': ['dB', 'ra_P']},
         {'at': 1.35, 'type': 'show', 'ids': ['dBx']},
         {'at': 1.62, 'type': 'show', 'ids': ['dBp', 'proj']},
         {'at': 1.88, 'type': 'show', 'ids': ['th']},
         {'at': 2.3, 'type': 'show', 'ids': ['dl2']},
         {'at': 2.5, 'type': 'show', 'ids': ['r2']},
         {'at': 'ans', 'type': 'show', 'ids': ['dB2', 'dB2p']},
         {'at': 'ok:1.6', 'type': 'swap', 'hide': ['dBp', 'dB2p'], 'show': ['cancel']},
         {'at': 'ok:2.45', 'type': 'show', 'ids': ['sum']},
         {'at': 'ok:2.8', 'type': 'status', 'text': '⊥ parts cancel in pairs · axial parts add', 'tone': 'green'},
     ],
     'ask': {'kind': 'pick', 'device': 'predict-then-see', 'prompt': 'Which part of dB cancels? Tap it.', 'xp': 10,
             'options': [
                 {'v': 'dbx', 't': 'the part along the axis', 'say': [
                     s('Neeche wale dB dash ka axial part bhi isi direction me, aage ki taraf hoga.',
                       'नीचे वाले डी बी डैश का एक्सियल पार्ट भी इसी डायरेक्शन में, आगे की तरफ़ होगा।',
                       "The axial part of the bottom element's dB′ will also point this way, forward."),
                     s('Same direction wale parts add hote hain, cancel nahi hote, ' + NO,
                       'सेम डायरेक्शन वाले पार्ट्स ऐड होते हैं, कैंसल नहीं होते, फिर सोचो।',
                       'Parts in the same direction add up, they do not cancel; think again.'),
                 ]},
                 {'v': 'dbp', 't': 'the part ⊥ to the axis', 'ok': True, 'say': [
                     s('Wah!', 'वाह!', 'Wonderful!'),
                     s('dB dash dekho: uska perpendicular part neeche hai, equal aur opposite, to dono cancel.',
                       'डी बी डैश देखो, उसका परपेंडिकुलर पार्ट नीचे है, इक्वल और ऑपोज़िट, तो दोनों कैंसल।',
                       'Look at dB′: its perpendicular part points down, equal and opposite, so the two cancel.'),
                     s('Har element ka partner us paar hai: perpendicular parts cancel, axial parts add; isliye Aman ne sirf dB cos theta joda.',
                       'हर एलिमेंट का पार्टनर उस पार है, परपेंडिकुलर पार्ट्स कैंसल, एक्सियल पार्ट्स ऐड, इसलिए अमन ने सिर्फ़ डी बी कॉस थीटा जोड़ा।',
                       'Every element has a partner across the loop: the perpendicular parts cancel and the axial parts add; that is why Aman added only dB cos θ.'),
                 ]},
                 {'v': 'db', 't': 'the whole dB', 'say': [
                     s('Agar poora dB cancel hota, to axis par field zero hota.',
                       'अगर पूरा डी बी कैंसल होता, तो एक्सिस पर फ़ील्ड ज़ीरो होता।',
                       'If the whole of dB cancelled, the field on the axis would be zero.'),
                     s('dB aur dB dash ek line me opposite nahi hain, ' + NO,
                       'डी बी और डी बी डैश एक लाइन में ऑपोज़िट नहीं हैं, फिर सोचो।',
                       'dB and dB′ are not opposite along one line; think again.'),
                 ]},
             ],
             'hint': [s('Neeche wale element ka dB dash, dB ki mirror image hoga, axis me; ab dono parts ki direction socho.',
                        'नीचे वाले एलिमेंट का डी बी डैश, डी बी की मिरर इमेज होगा, एक्सिस में, अब दोनों पार्ट्स की डायरेक्शन सोचो।',
                        "The bottom element's dB′ is the mirror image of dB in the axis; now think about the direction of each part.")]}},
]})

# ---------- 4 · (a) add round the loop
sections.append({'id': 'add', 'title': '(a) Add round the loop', 'scenes': [
    {'id': 's06', 'title': 'cos θ from the figure',
     'say': [
         s('Ye sentence copy me zaroor likho; Riya jaisi copies isi ka poora ek mark kho deti hain.',
           'ये सेंटेंस कॉपी में ज़रूर लिखो, रिया जैसी कॉपीज़ इसी का पूरा एक मार्क खो देती हैं।',
           'Always write this sentence in your copy; copies like Riya\'s lose one full mark for it.'),
         s('Ab sirf axial parts add karne hain, yaani har element ka dB cos theta.',
           'अब सिर्फ़ एक्सियल पार्ट्स ऐड करने हैं, यानी हर एलिमेंट का डी बी कॉस थीटा।',
           'Now we only add the axial parts, that is, dB cos θ of every element.'),
         s('Figure me do right angles hain: dB r ke perpendicular, aur axis R ke perpendicular; to cos theta kya hoga?',
           'फ़िगर में दो राइट एंगल्स हैं, डी बी आर के परपेंडिकुलर, और एक्सिस आर के परपेंडिकुलर, तो कॉस थीटा क्या होगा?',
           'The figure has two right angles: dB is perpendicular to r, and the axis is perpendicular to R; so what is cos θ?'),
     ],
     'board': [
         {'at': 0, 'type': 'fig', 'fig': FIG},
         {'at': 0.25, 'type': 'point', 'head': 'Resolve dB', 'text': L8, 'mark': '1'},
         w(1.5, L9, eq=False, size='sm'),
         {'at': 2.25, 'type': 'pulse', 'ids': ['ra_P']},
         {'at': 2.5, 'type': 'pulse', 'ids': ['ra_O']},
         {'at': 'ans', 'type': 'show', 'ids': ['th2']},
         w('ok:2.45', L10),
     ],
     'ask': {'kind': 'mcq', 'device': 'next-step', 'prompt': 'From the figure, cos θ is…', 'xp': 10,
             'options': [
                 {'v': 'ok', 't': '{R/r}', 'ok': True, 'say': [
                     s('Yahi to!', 'यही तो!', 'Exactly that!'),
                     s('Do lines ke beech ka angle unke perpendiculars ke beech ke angle ke equal hai, to theta element par bhi hai, R aur r ke beech.',
                       'दो लाइन्स के बीच का एंगल, उनके परपेंडिकुलर्स के बीच के एंगल के इक्वल है, तो थीटा एलिमेंट पर भी है, कैपिटल आर और स्मॉल आर के बीच।',
                       'The angle between two lines equals the angle between their perpendiculars, so θ also sits at the element, between R and r.'),
                     s('To cos theta equal to capital R by small r.',
                       'तो कॉस थीटा इक्वल टू, कैपिटल आर बाय स्मॉल आर।',
                       'So cos θ = R/r.'),
                 ]},
                 {'v': 'xr', 't': '{x/r}', 'say': [
                     s('x by r to P par r aur axis ke beech wale angle ka cos hai, wo theta nahi hai.',
                       'एक्स बाय आर तो पी पर, आर और एक्सिस के बीच वाले एंगल का कॉस है, वो थीटा नहीं है।',
                       'x/r is the cos of the angle between r and the axis at P; that is not θ.'),
                     s('Isse centre par field zero aa jaayega; theta dB aur axis ke beech hai, ' + NO,
                       'इससे सेंटर पर फ़ील्ड ज़ीरो आ जाएगा, थीटा डी बी और एक्सिस के बीच है, फिर सोचो।',
                       'That would make the field zero at the centre; θ is between dB and the axis, think again.'),
                 ]},
                 {'v': 'rx', 't': '{R/x}', 'say': [
                     s('R by x to tan jaisa ratio hai, dono sides right angle ke saath wali.',
                       'आर बाय एक्स तो टैन जैसा रेशियो है, दोनों साइड्स राइट एंगल के साथ वाली।',
                       'R/x is a tan-like ratio: both sides sit next to the right angle.'),
                     s('Cos me neeche hypotenuse aata hai, ' + NO,
                       'कॉस में नीचे हाइपॉटेन्यूज़ आता है, फिर सोचो।',
                       'A cos has the hypotenuse below; think again.'),
                 ]},
             ]}},
    {'id': 's07', 'title': 'Add the axial parts',
     'say': [
         s('Ab poore loop par ek baar ghoom kar add karo: ye closed integral hai.',
           'अब पूरे लूप पर एक बार घूम कर ऐड करो, ये क्लोज़्ड इंटीग्रल है।',
           'Now go round the whole loop once and add: this is the closed integral.'),
         s('Jo har element ke liye same hai, wo bahar aata hai; jaldi batao, kya same hai?',
           'जो हर एलिमेंट के लिए सेम है, वो बाहर आता है, जल्दी बताओ, क्या सेम है?',
           'Whatever is the same for every element comes outside; quickly, what is the same?'),
     ],
     'board': [
         w(0.55, L11),
         {'at': 0.75, 'type': 'pulse', 'ids': ['loop']},
         w('ans', L12, indent=1),
         w('ok:1.75', L13, eq=False, size='sm'),
         w('ok:2.5', L14, mark='1'),
     ],
     'ask': {'kind': 'lightning', 'device': 'quick-recall', 'prompt': 'Round the loop: true or false?', 'xp': 10, 'seconds': 20,
             'cards': [
                 {'t': 'The current I is the same all round the loop', 'true': True},          # plain text: the card is a grid,
                 {'t': 'The distance r changes round the loop', 'true': False},                # so markup (x^2, μ_0) would stack
                 {'t': 'cos θ is the same for every dl', 'true': True},
                 {'t': '∮dl round the loop is its area', 'true': False},
             ],
             'ok_say': [
                 s('Badhiya!', 'बढ़िया!', 'Nicely done!'),
                 s('Jo same hai wo bahar; andar sirf closed integral dl, yaani loop ki length 2 pi R, area pi R square nahi.',
                   'जो सेम है वो बाहर, अंदर सिर्फ़ क्लोज़्ड इंटीग्रल डी एल, यानी लूप की लेंथ टू पाई आर, एरिया पाई आर स्क्वेयर नहीं।',
                   'What is the same comes outside; inside stays only the closed integral of dl, the length of the loop, 2πR, not the area πR².'),
             ]}},
    {'id': 's08', 'title': 'The result and its direction',
     'say': [
         s('Simplify karo: 2 pi by 4 pi se neeche 2, aur R into R se R square.',
           'सिम्प्लिफ़ाई करो, टू पाई बाय फ़ोर पाई से नीचे टू, और आर इनटू आर से आर स्क्वेयर।',
           'Simplify: 2π over 4π leaves 2 below, and R times R gives R².'),
         s('Direction: right hand ki fingers current ke saath curl karo; thumb B deta hai, axis ke along, P par loop se door.',
           'डायरेक्शन, राइट हैंड की फ़िंगर्स करंट के साथ कर्ल करो, थम्ब बी देता है, एक्सिस के अलॉन्ग, पी पर लूप से दूर।',
           'Direction: curl the fingers of your right hand along the current; the thumb gives B, along the axis, at P away from the loop.'),
     ],
     'board': [
         w(0.7, L15, color='green', mark='½'),
         {'at': 1.45, 'type': 'swap', 'hide': ['dB', 'dBx', 'dB2', 'cancel', 'sum', 'proj', 'th', 'ra_P'], 'show': ['Bax']},
         w(1.75, L16, color='green', eq=False, wrap=True),
     ]},
]})

# ---------- 5 · (b) the coil and B_0
sections.append({'id': 'centre', 'title': '(b) Coil of 100 turns', 'scenes': [
    {'id': 's09', 'title': 'Given, and the field at the centre',
     'say': [
         s('Ab part (b): 100 turns ki coil.',
           'अब पार्ट बी, हंड्रेड टर्न्स की कॉइल।',
           'Now part (b): a coil of 100 turns.'),
         s('Axis par iska field centre par sabse zyada hai, aur door jaate hi tezi se girta hai.',
           'एक्सिस पर इसका फ़ील्ड सेंटर पर सबसे ज़्यादा है, और दूर जाते ही तेज़ी से गिरता है।',
           'Along the axis its field is greatest at the centre, and falls fast as you move away.'),
         s('Result (a) ek loop ka hai; to centre par, 100 turns ke liye, B naught kya hoga?',
           'रिज़ल्ट ए एक लूप का है, तो सेंटर पर, हंड्रेड टर्न्स के लिए, बी नॉट क्या होगा?',
           'Result (a) is for one loop; so at the centre, for 100 turns, what is B₀?'),
     ],
     'board': [
         {'at': 0, 'type': 'fig', 'fig': GRAPH},
         {'at': 0.2, 'type': 'show', 'ids': ['coil']},
         {'at': 0.3, 'type': 'given', 'given': ['N = 100', 'R = 10 cm = 0.1 m', 'I = 2 A'],
          'asked': ['field at the centre, B_0', 'x where B = {B_0/8}']},
         {'at': 1.05, 'type': 'show', 'ids': ['axes']},
         {'at': 1.5, 'type': 'show', 'ids': ['curve']},
         w(2.1, L19, eq=False, size='sm'),
         {'at': 'ans', 'type': 'show', 'ids': ['b0']},
         w('ans', L20a, eq=False, size='sm'),
         w('ans', L20),
     ],
     'ask': {'kind': 'tiles', 'device': 'choose-formula', 'prompt': 'At the centre of the coil, B_0 is…', 'xp': 10,
             'options': [
                 {'v': 'noN', 't': '{μ_{0}I/2R}', 'say': [
                     s('Ye ek loop ka field hai; coil me 100 turns hain.',
                       'ये एक लूप का फ़ील्ड है, कॉइल में हंड्रेड टर्न्स हैं।',
                       'This is the field of one loop; the coil has 100 turns.'),
                     s('Un turns ka kya hua, ' + NO,
                       'उन टर्न्स का क्या हुआ, फिर सोचो।',
                       'Ask what happened to those turns; think again.'),
                 ]},
                 {'v': 'wire', 't': '{μ_{0}NI/2πR}', 'say': [
                     s('Ye straight wire ke field jaisa form hai, jisme neeche 2 pi aata hai.',
                       'ये स्ट्रेट वायर के फ़ील्ड जैसा फ़ॉर्म है, जिसमें नीचे टू पाई आता है।',
                       'This is the form of the field of a straight wire, with 2π below.'),
                     s('Result (a) me x zero rakh kar dekho, ' + NO,
                       'रिज़ल्ट ए में एक्स ज़ीरो रख कर देखो, फिर सोचो।',
                       'Put x = 0 in result (a) and see; think again.'),
                 ]},
                 {'v': 'ok', 't': '{μ_{0}NI/2R}', 'ok': True, 'say': [
                     s('Shabaash!', 'शाबाश!', 'Well done!'),
                     s('x equal to zero rakho, to R square upon R cube, 1 by R ban jaata hai.',
                       'एक्स इक्वल टू ज़ीरो रखो, तो आर स्क्वेयर अपॉन आर क्यूब, वन बाय आर बन जाता है।',
                       'Put x = 0, and R² over R³ becomes 1/R.'),
                     s('Aur N turns ek hi position par hain, to field ek loop ka N times hai.',
                       'और एन टर्न्स एक ही पोज़िशन पर हैं, तो फ़ील्ड एक लूप का एन टाइम्स है।',
                       'And the N turns sit at the same position, so the field is N times that of one loop.'),
                 ]},
             ]}},
    {'id': 's10', 'title': 'B₀',
     'say': [
         s('200 upon 0.2 hai 1000, to B naught equal to 4 pi into 10 ki power minus 4 tesla.',
           'टू हंड्रेड अपॉन ज़ीरो पॉइंट टू है थाउज़ेंड, तो बी नॉट इक्वल टू फ़ोर पाई इनटू टेन की पावर माइनस फ़ोर टेस्ला।',
           '200 over 0.2 is 1000, so B₀ = 4π × 10⁻⁴ tesla.'),
         s('4 pi lagbhag 12.56, to B naught lagbhag 1.26 into 10 ki power minus 3 tesla.',
           'फ़ोर पाई लगभग ट्वेल्व पॉइंट फ़िफ़्टी सिक्स, तो बी नॉट लगभग वन पॉइंट टू सिक्स इनटू टेन की पावर माइनस थ्री टेस्ला।',
           '4π is about 12.56, so B₀ is about 1.26 × 10⁻³ tesla.'),
         s('Ab graph par B naught ka one-eighth wala level: wo point kahan hai?',
           'अब ग्राफ़ पर बी नॉट का वन एटथ वाला लेवल, वो पॉइंट कहाँ है?',
           'Now the level of one-eighth of B₀ on the graph: where is that point?'),
     ],
     'board': [
         w(0.05, L21, indent=1),
         w(0.6, L21a, indent=1),
         {'at': 0.9, 'type': 'pulse', 'ids': ['b0']},
         w(1.55, L22, color='green', mark='1'),
         {'at': 2.4, 'type': 'show', 'ids': ['eighth']},
     ]},
]})

# ---------- 6 · (b) where B is one-eighth
sections.append({'id': 'eighth', 'title': '(b) Where B is one-eighth', 'scenes': [
    {'id': 's11', 'title': 'The ratio',
     'say': [
         s('Ab wo point jahan field B naught ka one-eighth hai.',
           'अब वो पॉइंट जहाँ फ़ील्ड बी नॉट का वन एटथ है।',
           'Now the point where the field is one-eighth of B₀.'),
         s('Coil ka B upon B naught: mu naught, N, I aur 2 cancel, aur R square into R se R cube.',
           'कॉइल का बी अपॉन बी नॉट, म्यू नॉट, एन, आई और टू कैंसल, और आर स्क्वेयर इनटू आर से आर क्यूब।',
           "The coil's B over B₀: μ₀, N, I and the 2 cancel, and R² times R gives R³."),
         s('Ab wo step jo bachche chhodte hain: 8 hai 2 cube, to dono sides ka cube root lo; kya milega?',
           'अब वो स्टेप जो बच्चे छोड़ते हैं, एट है टू क्यूब, तो दोनों साइड्स का क्यूब रूट लो, क्या मिलेगा?',
           'Now the step students skip: 8 is 2 cubed, so take the cube root of both sides; what do you get?'),
     ],
     'board': [
         {'at': 0, 'type': 'fig', 'fig': FIG},
         {'at': 0.1, 'type': 'hide', 'ids': ['Bax', 'th2', 'dl2', 'r2']},
         w(0.5, L23, eq=False, size='sm'),
         w(1.55, L24),
         {'at': 2.35, 'type': 'pulse', 'ids': ['r']},
         w('ans', L24a),
         w('ok:1.8', L25),
     ],
     'ask': {'kind': 'mcq', 'device': 'next-step', 'prompt': '8 = 2^3. Take the cube root: (x^2 + R^2)^{1/2} = …', 'xp': 10,
             'options': [
                 {'v': 'ok', 't': '2R', 'ok': True, 'say': [
                     s('Ekdum sahi!', 'एकदम सही!', 'Exactly right!'),
                     s('Cube root se 8 ka 2, aur 3 by 2 power ka half; phir cross-multiply karo, to root x square plus R square equal to 2R.',
                       'क्यूब रूट से एट का टू, और थ्री बाय टू पावर का हाफ़, फिर क्रॉस मल्टिप्लाई करो, तो रूट एक्स स्क्वेयर प्लस आर स्क्वेयर इक्वल टू टू आर।',
                       'The cube root turns 8 into 2, and the power 3/2 into one-half; then cross-multiply: √(x² + R²) = 2R.'),
                 ]},
                 {'v': 'eight', 't': '8R', 'say': [
                     s('8 ka cube root lena chhoot gaya, ' + NO,
                       'एट का क्यूब रूट लेना छूट गया, फिर सोचो।',
                       'You forgot to take the cube root of 8; think again.'),
                 ]},
                 {'v': 'four', 't': '4R', 'say': [
                     s('8 ko 2 se divide kiya, cube root nahi liya, ' + NO,
                       'एट को टू से डिवाइड किया, क्यूब रूट नहीं लिया, फिर सोचो।',
                       'You divided 8 by 2 instead of taking its cube root; think again.'),
                 ]},
             ]}},
    {'id': 's12', 'title': 'From 2R to x',
     'say': [
         s('Ruko, answer abhi nahi aaya.',
           'रुको, आंसर अभी नहीं आया।',
           'Wait, the answer has not come yet.'),
         s('Left side akela x nahi hai, aur question ne x poocha tha, axis ke along.',
           'लेफ़्ट साइड अकेला एक्स नहीं है, और क्वेश्चन ने एक्स पूछा था, एक्सिस के अलॉन्ग।',
           'The left side is not x alone, and the question asked for x, along the axis.'),
         s('R equal to 10 centimetre hai, to x kitna aayega?',
           'आर इक्वल टू टेन सेंटीमीटर है, तो एक्स कितना आएगा?',
           'R is 10 centimetres, so what does x come to?'),
     ],
     'board': [
         {'at': 'ans', 'type': 'show', 'ids': ['lab_r']},          # the figure first: a figure show after a write scrolls the board back up (player)
         w('ans', TRAP, color='red', eq=False, size='sm'),
         {'at': 'ok:0.6', 'type': 'pulse', 'ids': ['lab_r']},
         w('ok:1.5', L25a),
         w('ok:1.85', L26),
         w('ok:2.4', L27, indent=1),
     ],
     'ask': {'kind': 'tiles', 'device': 'compute', 'prompt': 'The distance along the axis, x, comes to…', 'xp': 10,
             'options': [
                 {'v': 'r', 't': '20 cm', 'say': [
                     s('Tum 2R par ruk gaye; wo r hai, dl se P tak ki distance.',
                       'तुम टू आर पर रुक गए, वो आर है, डी एल से पी तक की डिस्टेंस।',
                       'You stopped at 2R; that is r, the distance from dl to P.'),
                     s('Question ne axis ke along distance poochi hai, ' + NO,
                       'क्वेश्चन ने एक्सिस के अलॉन्ग डिस्टेंस पूछी है, फिर सोचो।',
                       'The question asks for the distance along the axis; think again.'),
                 ]},
                 {'v': 'ok', 't': '17.3 cm', 'ok': True, 'say': [
                     s('Perfect!', 'परफ़ेक्ट!', 'Perfect!'),
                     s('Dono sides square karo: x square plus R square equal to 4R square, to x square equal to 3R square.',
                       'दोनों साइड्स स्क्वेयर करो, एक्स स्क्वेयर प्लस आर स्क्वेयर इक्वल टू फ़ोर आर स्क्वेयर, तो एक्स स्क्वेयर इक्वल टू थ्री आर स्क्वेयर।',
                       'Square both sides: x² + R² = 4R², so x² = 3R².'),
                     s('x equal to root 3 R, yaani 1.732 into 10 centimetre, approximately 17.3 centimetre.',
                       'एक्स इक्वल टू रूट थ्री आर, यानी वन पॉइंट सेवन थ्री टू इनटू टेन सेंटीमीटर, अप्रॉक्सिमेटली सेवनटीन पॉइंट थ्री सेंटीमीटर।',
                       'x = √3 R, that is 1.732 × 10 centimetres, approximately 17.3 centimetres.'),
                 ]},
                 {'v': 'R', 't': '10 cm', 'say': [
                     s('x equal to R aaya, matlab square karte waqt 2 ka square chhoot gaya.',
                       'एक्स इक्वल टू आर आया, मतलब स्क्वेयर करते वक़्त, टू का स्क्वेयर छूट गया।',
                       'You got x = R, which means the 2 was not squared when you squared both sides.'),
                     s('Dono sides poori square karo, ' + NO,
                       'दोनों साइड्स पूरी स्क्वेयर करो, फिर सोचो।',
                       'Square both sides fully; think again.'),
                 ]}
             ]}},
    {'id': 's13', 'title': 'The answer',
     'say': [
         s('To part (b) ka doosra answer: x approximately 17.3 centimetre.',
           'तो पार्ट बी का दूसरा आंसर, एक्स अप्रॉक्सिमेटली, सेवनटीन पॉइंट थ्री सेंटीमीटर।',
           'So the second answer of part (b): x is approximately 17.3 centimetres.'),
     ],
     'board': [
         {'at': 0.1, 'type': 'show', 'ids': ['lab_x']},            # before the write, so the last scroll is to the answer line
         w(0.3, L28, color='green', mark='1'),
     ]},
]})

L = {
    'id': 'c12-phy-moving-charges-01', 'class': 12, 'subject': 'Physics', 'chapter': 'Moving Charges and Magnetism',
    'topic': 'Magnetic field on the axis of a circular loop', 'title': 'Field on the axis of a loop', 'marks': 5,
    'pattern': 'standard-derivation-or-proof', 'format': 'derivation',
    'source': {'label': Q['source_text']},
    'style': {'hook': 'two-students', 'opening': 'wrong-answer-first', 'skeleton': 'exam-copy', 'exam': 'copy-on-board', 'ending': 'real-life-link'},
    'question': {'text': QTEXT},
    'hook': {'title': 'Class 12 · Moving Charges and Magnetism · 5 marks',
             'text': 'Two students, one loop, two different answers. Only one of them adds the right thing.'},
    'intro': [
        s('Ek loop, uske axis par ek point, aur do students ke do alag answers.',
          'एक लूप, उसके एक्सिस पर एक पॉइंट, और दो स्टूडेंट्स के दो अलग आंसर्स।',
          'One loop, one point on its axis, and two students with two different answers.'),
        s('Chalo dekhte hain kaun sahi hai, aur kyun.',
          'चलो देखते हैं कौन सही है, और क्यों।',
          "Let's see who is right, and why."),
    ],
    'figures': {FIG: SVG, GRAPH: SVG2},
    'sections': sections,
    'remember': [
        'Write it: ⊥ components cancel in pairs',
        'Law uses r: r^2 = x^2 + R^2, cos θ = {R/r}',
        'B = {B_0/8} at x = √{3} R, not at 2R',
    ],
    'words': [
        ['current element (I dl)', 'A very small piece of the wire, of length dl, carrying the current I.', 'Here dl is the piece at the top of the loop.'],
        ['axis of the loop', 'The straight line through the centre of the loop, perpendicular to its plane.', 'P lies on this line, at a distance x from O.'],
        ['component (to resolve)', 'The part of a vector along a chosen direction; to resolve is to split a vector into two such parts.', 'dB is split into a part along the axis and a part perpendicular to it.'],
        ['diametrically opposite', 'At the two ends of one diameter of the loop.', 'The top and bottom elements of the loop.'],
        ['∮ (closed-loop integral)', 'Add up over the whole loop, once round.', '∮dl is the full length of the wire.'],
        ['μ_{0} (permeability of free space)', 'A constant of nature: 4π × 10^{−7} T m A^{−1}.', 'It appears in the Biot–Savart law.'],
        ['right-hand thumb rule', 'Curl the fingers of the right hand the way the current goes round; the thumb shows the field.', 'It gives the direction of B on the axis.'],
        ['turns (N)', 'How many times the wire goes round.', 'The coil in part (b) has 100 turns.'],
        ['tesla (T)', 'The SI unit of magnetic field.', 'B₀ is written in tesla.'],
    ],
    'end': {
        'title': 'Loop axis: x = √{3} R ≈ 17.3 cm',
        'card': 'Wireless charger: the field falls fast',
        'say': [
            s('To yaad rakho: perpendicular components pairs me cancel hote hain; Aman ki tarah ye sentence zaroor likho.',
              'तो याद रखो, परपेंडिकुलर कंपोनेंट्स पेयर्स में कैंसल होते हैं, अमन की तरह ये सेंटेंस ज़रूर लिखो।',
              'So remember: the perpendicular components cancel in pairs; like Aman, always write this sentence.'),
            s('Law me r lagta hai, aur cos theta equal to capital R by small r.',
              'लॉ में आर लगता है, और कॉस थीटा इक्वल टू कैपिटल आर बाय स्मॉल आर।',
              'The law uses r, and cos θ = R/r.'),
            s('B naught ka one-eighth root 3 R par hai, 2R par nahi.',
              'बी नॉट का वन एटथ, रूट थ्री आर पर है, टू आर पर नहीं।',
              'One-eighth of B₀ is at √3 R, not at 2R.'),
            s('Wireless charger ki flat coil ka field bhi axis par itni jaldi kam hota hai ki phone thoda uthao to charging ruk jaati hai.',
              'वायरलेस चार्जर की फ़्लैट कॉइल का फ़ील्ड भी, एक्सिस पर इतनी जल्दी कम होता है, कि फ़ोन थोड़ा उठाओ, तो चार्जिंग रुक जाती है।',
              "A wireless charger's flat coil has a field that also falls so fast along the axis that lifting the phone a little stops the charging."),
        ],
        'remember_at': [0.55, 1.6, 2.5],
        'card_at': 3.4,
        'figure': GRAPH,
    },
}

out = os.path.join(HERE, 'lesson.json')
json.dump(L, open(out, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('wrote', out)
