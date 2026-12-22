"""Writes lesson.json for c12-geo-primary-activities-01.
Figures: fig_cases.py -> fig_cases.svg (the two cases as one schematic) · fig_areas.sh -> fig_areas.svg (the world map of row 5, made by pipeline/tools/map.py).
Rules version 2 (teachers' review, 21 December 2026): 5 marks = at most 240 s of voice and 4 asks; every ask needs the chapter (the outsider test).
usage: python3 lessons/geography/c12-geo-primary-activities-01/make_lesson.py"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
def S(hi, dev, en): return {"hi": hi, "dev": dev, "en": en}
Q = json.load(open(os.path.join(HERE, 'question.json')))
ROWS = Q['answer_tables'][0]['rows']                     # the teachers' five rows, word for word
COLS = Q['answer_tables'][0]['cols']
assert COLS == ["Basis", "Nomadic herding", "Commercial livestock rearing"]
# final check, fix 2: the heads tie each type to its case, so the end model answer (the tables only) also answers "Identify"
COLS = ["Basis", "Nomadic herding (Case 1)", "Commercial livestock rearing (Case 2)"]
assert [r[0] for r in ROWS] == ["Purpose", "Movement", "Capital and method", "Animals", "Main areas"]
CASES = open(os.path.join(HERE, 'fig_cases.svg')).read().strip()
AREAS = open(os.path.join(HERE, 'fig_areas.svg')).read().strip()
for p in ('c1', 'c2', 'name1', 'name2'): assert f'data-p="{p}"' in CASES, p
for p in ('pin_a', 'pin_b', 'pin_c', 'lab_a', 'lab_b', 'lab_c', 'pin_madagascar', 'c_uruguay', 'lab_c_usa'): assert f'data-p="{p}"' in AREAS, p
for v in 'abc': assert f'data-pick="{v}"' in AREAS, v

NAME1 = "Case 1 shows **nomadic herding (pastoral nomadism)**"
NAME2 = "and Case 2 shows **commercial livestock rearing (ranching)**."
assert NAME1 + " " + NAME2 == Q['model_answer'][0]['line']
# the facts the asks rest on are in the teachers' rows
assert "capital intensive" in ROWS[2][2] and "scientific basis" in ROWS[2][2]
assert "wide variety of animals" in ROWS[3][1] and "only one type of animal" in ROWS[3][2]
assert "South-west Africa and Madagascar" in ROWS[4][1] and "Australia" in ROWS[4][2] and "Argentina" in ROWS[4][2]

L = {
 "id": "c12-geo-primary-activities-01", "class": 12, "subject": "Geography", "chapter": "Primary Activities",
 "topic": "Nomadic herding and commercial livestock rearing",
 "title": "Tenzin's sheep, Peter's ranch", "marks": 5,
 "pattern": "compare-or-differentiate", "format": "table",
 "source": {"label": Q['source_text']},
 "rules": 2,
 "style": {"hook": "common-mistake", "opening": "recall-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "what-if-challenge"},
 "question": {
  "source": {"title": "Read the given cases and answer the question that follows:",
   "text": "Case 1: Tenzin's family [[c1move|moves with its sheep]] [[c1season|from the plains to the mountain pastures in summers and returns in winters]]. The animals give the family [[c1needs|food, clothing and shelter]].\nCase 2: Peter rears [[c2one|only cattle]] on a [[c2perm|permanent farm]]. The farm is divided into [[c2fence|fenced parcels]] and its meat is packed and [[c2export|sent to other countries]]."},
  "text": "[[typ|Identify the types of animal rearing]] shown in Case 1 and Case 2. [[five|Compare them on the basis of any five points]]."},
 "hook": {"title": "Class 12 · Primary Activities · 5 marks",
          "text": "Tenzin's family moves with the seasons; Peter's farm never moves. Most students name Case 1 wrongly. Name both types, then build the five-mark table."},
 "intro": [
  S("Do cases, paanch marks, ek table.",
    "दो केसेज़, पाँच मार्क्स, एक टेबल।",
    "Two cases, five marks, one table."),
 ],
 "figures": {"cases": CASES, "areas": AREAS},
 "sections": [
  # ------------------------------------------------------------------ the two names
  {"id": "name", "title": "Two cases, two types", "scenes": [
   {"id": "s01", "title": "The two cases",
    "say": [
     S("Case 1: Tenzin ki family sheep ke saath plains se mountain pastures jaati hai.",
       "केस वन, तेनज़िन की फ़ैमिली शीप के साथ, प्लेन्स से माउंटेन पास्चर्स जाती है।",
       "Case 1: Tenzin's family goes with its sheep from the plains to the mountain pastures."),
     S("Case 2: Peter permanent farm par only cattle rakhta hai, meat export hota hai.",
       "केस टू, पीटर परमानेंट फ़ार्म पर ओनली कैटल रखता है, मीट एक्सपोर्ट होता है।",
       "Case 2: Peter keeps only cattle on a permanent farm, and the meat is exported."),
    ],
    "board": [
     {"at": 0, "type": "fig", "fig": "cases", "size": "l"},
     {"at": 0.3, "type": "pulse", "ids": ["c1"]},
     {"at": 1.1, "type": "show", "ids": ["c2"]},
    ]},
   {"id": "s02", "title": "Name both types",
    "say": [
     S("To ye animal rearing ke kaunse do types hain?",
       "तो ये एनिमल रियरिंग के कौन से दो टाइप्स हैं?",
       "So which two types of animal rearing are these?"),
    ],
    "board": [
     {"at": "ok:0.3", "type": "show", "ids": ["name1"]},
     {"at": "ok:0.6", "type": "show", "ids": ["name2"]},
     {"at": "ok:0.8", "type": "write", "wrap": True, "color": "blue", "text": NAME1},
     {"at": "ok:1.4", "type": "write", "wrap": True, "color": "blue", "indent": 1, "text": NAME2},
    ],
    "ask": {"kind": "mcq", "device": "choose-formula", "prompt": "Case 1 and Case 2 show which types? Tap one pair.", "xp": 10,
     "options": [
      {"v": "td", "t": "Transhumance · Dairy farming", "say": [
        S("Transhumance seasonal movement ka naam hai; dairy me milk bikta hai.",
          "ट्रांसह्यूमेंस सीज़नल मूवमेंट का नाम है, डेयरी में मिल्क बिकता है।",
          "Transhumance is the name of a seasonal movement; in dairy farming milk is sold."),
        S("Dono cases dobara dekho, phir socho.",
          "दोनों केसेज़ दोबारा देखो, फिर सोचो।",
          "Look at both cases again, and think again.")]},
      {"v": "nf", "t": "Nomadic herding · Factory farming", "say": [
        S("Factory farming me animals stalls aur pens me rehte hain.",
          "फ़ैक्ट्री फ़ार्मिंग में एनिमल्स स्टॉल्स और पेन्स में रहते हैं।",
          "In factory farming the animals are kept in stalls and pens."),
        S("Peter ke fenced parcels dekho, phir socho.",
          "पीटर के फ़ेंस्ड पार्सल्स देखो, फिर सोचो।",
          "Look at Peter's fenced parcels, and think again.")]},
      {"v": "ok", "t": "Nomadic herding · Commercial livestock rearing", "ok": True, "say": [
        S("Kamaal!", "कमाल!", "Brilliant!"),
        S("Transhumance movement ka naam hai; type nomadic herding hai.",
          "ट्रांसह्यूमेंस मूवमेंट का नाम है, टाइप नोमैडिक हर्डिंग है।",
          "Transhumance is the name of the movement; the type is nomadic herding.")]},
      {"v": "tc", "t": "Transhumance · Commercial livestock rearing", "say": [
        S("Case 2 sahi hai, par transhumance seasonal movement ka naam hai.",
          "केस टू सही है, पर ट्रांसह्यूमेंस सीज़नल मूवमेंट का नाम है।",
          "Case 2 is right, but transhumance is the name of a seasonal movement."),
        S("Question type poochta hai, phir socho.",
          "क्वेश्चन टाइप पूछता है, फिर सोचो।",
          "The question asks for the type; think again.")]},
     ],
     "hint": [S("Movement ka naam aur rearing ka type, do alag cheezein hain.",
               "मूवमेंट का नाम और रियरिंग का टाइप, दो अलग चीज़ें हैं।",
               "The name of a movement and the type of rearing are two different things.")]}},
  ]},
  # ------------------------------------------------------------------ rows 1 to 4
  {"id": "table", "title": "Five bases, one row each", "scenes": [
   {"id": "s03", "title": "Rows 1 and 2",
    "say": [
     S("Ab comparison: paanch bases, har row ek mark.",
       "अब कंपैरिज़न, पाँच बेसेज़, हर रो एक मार्क।",
       "Now the comparison: five bases, one mark a row."),
     S("Pehla basis purpose: nomadic herding primitive subsistence activity hai, commercial rearing me products export hote hain.",
       "पहला बेसिस पर्पस, नोमैडिक हर्डिंग प्रिमिटिव सब्सिस्टेंस एक्टिविटी है, कमर्शियल रियरिंग में प्रोडक्ट्स एक्सपोर्ट होते हैं।",
       "The first basis is purpose: nomadic herding is a primitive subsistence activity; in commercial rearing the products are exported."),
     S("Doosra basis movement: herders pastures aur water ki search me ghoomte hain.",
       "दूसरा बेसिस मूवमेंट, हर्डर्स पास्चर्स और वॉटर की सर्च में घूमते हैं।",
       "The second basis is movement: herders move in search of pastures and water."),
     S("Ranch permanent hai; animals bas ek fenced parcel se doosre me jaate hain.",
       "रैंच परमानेंट है, एनिमल्स बस एक फ़ेंस्ड पार्सल से दूसरे में जाते हैं।",
       "A ranch is permanent; the animals only go from one fenced parcel to another."),
    ],
    "board": [
     {"at": 0.3, "type": "table", "kind": "compare", "stack": True, "id": "t1", "hold": True, "cols": COLS, "rows": ROWS[:4]},
     {"at": 1.2, "type": "reveal", "ref": "t1", "rows": [0], "mark": "1"},
     {"at": 2.2, "type": "reveal", "ref": "t1", "rows": [1], "mark": "1"},
    ]},
   {"id": "s04", "title": "Row 3",
    "say": [
     S("Teesra basis: nomadic herding tradition se chalti hai, natural pastures par.",
       "तीसरा बेसिस, नोमैडिक हर्डिंग ट्रेडिशन से चलती है, नैचुरल पास्चर्स पर।",
       "The third basis: nomadic herding is carried on by tradition, on natural pastures."),
     S("To ranching kis cheez me intensive hai?",
       "तो रैंचिंग किस चीज़ में इंटेंसिव है?",
       "So in what is ranching intensive?"),
    ],
    "board": [
     {"at": 0.4, "type": "write", "wrap": True, "size": "sm", "text": "Row 3 · nomadic herding: by tradition, on natural pastures"},
     {"at": "ok:0.4", "type": "write", "wrap": True, "size": "sm", "color": "blue", "text": "Peter's ranch: fences, packing, export, all need capital"},
     {"at": "ok:1.2", "type": "reveal", "ref": "t1", "rows": [2], "mark": "1"},
    ],
    "ask": {"kind": "tiles", "device": "next-step", "prompt": "Ranching is '___ intensive'. Tap the word.", "xp": 10,
     "options": [
      {"v": "labour", "t": "labour", "say": [
        S("Labour intensive wo hai jahan bahut workers chahiye.",
          "लेबर इंटेंसिव वो है, जहाँ बहुत वर्कर्स चाहिए।",
          "Labour intensive is where many workers are needed."),
        S("Peter ke farm par kya-kya laga hai, phir socho.",
          "पीटर के फ़ार्म पर क्या-क्या लगा है, फिर सोचो।",
          "Think again: what all has gone into Peter's farm?")]},
      {"v": "ok", "t": "capital", "ok": True, "say": [
        S("Badhiya!", "बढ़िया!", "Good!"),
        S("Fences, packing, export, sab me capital lagta hai, aur method scientific hai.",
          "फ़ेंसेज़, पैकिंग, एक्सपोर्ट, सब में कैपिटल लगता है, और मेथड साइंटिफ़िक है।",
          "Fences, packing and export all need capital, and the method is scientific.")]},
      {"v": "land", "t": "land", "say": [
        S("Ranch bada hai, par ye row method ki hai.",
          "रैंच बड़ा है, पर ये रो मेथड की है।",
          "A ranch is big, but this row is about the method."),
        S("Organised, scientific method ko kya chahiye, phir socho.",
          "ऑर्गनाइज़्ड, साइंटिफ़िक मेथड को क्या चाहिए, फिर सोचो।",
          "Think again: what does an organised, scientific method need?")]},
     ],
     "hint": [S("Peter ka case dekho: uska farm kin cheezon par chalta hai?",
               "पीटर का केस देखो, उसका फ़ार्म किन चीज़ों पर चलता है?",
               "Look at Peter's case: what does his farm run on?")]}},
   {"id": "s05", "title": "Row 4",
    "say": [
     S("Chautha basis animals.",
       "चौथा बेसिस एनिमल्स।",
       "The fourth basis is animals."),
     S("Rohan aur Meera ne ye row alag-alag likhi hai.",
       "रोहन और मीरा ने ये रो अलग-अलग लिखी है।",
       "Rohan and Meera have written this row differently."),
     S("To kiski row mark layegi?",
       "तो किसकी रो मार्क लाएगी?",
       "So whose row will earn the mark?"),
    ],
    "board": [
     {"at": 0, "type": "students", "students": [
       {"name": "Rohan", "lines": ["Nomadic herding:", "sheep", "Commercial:", "cattle"]},
       {"name": "Meera", "lines": ["Nomadic herding:", "a wide variety", "Commercial:", "only one type"]}]},
     {"at": "ok:0.5", "type": "reveal", "ref": "t1", "rows": [3], "mark": "1"},
    ],
    "ask": {"kind": "two", "device": "compare-answers", "prompt": "Whose 'Animals' row earns the mark? Tap a name.", "xp": 10,
     "options": [
      {"v": "rohan", "t": "Rohan", "say": [
        S("Sheep ranches par bhi hain, aur herders cattle bhi rakhte hain.",
          "शीप रैंचेज़ पर भी हैं, और हर्डर्स कैटल भी रखते हैं।",
          "Sheep are on ranches too, and herders keep cattle too."),
        S("Real difference dhoondho, phir socho.",
          "रियल डिफ़रेंस ढूँढो, फिर सोचो।",
          "Look for the real difference, and think again.")]},
      {"v": "meera", "t": "Meera", "ok": True, "say": [
        S("Zabardast!", "ज़बरदस्त!", "Superb!"),
        S("Difference variety ka hai: nomadic me many animals, ranching me only one type.",
          "डिफ़रेंस वैरायटी का है, नोमैडिक में मेनी एनिमल्स, रैंचिंग में ओनली वन टाइप।",
          "The difference is variety: many animals in nomadic herding, only one type in ranching.")]},
      {"v": "both", "t": "Both", "say": [
        S("Rohan ki row sirf in do cases par chalti hai.",
          "रोहन की रो सिर्फ़ इन दो केसेज़ पर चलती है।",
          "Rohan's row works only for these two cases."),
        S("Question types compare karta hai, phir socho.",
          "क्वेश्चन टाइप्स कंपेयर करता है, फिर सोचो।",
          "The question compares the types; think again.")]},
     ],
     "hint": [S("Kya ranch par sirf cattle hi rear kiye jaate hain?",
               "क्या रैंच पर सिर्फ़ कैटल ही रियर किए जाते हैं?",
               "Are only cattle reared on ranches?")]}},
  ]},
  # ------------------------------------------------------------------ row 5, on the map
  {"id": "areas", "title": "Main areas on the map", "scenes": [
   {"id": "s06", "title": "The third area",
    "say": [
     S("Paanchva basis main areas.",
       "पाँचवाँ बेसिस मेन एरियाज़।",
       "The fifth basis is main areas."),
     S("Nomadic herding ka core region North Africa se Mongolia aur Central China tak hai.",
       "नोमैडिक हर्डिंग का कोर रीजन, नॉर्थ अफ़्रीका से मंगोलिया और सेंट्रल चाइना तक है।",
       "The core region of nomadic herding runs from North Africa to Mongolia and Central China."),
     S("Doosra region tundra of Eurasia hai.",
       "दूसरा रीजन टुंड्रा ऑफ़ यूरेशिया है।",
       "The second region is the tundra of Eurasia."),
     S("Teesra area southern hemisphere me hai: A, B ya C?",
       "तीसरा एरिया सदर्न हेमिस्फ़ियर में है, ए, बी या सी?",
       "The third area is in the southern hemisphere: A, B or C?"),
    ],
    "board": [
     {"at": 0, "type": "fig", "fig": "areas", "size": "l"},
     {"at": 1.15, "type": "show", "ids": ["pin_north_africa", "lab_north_africa"]},
     {"at": 1.5, "type": "show", "ids": ["pin_mongolia", "lab_mongolia"]},
     {"at": 1.75, "type": "show", "ids": ["pin_central_china", "lab_central_china"]},
     {"at": 2.4, "type": "show", "ids": ["pin_tundra_of_eurasia", "lab_tundra_of_eurasia"]},
     {"at": 3.3, "type": "show", "ids": ["pin_a", "lab_a", "pin_b", "lab_b", "pin_c", "lab_c"]},
     {"at": 3.4, "type": "status", "text": "Named pins: areas of nomadic herding", "tone": "amber"},
     {"at": "ok:0.5", "type": "hide", "ids": ["pin_b", "lab_b", "pin_c", "lab_c"]},
     {"at": "ok:0.5", "type": "show", "ids": ["pin_madagascar", "lab_madagascar"]},
     {"at": "ok:0.6", "type": "status", "text": "A is South-west Africa", "tone": "green"},
    ],
    "ask": {"kind": "pick", "device": "where-on-figure", "prompt": "Tap A, B or C on the map: the third area of nomadic herding.", "xp": 10,
     "options": [
      {"v": "a", "t": "A", "ok": True, "say": [
        S("Shaandaar!", "शानदार!", "Splendid!"),
        S("A South-west Africa hai, aur saath me Madagascar.",
          "ए साउथ वेस्ट अफ़्रीका है, और साथ में मैडागास्कर।",
          "A is South-west Africa, and with it Madagascar.")]},
      {"v": "b", "t": "B", "say": [
        S("B Argentina hai, jo ranching ka country hai.",
          "बी अर्जेंटीना है, जो रैंचिंग का कंट्री है।",
          "B is Argentina, which is a ranching country."),
        S("Nomadic herding ka area dhoondho, phir socho.",
          "नोमैडिक हर्डिंग का एरिया ढूँढो, फिर सोचो।",
          "Look for the area of nomadic herding, and think again.")]},
      {"v": "c", "t": "C", "say": [
        S("C Australia hai, wahan commercial ranches hain.",
          "सी ऑस्ट्रेलिया है, वहाँ कमर्शियल रैंचेज़ हैं।",
          "C is Australia, where there are commercial ranches."),
        S("Baaki do me se chuno, phir socho.",
          "बाक़ी दो में से चुनो, फिर सोचो।",
          "Choose from the other two, and think again.")]},
     ],
     "hint": [S("Ranching ke countries yaad karo, unhe hata do.",
               "रैंचिंग के कंट्रीज़ याद करो, उन्हें हटा दो।",
               "Recall the countries of ranching, and rule them out.")]}},
   {"id": "s07", "title": "Row 5",
    "say": [
     S("To nomadic side me South-west Africa aur Madagascar bhi likho.",
       "तो नोमैडिक साइड में, साउथ वेस्ट अफ़्रीका और मैडागास्कर भी लिखो।",
       "So on the nomadic side, write South-west Africa and Madagascar too."),
     S("Commercial side: New Zealand, Australia, Argentina, Uruguay aur United States of America.",
       "कमर्शियल साइड, न्यूज़ीलैंड, ऑस्ट्रेलिया, अर्जेंटीना, उरुग्वे और यूनाइटेड स्टेट्स ऑफ़ अमेरिका।",
       "The commercial side: New Zealand, Australia, Argentina, Uruguay and United States of America."),
     S("Paanch rows, paanch marks poore.",
       "पाँच रोज़, पाँच मार्क्स पूरे।",
       "Five rows, all five marks."),
    ],
    "board": [
     {"at": 0.1, "type": "table", "kind": "compare", "stack": True, "id": "t2", "hold": True, "title": "Row 5 of the same table", "cols": COLS, "rows": ROWS[4:]},
     {"at": 0.4, "type": "reveal", "ref": "t2", "rows": [0], "mark": "1"},
     {"at": 1.15, "type": "show", "ids": ["c_new_zealand", "lab_c_new_zealand"]},
     {"at": 1.3, "type": "show", "ids": ["c_australia", "lab_c_australia"]},
     {"at": 1.45, "type": "show", "ids": ["c_argentina", "lab_c_argentina"]},
     {"at": 1.6, "type": "show", "ids": ["c_uruguay", "lab_c_uruguay"]},
     {"at": 1.75, "type": "show", "ids": ["c_usa", "lab_c_usa"]},
     {"at": 2.1, "type": "status", "text": "A = South-west Africa · Red = ranching", "tone": "blue"},
    ]},
  ]},
 ],
 "remember": ["Name the type: transhumance is only a movement", "Animals row: wide variety against one type"],
 "words": [
  ["transhumance", "The seasonal movement of herders: to the mountain pastures in summer, back to the plains in winter.", "It is what Tenzin's family does, but it is not the name of the type."],
  ["subsistence", "Producing for one's own needs, not for sale.", "Row 1: nomadic herding is a primitive subsistence activity."],
  ["herders", "People who look after a herd of animals.", "Row 1: herders rely on animals for food, clothing, shelter, tools and transport."],
  ["livestock", "Animals kept for use or sale, such as cattle, sheep and goats.", "Both columns are about rearing livestock."],
  ["pastures", "Grassland where animals graze.", "Row 2: herders move in search of pastures and water."],
  ["ranch", "A large permanent farm where animals are reared for sale.", "Peter's farm; commercial livestock rearing is also called ranching."],
  ["capital intensive", "Needing a lot of money for land, fences, animals and their care.", "Row 3, the commercial side."],
  ["hides and skin", "The outer covering of animals, used for leather.", "Row 1: exported to world markets."],
  ["tundra", "The very cold, treeless region of the far north.", "Row 5: the tundra region of Eurasia."],
 ],
 "end": {"title": "Type, not movement", "card": "What if Peter sold milk, not meat?", "answer": True,
  "say": [
   S("Yaad rakho, transhumance movement hai, rearing ka type nahi.",
     "याद रखो, ट्रांसह्यूमेंस मूवमेंट है, रियरिंग का टाइप नहीं।",
     "Remember: transhumance is a movement, not a type of rearing."),
   S("Ab socho: Peter meat nahi, milk bechta, to kaunsa type hota?",
     "अब सोचो, पीटर मीट नहीं, मिल्क बेचता, तो कौन सा टाइप होता?",
     "Now think: if Peter sold milk, not meat, which type would it be?"),
  ],
  "remember_at": [0.5, 1.5]},
}
json.dump(L, open(os.path.join(HERE, 'lesson.json'), 'w'), ensure_ascii=False, indent=1)
print('wrote lesson.json')
