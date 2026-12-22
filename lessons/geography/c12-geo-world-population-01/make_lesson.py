"""Writes lesson.json for c12-geo-world-population-01 (the figure comes from fig_curve.py → fig_curve.svg).
Rules version 2 (teachers' review, 21 December 2026): 1 mark = at most 75 s of voice and 2 asks.
usage: python3 lessons/geography/c12-geo-world-population-01/make_lesson.py"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
def S(hi, dev, en): return {"hi": hi, "dev": dev, "en": en}
CURVE = open(os.path.join(HERE, 'fig_curve.svg')).read().strip()

def question_copy(svg):
    """The question screen shows its figure with every part visible (the player hides parts only on the board),
    so it gets a copy with only the parts that are on from the start: no stage bands, no ring, no gap mark, no tap areas."""
    out = re.sub(r'<g data-p="bands">.*?</g>', '', svg)
    out = re.sub(r'<circle data-p="ringS"[^>]*/>', '', out)
    out = re.sub(r'<path data-p="gapR"[^>]*/>', '', out)
    out = re.sub(r'<g data-p="gapQ".*?</g>', '', out)
    out = re.sub(r'<rect [^>]*fill="transparent"/>', '', out)
    out = re.sub(r' data-pick="[A-Z]"', '', out)
    assert 'Stage' not in out and 'ringS' not in out and 'gapR' not in out and 'gapQ' not in out and 'data-pick' not in out
    return out

L = {
 "id": "c12-geo-world-population-01", "class": 12, "subject": "Geography",
 "chapter": "The World Population: Distribution, Density and Growth",
 "pattern": "identify-from-case", "format": "mcq", "topic": "Demographic transition: reading the curve",
 "title": "Country Z on the curve", "marks": 1,
 "source": {"label": "Competency-based question · teachers' bank"},
 "rules": 2,
 "style": {"hook": "predict", "opening": "predict-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "recap-trap"},
 "question": {
  "text": "Study the given diagram. P, Q, R and S show the [[four|positions of four countries]] on the demographic transition curve.\nCountry Z is [[urb|highly urbanised and literate]]. Its people [[fam|deliberately control the family size]] and its population is [[stb|almost stable]]. [[ask|Which position on the diagram best represents Country Z?]]",
  "options": ["(A) P", "(B) Q", "(C) R", "(D) S"],
  "figure": "curve_q"},
 "hook": {"title": "Class 12 · World Population · 1 mark",
          "text": "Four positions on one curve, and three clues about Country Z. Place it yourself, then see the proof."},
 "intro": [
  S("Ek curve, chaar positions, aur ek mark.",
    "एक कर्व, चार पोज़िशन्स, और एक मार्क।",
    "One curve, four positions, and one mark."),
 ],
 "figures": {"curve": CURVE, "curve_q": question_copy(CURVE)},
 "sections": [
  {"id": "find", "title": "Place Country Z", "scenes": [
   {"id": "s01", "title": "Two lines, three clues",
    "say": [
     S("Blue line birth rate hai, red dashed line death rate.",
       "ब्लू लाइन बर्थ रेट है, रेड डैश्ड लाइन डेथ रेट।",
       "The blue line is the birth rate, the red dashed line the death rate."),
     S("Country Z ke log family size control karte hain, aur population almost stable hai.",
       "कंट्री ज़ेड के लोग फ़ैमिली साइज़ कंट्रोल करते हैं, और पॉपुलेशन ऑलमोस्ट स्टेबल है।",
       "The people of Country Z control the family size, and its population is almost stable."),
    ],
    "board": [
     {"at": 0, "type": "fig", "fig": "curve", "size": "l"},
     {"at": 0.15, "type": "pulse", "ids": ["birth"]},
     {"at": 0.6, "type": "pulse", "ids": ["death"]},
     {"at": 1.1, "type": "status", "text": "Z: family size controlled · almost stable", "tone": "blue"},
    ]},
   {"id": "s02", "title": "Your answer first",
    "say": [
     S("To curve par Country Z kis position par hai?",
       "तो कर्व पर कंट्री ज़ेड किस पोज़िशन पर है?",
       "So at which position on the curve is Country Z?"),
    ],
    "board": [
     {"at": 0.4, "type": "pulse", "ids": ["colP", "colQ", "colR", "colS"]},
     {"at": "ok:1.0", "type": "show", "ids": ["ringS"]},
    ],
    "ask": {"kind": "mcq", "paper": True, "device": "next-step", "prompt": "Which position best represents Country Z? Tap one option.", "xp": 10,
     "options": [
      {"v": "P", "t": "(A) P", "say": [
        S("P par dono rates high hain.",
          "पी पर दोनों रेट्स हाई हैं।",
          "At P both rates are high."),
        S("Family size control se kaunsa rate girta hai, phir socho.",
          "फ़ैमिली साइज़ कंट्रोल से कौनसा रेट गिरता है, फिर सोचो।",
          "Think again: which rate falls when family size is controlled?")]},
      {"v": "Q", "t": "(B) Q", "say": [
        S("Q par births deaths se bahut zyada hain.",
          "क्यू पर बर्थ्स, डेथ्स से बहुत ज़्यादा हैं।",
          "At Q births are far more than deaths."),
        S("Figure ke neeche 'almost stable' padho, phir socho.",
          "फ़िगर के नीचे, ऑलमोस्ट स्टेबल पढ़ो, फिर सोचो।",
          "Read 'almost stable' under the figure, and think again.")]},
      {"v": "R", "t": "(C) R", "say": [
        S("R par birth rate abhi death rate se upar hai.",
          "आर पर बर्थ रेट अभी डेथ रेट से ऊपर है।",
          "At R the birth rate is still above the death rate."),
        S("Stable me gap kaisa hoga, phir socho.",
          "स्टेबल में गैप कैसा होगा, फिर सोचो।",
          "Think again: what is the gap when the population is stable?")]},
      {"v": "S", "t": "(D) S", "ok": True, "say": [
        S("Bilkul!", "बिल्कुल!", "Exactly!"),
        S("Option D, position S: dono rates low aur almost equal.",
          "ऑप्शन डी, पोज़िशन एस, दोनों रेट्स लो और ऑलमोस्ट इक्वल।",
          "Option D, position S: both rates are low and almost equal.")]},
     ],
     "hint": [S("Har clue ko ek line se jodo: birth rate ya death rate.",
                "हर क्लू को एक लाइन से जोड़ो, बर्थ रेट या डेथ रेट।",
                "Link each clue to a line: the birth rate or the death rate.")]}},
   {"id": "s03", "title": "The proof",
    "say": [
     S("Family size control, yaani birth rate low.",
       "फ़ैमिली साइज़ कंट्रोल, यानी बर्थ रेट लो।",
       "Family size is controlled, so the birth rate is low."),
     S("Almost stable, yaani births aur deaths almost equal.",
       "ऑलमोस्ट स्टेबल, यानी बर्थ्स और डेथ्स ऑलमोस्ट इक्वल।",
       "Almost stable means births and deaths are almost equal."),
     S("Dono saath sirf S par hain.",
       "दोनों साथ सिर्फ़ एस पर हैं।",
       "Both are true together only at S."),
    ],
    "board": [
     {"at": 0.3, "type": "row", "label": "family size controlled", "text": "low birth rate"},
     {"at": 1.3, "type": "row", "label": "almost stable", "text": "births ≈ deaths", "tone": "alt"},
     {"at": 2.4, "type": "status", "text": "Low and almost equal: only at S", "tone": "green"},
    ]},
  ]},
  {"id": "copy", "title": "The exam copy", "scenes": [
   {"id": "s04", "title": "Write it the exam way",
    "say": [
     S("Copy me reason NCERT ke words me likho: Country Z last stage me hai.",
       "कॉपी में रीज़न एन सी ई आर टी के वर्ड्स में लिखो, कंट्री ज़ेड लास्ट स्टेज में है।",
       "In the copy, write the reason in NCERT's words: Country Z is in the last stage."),
     S("Yahan fertility aur mortality dono considerably decline kar chuke hain.",
       "यहाँ फ़र्टिलिटी और मॉर्टेलिटी दोनों कंसिडरेबली डिक्लाइन कर चुके हैं।",
       "Here both fertility and mortality have declined considerably."),
     S("Population stable hai, ya slowly badhti hai.",
       "पॉपुलेशन स्टेबल है, या स्लोली बढ़ती है।",
       "The population is stable, or grows slowly."),
     S("R par mat rukna: wahan birth rate abhi death rate se upar hai.",
       "आर पर मत रुकना, वहाँ बर्थ रेट अभी डेथ रेट से ऊपर है।",
       "Do not stop at R: there the birth rate is still above the death rate."),
     S("Answer line: option D, position S, ek mark.",
       "आंसर लाइन, ऑप्शन डी, पोज़िशन एस, एक मार्क।",
       "The answer line: option D, position S, one mark."),
    ],
    "board": [
     {"at": 0, "type": "fig", "fig": "curve"},
     {"at": 0, "type": "show", "ids": ["ringS"]},
     {"at": 0.75, "type": "show", "ids": ["bands"]},
     {"at": 0.8, "type": "write", "wrap": True, "text": "Country Z is in the **last stage**, where both fertility and mortality have declined considerably"},
     {"at": 2.3, "type": "write", "wrap": True, "indent": 1, "text": "and the population is either stable or grows slowly."},
     {"at": 3.3, "type": "show", "ids": ["gapR"]},
     {"at": 3.5, "type": "write", "wrap": True, "color": "red", "text": "At R, the birth rate is still above the death rate, so the population is still growing."},
     {"at": 4.1, "type": "write", "wrap": True, "color": "green", "text": "Ans. (D) S", "mark": "1"},
    ]},
  ]},
 ],
 "remember": ["A falling birth rate is not enough (R)", "Last stage: both lines low, almost meeting (S)"],
 "words": [
  ["Demographic transition", "The change of a region's population from high births and high deaths to low births and low deaths, as society becomes urban, industrial and literate.", "The curve in the question draws this change over time."],
  ["Fertility", "Here, the birth rate: how many children are born.", "The teachers' reason says it has declined: read it on the birth rate line."],
  ["Mortality", "Here, the death rate: how many people die.", "Read it on the death rate line."],
  ["CBR / CDR", "Crude birth rate and crude death rate: live births, or deaths, in a year per thousand of population.", "The label of the vertical axis."],
  ["Urbanised", "Most of the people live in towns and cities.", "A feature of Country Z that a graph of rates cannot show."],
  ["Deliberately", "On purpose, by choice.", "People choose small families, so the birth rate is low."],
  ["Stable population", "A population that hardly changes: births and deaths are almost equal.", "The case says the population of Country Z is almost stable."],
 ],
 "end": {"title": "Low and almost equal: S", "card": "A falling birth rate is not enough.", "answer": True,
  "say": [
   S("Yaad rakho, girta hua birth rate kaafi nahi hai.",
     "याद रखो, गिरता हुआ बर्थ रेट काफ़ी नहीं है।",
     "Remember, a falling birth rate is not enough."),
   S("Last stage tab, jab dono lines low hon aur almost meet karein.",
     "लास्ट स्टेज तब, जब दोनों लाइन्स लो हों, और ऑलमोस्ट मीट करें।",
     "It is the last stage only when both lines are low and almost meet."),
  ],
  "remember_at": [0.5, 1.5]},
}
json.dump(L, open(os.path.join(HERE, 'lesson.json'), 'w'), ensure_ascii=False, indent=1)
print('wrote lesson.json')
