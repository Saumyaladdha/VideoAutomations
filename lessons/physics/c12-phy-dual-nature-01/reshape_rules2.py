#!/usr/bin/env python3
"""Reshapes this lesson to rules version 2 (teachers' review, 21 December 2026): pipeline/rules/teacher-review.md.
Keeps the id, the question, the figures and the word cards of lesson.json; replaces the script (intro, sections, end).
Every part is answered on the paper's own four options, (A) to (D), in the paper's order ("paper": true).
Run from anywhere: python3 reshape_rules2.py   (it rewrites lesson.json beside it; running it twice gives the same file)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(D, 'lesson.json')
L = json.load(open(P, encoding='utf8'))
S = lambda hi, dev, en: {'hi': hi, 'dev': dev, 'en': en}
SUBS = L['question']['subs']            # the four sub-questions with the paper's options, copied from the teachers' bank
def stacked(opts):
    """For tiles: "(B) e/h" is written "(B) {e/h}", so the letter stays outside the stacked fraction."""
    import re
    return [dict(o, t=re.sub(r'^(\([A-D]\)) (\S+/\S+)$', r'\1 {\2}', o['t'])) for o in opts]
def paper(i, ok, says):
    """The paper's own options of sub-question i, in the paper's order; ok = the right letter; says = {letter: sentences}."""
    return [dict({'v': o[1], 't': o, 'say': says[o[1]]}, **({'ok': True} if o[1] == ok else {})) for o in SUBS[i]['options']]

L['rules'] = 2
L['style'] = {'hook': 'real-life', 'opening': 'real-scene-first', 'skeleton': 'exam-copy', 'exam': 'copy-on-board', 'ending': 'recap-trap'}
L['hook'] = {'title': 'Class 12 · Dual Nature · 4 marks', 'text': 'A street light switches itself on at dusk. Four MCQs, one mark each, and one photon idea answers them all.'}
L['intro'] = [S('Street light dusk par khud on kaise hoti hai?', 'स्ट्रीट लाइट डस्क पर ख़ुद ऑन कैसे होती है?', 'How does a street light switch itself on at dusk?')]

L['sections'] = [
 {'id': 'street', 'title': 'The photocell', 'scenes': [
  {'id': 's01', 'title': 'A street light',
   'say': [
    S('Iske photocell ka cathode caesium hai: work function 2.14 electron volt.', 'इसके फ़ोटोसेल का कैथोड सीज़ियम है, वर्क फ़ंक्शन टू पॉइंट वन फ़ोर इलेक्ट्रॉन वोल्ट।', 'The cathode of its photocell is caesium: work function 2.14 electron volt.'),
    S('Daylight me electrons nikalte hain, to lamp off rehta hai.', 'डेलाइट में इलेक्ट्रॉन्स निकलते हैं, तो लैंप ऑफ़ रहता है।', 'In daylight electrons come out, so the lamp stays off.'),
   ],
   'board': [
    {'type': 'fig', 'fig': 'street', 'at': 0},      # full size where no four-option card needs the room: at size s the labels were about 7 px on a 360 px phone
    {'type': 'show', 'ids': ['pole', 'lamp'], 'at': 0},
    {'type': 'show', 'ids': ['cell'], 'at': 0.25},
    {'type': 'status', 'text': 'caesium: φ_{0} = 2.14 eV', 'tone': 'blue', 'at': 0.7},
    {'type': 'pulse', 'ids': ['cell'], 'at': 1.2},
    {'type': 'status', 'text': 'Light on the cell → current → lamp OFF', 'tone': 'blue', 'at': 1.55},
   ]},
 ]},
 {'id': 'p1', 'title': '(i) Threshold frequency', 'part': 'i', 'scenes': [
  {'id': 's02', 'title': 'Find ν₀',
   'say': [
    S('Threshold frequency par photon electron ko bas nikaal paata hai.', 'थ्रेशोल्ड फ़्रीक्वेंसी पर फ़ोटॉन इलेक्ट्रॉन को बस निकाल पाता है।', 'At the threshold frequency a photon can only just free an electron.'),
    S('Nu naught kitna aayega?', 'न्यू नॉट कितना आएगा?', 'What does nu naught come to?'),
   ],
   'board': [
    {'type': 'given', 'given': ['φ_{0} = 2.14 eV', 'h = 6.63 × 10^{−34} J s', '1 eV = 1.6 × 10^{−19} J'], 'asked': ['threshold frequency, ν_{0}'], 'at': 0.5},
   ],
   'ask': {'kind': 'mcq', 'paper': True, 'device': 'compute', 'prompt': '(i) The threshold frequency of caesium is about:', 'xp': 10,   # the paper's own four options (as tiles the lettered values were cut off at 360 wide)
    'options': paper(0, 'B', {
     'A': [S('Threshold par poora phi naught, h nu naught ke equal hai.', 'थ्रेशोल्ड पर पूरा फ़ाई नॉट, एच न्यू नॉट के ईक्वल है।', 'At the threshold the whole of phi naught equals h nu naught.'),
           S('Phi naught joule me lo, phir socho.', 'फ़ाई नॉट जूल में लो, फिर सोचो।', 'Take phi naught in joule; think again.')],
     'B': [S('Sahi!', 'सही!', 'Right!'),
           S('Electron volt ko joule me badla, tabhi 5.2 aaya.', 'इलेक्ट्रॉन वोल्ट को जूल में बदला, तभी फ़ाइव पॉइंट टू आया।', 'You changed electron volt to joule, and that is how 5.2 came.')],
     'C': [S('h nu naught, phi naught ke equal hai.', 'एच न्यू नॉट, फ़ाई नॉट के ईक्वल है।', 'h nu naught equals phi naught.'),
           S('Phi naught joule me lo, phir socho.', 'फ़ाई नॉट जूल में लो, फिर सोचो।', 'Take phi naught in joule; think again.')],
     'D': [S('Given me powers of ten dekho: minus 19 aur minus 34.', 'गिवन में पावर्स ऑफ़ टेन देखो, माइनस नाइनटीन और माइनस थर्टी फ़ोर।', 'Look at the powers of ten in the Given: minus 19 and minus 34.'),
           S('Division dobara karo, phir socho.', 'डिवीज़न दोबारा करो, फिर सोचो।', 'Do the division again; think again.')],
    }),
    'hint': [S('2.14 electron volt ko pehle joule me badlo.', 'टू पॉइंट वन फ़ोर इलेक्ट्रॉन वोल्ट को पहले जूल में बदलो।', 'First change 2.14 electron volt to joule.')],
   }},
  {'id': 's03', 'title': 'The working',
   'say': [
    S('Threshold par h nu naught, phi naught ke equal hai.', 'थ्रेशोल्ड पर एच न्यू नॉट, फ़ाई नॉट के ईक्वल है।', 'At the threshold, h nu naught equals phi naught.'),
    S('Phi naught ko joule me badlo: 2.14 into 1.6 into 10 ki power minus 19.', 'फ़ाई नॉट को जूल में बदलो, टू पॉइंट वन फ़ोर इंटू वन पॉइंट सिक्स इंटू टेन की पावर माइनस नाइनटीन।', 'Change phi naught to joule: 2.14 × 1.6 × 10^−19.'),
    S('Ye 3.42 into 10 ki power minus 19 joule hai.', 'ये थ्री पॉइंट फ़ोर टू इंटू टेन की पावर माइनस नाइनटीन जूल है।', 'That is 3.42 × 10^−19 joule.'),
    S('h se divide karo: nu naught about 5.2 into 10 ki power 14 hertz.', 'एच से डिवाइड करो, न्यू नॉट अबाउट फ़ाइव पॉइंट टू इंटू टेन की पावर फ़ोर्टीन हर्ट्ज़।', 'Divide by h: nu naught is about 5.2 × 10^14 hertz.'),
    S('Answer: option B, 5.2 into 10 ki power 14 hertz.', 'आंसर, ऑप्शन बी, फ़ाइव पॉइंट टू इंटू टेन की पावर फ़ोर्टीन हर्ट्ज़।', 'Answer: option B, 5.2 × 10^14 Hz.'),
   ],
   'board': [
    # the picture of hν_0 just reaching φ_0 comes with the working: before the ask it gave the relation away and pushed the Given under the card
    {'type': 'fig', 'fig': 'thr', 'at': 0},
    {'type': 'show', 'ids': ['base', 'need'], 'at': 0.05},
    {'type': 'show', 'ids': ['ph0'], 'at': 0.25},
    {'type': 'write', 'text': '(i) hν_{0} = φ_{0} ⇒ ν_{0} = {φ_{0}/h}', 'color': 'blue', 'eq': True, 'at': 0.4},
    {'type': 'write', 'text': 'φ_{0} is in eV, h in J s: × 1.6 × 10^{−19}', 'color': 'red', 'size': 'sm', 'at': 1.25},
    {'type': 'write', 'text': 'ν_{0} = {2.14 × 1.6 × 10^{−19}/6.63 × 10^{−34}}', 'color': 'blue', 'eq': True, 'at': 1.55},
    {'type': 'write', 'text': '= {3.42 × 10^{−19}/6.63 × 10^{−34}}', 'color': 'blue', 'eq': True, 'indent': 1, 'at': 2.3},
    {'type': 'write', 'text': 'ν_{0} ≈ 5.2 × 10^{14} Hz', 'color': 'blue', 'eq': True, 'at': 3.5},
    {'type': 'write', 'text': 'Answer: (B) 5.2 × 10^{14} Hz', 'color': 'green', 'mark': '1', 'at': 4.3},
   ]},
 ]},
 {'id': 'p2', 'title': '(ii) Slope of the graph', 'part': 'ii', 'scenes': [
  {'id': 's04', 'title': 'Slope of V₀ against ν',
   'say': [
    S('Part two: graph me y-axis par V naught hai, x-axis par nu.', 'पार्ट टू, ग्राफ़ में वाई ऐक्सिस पर वी नॉट है, एक्स ऐक्सिस पर न्यू।', 'Part two: on the graph, V naught is on the y-axis and nu on the x-axis.'),
    S('Einstein ki photoelectric equation yaad karo: is line ka slope kya hai?', 'आइंस्टाइन की फ़ोटोइलेक्ट्रिक इक्वेशन याद करो, इस लाइन का स्लोप क्या है?', "Recall Einstein's photoelectric equation: what is the slope of this line?"),
   ],
   'board': [
    {'type': 'fig', 'fig': 'v0nu', 'at': 0},
    {'type': 'show', 'ids': ['ax'], 'at': 0.3},
    {'type': 'show', 'ids': ['line'], 'at': 1.2},                     # the paper says the graph is a straight line: showing it gives nothing away
    {'type': 'show', 'ids': ['nu0'], 'at': 'ans'},
    {'type': 'show', 'ids': ['tri', 'trl'], 'at': 'ok:1.5'},
   ],
   'ask': {'kind': 'tiles', 'device': 'next-step', 'prompt': '(ii) The slope of the V_0 against ν graph equals:', 'xp': 10,   # the paper's four short options, lettered, as tiles
    'options': stacked(paper(1, 'C', {
     'A': [S('Equation me e V naught hai, graph par akela V naught.', 'इक्वेशन में ई वी नॉट है, ग्राफ़ पर अकेला वी नॉट।', 'The equation has e V naught; the graph has V naught alone.'),
           S('Use akela karo, phir socho.', 'उसे अकेला करो, फिर सोचो।', 'Get it alone; think again.')],
     'B': [S('Ratio flip ho gaya.', 'रेशियो फ़्लिप हो गया।', 'The ratio is flipped.'),
           S('Equation me nu ke saath h hai, phir socho.', 'इक्वेशन में न्यू के साथ एच है, फिर सोचो।', 'In the equation, h goes with nu; think again.')],
     'C': [S('Bilkul!', 'बिल्कुल!', 'Exactly!'),
           S('e se divide kiya, to nu ke saath h by e bacha.', 'ई से डिवाइड किया, तो न्यू के साथ एच बाई ई बचा।', 'Divide by e, and h by e is left with nu.')],
     'D': [S('Is term me nu nahi hai: ye intercept hai.', 'इस टर्म में न्यू नहीं है, ये इंटरसेप्ट है।', 'This term has no nu in it: it is the intercept.'),
           S('Slope nu wala term hai, phir socho.', 'स्लोप न्यू वाला टर्म है, फिर सोचो।', 'The slope is the term with nu; think again.')],
    })),
    'hint': [S('Equation me V naught ko akela karo, phir nu ka coefficient dekho.', 'इक्वेशन में वी नॉट को अकेला करो, फिर न्यू का कोएफ़िशिएंट देखो।', 'In the equation get V naught alone, then look at the coefficient of nu.')],
   }},
  {'id': 's05', 'title': 'Write (ii)',
   'say': [
    S('Einstein ki equation: e V naught equal to h nu minus phi naught.', 'आइंस्टाइन की इक्वेशन, ई वी नॉट ईक्वल टू एच न्यू माइनस फ़ाई नॉट।', "Einstein's equation: e V naught equals h nu minus phi naught."),
    S('Har term ko e se divide karo.', 'हर टर्म को ई से डिवाइड करो।', 'Divide every term by e.'),
    S('Ye straight line hai: slope h by e, intercept minus phi naught by e.', 'ये स्ट्रेट लाइन है, स्लोप एच बाई ई, इंटरसेप्ट माइनस फ़ाई नॉट बाई ई।', 'This is a straight line: slope h by e, intercept minus phi naught by e.'),
    S('Answer: option C, h by e.', 'आंसर, ऑप्शन सी, एच बाई ई।', 'Answer: option C, h/e.'),
   ],
   'board': [
    {'type': 'write', 'text': '(ii) eV_0 = hν − φ_{0}', 'color': 'blue', 'eq': True, 'at': 0.35},
    {'type': 'write', 'text': 'V_0 = ({h/e})ν − {φ_{0}/e}', 'color': 'blue', 'eq': True, 'at': 1.5},
    {'type': 'write', 'text': 'Straight line (y = mx + c), slope = {h/e}', 'color': 'blue', 'at': 2.3},
    {'type': 'pulse', 'ids': ['tri'], 'at': 2.45},
    {'type': 'show', 'ids': ['ext', 'icpt'], 'at': 2.65},
    {'type': 'write', 'text': 'Answer: (C) {h/e}', 'color': 'green', 'mark': '1', 'at': 3.3},
   ]},
 ]},
 {'id': 'p3', 'title': '(iii) Brighter daylight', 'part': 'iii', 'scenes': [
  {'id': 's06', 'title': 'What does brighter change?',
   'say': [
    S('Part three: daylight brighter hui, par frequency same hai.', 'पार्ट थ्री, डेलाइट ब्राइटर हुई, पर फ़्रीक्वेंसी सेम है।', 'Part three: the daylight gets brighter, but the frequency is the same.'),
    S('Photocell me kya badlega?', 'फ़ोटोसेल में क्या बदलेगा?', 'What will change in the photocell?'),
   ],
   # ask before explaining (ask review 1): only the two pictures and the phrase of the question; the photon reasoning comes after the answer
   'board': [
    {'type': 'fig', 'fig': 'photons', 'size': 's', 'at': 0},
    {'type': 'show', 'ids': ['dim'], 'at': 0.3},
    {'type': 'show', 'ids': ['bri'], 'at': 0.6},
    {'type': 'write', 'text': 'Brighter daylight, same frequency', 'color': 'blue', 'size': 'sm', 'at': 0.75},
    {'type': 'show', 'ids': ['dimE', 'briE'], 'at': 'ans'},
   ],
   'ask': {'kind': 'mcq', 'paper': True, 'device': 'predict-then-see', 'prompt': '(iii) Daylight gets brighter at the same frequency:', 'xp': 10,
    'options': paper(2, 'B', {
     'A': [S('Stopping potential photon ki energy h nu se aata hai.', 'स्टॉपिंग पोटेंशियल फ़ोटॉन की एनर्जी एच न्यू से आता है।', 'The stopping potential comes from the photon energy h nu.'),
           S('Kya nu badla, phir socho.', 'क्या न्यू बदला, फिर सोचो।', 'Ask whether nu changed; think again.')],
     'B': [S('Shabaash!', 'शाबाश!', 'Well done!'),
           S('Zyada photons se zyada photoelectrons nikle, to saturation current bada.', 'ज़्यादा फ़ोटॉन्स से ज़्यादा फ़ोटोइलेक्ट्रॉन्स निकले, तो सैचुरेशन करंट बड़ा।', 'More photons free more photoelectrons, so a larger saturation current.')],
     'C': [S('Threshold frequency metal ki property hai: phi naught by h.', 'थ्रेशोल्ड फ़्रीक्वेंसी मेटल की प्रॉपर्टी है, फ़ाई नॉट बाई एच।', 'The threshold frequency is a property of the metal: phi naught by h.'),
           S('Metal wahi caesium hai, phir socho.', 'मेटल वही सीज़ियम है, फिर सोचो।', 'The metal is still caesium; think again.')],
     'D': [S('Brighter light me har second zyada photons aate hain.', 'ब्राइटर लाइट में हर सेकंड ज़्यादा फ़ोटॉन्स आते हैं।', 'In brighter light more photons arrive every second.'),
           S('Kuch to badlega, phir socho.', 'कुछ तो बदलेगा, फिर सोचो।', 'Something must change; think again.')],
    }),
    'hint': [S('Brighter se photons ka number badla, energy nahi.', 'ब्राइटर से फ़ोटॉन्स का नंबर बदला, एनर्जी नहीं।', 'Brighter changed the number of photons, not their energy.')],
   }},
  {'id': 's07', 'title': 'Write (iii)',
   'say': [
    S('Ek photon ki energy h nu hai, aur ek photon ek hi electron nikaalta hai.', 'एक फ़ोटॉन की एनर्जी एच न्यू है, और एक फ़ोटॉन एक ही इलेक्ट्रॉन निकालता है।', 'One photon carries h nu, and one photon frees only one electron.'),
    S('Brighter matlab har second zyada photons: zyada photoelectrons, bada saturation current.', 'ब्राइटर मतलब हर सेकंड ज़्यादा फ़ोटॉन्स, ज़्यादा फ़ोटोइलेक्ट्रॉन्स, बड़ा सैचुरेशन करंट।', 'Brighter means more photons every second: more photoelectrons, a larger saturation current.'),
    S('V naught aur nu naught intensity par depend nahi karte.', 'वी नॉट और न्यू नॉट इंटेंसिटी पर डिपेंड नहीं करते।', 'V naught and nu naught do not depend on intensity.'),
    S('Answer: option B, the saturation current increases.', 'आंसर, ऑप्शन बी, द सैचुरेशन करंट इनक्रीज़ेज़।', 'Answer: option B, the saturation current increases.'),
   ],
   'board': [
    {'type': 'write', 'text': 'One photon (hν) frees at most one electron', 'color': 'blue', 'size': 'sm', 'at': 0.4},
    {'type': 'show', 'ids': ['same'], 'at': 0.25},
    {'type': 'point', 'n': '(iii)', 'head': 'More photons per second', 'text': 'Brighter light means more photons per second, so more photoelectrons and a larger **saturation current**. V_0 and ν_{0} do not depend on intensity.', 'quote': 'brighter at the same frequency', 'at': 1.3},
    {'type': 'write', 'text': 'Brighter ≠ more energy per photon', 'color': 'red', 'size': 'sm', 'at': 2.5},
    {'type': 'write', 'text': 'Answer: (B) the saturation current increases', 'color': 'green', 'mark': '1', 'wrap': True, 'at': 3.3},
   ]},
 ]},
 {'id': 'p4', 'title': '(iv) Only 700 nm light', 'part': 'iv', 'scenes': [
  {'id': 's08', 'title': 'Enough energy?',
   'say': [
    S('Part four: ab sirf 700 nanometre ki light hai, har photon me 1.77 electron volt.', 'पार्ट फ़ोर, अब सिर्फ़ सेवन हंड्रेड नैनोमीटर की लाइट है, हर फ़ोटॉन में वन पॉइंट सेवन सेवन इलेक्ट्रॉन वोल्ट।', 'Part four: now there is only 700 nanometre light, with 1.77 electron volt in each photon.'),
    S('Ye light bahut bright kar do: caesium se electrons niklenge kya?', 'ये लाइट बहुत ब्राइट कर दो, सीज़ियम से इलेक्ट्रॉन्स निकलेंगे क्या?', 'Make this light very bright: will electrons come out of the caesium?'),
   ],
   'board': [
    {'type': 'fig', 'fig': 'wall', 'size': 's', 'at': 0},
    {'type': 'show', 'ids': ['base'], 'at': 0.2},
    {'type': 'show', 'ids': ['ph7'], 'at': 0.65},
    {'type': 'show', 'ids': ['need', 'gap'], 'at': 'ans'},
   ],
   'ask': {'kind': 'mcq', 'paper': True, 'device': 'why', 'prompt': '(iv) Only 700 nm light (photon energy ≈ 1.77 eV) falls on the cell:', 'xp': 10,
    'options': paper(3, 'C', {
     'A': [S('Ye phi naught minus photon ki energy hai.', 'ये फ़ाई नॉट माइनस फ़ोटॉन की एनर्जी है।', 'This is phi naught minus the photon energy.'),
           S('Kinetic energy negative nahi hoti, phir socho.', 'काइनेटिक एनर्जी नेगेटिव नहीं होती, फिर सोचो।', 'Kinetic energy is never negative; think again.')],
     'B': [S('Bahar aane ke liye electron phi naught deta hai.', 'बाहर आने के लिए इलेक्ट्रॉन फ़ाई नॉट देता है।', 'To come out, an electron gives up phi naught.'),
           S('Passage me caesium ka work function dekho, phir socho.', 'पैसेज में सीज़ियम का वर्क फ़ंक्शन देखो, फिर सोचो।', 'Look at the work function of caesium in the passage; think again.')],
     'C': [S('Ekdum sahi!', 'एकदम सही!', 'Exactly right!'),
           S('1.77, 2.14 se kam hai: koi photon electron nahi nikaal sakta.', 'वन पॉइंट सेवन सेवन, टू पॉइंट वन फ़ोर से कम है, कोई फ़ोटॉन इलेक्ट्रॉन नहीं निकाल सकता।', '1.77 is less than 2.14: no photon can free an electron.')],
     'D': [S('Bright light me bhi har photon 1.77 ka hai.', 'ब्राइट लाइट में भी हर फ़ोटॉन वन पॉइंट सेवन सेवन का है।', 'Even in bright light each photon has 1.77.'),
           S('Electron ek hi photon leta hai, phir socho.', 'इलेक्ट्रॉन एक ही फ़ोटॉन लेता है, फिर सोचो।', 'An electron takes only one photon; think again.')],
    }),
    'hint': [S('Ek photon ki energy ko work function se compare karo.', 'एक फ़ोटॉन की एनर्जी को वर्क फ़ंक्शन से कंपेयर करो।', 'Compare the energy of one photon with the work function.')],
   }},
  {'id': 's09', 'title': 'Write (iv)',
   'say': [
    S('1.77 electron volt, 2.14 se kam hai: 0.37 electron volt short.', 'वन पॉइंट सेवन सेवन इलेक्ट्रॉन वोल्ट, टू पॉइंट वन फ़ोर से कम है, ज़ीरो पॉइंट थ्री सेवन इलेक्ट्रॉन वोल्ट शॉर्ट।', '1.77 electron volt is less than 2.14: it is 0.37 electron volt short.'),
    S('Light kitni bhi bright ho, koi photon electron ko free nahi kar sakta.', 'लाइट कितनी भी ब्राइट हो, कोई फ़ोटॉन इलेक्ट्रॉन को फ़्री नहीं कर सकता।', 'However bright the light, no photon can free an electron.'),
    S('Answer: option C, no electrons are emitted.', 'आंसर, ऑप्शन सी, नो इलेक्ट्रॉन्स आर एमिटेड।', 'Answer: option C, no electrons are emitted.'),
   ],
   'board': [
    {'type': 'pulse', 'ids': ['gap'], 'at': 0.6},
    {'type': 'write', 'text': 'One electron takes one photon: 1.77 eV', 'color': 'blue', 'size': 'sm', 'at': 0.15},
    {'type': 'point', 'n': '(iv)', 'head': '1.77 eV < 2.14 eV', 'text': 'No photon has enough energy to free an electron, however bright the light.', 'quote': 'work function 2.14 eV', 'at': 0.4},
    {'type': 'write', 'text': 'Answer: (C) no electrons are emitted', 'color': 'green', 'mark': '1', 'at': 2.3},
   ]},
 ]},
]
L['remember'] = ['Brighter: more photons, more current only', 'Frequency sets the energy of each photon']
L['end'] = {'title': 'Brightness is not energy', 'card': 'Brighter = more current, not more energy', 'card_at': 0.7, 'answer': True, 'remember_at': [0.5, 1.4],
 'say': [
  S('Yaad rakho: brightness photons ka number increase karti hai, photon ki energy nahi.', 'याद रखो, ब्राइटनेस फ़ोटॉन्स का नंबर इनक्रीज़ करती है, फ़ोटॉन की एनर्जी नहीं।', 'Remember: brightness increases the number of photons, not the energy of a photon.'),
  S('Energy sirf frequency decide karti hai.', 'एनर्जी सिर्फ़ फ़्रीक्वेंसी डिसाइड करती है।', 'Only the frequency decides the energy.'),
 ]}
json.dump(L, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('wrote', P)
