#!/usr/bin/env python3
"""Reshapes this lesson to rules version 2 (teachers' review, 21 December 2026): pipeline/rules/teacher-review.md.
Keeps the id, the question, the two figures and the word cards of lesson.json; replaces the script (intro, sections, end).
5 marks: 4 asks (pick, tiles, mcq, tiles), the first within 20 s, every stretch of talk under 45 s, the copy in the teachers' order.
Run from anywhere: python3 reshape_rules2.py   (it rewrites lesson.json beside it; running it twice gives the same file)."""
import json, math, os
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(D, 'lesson.json')
L = json.load(open(P, encoding='utf8'))
S = lambda hi, dev, en: {'hi': hi, 'dev': dev, 'en': en}

# ---- the numbers of part (b), checked before anything is written
B0 = 4 * math.pi * 1e-7 * 100 * 2 / (2 * 0.1)
assert abs(100 * 2 / (2 * 0.1) - 1000) < 1e-9 and abs(B0 - 4 * math.pi * 1e-4) < 1e-12
assert round(4 * math.pi, 2) == 12.57 and abs(4 * 3.14 - 12.56) < 1e-9 and f'{B0:.2e}' == '1.26e-03'      # 4π ≈ 12.56 with π = 3.14, as the bank works it
R_cm = 10.0; x = math.sqrt(3) * R_cm
assert abs(R_cm ** 3 / (x ** 2 + R_cm ** 2) ** 1.5 - 1 / 8) < 1e-12 and abs(math.sqrt(x ** 2 + R_cm ** 2) - 2 * R_cm) < 1e-9
assert round(math.sqrt(3), 3) == 1.732 and round(1.732 * 10, 1) == 17.3 and round(x, 1) == 17.3
# the four tiles of the B0 ask (ask review 1): the right value and three real slips, each computed
_mu0, _N, _I, _R = 4 * math.pi * 1e-7, 100, 2.0, 0.1
assert f'{_mu0 * _N * _I / (2 * _R):.2e}' == '1.26e-03'             # right: μ0NI/2R
assert f'{_mu0 * _I / (2 * _R):.2e}' == '1.26e-05'                  # N left out: the field of one turn
assert f'{_mu0 * _N * _I / (2 * math.pi * _R):.1e}' == '4.0e-04'    # 2πR of the long straight wire
assert f'{_mu0 * _N * _I / _R:.1e}' == '2.5e-03'                    # the 2 of the denominator dropped
assert 2 * R_cm == 20.0                                    # wrong tile "20 cm": stopped at (x² + R²)^{1/2} = 2R, which is r
assert round(math.sqrt(8 - 1) * R_cm, 1) == 26.5           # wrong tile "26.5 cm": square root in place of the cube root, x² + R² = 8R²

L['rules'] = 2
# the figure with the tap boxes of rules version 2 (fig_loop-axis.py writes the svg; three separate boxes of 74 × 72)
L['figures']['loop-axis'] = open(os.path.join(D, 'fig_loop-axis.svg'), encoding='utf8').read()
L['style'] = {'hook': 'surprise', 'opening': 'draw-first', 'skeleton': 'exam-copy', 'exam': 'copy-on-board', 'ending': 'recap-trap'}
L['hook'] = {'title': 'Class 12 · Moving Charges and Magnetism · 5 marks',
             'text': 'Every element of the loop gives a tilted field at P. What is left when the whole loop is added?'}
L['intro'] = [
 S('Har element ka field P par tilted hai.', 'हर एलिमेंट का फ़ील्ड पी पर टिल्टेड है।', 'Every element gives a tilted field at P.'),
 S('Poore loop ka net field kis taraf hoga?', 'पूरे लूप का नेट फ़ील्ड किस तरफ़ होगा?', 'Which way will the net field of the whole loop point?'),
]
L['parts'] = [
 {'key': 'a', 'label': '(a)', 'title': 'Field on the axis of a loop', 'marks': 3},
 {'key': 'b', 'label': '(b)', 'title': 'A coil of 100 turns', 'marks': 2,
  'carry': ['From (a): B = {μ_{0}IR^{2}/2(x^2 + R^2)^{3/2}}'],
  'say': [S('Part (a) se ek loop ke axis par field ka result mila tha.', 'पार्ट ए से एक लूप के एक्सिस पर फ़ील्ड का रिज़ल्ट मिला था।', 'Part (a) gave us the field on the axis of one loop.')]},
]

HIDE_FOR_B = ['Bax', 'th2', 'dl2', 'r2', 'dB', 'dBx', 'dBp', 'dB2', 'dB2p', 'cancel', 'sum', 'proj', 'th', 'ra_P']
SHOW_FOR_B = ['loop', 'I', 'axis', 'P', 'dl', 'r', 'O', 'R', 'xdim', 'ra_O', 'tri']

L['sections'] = [
 # ------------------------------------------------------------------ (a) the prediction: within 20 s
 {'id': 'predict', 'title': '(a) Which component cancels?', 'part': 'a', 'scenes': [
  {'id': 's01', 'title': 'dB at P',
   'say': [
    S('Top element ka field dB, r ke perpendicular hai.', 'टॉप एलिमेंट का फ़ील्ड डी बी, आर के परपेंडिकुलर है।', 'The field dB of the top element is perpendicular to r.'),
    S('dB ke do components hain: axis ke along, aur perpendicular.', 'डी बी के दो कंपोनेंट्स हैं, एक्सिस के अलॉन्ग, और परपेंडिकुलर।', 'dB has two components: along the axis, and perpendicular to it.'),
   ],
   'board': [
    {'type': 'fig', 'fig': 'loop-axis', 'at': 0},
    {'type': 'show', 'ids': ['loop', 'I', 'axis', 'P'], 'at': 0},
    {'type': 'show', 'ids': ['dl'], 'at': 0.2},
    {'type': 'show', 'ids': ['r'], 'at': 0.45},
    {'type': 'show', 'ids': ['dB', 'ra_P'], 'at': 0.6},
    {'type': 'status', 'text': 'dB is perpendicular to r', 'tone': 'blue', 'at': 0.85},
    {'type': 'show', 'ids': ['dBx'], 'at': 1.45},
    {'type': 'show', 'ids': ['dBp', 'proj'], 'at': 1.8},
   ]},
  {'id': 's02', 'title': 'Predict',
   'say': [
    S('Opposite element dl-prime ka field socho: kaunsa component cancel hoga?', 'ऑपोज़िट एलिमेंट डी एल प्राइम का फ़ील्ड सोचो, कौनसा कंपोनेंट कैंसल होगा?', 'Think of the field of the opposite element dl′: which component will cancel?'),
   ],
   'board': [
    {'type': 'show', 'ids': ['dl2', 'r2'], 'at': 0.1},
    # outsider test: dB′ is NOT drawn before the ask. Where it points (perpendicular to its own r) is the student's step;
    # with dB′ on the figure anyone who knows vectors could read the answer off it
    {'type': 'show', 'ids': ['dB2', 'dB2p'], 'at': 'ans'},
    {'type': 'swap', 'hide': ['dBp', 'dB2p'], 'show': ['cancel'], 'at': 'ok:1.5'},
    {'type': 'swap', 'hide': ['dBx'], 'show': ['sum'], 'at': 'ok:1.85'},      # the green sum takes the place of dB_x: nothing is drawn on top of anything
    {'type': 'status', 'text': '⊥ components cancel in pairs · axial ones add', 'tone': 'green', 'at': 'ok:1.9'},
   ],
   'ask': {'kind': 'pick', 'device': 'predict-then-see', 'prompt': 'With dl′ too, which part of dB cancels? Tap it on the figure.', 'xp': 10,
    'options': [
     {'v': 'dbx', 't': 'dBₓ', 'say': [
       S('dB-prime ka axial part bhi forward hai.', 'डी बी प्राइम का ऐक्सियल पार्ट भी फ़ॉरवर्ड है।', 'The axial part of dB′ also points forward.'),
       S('Ye parts add honge, phir socho.', 'ये पार्ट्स ऐड होंगे, फिर सोचो।', 'These parts add up; think again.')]},
     {'v': 'dbp', 't': 'dB⊥', 'ok': True, 'say': [
       S('Sahi pakda!', 'सही पकड़ा!', 'Well caught!'),
       S('dB-prime ka perpendicular part neeche hai: equal and opposite, to cancel.', 'डी बी प्राइम का परपेंडिकुलर पार्ट नीचे है, ईक्वल ऐंड ऑपोज़िट, तो कैंसल।', 'The perpendicular part of dB′ points down: equal and opposite, so they cancel.')]},
     {'v': 'db', 't': 'the whole dB', 'say': [
       S('dB-prime, dB ki line par nahi hai.', 'डी बी प्राइम, डी बी की लाइन पर नहीं है।', 'dB′ does not lie along the line of dB.'),
       S('Poora cancel nahi hoga, phir socho.', 'पूरा कैंसल नहीं होगा, फिर सोचो।', 'The whole of it will not cancel; think again.')]},
    ],
    'hint': [S('dB-prime bhi apne r ke perpendicular hai: use resolve karo.', 'डी बी प्राइम भी अपने आर के परपेंडिकुलर है, उसे रिज़ॉल्व करो।', 'dB′ too is perpendicular to its own r: resolve it.')]}},
 ]},
 # ------------------------------------------------------------------ (a) the copy: one element  [½]
 {'id': 'element', 'title': '(a) Field of one element', 'part': 'a', 'scenes': [
  {'id': 's03', 'title': 'Biot–Savart law for dl',
   'say': [
    S('Ab ise exam copy me likho: pehle ek element ka field.', 'अब इसे एग्ज़ाम कॉपी में लिखो, पहले एक एलिमेंट का फ़ील्ड।', 'Now write it in the exam copy: first, the field of one element.'),
    S('Biot–Savart law lagao: angle 90 degree hai, kyunki dl, r ke perpendicular hai.', 'बायो सावर्ट लॉ लगाओ, एंगल नाइंटी डिग्री है, क्योंकि डी एल, आर के परपेंडिकुलर है।', 'Apply the Biot–Savart law: the angle is 90°, because dl is perpendicular to r.'),
    S('O par right angle hai: small r square, x square plus capital R square.', 'ओ पर राइट एंगल है, स्मॉल आर स्क्वेयर, एक्स स्क्वेयर प्लस कैपिटल आर स्क्वेयर।', 'There is a right angle at O, so r² = x² + R².'),
    S('Ise law me rakho: pehla half mark yahin hai.', 'इसे लॉ में रखो, पहला हाफ़ मार्क यहीं है।', 'Put it into the law: the first half mark is here.'),
   ],
   'board': [
    {'type': 'fig', 'fig': 'loop-axis', 'at': 0},
    {'type': 'pulse', 'ids': ['dl'], 'at': 0.5},
    {'type': 'point', 'head': 'Field of one element', 'text': 'By the Biot–Savart law, the element dl at the top of the loop gives at P', 'at': 0.6},
    {'type': 'write', 'text': 'dB = {μ_{0}/4π} · {I dl sin 90°/r^2}', 'color': 'blue', 'eq': True, 'at': 1.2},
    {'type': 'status', 'text': 'dl ⊥ r, so sin 90° = 1', 'tone': 'blue', 'at': 1.6},
    {'type': 'show', 'ids': ['O', 'R', 'xdim'], 'at': 2.05},
    {'type': 'show', 'ids': ['ra_O', 'tri'], 'at': 2.2},
    {'type': 'write', 'text': 'r^2 = x^2 + R^2', 'color': 'blue', 'eq': True, 'at': 2.5},
    {'type': 'write', 'text': 'dB = {μ_{0}/4π} · {I dl/x^2 + R^2}', 'color': 'blue', 'eq': True, 'mark': '½', 'at': 3.3},
    {'type': 'write', 'text': '(dl is perpendicular to r for every element of the loop.)', 'color': 'blue', 'size': 'sm', 'wrap': True, 'at': 3.8},
   ]},
 ]},
 # ------------------------------------------------------------------ (a) resolve [1], add round the loop [1], result [½]
 {'id': 'add', 'title': '(a) Resolve and add', 'part': 'a', 'scenes': [
  {'id': 's04', 'title': 'Resolve dB',
   'say': [
    S('Ab wahi cancel wali baat likho: ye sentence poore ek mark ka hai.', 'अब वही कैंसल वाली बात लिखो, ये सेंटेंस पूरे एक मार्क का है।', 'Now write that cancelling in words: this sentence carries one full mark.'),
    S('To sirf axial components add honge: har element ka dB cos theta.', 'तो सिर्फ़ ऐक्सियल कंपोनेंट्स ऐड होंगे, हर एलिमेंट का डी बी कॉस थीटा।', 'So only the axial components add: dB cos θ of every element.'),
    S('Figure me do right angles hain: dB aur r, axis aur radius.', 'फ़िगर में दो राइट एंगल्स हैं, डी बी और आर, एक्सिस और रेडियस।', 'The figure has two right angles: dB with r, and the axis with the radius.'),
    S('To cos theta kya hoga?', 'तो कॉस थीटा क्या होगा?', 'So what is cos θ?'),
   ],
   'board': [
    {'type': 'fig', 'fig': 'loop-axis', 'at': 0},
    {'type': 'point', 'head': 'Resolve dB', 'text': 'dB has a component dB_x = dB cos θ along the axis and dB_{⊥} = dB sin θ perpendicular to it. For diametrically opposite elements the perpendicular components are **equal and opposite**, so they **cancel**.', 'mark': '1', 'half': 'Components, no cancelling', 'at': 0.3},
    {'type': 'pulse', 'ids': ['cancel'], 'at': 0.6},
    {'type': 'write', 'text': 'Add the axial components: from the figure,', 'color': 'blue', 'size': 'sm', 'at': 1.4},
    {'type': 'pulse', 'ids': ['sum'], 'at': 1.6},
    {'type': 'show', 'ids': ['th'], 'at': 1.85},
    {'type': 'pulse', 'ids': ['ra_P'], 'at': 2.5},
    {'type': 'pulse', 'ids': ['ra_O'], 'at': 2.8},
    {'type': 'show', 'ids': ['th2'], 'at': 'ans'},
    {'type': 'write', 'text': 'cos θ = {R/r} = {R/(x^2 + R^2)^{1/2}}', 'color': 'blue', 'eq': True, 'at': 'ok:1.4', 'answer': True},
   ],
   'ask': {'kind': 'tiles', 'device': 'next-step', 'prompt': 'θ is between dB and the axis. Tap the ratio equal to cos θ.', 'xp': 10,
    'options': [
     {'v': 'xr', 't': '{x/r}', 'say': [
       S('Figure me x by r, r aur axis ka cos hai.', 'फ़िगर में एक्स बाय आर, आर और एक्सिस का कॉस है।', 'In the figure, x/r is the cos of the angle between r and the axis.'),
       S('Theta wo nahi, phir socho.', 'थीटा वो नहीं, फिर सोचो।', 'That is not θ; think again.')]},
     {'v': 'ok', 't': '{R/r}', 'ok': True, 'say': [
       S('Exactly!', 'एग्ज़ैक्टली!', 'Exactly!'),
       S('Yahi theta element par bhi hai, radius aur r ke beech.', 'यही थीटा एलिमेंट पर भी है, रेडियस और आर के बीच।', 'The same θ also sits at the element, between the radius and r.')]},
     {'v': 'rx', 't': '{R/x}', 'say': [
       S('Triangle me radius aur x right angle ke sides hain.', 'ट्रायंगल में रेडियस और एक्स राइट एंगल के साइड्स हैं।', 'In the triangle, the radius and x are the sides of the right angle.'),
       S('cos me hypotenuse chahiye, phir socho.', 'कॉस में हाइपॉटेन्यूज़ चाहिए, फिर सोचो।', 'A cos needs the hypotenuse; think again.')]},
    ],
    'hint': [S('Theta ko triangle me dhundho: element par, radius aur r ke beech.', 'थीटा को ट्रायंगल में ढूँढो, एलिमेंट पर, रेडियस और आर के बीच।', 'Find θ in the triangle: at the element, between the radius and r.')]}},
  {'id': 's05', 'title': 'Add round the loop',
   'say': [
    S('Ab poore loop par add karo: B equal to closed integral dB cos theta.', 'अब पूरे लूप पर ऐड करो, बी इक्वल टू क्लोज़्ड इंटीग्रल डी बी कॉस थीटा।', 'Now add round the whole loop: B = ∮dB cos θ.'),
    S('mu naught, I, radius aur r har element ke liye same hain.', 'म्यू नॉट, आई, रेडियस और आर हर एलिमेंट के लिए सेम हैं।', 'μ₀, I, the radius and r are the same for every element.'),
    S('Andar bacha closed integral dl: loop ki length, 2 pi R.', 'अंदर बचा क्लोज़्ड इंटीग्रल डी एल, लूप की लेंथ, टू पाई आर।', 'Inside, only ∮dl is left: the length of the loop, 2πR.'),
    S('Simplify karo: neeche 2 bacha, aur upar capital R square.', 'सिंप्लिफ़ाई करो, नीचे टू बचा, और ऊपर कैपिटल आर स्क्वेयर।', 'Simplify: 2 is left below, and R² on top.'),
    S('Direction right-hand thumb rule se: field axis ke along hai.', 'डायरेक्शन राइट हैंड थम्ब रूल से, फ़ील्ड एक्सिस के अलॉन्ग है।', 'The direction comes from the right-hand thumb rule: the field is along the axis.'),
   ],
   'board': [
    {'type': 'pulse', 'ids': ['loop'], 'at': 0.3},
    {'type': 'write', 'text': 'B = ∮dB cos θ', 'color': 'blue', 'eq': True, 'at': 0.55, 'answer': True},
    # T3 (teachers, 22 Dec 2026): marks on the working. (a), 3 marks: dB ½, the cancelling 1, dB and cos θ put into the sum ½, ∮dl = 2πR used ½, the result ½
    {'type': 'write', 'text': '= {μ_{0}I/4π(x^2 + R^2)} · {R/(x^2 + R^2)^{1/2}} ∮dl', 'color': 'blue', 'eq': True, 'indent': 1, 'mark': '½', 'at': 1.5},
    {'type': 'write', 'text': 'Use ∮dl = 2πR:', 'color': 'blue', 'size': 'sm', 'at': 2.35},
    {'type': 'write', 'text': 'B = {μ_{0}IR/4π(x^2 + R^2)^{3/2}} × 2πR', 'color': 'blue', 'eq': True, 'mark': '½', 'at': 2.75},
    {'type': 'write', 'text': 'B = {μ_{0}IR^{2}/2(x^2 + R^2)^{3/2}}', 'color': 'green', 'eq': True, 'mark': '½', 'at': 3.5},
    {'type': 'swap', 'hide': ['dB', 'dBx', 'dB2', 'cancel', 'sum', 'proj', 'th', 'ra_P'], 'show': ['Bax'], 'at': 4.3},
    {'type': 'write', 'text': 'The field is along the axis, in the direction given by the right-hand thumb rule.', 'color': 'green', 'wrap': True, 'at': 4.6, 'answer': True},
   ]},
 ]},
 # ------------------------------------------------------------------ (b) the field at the centre  [1]
 {'id': 'centre', 'title': '(b) Field at the centre', 'part': 'b', 'scenes': [
  {'id': 's06', 'title': 'Given, and B₀',
   'say': [
    S('Part (b): coil me 100 turns, radius 0.1 metre, current 2 ampere.', 'पार्ट बी, कॉइल में हंड्रेड टर्न्स, रेडियस ज़ीरो पॉइंट वन मीटर, करंट टू ऐम्पियर।', 'Part (b): a coil of 100 turns, radius 0.1 metre, current 2 ampere.'),
    S('Coil ke centre par field B naught kitna hai?', 'कॉइल के सेंटर पर फ़ील्ड बी नॉट कितना है?', 'What is the field B₀ at the centre of the coil?'),
   ],
   # ask review 1: the student produces the value. Nothing before the ask says "x = 0" or "× N"; the graph and the working come after
   'board': [
    {'type': 'given', 'given': ['N = 100', 'R = 10 cm = 0.1 m', 'I = 2 A'], 'asked': ['field at the centre, B_0', 'x where B = {B_0/8}'], 'at': 0.35},
   ],
   # each wrong value is what a real slip gives (computed at the top of this file)
   'ask': {'kind': 'mcq', 'device': 'compute', 'prompt': 'The field at the centre of the coil, B_0, is about…', 'xp': 10,
    'options': [
     {'v': 'noN', 't': '1.26 × 10^{−5} T', 'say': [
       S('Ye ek turn ka field hai.', 'ये एक टर्न का फ़ील्ड है।', 'This is the field of one turn.'),
       S('Given me N dekho, phir socho.', 'गिवन में एन देखो, फिर सोचो।', 'Look at N in the Given; think again.')]},
     {'v': 'wire', 't': '4.0 × 10^{−4} T', 'say': [
       S('Ye long straight wire ka formula hai.', 'ये लॉन्ग स्ट्रेट वायर का फ़ॉर्मूला है।', 'This is the formula of a long straight wire.'),
       S('Result (a) me x zero rakho, phir socho.', 'रिज़ल्ट ए में एक्स ज़ीरो रखो, फिर सोचो।', 'Put x = 0 in result (a); think again.')]},
     {'v': 'ok', 't': '1.26 × 10^{−3} T', 'ok': True, 'say': [
       S('Badhiya!', 'बढ़िया!', 'Nice!'),
       S('x zero rakha, aur turns ke liye N se multiply kiya.', 'एक्स ज़ीरो रखा, और टर्न्स के लिए एन से मल्टिप्लाई किया।', 'You put x = 0, and multiplied by N for the turns.')]},
     {'v': 'no2', 't': '2.5 × 10^{−3} T', 'say': [
       S('Result (a) ke denominator me 2 bhi hai.', 'रिज़ल्ट ए के डिनॉमिनेटर में टू भी है।', 'The denominator of result (a) also has a 2.'),
       S('Use rakh kar dobara nikaalo, phir socho.', 'उसे रख कर दोबारा निकालो, फिर सोचो।', 'Keep it and work it out again; think again.')]},
    ],
    'hint': [S('Result (a) me x zero rakho, phir turns socho.', 'रिज़ल्ट ए में एक्स ज़ीरो रखो, फिर टर्न्स सोचो।', 'Put x = 0 in result (a), then think of the turns.')]}},
  {'id': 's07', 'title': 'The value of B₀',
   'say': [
    S('Centre par x zero hai, aur N turns: B naught, mu naught N I by 2R.', 'सेंटर पर एक्स ज़ीरो है, और एन टर्न्स, बी नॉट, म्यू नॉट एन आई बाय टू आर।', 'At the centre x is zero, and there are N turns: B₀ = μ₀NI/2R.'),
    S('Values rakho: 100 into 2 by 2 into 0.1, yaani 1000.', 'वैल्यूज़ रखो, हंड्रेड इनटू टू, बाय टू इनटू ज़ीरो पॉइंट वन, यानी थाउज़ेंड।', 'Put in the values: 100 × 2 over 2 × 0.1, that is 1000.'),
    S('To B naught 4 pi into 10 ki power minus 4 tesla.', 'तो बी नॉट, फ़ोर पाई इनटू टेन की पावर माइनस फ़ोर टेस्ला।', 'So B₀ is 4π × 10^−4 tesla.'),
    S('4 pi about 12.56 hai: B naught 1.26 into 10 ki power minus 3 tesla.', 'फ़ोर पाई अबाउट ट्वेल्व पॉइंट फ़ाइव सिक्स है, बी नॉट वन पॉइंट टू सिक्स इनटू टेन की पावर माइनस थ्री टेस्ला।', '4π is about 12.56: B₀ is about 1.26 × 10^−3 tesla.'),
    S('Graph par B naught ka one-eighth yahan hai.', 'ग्राफ़ पर बी नॉट का वन एट्थ यहाँ है।', 'On the graph, one-eighth of B₀ is here.'),
   ],
   'board': [
    {'type': 'fig', 'fig': 'field-graph', 'at': 0},
    {'type': 'show', 'ids': ['coil', 'axes'], 'at': 0},
    {'type': 'show', 'ids': ['curve'], 'at': 0.15},
    {'type': 'write', 'text': 'Field at the centre (x = 0), N turns:', 'color': 'blue', 'size': 'sm', 'at': 0.3},
    {'type': 'show', 'ids': ['b0'], 'at': 0.45},
    {'type': 'write', 'text': 'B_0 = {μ_{0}NI/2R}', 'color': 'blue', 'eq': True, 'at': 0.65, 'answer': True},
    # T3: (b), 2 marks as the teachers split them (B_0 1, x 1), each spread: the formula with the values ½, B_0 with unit ½; x^2 + R^2 = 4R^2 ½, x with unit ½
    {'type': 'write', 'text': '= {4π × 10^{−7} × 100 × 2/2 × 0.1}', 'color': 'blue', 'eq': True, 'indent': 1, 'at': 1.2, 'answer': True, 'mark': '½'},
    {'type': 'write', 'text': '= 4π × 10^{−7} × 1000', 'color': 'blue', 'eq': True, 'indent': 1, 'at': 1.85},
    {'type': 'write', 'text': '= 4π × 10^{−4} T', 'color': 'blue', 'eq': True, 'indent': 1, 'at': 2.4},
    {'type': 'pulse', 'ids': ['b0'], 'at': 2.7},
    {'type': 'status', 'text': '4π ≈ 12.56', 'tone': 'blue', 'at': 3.25},
    {'type': 'write', 'text': 'B_0 ≈ 1.26 × 10^{−3} T', 'color': 'green', 'eq': True, 'mark': '½', 'at': 3.6},
    {'type': 'show', 'ids': ['eighth'], 'at': 4.45},
   ]},
 ]},
 # ------------------------------------------------------------------ (b) where the field is one-eighth  [1]
 {'id': 'eighth', 'title': '(b) Where B is one-eighth', 'part': 'b', 'scenes': [
  {'id': 's08', 'title': 'Find x',
   'say': [
    S('B by B naught lo: mu naught, N aur I cancel.', 'बी बाय बी नॉट लो, म्यू नॉट, एन और आई कैंसल।', 'Take B over B₀: μ₀, N and I cancel.'),
    S('R 10 centimetre hai: to x, axis ke along, kitna hai?', 'आर टेन सेंटीमीटर है, तो एक्स, एक्सिस के अलॉन्ग, कितना है?', 'R is 10 centimetres: so what is x, along the axis?'),
   ],
   'board': [
    {'type': 'fig', 'fig': 'loop-axis', 'at': 0},
    {'type': 'swap', 'hide': HIDE_FOR_B, 'show': SHOW_FOR_B, 'at': 0.05},
    # a heading, in the question's words ("falls to one-eighth"); with "=" validate.py read it as a working line (T3)
    {'type': 'write', 'text': 'Point where B falls to {B_0/8}:', 'color': 'blue', 'size': 'sm', 'at': 0.2},
    {'type': 'write', 'text': '{B/B_0} = {R^3/(x^2 + R^2)^{3/2}} = {1/8}', 'color': 'blue', 'eq': True, 'at': 0.6, 'answer': True},
    {'type': 'pulse', 'ids': ['xdim'], 'at': 1.5},
   ],
   # the whole result is the student's; each wrong tile is what a real slip gives (checked at the top of this file)
   'ask': {'kind': 'tiles', 'device': 'compute', 'prompt': 'The distance along the axis, x, comes to…', 'xp': 10,
    'options': [
     {'v': 'r', 't': '20 cm', 'say': [
       S('Ratio me neeche x square plus R square hai, akela x nahi, phir socho.', 'रेशियो में नीचे एक्स स्क्वेयर प्लस आर स्क्वेयर है, अकेला एक्स नहीं, फिर सोचो।', 'Below, the ratio has x² + R², not x alone; think again.')]},
     {'v': 'ok', 't': '17.3 cm', 'ok': True, 'say': [
       S('Perfect!', 'परफ़ेक्ट!', 'Perfect!'),
       S('Cube root se 2R aaya, jo small r hai.', 'क्यूब रूट से टू आर आया, जो स्मॉल आर है।', 'The cube root gave 2R, which is r.')]},
     {'v': 'sq', 't': '26.5 cm', 'say': [
       S('Board par power dekho: 3 by 2 hai.', 'बोर्ड पर पावर देखो, थ्री बाय टू है।', 'Look at the power on the board: it is 3/2.'),
       S('8 ka cube root lo, phir socho.', 'एट का क्यूब रूट लो, फिर सोचो।', 'Take the cube root of 8; think again.')]},
    ],
    'hint': [S('Pehle dono sides ka cube root lo.', 'पहले दोनों साइड्स का क्यूब रूट लो।', 'First take the cube root of both sides.')]}},
  {'id': 's09', 'title': 'The working, and the answer',
   'say': [
    S('Dono sides ka cube root lo: right side 1 by 2 bana.', 'दोनों साइड्स का क्यूब रूट लो, राइट साइड वन बाय टू बना।', 'Take the cube root of both sides: the right side becomes 1/2.'),
    S('Cross-multiply karo: ye root wala term 2R ke equal hai.', 'क्रॉस मल्टिप्लाई करो, ये रूट वाला टर्म टू आर के ईक्वल है।', 'Cross-multiply: this root term equals 2R.'),
    S('Ye 2R small r hai, x nahi: dono sides square karo.', 'ये टू आर स्मॉल आर है, एक्स नहीं, दोनों साइड्स स्क्वेयर करो।', 'This 2R is r, not x: square both sides.'),
    S('To x square 3 R square, aur x root 3 R.', 'तो एक्स स्क्वेयर थ्री आर स्क्वेयर, और एक्स रूट थ्री आर।', 'So x² = 3R², and x = √3 R.'),
    S('Root 3, 1.732 hai: into 10, to x about 17.3 centimetre.', 'रूट थ्री, वन पॉइंट सेवन थ्री टू है, इनटू टेन, तो एक्स अबाउट सेवनटीन पॉइंट थ्री सेंटीमीटर।', '√3 is 1.732: times 10, so x is about 17.3 centimetres.'),
   ],
   'board': [
    {'type': 'write', 'text': '{R/(x^2 + R^2)^{1/2}} = {1/2}', 'color': 'blue', 'eq': True, 'at': 0.55},
    {'type': 'write', 'text': '(x^2 + R^2)^{1/2} = 2R', 'color': 'blue', 'eq': True, 'at': 1.5, 'answer': True},
    {'type': 'show', 'ids': ['lab_r'], 'at': 2.2},
    {'type': 'write', 'text': '2R is r (dl to P), not x', 'color': 'red', 'size': 'sm', 'at': 2.3},
    {'type': 'write', 'text': 'x^2 + R^2 = 4R^2', 'color': 'blue', 'eq': True, 'mark': '½', 'at': 2.75},
    {'type': 'write', 'text': 'x^2 = 3R^2 ⇒ x = √{3} R', 'color': 'blue', 'eq': True, 'at': 3.3, 'answer': True},
    {'type': 'write', 'text': '= 1.732 × 10 cm', 'color': 'blue', 'eq': True, 'indent': 1, 'at': 4.3},
    {'type': 'show', 'ids': ['lab_x'], 'at': 4.6},
    {'type': 'write', 'text': 'x ≈ 17.3 cm', 'color': 'green', 'eq': True, 'mark': '½', 'at': 4.7},
   ]},
 ]},
]

L['remember'] = ['(x^2 + R^2)^{1/2} = 2R is r: x = √{3} R', 'Write it: ⊥ components cancel in pairs']
L['end'] = {'title': 'Loop axis: x = √{3} R ≈ 17.3 cm', 'card': '2R is r. The answer is x = √3 R.', 'answer': True,
            'say': [
             S('Yaad rakho: 2R par mat rukna, wo small r hai; x root 3 R hai.', 'याद रखो, टू आर पर मत रुकना, वो स्मॉल आर है, एक्स रूट थ्री आर है।', 'Remember: do not stop at 2R, that is r; x is √3 R.'),
             S('Aur cancel wali line zaroor likhna.', 'और कैंसल वाली लाइन ज़रूर लिखना।', 'And always write the line about cancelling.'),
            ],
            'remember_at': [0.5, 1.4]}

json.dump(L, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('wrote', P)
