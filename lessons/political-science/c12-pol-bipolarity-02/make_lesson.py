#!/usr/bin/env python3
"""Writes lesson.json for c12-pol-bipolarity-02 (rules version 2, reshaped after the teachers' review of 21 December 2026).
Run from anywhere: python3 make_lesson.py. The map is fig_region.svg, unchanged."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
S = lambda hi, dev, en: {"hi": hi, "dev": dev, "en": en}
B = json.load(open(os.path.join(D, 'question.json'), encoding='utf8'))
QT = "[[ask|Can Shock Therapy be called the best way]] to make transition from authoritarian socialist system to liberal capitalist system [[when|after the disintegration of Soviet Union]]? [[cmd|Explain.]]"
import re
assert re.sub(r'\[\[\w+\|([^\]]*)\]\]', r'\1', QT) == B['question']['text']
M = B['model_answer']                                   # the teachers' answer: the copy is their words
VERDICT = re.sub(r'^\*\*Ans\.\*\*\s*', '', M[0]['line'])
V1, V2 = "No, Shock Therapy cannot be called the best way of transition,", "because it brought ruin to the economies and disaster upon the people of the region."
assert V1 + ' ' + V2 == VERDICT
P1, P2 = M[1], M[2]

L = {
 "id": "c12-pol-bipolarity-02", "rules": 2, "class": 12, "subject": "Political Science", "chapter": "The End of Bipolarity",
 "topic": "Shock Therapy", "title": "Shock Therapy: the best way?", "marks": 2, "pattern": "opinion-or-evaluation", "format": "points",
 "source": {"label": "Competency-based question · teachers' bank"},
 "style": {"hook": "surprise", "opening": "real-scene-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "what-if-challenge"},
 "question": {"text": QT},
 "hook": {"title": "Class 12 · The End of Bipolarity · 2 marks",
          "text": "You know what Shock Therapy was. This question does not ask that. It asks you to judge it: a verdict, with its reason."},
 "intro": [S("Yahan Shock Therapy ko judge karna hai: verdict, phir reasons.",
             "यहाँ शॉक थेरेपी को जज करना है, वर्डिक्ट, फिर रीज़न्स।",
             "Here you have to judge Shock Therapy: a verdict, then reasons.")],
 "figures": {"region": open(os.path.join(D, 'fig_region.svg'), encoding='utf8').read().strip()},
 "sections": [
  {"id": "where", "title": "After December 1991", "scenes": [
   {"id": "s01", "title": "What it was",
    "say": [S("1991 ke baad Russia, Central Asia aur east Europe ka transition model: Shock Therapy.",
              "उन्नीस सौ इक्यानवे के बाद, रशिया, सेंट्रल एशिया और ईस्ट यूरोप का ट्रांज़िशन मॉडल, शॉक थेरेपी।",
              "After 1991, the model of transition in Russia, Central Asia and east Europe: Shock Therapy.")],
    "board": [
     {"type": "fig", "fig": "region", "at": 0},
     {"type": "show", "ids": ["c_soviet_union", "lab_c_soviet_union"], "at": 0.05},
     {"type": "swap", "hide": ["c_soviet_union", "lab_c_soviet_union"], "show": ["c_russia", "c_central_asia", "c_baltic", "c_west", "c_caucasus"], "at": 0.3},
     {"type": "show", "ids": ["lab_c_russia"], "at": 0.4},
     {"type": "show", "ids": ["lab_c_central_asia"], "at": 0.5},
     {"type": "note", "title": "Shock Therapy (NCERT)", "lines": ["the model of transition in Russia,", "Central Asia and east Europe,", "influenced by the World Bank and the IMF"], "at": 0.75}]}]},
  {"id": "verdict", "title": "The opening line", "scenes": [
   {"id": "s02", "title": "Which opening line?",
    "say": [
     S("Question poochta hai: can it be called the best way?",
       "क्वेश्चन पूछता है, कैन इट बी कॉल्ड द बेस्ट वे?",
       "The question asks: can it be called the best way?"),
     S("To kaunsi opening line fit hoti hai?", "तो कौन सी ओपनिंग लाइन फ़िट होती है?", "So which opening line fits?")],
    "board": [
     {"type": "question", "at": 0},
     {"type": "mark", "target": "ask", "style": "highlight", "at": 0.45},
     {"type": "write", "wrap": True, "text": V1, "answer": True, "at": "ans"},
     {"type": "write", "wrap": True, "indent": 1, "text": V2, "answer": True, "at": "ans"}],
    "ask": {"kind": "mcq", "device": "next-step", "prompt": "Which opening line fits this question?", "xp": 10,
     "options": [
      {"v": "aim", "t": "Yes: it brought private ownership and free trade quickly", "say": [
        S("Ye Shock Therapy ka plan tha.", "ये शॉक थेरेपी का प्लान था।", "That was the plan of Shock Therapy."),
        S("Best way result se judge hota hai; result kya nikla, phir socho.", "बेस्ट वे रिज़ल्ट से जज होता है, रिज़ल्ट क्या निकला, फिर सोचो।", "The best way is judged by its result; recall the result; think again.")]},
      {"v": "ruin", "t": "No: it brought ruin to the economies and disaster upon the people", "ok": True, "say": [
        S("Sahi decision!", "सही डिसीज़न!", "The right call!"),
        S("Verdict No, aur reason Shock Therapy ka result: ruin aur disaster.",
          "वर्डिक्ट नो, और रीज़न शॉक थेरेपी का रिज़ल्ट, रूइन और डिज़ास्टर।",
          "The verdict is No, and the reason is a result of Shock Therapy: ruin and disaster.")]},
      {"v": "soviet", "t": "No: the Soviet system was bureaucratic and authoritarian", "say": [
        S("Ye sach hai, par disintegration se pehle ka hai.", "ये सच है, पर डिसइंटिग्रेशन से पहले का है।", "This is true, but it is from before the disintegration."),
        S("Question Shock Therapy ko judge karta hai, phir socho.", "क्वेश्चन शॉक थेरेपी को जज करता है, फिर सोचो।", "The question judges Shock Therapy; think again.")]},
      {"v": "gdp", "t": "Yes: by 1999 Russia’s real GDP was above its 1989 level", "say": [
        S("Russia ka real GDP gira tha, badha nahi; phir socho.", "रशिया का रियल जी डी पी गिरा था, बढ़ा नहीं, फिर सोचो।", "Russia's real GDP fell, it did not rise; think again.")]}],
     "hint": [S("Pehle verdict socho, phir uska reason: Shock Therapy ka result.",
                "पहले वर्डिक्ट सोचो, फिर उसका रीज़न, शॉक थेरेपी का रिज़ल्ट।",
                "First the verdict, then its reason: a result of Shock Therapy.")]}}]},
  {"id": "reasons", "title": "Two reasons, two marks", "scenes": [
   {"id": "s03", "title": "What Explain wants",
    "say": [
     S("Verdict line par mark nahi hai; marks do reasons par hain.",
       "वर्डिक्ट लाइन पर मार्क नहीं है, मार्क्स दो रीज़न्स पर हैं।",
       "The verdict line carries no mark; the marks are on the two reasons."),
     S("Explain ka matlab: Shock Therapy ke do results, jo No prove karein.",
       "एक्सप्लेन का मतलब, शॉक थेरेपी के दो रिज़ल्ट्स, जो नो प्रूव करें।",
       "Explain means two results of Shock Therapy that prove the No.")],
    "board": [
     {"type": "write", "size": "sm", "color": "blue", "text": "Explain = 2 results that prove the ‘No’", "at": 1.3}]},
   {"id": "s04", "title": "Be the examiner",
    "say": [
     S("Ek student, Meera, ne chaar reasons likhe hain.", "एक स्टूडेंट, मीरा, ने चार रीज़न्स लिखे हैं।", "A student, Meera, has written four reasons."),
     S("Examiner bano: kaunse reasons Shock Therapy ke results hain?", "एग्ज़ामिनर बनो, कौन से रीज़न्स शॉक थेरेपी के रिज़ल्ट्स हैं?", "Be the examiner: which reasons are results of Shock Therapy?")],
    "board": [
     {"type": "copy", "who": "Meera", "lines": ["1. Severe consumer shortages", "2. The ruble fell sharply", "3. Rise of nationalism", "4. Welfare system destroyed"], "at": 0.2}],
    "ask": {"kind": "examine", "device": "be-the-examiner", "prompt": "Result of Shock Therapy? ✓ if it is, ✗ if it is not", "xp": 10,
     "lines": [
      {"ok": False, "say": [
        S("Consumer shortages Soviet system ki problem thi, Shock Therapy se pehle; phir socho.",
          "कंज़्यूमर शॉर्टेजेज़ सोवियत सिस्टम की प्रॉब्लम थी, शॉक थेरेपी से पहले, फिर सोचो।",
          "Consumer shortages were a problem of the Soviet system, before Shock Therapy; think again.")]},
      {"ok": True, "say": [
        S("Ruble kab giri: Shock Therapy ke time, ya usse pehle?", "रूबल कब गिरी, शॉक थेरेपी के टाइम, या उससे पहले?", "When did the ruble fall: during Shock Therapy, or before it?"),
        S("Line two dobara dekho, phir socho.", "लाइन टू दोबारा देखो, फिर सोचो।", "Look at line 2 again; think again.")]},
      {"ok": False, "say": [
        S("Nationalism ne Soviet Union ko toda; wo disintegration ka cause hai, phir socho.",
          "नेशनलिज़्म ने सोवियत यूनियन को तोड़ा, वो डिसइंटिग्रेशन का कॉज़ है, फिर सोचो।",
          "Nationalism broke the Soviet Union; it is a cause of the disintegration; think again.")]},
      {"ok": True, "say": [
        S("Welfare system kab destroy hua: Shock Therapy me, ya pehle?", "वेलफ़ेयर सिस्टम कब डिस्ट्रॉय हुआ, शॉक थेरेपी में, या पहले?", "When was the welfare system destroyed: under Shock Therapy, or before?"),
        S("Line four dobara dekho, phir socho.", "लाइन फ़ोर दोबारा देखो, फिर सोचो।", "Look at line 4 again; think again.")]}],
     "ok_say": [
      S("Sahi.", "सही।", "Right."),
      S("Line two aur four results hain; one aur three disintegration ke causes.",
        "लाइन टू और फ़ोर रिज़ल्ट्स हैं, वन और थ्री डिसइंटिग्रेशन के कॉज़ेज़।",
        "Lines 2 and 4 are results; lines 1 and 3 are causes of the disintegration.")],
     "hint": [S("Socho: kaunsi lines Soviet Union tootne se pehle ki hain?",
                "सोचो, कौन सी लाइन्स सोवियत यूनियन टूटने से पहले की हैं?",
                "Think: which lines are from before the Soviet Union broke up?")]}},
   {"id": "s05", "title": "The two points",
    "say": [
     S("Point one, heading Economic collapse: valuable industries throwaway prices par biki.",
       "पॉइंट वन, हेडिंग इकनॉमिक कोलैप्स, वैल्युएबल इंडस्ट्रीज़ थ्रोअवे प्राइसेज़ पर बिकीं।",
       "Point one, the heading Economic collapse: valuable industries were sold at throwaway prices."),
     S("Book ise largest garage sale in history kehti hai, quote marks me likho.",
       "बुक इसे लार्जेस्ट गराज सेल इन हिस्ट्री कहती है, कोट मार्क्स में लिखो।",
       "The book calls it the largest garage sale in history; write it in quote marks."),
     S("Ruble sharply giri.", "रूबल शार्पली गिरी।", "The ruble fell sharply."),
     S("1999 ka real GDP 1989 se neeche raha.",
       "उन्नीस सौ निन्यानवे का रियल जी डी पी, उन्नीस सौ नवासी से नीचे रहा।",
       "The real GDP of 1999 stayed below that of 1989."),
     S("Point two, heading Social hardship: welfare system destroyed, subsidies withdrawn, log poverty me.",
       "पॉइंट टू, हेडिंग सोशल हार्डशिप, वेलफ़ेयर सिस्टम डिस्ट्रॉइड, सब्सिडीज़ विदड्रॉन, लोग पॉवर्टी में।",
       "Point two, the heading Social hardship: the welfare system destroyed, subsidies withdrawn, people in poverty."),
     S("Last sentence: a gradual change would have been better.",
       "लास्ट सेंटेंस, अ ग्रैजुअल चेंज वुड हैव बीन बेटर।",
       "The last sentence: a gradual change would have been better.")],
    "board": [
     {"type": "point", "n": "1.", "head": "Economic collapse:", "text": P1['text'], "mark": "1", "at": 0.25},
     {"type": "write", "size": "sm", "color": "red", "text": "‘…’ quote marks: the book’s own phrase", "at": 1.6},
     {"type": "point", "n": "2.", "head": "Social hardship:", "text": P2['text'], "mark": "1", "at": 4.05}]}]}],
 "remember": ["‘Can … be called’: the verdict first, with its reason", "Two reasons of two kinds: economy, people"],
 "words": [
  ["Shock Therapy", "The model of transition in Russia, Central Asia and east Europe, influenced by the World Bank and the IMF.", "The model this question asks you to judge."],
  ["transition", "The change from one system to another.", "Here, from the socialist system to the capitalist system."],
  ["authoritarian socialist system", "One party in control, and the state owning the industries and the land.", "The Soviet system before December 1991."],
  ["liberal capitalist system", "Private ownership, free markets and free trade.", "The system the post-communist countries moved to."]],
 "end": {"title": "A verdict, then two reasons", "answer": True, "card": "What if: ‘Explain any two consequences’?", "card_at": 1.6, "remember_at": [0.45, 1.3],
  "say": [
   S("Yaad rakho: can it be called ho, to pehle verdict, uske reason ke saath.",
     "याद रखो, कैन इट बी कॉल्ड हो, तो पहले वर्डिक्ट, उसके रीज़न के साथ।",
     "Remember: when it says 'can it be called', the verdict comes first, with its reason."),
   S("Phir do alag kind ke reasons: economy, aur people.",
     "फिर दो अलग काइंड के रीज़न्स, इकॉनमी, और पीपल।",
     "Then two reasons of two different kinds: the economy, and the people.")]}
}
json.dump(L, open(os.path.join(D, 'lesson.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('written', L['id'])
