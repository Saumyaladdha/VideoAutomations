#!/usr/bin/env python3
"""Writes lesson.json for c12-pol-bipolarity-03 (rules version 2, reshaped after the teachers' review of 21 December 2026).
Run from anywhere: python3 make_lesson.py. The figures come from fig_v2.py (simplified from fig_india_russia.py).

Shape: 3 asks for 6 marks (ask review 1 removed the asks an outsider could answer; R7 allows fewer than the table). Every ask
needs the chapter. After each ask Sir writes the whole point in the teachers' words with its 2 marks, so the end board shows the
complete model answer.
  s02 mcq     three true facts of the friendship: which one is from after December 1991 (the trap of the question)
  s05 tiles   reason 1: the book's term for the world order both want (Unipolar / Multipolar / Non-aligned; four tiles break
              their words at 360 px, so Bipolar is only in the pictures shown after the answer)
  s09 sort    reason 3: India benefits or Russia benefits (the direction students get wrong)"""
import json, os, re, sys

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import fig_v2

S = lambda hi, dev, en: {"hi": hi, "dev": dev, "en": en}
B = json.load(open(os.path.join(D, 'question.json'), encoding='utf8'))
QT = "[[cmd|Examine]] [[n|any three]] reasons for the [[rel|friendly and cooperative relations]] between India and Russia [[when|after the disintegration]] of the Soviet Union."
assert re.sub(r'\[\[\w+\|([^\]]*)\]\]', r'\1', QT) == B['question']['text']
M = B['model_answer']                                   # the teachers' answer: the copy is their words
OPEN = re.sub(r'^\*\*Ans\.\*\*\s*', '', M[0]['line'])
O1, O2 = "India has maintained good relations with all the post-communist countries,", "but its strongest relations are with Russia. The main reasons are:"
assert O1 + ' ' + O2 == OPEN
P1, P2, P3 = M[1], M[2], M[3]
CLOSE = M[4]['line']
assert [p['head'] for p in (P1, P2, P3)] == ["Shared vision of a multipolar world", "Strategic and political cooperation", "Cooperation in defence, energy and science"]

FIGS = {F.name: F.svg() for F in fig_v2.figures()}
for F in fig_v2.figures():
    open(os.path.join(D, f'fig_{F.name}.svg'), 'w', encoding='utf8').write(F.svg())

L = {
 "id": "c12-pol-bipolarity-03", "rules": 2, "class": 12, "subject": "Political Science", "chapter": "The End of Bipolarity",
 "topic": "India and Russia after 1991", "title": "India and Russia: three reasons", "marks": 6, "pattern": "conceptual-reasoning", "format": "points",
 "source": {"label": "Competency-based question · teachers' bank"},
 "style": {"hook": "trap", "opening": "wrong-answer-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "exam-tip"},
 "question": {"text": QT},
 "hook": {"title": "Class 12 · The End of Bipolarity · 6 marks",
          "text": "A true fact can still score zero here. One phrase in the question decides which facts count."},
 "intro": [S("Is long answer me ek phrase decide karta hai, kaunse facts count honge.",
             "इस लॉन्ग आंसर में एक फ़्रेज़ डिसाइड करता है, कौन से फ़ैक्ट्स काउंट होंगे।",
             "In this long answer one phrase decides which facts will count.")],
 "figures": FIGS,
 "sections": [
  {"id": "read", "title": "Which facts count?", "scenes": [
   {"id": "s01", "title": "Any three reasons",
    "say": [
     S("India aur Russia ke friendly relations ke any three reasons examine karne hain.",
       "इंडिया और रशिया के फ़्रेंडली रिलेशन्स के एनी थ्री रीज़न्स एग्ज़ामिन करने हैं।",
       "We have to examine any three reasons for the friendly relations between India and Russia.")],
    "board": [
     {"type": "question", "at": 0},
     {"type": "mark", "target": "cmd", "style": "underline", "at": 0.75},
     {"type": "mark", "target": "n", "style": "underline", "at": 0.55}]},
   {"id": "s02", "title": "Three true facts",
    "say": [
     S("Ye teeno facts sach hain, aur teeno isi friendship ke hain.",
       "ये तीनों फ़ैक्ट्स सच हैं, और तीनों इसी फ़्रेंडशिप के हैं।",
       "All three of these facts are true, and all three belong to this friendship."),
     S("Par is answer me marks sirf ek ko milenge: kaunsa?",
       "पर इस आंसर में मार्क्स सिर्फ़ एक को मिलेंगे, कौन सा?",
       "But only one of them earns marks in this answer: which one?")],
    "board": [
     {"type": "fig", "fig": "time", "at": 0.1},
     {"type": "show", "ids": ["f1"], "at": 0.2},
     {"type": "show", "ids": ["f2"], "at": 0.4},
     {"type": "show", "ids": ["f3"], "at": 0.6},
     {"type": "mark", "target": "when", "style": "highlight", "at": "ans"},
     {"type": "show", "ids": ["axis", "cut"], "at": "ok:1.05"},
     {"type": "show", "ids": ["before", "after"], "at": "ok:1.25"},
     {"type": "show", "ids": ["d3", "yes"], "at": "ok:1.4"},
     {"type": "show", "ids": ["d12", "no"], "at": "ok:1.75"}],
    "ask": {"kind": "mcq", "device": "predict-then-see", "focus": "when", "prompt": "Which fact earns marks in this answer?", "xp": 10,
     "options": [
      {"v": "bhilai", "t": "Aid for the Bhilai steel plant", "say": [
        S("Bhilai ki aid Soviet Union ne di thi.", "भिलाई की एड सोवियत यूनियन ने दी थी।", "The aid for Bhilai came from the Soviet Union."),
        S("Question 'after the disintegration' kehta hai, phir socho.", "क्वेश्चन, आफ़्टर द डिसइंटिग्रेशन कहता है, फिर सोचो।", "The question says ‘after the disintegration’; think again.")]},
      {"v": "deal", "t": "More than 80 agreements", "ok": True, "say": [
        S("Sahi pakda!", "सही पकड़ा!", "Well caught!"),
        S("Agreements Russia ke saath hain; baaki do facts Soviet Union ke time ke.",
          "एग्रीमेंट्स रशिया के साथ हैं, बाक़ी दो फ़ैक्ट्स सोवियत यूनियन के टाइम के।",
          "The agreements are with Russia; the other two facts are from the time of the Soviet Union.")]},
      {"v": "rupee", "t": "Trade in Indian currency", "say": [
        S("Ye trade Soviet Union ke saath hota tha.", "ये ट्रेड सोवियत यूनियन के साथ होता था।", "This trade was with the Soviet Union."),
        S("Hume disintegration ke baad ka fact chahiye, phir socho.", "हमें डिसइंटिग्रेशन के बाद का फ़ैक्ट चाहिए, फिर सोचो।", "We need a fact from after the disintegration; think again.")]}],
     "hint": [S("Question kehta hai: after the disintegration of the Soviet Union.",
                "क्वेश्चन कहता है, आफ़्टर द डिसइंटिग्रेशन ऑफ़ द सोवियत यूनियन।",
                "The question says: after the disintegration of the Soviet Union.")]}},
   {"id": "s03", "title": "Only after December 1991",
    "say": [
     S("Question ke last words dekho: after the disintegration.",
       "क्वेश्चन के लास्ट वर्ड्स देखो, आफ़्टर द डिसइंटीग्रेशन।",
       "Look at the last words of the question: after the disintegration."),
     S("Yaani December 1991 ke baad ke facts, aur naam Russia, USSR nahi.",
       "यानी दिसंबर उन्नीस सौ इक्यानवे के बाद के फ़ैक्ट्स, और नाम रशिया, यू एस एस आर नहीं।",
       "That means facts from after December 1991, and the name is Russia, not the USSR.")],
    "board": [
     {"type": "pulse", "ids": ["cut"], "at": 0.6},
     {"type": "write", "size": "sm", "color": "blue", "text": "After December 1991: Russia, not the USSR", "at": 1.4}]}]},
  {"id": "open", "title": "The opening line", "scenes": [
   {"id": "s04", "title": "The shape of the copy",
    "say": [
     S("Copy me opening line, teen points do-do marks ke, phir closing line.",
       "कॉपी में ओपनिंग लाइन, तीन पॉइंट्स दो-दो मार्क्स के, फिर क्लोज़िंग लाइन।",
       "The copy has an opening line, three points of 2 marks each, then a closing line."),
     S("Any three yaani sirf teen points; chauthe ke marks nahi.",
       "एनी थ्री यानी सिर्फ़ तीन पॉइंट्स, चौथे के मार्क्स नहीं।",
       "'Any three' means only three points; a fourth earns no marks."),
     S("Opening line likho: India ke strongest relations Russia ke saath hain.",
       "ओपनिंग लाइन लिखो, इंडिया के स्ट्रॉन्गेस्ट रिलेशन्स रशिया के साथ हैं।",
       "Write the opening line: India's strongest relations are with Russia.")],
    "board": [
     {"type": "write", "size": "sm", "color": "blue", "text": "Opening line · 3 points × 2 marks · closing", "at": 0.3},
     {"type": "write", "size": "sm", "color": "red", "text": "any three: a fourth reason earns no marks", "at": 1.4},
     {"type": "write", "wrap": True, "text": O1, "answer": True, "at": 2.2},
     {"type": "write", "wrap": True, "indent": 1, "text": O2, "answer": True, "at": 2.65}]}]},
  {"id": "r1", "title": "Reason 1: the world both want", "scenes": [
   {"id": "s05", "title": "Which world order?",
    "say": [
     S("Pehla reason dono countries ka shared vision hai.",
       "पहला रीज़न दोनों कंट्रीज़ का शेयर्ड विज़न है।",
       "The first reason is a vision the two countries share."),
     S("India aur Russia kis world order ka vision share karte hain?",
       "इंडिया और रशिया किस वर्ल्ड ऑर्डर का विज़न शेयर करते हैं?",
       "India and Russia share a vision of which world order?")],
    "board": [
     {"type": "write", "size": "sm", "color": "blue", "text": "Reason 1: a vision both countries share", "at": 0.5},
     {"type": "fig", "fig": "worlds", "at": "ok:1.0"},
     {"type": "show", "ids": ["frame", "w1"], "at": "ok:1.05"},
     {"type": "show", "ids": ["w2"], "at": "ok:1.2"},
     {"type": "show", "ids": ["w3"], "at": "ok:1.35"},
     {"type": "show", "ids": ["g3"], "at": "ok:1.6"}],
    "ask": {"kind": "tiles", "device": "choose-formula", "prompt": "India and Russia share a vision of which world order?", "xp": 10,
     "options": [
      {"v": "uni", "t": "Unipolar", "say": [
        S("Unipolar world me ek hi superpower hota hai, jaise US.", "यूनिपोलर वर्ल्ड में एक ही सुपरपावर होता है, जैसे यू एस।", "A unipolar world has a single superpower, like the US."),
        S("Kya dono yahi chahte hain, phir socho.", "क्या दोनों यही चाहते हैं, फिर सोचो।", "Is this what the two want; think again.")]},
      {"v": "multi", "t": "Multipolar", "ok": True, "say": [
        S("Bilkul sahi.", "बिल्कुल सही।", "Exactly right."),
        S("Multipolar world me several powers co-exist karti hain; figure me teeno dekho.",
          "मल्टीपोलर वर्ल्ड में सेवरल पावर्स को-एग्ज़िस्ट करती हैं, फ़िगर में तीनों देखो।",
          "In a multipolar world several powers co-exist; see all three on the figure.")]},
      {"v": "nam", "t": "Non-aligned", "say": [
        S("Non-alignment India ki Cold War policy thi.", "नॉन-अलाइनमेंट इंडिया की कोल्ड वॉर पॉलिसी थी।", "Non-alignment was India's policy in the Cold War."),
        S("Question disintegration ke baad ka vision poochta hai, phir socho.", "क्वेश्चन डिसइंटिग्रेशन के बाद का विज़न पूछता है, फिर सोचो।", "The question asks for the vision after the disintegration; think again.")]}],
     "hint": [S("World order yaani power kitni countries ke paas hai, kisi ek country ki policy nahi.",
                "वर्ल्ड ऑर्डर यानी पावर कितनी कंट्रीज़ के पास है, किसी एक कंट्री की पॉलिसी नहीं।",
                "A world order is about how many countries hold power; it is not one country's policy.")]}},
   {"id": "s06", "title": "Point 1 on the copy",
    "say": [
     S("Is vision ka ek part collective security hai: ek country par attack, sab ke liye threat.",
       "इस विज़न का एक पार्ट कलेक्टिव सिक्योरिटी है, एक कंट्री पर अटैक, सब के लिए थ्रेट।",
       "One part of this vision is collective security: an attack on one country is a threat to all."),
     S("Point one likho: heading, phir poora vision, UN strengthened and democratised tak.",
       "पॉइंट वन लिखो, हेडिंग, फिर पूरा विज़न, यू एन स्ट्रेंथन्ड एंड डेमोक्रेटाइज़्ड तक।",
       "Write point one: the heading, then the whole vision, up to the UN strengthened and democratised.")],
    "board": [
     {"type": "write", "wrap": True, "size": "sm", "color": "blue", "text": "collective security: an attack on any country is a threat to all countries", "at": 0.5},
     {"type": "point", "n": "1.", "head": P1['head'] + ":", "text": P1['text'], "mark": "2", "at": 1.2}]}]},
  {"id": "r2", "title": "Reason 2: the agreements", "scenes": [
   {"id": "s08", "title": "Point 2 on the copy",
    "say": [
     S("Doosra reason: Strategic and political cooperation.",
       "दूसरा रीज़न, स्ट्रैटेजिक एंड पॉलिटिकल कोऑपरेशन।",
       "The second reason: Strategic and political cooperation."),
     S("Fact: more than 80 bilateral agreements, 2001 ke Strategic Agreement ke part.",
       "फ़ैक्ट, मोर दैन एटी बाइलैटरल एग्रीमेंट्स, दो हज़ार एक के स्ट्रैटेजिक एग्रीमेंट के पार्ट।",
       "The fact: more than 80 bilateral agreements, part of the Strategic Agreement of 2001."),
     S("India ke benefits: Kashmir, energy supplies, terrorism information, Central Asia ka access, China ke saath balance.",
       "इंडिया के बेनिफ़िट्स, कश्मीर, एनर्जी सप्लाइज़, टेररिज़्म इन्फ़ॉर्मेशन, सेंट्रल एशिया का एक्सेस, चाइना के साथ बैलेंस।",
       "India's benefits: Kashmir, energy supplies, information on terrorism, access to Central Asia, a balance with China.")],
    "board": [
     {"type": "fig", "fig": "gains", "at": 0.1},
     {"type": "show", "ids": ["ind", "rus"], "at": 0.35},
     {"type": "show", "ids": ["deal"], "at": 1.2},
     {"type": "point", "n": "2.", "head": P2['head'] + ":", "text": P2['text'], "mark": "2", "at": 1.5},
     {"type": "status", "text": "Examine: who benefits, on which issues", "tone": "blue", "at": 2.05},
     {"type": "show", "ids": ["glab"], "at": 2.1},
     {"type": "show", "ids": ["c1"], "at": 2.2},
     {"type": "show", "ids": ["c2"], "at": 2.32},
     {"type": "show", "ids": ["c3"], "at": 2.5},
     {"type": "show", "ids": ["c4"], "at": 2.7},
     {"type": "show", "ids": ["c5"], "at": 2.88}]}]},
  {"id": "r3", "title": "Reason 3: who gains what?", "scenes": [
   {"id": "s09", "title": "India benefits, or Russia?",
    "say": [
     S("Teesra reason: Cooperation in defence, energy and science.",
       "तीसरा रीज़न, कोऑपरेशन इन डिफ़ेंस, एनर्जी एंड साइंस।",
       "The third reason: Cooperation in defence, energy and science."),
     S("Yahan direction par marks kat-te hain: kaunsa fact kis country ka benefit hai?",
       "यहाँ डायरेक्शन पर मार्क्स कटते हैं, कौन सा फ़ैक्ट किस कंट्री का बेनिफ़िट है?",
       "Marks are lost here on the direction: which fact is which country's benefit?")],
    "board": [
     {"type": "fig", "fig": "twoway", "at": 0.1},
     {"type": "show", "ids": ["ind", "rus"], "at": 0.35},
     {"type": "show", "ids": ["to_in", "q"], "at": 1.3},
     {"type": "show", "ids": ["to_ru"], "at": 1.6},
     {"type": "swap", "hide": ["q"], "show": ["l_ru"], "at": "ok:1.15"},
     {"type": "show", "ids": ["l_in"], "at": "ok:1.6"}],
    "ask": {"kind": "sort", "device": "given-or-asked", "prompt": "Who benefits from each fact: India or Russia?", "xp": 15,
     "bins": ["India benefits", "Russia benefits"],
     "cards": [
      {"t": "Oil and nuclear energy", "bin": 0, "say": [
        S("Oil import kaun karta hai, India ya Russia?", "ऑयल इम्पोर्ट कौन करता है, इंडिया या रशिया?", "Who imports oil, India or Russia?"),
        S("Need jiski, benefit usi ka; phir socho.", "नीड जिसकी, बेनिफ़िट उसी का, फिर सोचो।", "The one with the need gets the benefit; think again.")]},
      {"t": "A market for arms", "bin": 1, "say": [
        S("Arms kaun bechta hai?", "आर्म्स कौन बेचता है?", "Who sells the arms?"),
        S("Market usi country ko mila, phir socho.", "मार्केट उसी कंट्री को मिला, फिर सोचो।", "That country got the market; think again.")]},
      {"t": "Cryogenic rocket", "bin": 0, "say": [
        S("Space industry kis country ki thi jise rocket chahiye tha, phir socho.", "स्पेस इंडस्ट्री किस कंट्री की थी जिसे रॉकेट चाहिए था, फिर सोचो।", "Whose space industry needed the rocket; think again.")]}],
     "ok_say": [
      S("Exactly.", "एग्ज़ैक्टली।", "Exactly."),
      S("Arms ka market Russia ka benefit; baaki do India ke.",
        "आर्म्स का मार्केट रशिया का बेनिफ़िट, बाक़ी दो इंडिया के।",
        "The market for arms is Russia's benefit; the other two are India's.")],
     "hint": [S("Har card par poochho: need kis country ki thi?",
                "हर कार्ड पर पूछो, नीड किस कंट्री की थी?",
                "Ask of each card: which country had the need?")]}},
   {"id": "s10", "title": "Point 3 and the closing line",
    "say": [
     S("Point three me pehle Russia ka benefit: India, one of the largest arms markets.",
       "पॉइंट थ्री में पहले रशिया का बेनिफ़िट, इंडिया, वन ऑफ़ द लार्जेस्ट आर्म्स मार्केट्स।",
       "Point three starts with Russia's benefit: India is one of the largest markets for its arms."),
     S("Phir India ke teen: oil needs, nuclear energy plans, aur cryogenic rocket.",
       "फिर इंडिया के तीन, ऑयल नीड्स, न्यूक्लियर एनर्जी प्लान्स, और क्रायोजेनिक रॉकेट।",
       "Then India's three: oil needs, nuclear energy plans, and the cryogenic rocket."),
     S("Last me closing line: mutual benefit, trust aur history of friendship.",
       "लास्ट में क्लोज़िंग लाइन, म्यूचुअल बेनिफ़िट, ट्रस्ट और हिस्ट्री ऑफ़ फ़्रेंडशिप।",
       "Last, the closing line: mutual benefit, trust and a history of friendship.")],
    "board": [
     {"type": "point", "n": "3.", "head": P3['head'] + ":", "text": P3['text'], "mark": "2", "at": 0.3},
     {"type": "show", "ids": ["both"], "at": 1.5},
     {"type": "write", "wrap": True, "text": CLOSE, "answer": True, "at": 2.35}]}]}],
 "remember": ["Only facts after December 1991", "Write Russia, not the USSR"],
 "words": [
  ["disintegration", "Breaking up into parts. The Soviet Union broke up into 15 countries in December 1991.", "The question asks only about the years after it."],
  ["post-communist countries", "Countries that were communist earlier and gave it up after the collapse of the Soviet bloc.", "The opening line: India has good relations with all of them."],
  ["collective security", "An attack on any country is regarded as a threat to all countries and needs a collective response.", "Part of the shared vision in point 1."],
  ["negotiation", "Settling a conflict by talks, not by force.", "Point 1: conflicts are settled through negotiation."],
  ["independent foreign policy", "A country decides for itself how to deal with other countries, without orders from a big power.", "Point 1: every country has one."],
  ["democratised", "Made more democratic: more countries get a say in the decisions.", "Point 1: bodies like the UN are strengthened and democratised."],
  ["bilateral agreement", "An agreement between two countries.", "Point 2: more than 80 of them between India and Russia."],
  ["strategic", "About a country's long-term security and interests.", "Point 2: the Indo-Russian Strategic Agreement of 2001."],
  ["hardware (military)", "Weapons and equipment: aircraft, tanks, ships, missiles.", "Point 3: the Indian military gets most of it from Russia."],
  ["Central Asia", "The region of Kazakhstan, Kyrgyzstan, Tajikistan, Turkmenistan and Uzbekistan, once republics of the USSR.", "Point 2: India gets access to it."],
  ["cryogenic rocket", "A rocket engine that burns fuels kept as very cold liquids; it lifts heavy satellites.", "Point 3: Russia gave it when India needed it."],
  ["mutual benefit", "Both sides gain.", "The closing line."]],
 "end": {"title": "Three reasons, all after 1991", "answer": True, "card": "Any three: three points, 2 marks each", "remember_at": [0.45, 1.3],
  "say": [
   S("Yaad rakho: sirf December 1991 ke baad ke facts.",
     "याद रखो, सिर्फ़ दिसंबर उन्नीस सौ इक्यानवे के बाद के फ़ैक्ट्स।",
     "Remember: only facts from after December 1991."),
   S("Aur naam Russia likho, USSR nahi.",
     "और नाम रशिया लिखो, यू एस एस आर नहीं।",
     "And write the name Russia, not the USSR.")]}
}
json.dump(L, open(os.path.join(D, 'lesson.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('written', L['id'])
