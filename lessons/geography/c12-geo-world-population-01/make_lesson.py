"""Writes lesson.json for c12-geo-world-population-01 (the figure comes from fig_curve.py → fig_curve.svg).
usage: python3 lessons/geography/c12-geo-world-population-01/make_lesson.py"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
def S(hi, dev, en): return {"hi": hi, "dev": dev, "en": en}
CURVE = open(os.path.join(HERE, 'fig_curve.svg')).read().strip()
STORY = open(os.path.join(HERE, 'fig_story.svg')).read().strip()   # from fig_story.py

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
 "style": {"hook": "predict", "opening": "predict-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "next-topic-link"},
 "question": {
  "text": "Study the given diagram. P, Q, R and S show the [[four|positions of four countries]] on the demographic transition curve.\nCountry Z is [[urb|highly urbanised and literate]]. Its people [[fam|deliberately control the family size]] and its population is [[stb|almost stable]]. [[ask|Which position on the diagram best represents Country Z?]]",
  "options": ["(A) P", "(B) Q", "(C) R", "(D) S"],
  "figure": "curve_q"},
 "hook": {"title": "Class 12 · World Population · 1 mark",
          "text": "A country of small families. Guess its birth rate first, then find it on the curve."},
 "intro": [
  S("Small families wala ek desh, curve par kahan baithega?",
    "स्मॉल फ़ैमिलीज़ वाला एक देश, कर्व पर कहाँ बैठेगा?",
    "A country of small families: where will it sit on the curve?"),
 ],
 "figures": {"story": STORY, "curve": CURVE, "curve_q": question_copy(CURVE)},
 "sections": [
  {"id": "meet", "title": "Meet Country Z", "scenes": [
   {"id": "s01", "title": "Meet Country Z",
    "say": [
     S("Country Z: log shehar me, padhe-likhe, aur family small.",
       "कंट्री ज़ेड, लोग शहर में, पढ़े लिखे, और फ़ैमिली स्मॉल।",
       "Country Z: people live in cities, they are literate, and families are small."),
     S("Population almost stable hai.",
       "पॉपुलेशन ऑलमोस्ट स्टेबल है।",
       "The population is almost stable."),
    ],
    "board": [
     {"at": 0, "type": "question"},
     {"at": 0, "type": "fig", "fig": "story"},
     {"at": 0.2, "type": "show", "ids": ["city"]},
     {"at": 0.25, "type": "mark", "target": "urb", "style": "highlight"},
     {"at": 0.45, "type": "show", "ids": ["school"]},
     {"at": 0.75, "type": "show", "ids": ["family"]},
     {"at": 0.8, "type": "mark", "target": "fam", "style": "highlight"},
     {"at": 1.3, "type": "show", "ids": ["steady"]},
     {"at": 1.4, "type": "mark", "target": "stb", "style": "highlight"},
    ]},
   {"id": "s02", "title": "Guess first",
    "say": [
     S("Pehle guess karo, yahan birth rate kitna hoga?",
       "पहले गेस करो, यहाँ बर्थ रेट कितना होगा?",
       "Guess first: what will the birth rate be here?"),
    ],
    "board": [
     {"at": 0.5, "type": "pulse", "ids": ["family"]},
     {"at": "ok:1.5", "type": "status", "text": "Guess locked: check it on the curve", "tone": "amber"},
    ],
    "ask": {"kind": "estimate", "device": "estimate-first", "prompt": "Guess first: Country Z's birth rate (births per 1000 people in a year)", "xp": 10,
     "min": 5, "max": 45, "step": 1, "start": 30, "answer": 15, "close": 5, "unit": "per 1000",
     "ok_say": [
      S("Badhiya guess!", "बढ़िया गेस!", "Good guess!"),
      S("Small families matlab kam births, ab curve par check karte hain.",
        "स्मॉल फ़ैमिलीज़ मतलब कम बर्थ्स, अब कर्व पर चेक करते हैं।",
        "Small families mean few births; now let us check it on the curve."),
     ],
     "far_say": [
      S("Guess thoda door reh gaya.", "गेस थोड़ा दूर रह गया।", "The guess was a little far off."),
      S("Small families me births kam hote hain, par zero nahi, ab curve par check karte hain.",
        "स्मॉल फ़ैमिलीज़ में बर्थ्स कम होते हैं, पर ज़ीरो नहीं, अब कर्व पर चेक करते हैं।",
        "Small families have few births, but not zero; now let us check it on the curve."),
     ]}},
  ]},
  {"id": "find", "title": "Find Country Z", "scenes": [
   {"id": "s03", "title": "Growth is the gap",
    "say": [
     S("Solid blue birth rate hai, dashed red death rate.",
       "सॉलिड ब्लू बर्थ रेट है, डैश्ड रेड डेथ रेट।",
       "Solid blue is the birth rate, dashed red the death rate."),
     S("Births deaths se zyada hon, tabhi population badhti hai, to growth dono lines ke beech ka gap hai.",
       "बर्थ्स, डेथ्स से ज़्यादा हों, तभी पॉपुलेशन बढ़ती है, तो ग्रोथ, दोनों लाइन्स के बीच का गैप है।",
       "Population grows only when births are more than deaths, so the growth is the gap between the two lines."),
     S("To almost stable curve par kaisa dikhega?",
       "तो ऑलमोस्ट स्टेबल, कर्व पर कैसा दिखेगा?",
       "So how will almost stable look on this curve?"),
    ],
    "board": [
     {"at": 0, "type": "fig", "fig": "curve"},
     {"at": 0.2, "type": "pulse", "ids": ["birth"]},
     {"at": 0.65, "type": "pulse", "ids": ["death"]},
     {"at": 1.6, "type": "show", "ids": ["gapQ"]},
     {"at": 1.75, "type": "status", "text": "Growth = gap between the two lines", "tone": "blue"},
     {"at": "ok:1.5", "type": "status", "text": "Almost stable: the two lines almost meet", "tone": "green"},
    ],
    "ask": {"kind": "mcq", "device": "next-step", "prompt": "How does \"almost stable\" look on this curve?", "xp": 10,
     "options": [
      {"v": "flat", "t": "The birth rate line runs flat", "say": [
        S("Ek line flat ho, tab bhi doosri gir sakti hai.",
          "एक लाइन फ़्लैट हो, तब भी दूसरी गिर सकती है।",
          "One line can be flat while the other falls."),
        S("Growth kis cheez se banti hai, phir socho.",
          "ग्रोथ किस चीज़ से बनती है, फिर सोचो।",
          "Think again about what makes the growth.")]},
      {"v": "low", "t": "Both lines are low", "say": [
        S("Low hona to doosre clue ki baat hai.",
          "लो होना तो दूसरे क्लू की बात है।",
          "Being low belongs to the other clue."),
        S("Stable growth ki baat hai, aur growth kahan dikhti hai, phir socho.",
          "स्टेबल, ग्रोथ की बात है, और ग्रोथ कहाँ दिखती है, फिर सोचो।",
          "Stable is about growth, so think again where growth shows.")]},
      {"v": "meet", "t": "The two lines almost meet", "ok": True, "say": [
        S("Kamaal!", "कमाल!", "Brilliant!"),
        S("Gap lagbhag zero, yaani lines almost meet.",
          "गैप लगभग ज़ीरो, यानी लाइन्स ऑलमोस्ट मीट।",
          "The gap is almost zero, so the lines almost meet.")]},
      {"v": "fell", "t": "The death rate has fallen", "say": [
        S("Sirf death rate gire to gap khulta hai, band nahi hota.",
          "सिर्फ़ डेथ रेट गिरे, तो गैप खुलता है, बंद नहीं होता।",
          "If only the death rate falls, the gap opens; it does not close."),
        S("Stable ke liye gap ko kya hona chahiye, phir socho.",
          "स्टेबल के लिए गैप को क्या होना चाहिए, फिर सोचो।",
          "Think again what the gap must be for stable.")]},
     ],
     "hint": [S("Births aur deaths equal hon, to population kitni badhegi?",
                "बर्थ्स और डेथ्स इक्वल हों, तो पॉपुलेशन कितनी बढ़ेगी?",
                "If births and deaths are equal, how much will the population grow?")]}},
   {"id": "s04", "title": "Both clues",
    "say": [
     S("Doosra clue: family size control, matlab birth rate low.",
       "दूसरा क्लू, फ़ैमिली साइज़ कंट्रोल, मतलब बर्थ रेट लो।",
       "The second clue: family size control means a low birth rate."),
     S("Shehar aur padhai graph par nahi dikhte.",
       "शहर और पढ़ाई ग्राफ़ पर नहीं दिखते।",
       "Cities and schooling do not show on a graph."),
     S("To dono clue ek saath kahan sach hain?",
       "तो दोनों क्लू एक साथ कहाँ सच हैं?",
       "So where are both clues true together?"),
    ],
    "board": [
     {"at": 0.4, "type": "status", "text": "Family size control = low birth rate", "tone": "blue"},
     {"at": 0.7, "type": "pulse", "ids": ["birth"]},
     {"at": 1.75, "type": "status", "text": "Look for: lines almost meet + low birth rate", "tone": "blue"},
     {"at": 2.4, "type": "pulse", "ids": ["colP", "colQ", "colR", "colS"]},
     {"at": "ok:1.4", "type": "show", "ids": ["ringS"]},
     {"at": "ok:2.5", "type": "show", "ids": ["bands"]},
    ],
    "ask": {"kind": "pick", "device": "where-on-figure", "prompt": "Which position best represents Country Z?", "xp": 10,
     "options": [
      {"v": "P", "t": "P", "say": [
        S("Yahan lines milti hain, par dono 35 par hain.",
          "यहाँ लाइन्स मिलती हैं, पर दोनों पैंतीस पर हैं।",
          "Here the lines meet, but both are at 35."),
        S("Itne high birth rate par family size control kahan hua, phir dekho.",
          "इतने हाई बर्थ रेट पर, फ़ैमिली साइज़ कंट्रोल कहाँ हुआ, फिर देखो।",
          "With such a high birth rate there is no family size control, so look again.")]},
      {"v": "Q", "t": "Q", "say": [
        S("Yahan birth rate abhi bhi top par hai, aur lines ke beech bada gap hai.",
          "यहाँ बर्थ रेट अभी भी टॉप पर है, और लाइन्स के बीच बड़ा गैप है।",
          "Here the birth rate is still at the top, and there is a big gap between the lines."),
        S("Itna bada gap stable kaise hua, phir dekho.",
          "इतना बड़ा गैप स्टेबल कैसे हुआ, फिर देखो।",
          "Look again at whether such a big gap can be stable.")]},
      {"v": "R", "t": "R", "say": [
        S("Birth rate gira hai, theek.",
          "बर्थ रेट गिरा है, ठीक।",
          "The birth rate has fallen, right."),
        S("Par R par dono lines ke beech gap abhi khula hai, phir dekho.",
          "पर आर पर, दोनों लाइन्स के बीच गैप अभी खुला है, फिर देखो।",
          "But at R the gap between the two lines is still open, so look again.")]},
      {"v": "S", "t": "S", "ok": True, "say": [
        S("Wah!", "वाह!", "Well done!"),
        S("S par dono lines low hain aur almost meet karti hain.",
          "एस पर दोनों लाइन्स लो हैं, और ऑलमोस्ट मीट करती हैं।",
          "At S both lines are low and almost meet."),
        S("Chaar letters, par NCERT ke stages teen, S last stage me.",
          "चार लेटर्स, पर एन सी ई आर टी के स्टेजेज़ तीन, एस लास्ट स्टेज में।",
          "Four letters, but NCERT has only three stages, and S is in the last stage.")]},
     ],
     "hint": [S("Do cheezein ek saath chahiye: lines milein, aur dono neeche hon.",
                "दो चीज़ें एक साथ चाहिए, लाइन्स मिलें, और दोनों नीचे हों।",
                "You need two things together: the lines meet, and both are low.")]}},
  ]},
  {"id": "copy", "title": "The exam copy", "scenes": [
   {"id": "s05", "title": "Write it the exam way",
    "say": [
     S("Copy: Country Z last stage me hai, fertility aur mortality dono kaafi gir chuke hain, aur population stable hai ya slowly badhti hai.",
       "कॉपी, कंट्री ज़ेड लास्ट स्टेज में है, फ़र्टिलिटी और मॉर्टेलिटी दोनों काफ़ी गिर चुके हैं, और पॉपुलेशन स्टेबल है, या स्लोली बढ़ती है।",
       "The copy: Country Z is in the last stage, fertility and mortality have both fallen a lot, and the population is stable or grows slowly."),
     S("Ab apna guess check karo: S par birth rate aur death rate dono lagbhag 15, almost equal.",
       "अब अपना गेस चेक करो, एस पर बर्थ रेट और डेथ रेट दोनों लगभग पंद्रह, ऑलमोस्ट इक्वल।",
       "Now check your guess: at S the birth rate and the death rate are both about 15, almost equal."),
     S("R par birth rate abhi upar hai, to population badh rahi hai.",
       "आर पर बर्थ रेट अभी ऊपर है, तो पॉपुलेशन बढ़ रही है।",
       "At R the birth rate is still higher, so the population is growing."),
     S("Answer: option D, position S, ek mark.",
       "आंसर, ऑप्शन डी, पोज़िशन एस, एक मार्क।",
       "The answer: option D, position S, one mark."),
    ],
    "board": [
     {"at": 0, "type": "fig", "fig": "curve"},
     {"at": 0.3, "type": "write", "wrap": True, "text": "Country Z is in the **last stage**, where both fertility and mortality have declined considerably"},
     {"at": 0.7, "type": "write", "wrap": True, "indent": 1, "text": "and the population is either stable or grows slowly."},
     {"at": 1.2, "type": "pulse", "ids": ["colS"]},
     {"at": 1.5, "type": "status", "text": "Check your guess: at S, both about 15", "tone": "green"},
     {"at": 1.65, "type": "write", "wrap": True, "text": "At S, both rates are low (about 15 per 1000) and almost equal."},
     {"at": 2.2, "type": "show", "ids": ["gapR"]},
     {"at": 2.45, "type": "write", "wrap": True, "color": "red", "text": "At R, the birth rate is still above the death rate, so the population is still growing."},
     {"at": 3.0, "type": "write", "wrap": True, "color": "green", "text": "Ans. (D) S", "mark": "1"},
    ]},
  ]},
 ],
 "remember": ["Almost stable: the two lines almost meet", "Family size controlled: low birth rate", "Three stages only: S is in the last stage"],
 "words": [
  ["Demographic transition", "The change of a region's population from high births and high deaths to low births and low deaths, as society becomes urban, industrial and literate.", "The curve in the question draws this change over time."],
  ["Fertility", "Here, the birth rate: how many children are born.", "The teachers' reason says it has declined: read it on the birth rate line."],
  ["Mortality", "Here, the death rate: how many people die.", "Read it on the death rate line."],
  ["CBR / CDR", "Crude birth rate and crude death rate: live births, or deaths, in a year per thousand of population.", "The label of the vertical axis."],
  ["Urbanised", "Most of the people live in towns and cities.", "A feature of Country Z that a graph of rates cannot show."],
  ["Deliberately", "On purpose, by choice.", "People choose small families, so the birth rate is low."],
  ["Stable population", "A population that hardly changes: births and deaths are almost equal.", "The case says the population of Country Z is almost stable."],
 ],
 "end": {"title": "Read the gap, not one line", "card": "Next: the same gap in India's population",
  "say": [
   S("Pehle guess, phir curve ne check kiya.",
     "पहले गेस, फिर कर्व ने चेक किया।",
     "First a guess, then the curve checked it."),
   S("Stable matlab lines meet, family size control matlab low birth rate.",
     "स्टेबल मतलब लाइन्स मीट, फ़ैमिली साइज़ कंट्रोल मतलब लो बर्थ रेट।",
     "Stable means the lines meet; family size control means a low birth rate."),
   S("Stages sirf teen, S last stage me.",
     "स्टेजेज़ सिर्फ़ तीन, एस लास्ट स्टेज में।",
     "Only three stages, with S in the last stage."),
   S("Yahi gap India ki population me phir padhoge.",
     "यही गैप, इंडिया की पॉपुलेशन में फिर पढ़ोगे।",
     "You will read this same gap again in India's population."),
  ],
  "remember_at": [1.3, 1.8, 2.5], "card_at": 3.4},
}
json.dump(L, open(os.path.join(HERE, 'lesson.json'), 'w'), ensure_ascii=False, indent=1)
print('wrote lesson.json')
