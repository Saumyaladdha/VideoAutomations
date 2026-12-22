"""Writes lesson.json for c12-chem-carbonyl-01 (figures from fig_clues.svg, fig_r1.svg, fig_r2.svg, fig_r3.svg).

Rules version 2 (teachers' review, 21 December 2026): 3 marks = at most 150 s of voice and 3 asks.
Ask 1 (within 20 s): sort the three groups by the test results (the reasoning behind A).
Ask 2: which product is the yellow precipitate B.   Ask 3: how many I_2 the iodoform reaction needs (substitution: 3, not 3/2).
The copy is the teachers' answer line for line: A, B, C at half a mark each, then the three reactions at half a mark each.
"""
import json, os
D = os.path.dirname(os.path.abspath(__file__))

def S(hi, dev, en): return {"hi": hi, "dev": dev, "en": en}
def fig(name): return open(os.path.join(D, f"fig_{name}.svg"), encoding="utf-8").read().strip()

lesson = {
 "id": "c12-chem-carbonyl-01", "rules": 2, "class": 12, "subject": "Chemistry",
 "chapter": "Aldehydes, Ketones and Carboxylic Acids",
 "pattern": "identify-from-case", "format": "reaction", "topic": "Tests that identify a carbonyl compound",
 "title": "Four clues name A, B and C", "marks": 3,
 "source": {"label": "Competency-based question · teachers' bank"},
 "style": {"hook": "surprise", "opening": "recall-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "exam-tip"},
 "question": {"text": "An organic compound ‘A’ (molecular formula [[formula|C_8H_8O]]) [[dnp|gives the 2,4-DNP test]]. It [[tollens|does not give Tollens' test]], but gives a [[ppt|yellow precipitate ‘B’]] with [[iodo|NaOH and I_2]]. On [[drastic|drastic oxidation]], it gives a [[acid|carboxylic acid ‘C’]] with formula [[cformula|C_7H_6O_2]]. [[ask|Identify ‘A’, ‘B’ and ‘C’ and write the reactions involved.]]"},
 "hook": {"title": "Class 12 · Aldehydes and Ketones · 3 marks",
          "text": "A has 8 carbon atoms. The acid it gives has only 7. Each test result names one group: read them before you name A."},
 "intro": [S("Teen marks: A, B aur C ke naam, aur teen reactions.", "तीन मार्क्स, ए, बी और सी के नाम, और तीन रिएक्शन्स।", "Three marks: the names of A, B and C, and three reactions.")],
 "figures": {"clues": fig("clues"), "r1": fig("r1"), "r2": fig("r2"), "r3": fig("r3")},
 "sections": [
  {"id": "name", "title": "The tests name A, B and C", "scenes": [
   {"id": "s01", "title": "Read the test results",
    "say": [
     S("A, C_8H_8O, ne 2,4-DNP test diya, par Tollens' test nahi diya.",
       "ए, सी एट एच एट ओ, ने टू फ़ोर डी एन पी टेस्ट दिया, पर टॉलेन्स टेस्ट नहीं दिया।",
       "A, C_8H_8O, gave the 2,4-DNP test but did not give Tollens' test."),
     S("NaOH aur I_2 se yellow precipitate bhi aaya.",
       "एन ए ओ एच और आई टू से येलो प्रेसिपिटेट भी आया।",
       "With NaOH and I_2 it also gave a yellow precipitate."),
     S("Har result ek group batata hai: A me kaun sa hai, kaun sa nahi?",
       "हर रिज़ल्ट एक ग्रुप बताता है, ए में कौन सा है, कौन सा नहीं?",
       "Each result points to one group: which does A have, and which not?")],
    "board": [
     {"at": 0, "type": "fig", "fig": "clues"},
     {"at": 0.05, "type": "question", "label": "Competency-based question", "sub": "3 marks"},
     {"at": 0.2, "type": "mark", "target": "formula", "style": "underline"},
     {"at": 0.4, "type": "show", "ids": ["t1", "r1"]},
     {"at": 0.45, "type": "mark", "target": "dnp", "style": "underline"},
     {"at": 0.7, "type": "show", "ids": ["t2", "r2"]},
     {"at": 0.75, "type": "mark", "target": "tollens", "style": "underline"},
     {"at": 1.2, "type": "show", "ids": ["t3", "r3"]},
     {"at": 1.3, "type": "mark", "target": "iodo", "style": "underline"},
     {"at": 2.3, "type": "pulse", "ids": ["t1", "t2", "t3"]},
     {"at": "ans", "type": "show", "ids": ["q1", "q2", "q3"]}],
    "ask": {"kind": "sort", "device": "given-or-asked", "prompt": "Does A have the group? Tap a group, then tap its box", "xp": 10,
     "bins": ["A has it", "A does not"],
     "cards": [
      {"t": "–CHO group", "bin": 1, "say": [
        S("Tollens' test aldehyde deta hai; tube two me mirror dekho, phir socho.",
          "टॉलेन्स टेस्ट एल्डिहाइड देता है, ट्यूब टू में मिरर देखो, फिर सोचो।",
          "Aldehydes give Tollens' test; look for a mirror in tube two, think again.")]},
      {"t": "C=O group", "bin": 0, "say": [
        S("2,4-DNP test C=O group ka test hai, aur A ne ye test diya; phir socho.",
          "टू फ़ोर डी एन पी टेस्ट, सी डबल बॉन्ड ओ ग्रुप का टेस्ट है, और ए ने ये टेस्ट दिया, फिर सोचो।",
          "The 2,4-DNP test is the test for a C=O group, and A gave it; think again.")]},
      {"t": "CH_3CO– group", "bin": 0, "say": [
        S("NaOH aur I_2 ka yellow precipitate CH_3CO– group se aata hai; tube three dekho, phir socho.",
          "एन ए ओ एच और आई टू का येलो प्रेसिपिटेट, सी एच थ्री सी ओ ग्रुप से आता है, ट्यूब थ्री देखो, फिर सोचो।",
          "The yellow precipitate with NaOH and I_2 comes from a CH_3CO– group; look at tube three, think again.")]}],
     "ok_say": [
      S("Badhiya!", "बढ़िया!", "Good!"),
      S("C=O hai, –CHO nahi, aur CH_3CO– hai: A ek methyl ketone hai.",
        "सी डबल बॉन्ड ओ है, सी एच ओ नहीं, और सी एच थ्री सी ओ है, ए एक मिथाइल कीटोन है।",
        "It has C=O, no –CHO, and CH_3CO–: A is a methyl ketone.")],
     "hint": [S("Har tube ka result padho: test diya, ya nahi diya?", "हर ट्यूब का रिज़ल्ट पढ़ो, टेस्ट दिया, या नहीं दिया?", "Read the result on each tube: was the test given or not?")]}},
   {"id": "s02", "title": "A is acetophenone",
    "say": [
     S("Formula se dekho: C_8H_8O me se CH_3CO– hatao, to C_6H_5 bachta hai.",
       "फ़ॉर्मूले से देखो, सी एट एच एट ओ में से, सी एच थ्री सी ओ हटाओ, तो सी सिक्स एच फ़ाइव बचता है।",
       "Check with the formula: take CH_3CO– away from C_8H_8O, and C_6H_5 is left."),
     S("To A hai C_6H_5–CO–CH_3, yaani acetophenone: half mark.",
       "तो ए है, सी सिक्स एच फ़ाइव सी ओ सी एच थ्री, यानी एसिटोफ़ीनोन, हाफ़ मार्क।",
       "So A is C_6H_5–CO–CH_3, that is acetophenone: half a mark."),
     S("C_8H_8O ek aldehyde par bhi fit hota hai; Tollens' test use hatata hai.",
       "सी एट एच एट ओ एक एल्डिहाइड पर भी फ़िट होता है, टॉलेन्स टेस्ट उसे हटाता है।",
       "C_8H_8O fits an aldehyde too; Tollens' test rules it out.")],
    "board": [
     {"at": 0.5, "type": "write", "size": "sm", "color": "blue", "text": "C_8H_8O − CH_3CO = C_6H_5 (phenyl)"},
     {"at": 1.3, "type": "write", "text": "A = C_6H_5–CO–CH_3 (Acetophenone)", "mark": "½"},
     {"at": 2.15, "type": "pulse", "ids": ["t2"]},
     {"at": 2.3, "type": "write", "size": "sm", "color": "red", "text": "C_8H_8O fits an aldehyde too: Tollens' decides"}]},
   {"id": "s03", "title": "Which product is B?",
    "say": [
     S("B dekho: NaOH aur I_2, CH_3CO– group ko do products me todte hain.",
       "बी देखो, एन ए ओ एच और आई टू, सी एच थ्री सी ओ ग्रुप को दो प्रोडक्ट्स में तोड़ते हैं।",
       "Look at B: NaOH and I_2 split the CH_3CO– group into two products."),
     S("To yellow precipitate B kaun sa product hai?", "तो येलो प्रेसिपिटेट बी, कौन सा प्रोडक्ट है?", "So which product is the yellow precipitate B?")],
    "board": [
     {"at": 0.15, "type": "mark", "target": "ppt", "style": "highlight"},
     {"at": 0.3, "type": "pulse", "ids": ["t3"]},
     {"at": 0.8, "type": "write", "size": "sm", "color": "blue", "text": "NaOH + I_2 : CH_3CO– → two products"},
     {"at": 1.4, "type": "pulse", "ids": ["r3"]},
     {"at": "ok:1.3", "type": "write", "text": "B = CHI_3 (Iodoform)", "mark": "½"}],
    "ask": {"kind": "tiles", "device": "next-step", "prompt": "Tap the product that is the yellow precipitate B", "xp": 10,
     "options": [
      {"v": "salt", "t": "C_6H_5COONa", "say": [
        S("C_6H_5COONa sodium salt hai, water me dissolve rehta hai; tube three ka solid dekho, phir socho.",
          "सी सिक्स एच फ़ाइव सी ओ ओ एन ए सोडियम सॉल्ट है, वॉटर में डिज़ॉल्व रहता है, ट्यूब थ्री का सॉलिड देखो, फिर सोचो।",
          "C_6H_5COONa is a sodium salt and stays dissolved in water; look at the solid in tube three, think again.")]},
      {"v": "one", "t": "CH_3I", "say": [
        S("CH_3I me sirf ek iodine hai; I_2 teeno hydrogen replace karta hai, phir socho.",
          "सी एच थ्री आई में सिर्फ़ एक आयोडीन है, आई टू तीनों हाइड्रोजन रिप्लेस करता है, फिर सोचो।",
          "CH_3I has only one iodine; I_2 replaces all three hydrogens, think again.")]},
      {"v": "ok", "t": "CHI_3", "ok": True, "say": [
        S("Bilkul sahi!", "बिल्कुल सही!", "Exactly right!"),
        S("CHI_3 yaani iodoform; sodium salt dissolved rehta hai.",
          "सी एच आई थ्री यानी आयोडोफ़ॉर्म, सोडियम सॉल्ट डिज़ॉल्व्ड रहता है।",
          "CHI_3, that is iodoform; the sodium salt stays dissolved.")]}],
     "hint": [S("Precipitate wo product hai jo water me dissolve nahi hota.", "प्रेसिपिटेट वो प्रोडक्ट है, जो वॉटर में डिज़ॉल्व नहीं होता।", "A precipitate is the product that does not dissolve in water.")]}},
   {"id": "s04", "title": "C keeps seven carbons",
    "say": [
     S("C dekho: drastic oxidation ke baad acid me sirf 7 carbon hain, 8 nahi.",
       "सी देखो, ड्रास्टिक ऑक्सिडेशन के बाद, एसिड में सिर्फ़ सेवन कार्बन हैं, एट नहीं।",
       "Look at C: after drastic oxidation the acid has only 7 carbons, not 8."),
     S("Wahi CH_3 wala carbon nikalta hai: C hai C_6H_5–COOH, benzoic acid.",
       "वही सी एच थ्री वाला कार्बन निकलता है, सी है, सी सिक्स एच फ़ाइव सी ओ ओ एच, बेंज़ोइक एसिड।",
       "That same CH_3 carbon leaves: C is C_6H_5–COOH, benzoic acid.")],
    "board": [
     {"at": 0.15, "type": "show", "ids": ["t4", "r4"]},
     {"at": 0.7, "type": "show", "ids": ["q4"]},
     {"at": 1.5, "type": "write", "text": "C = C_6H_5–COOH (Benzoic acid)", "mark": "½"}]}]},
  {"id": "dnp", "title": "Reaction 1 · 2,4-DNP test", "scenes": [
   {"id": "s05", "title": "The C=N link",
    "say": [
     S("Ab teen reactions: pehli me 2,4-DNP ka amino end, A ke carbonyl group se judta hai.",
       "अब तीन रिएक्शन्स, पहली में टू फ़ोर डी एन पी का अमीनो एंड, ए के कार्बोनिल ग्रुप से जुड़ता है।",
       "Now the three reactions: in the first, the amino end of 2,4-DNP joins the carbonyl group of A."),
     S("Water nikalta hai aur C=N link banta hai; arrow par H^{+} likho.",
       "वॉटर निकलता है, और सी डबल बॉन्ड एन लिंक बनता है, एरो पर एच प्लस लिखो।",
       "Water leaves and a C=N link forms; write H^{+} on the arrow.")],
    "board": [
     {"at": 0, "type": "fig", "fig": "r1"},
     {"at": 0.08, "type": "write", "text": "Reactions :", "color": "navy"},
     {"at": 0.3, "type": "show", "ids": ["m1", "n1"]},
     {"at": 0.55, "type": "show", "ids": ["a1"]},
     {"at": 0.75, "type": "write", "wrap": True, "color": "blue", "mark": "½",
      # \u2060 (word joiner, invisible) after each dash inside a molecule: the line may break at "+" and at the arrow, never inside a formula
      "text": "C_6H_5COCH_3 + H_2N–\u2060NH–\u2060C_6H_3(NO_2)_2 \\to{H^{+}}{} C_6H_5C(CH_3)=N–\u2060NH–\u2060C_6H_3(NO_2)_2 + H_2O"},
     {"at": 1.2, "type": "show", "ids": ["m2", "n2"]}]}]},
  {"id": "iodo", "title": "Reaction 2 · iodoform test", "scenes": [
   {"id": "s06", "title": "How many I_2",
    "say": [
     S("Doosri reaction: A, I_2 aur NaOH se sodium benzoate aur CHI_3 banta hai.",
       "दूसरी रिएक्शन, ए, आई टू और एन ए ओ एच से, सोडियम बेंज़ोएट और सी एच आई थ्री बनता है।",
       "The second reaction: A with I_2 and NaOH gives sodium benzoate and CHI_3."),
     S("CH_3 ke teeno hydrogen, substitution se iodine bante hain.",
       "सी एच थ्री के तीनों हाइड्रोजन, सब्स्टिट्यूशन से आयोडीन बनते हैं।",
       "All three hydrogens of the CH_3 are replaced by iodine, by substitution."),
     S("To ek CHI_3 ke liye kitne I_2 molecules chahiye?",
       "तो एक सी एच आई थ्री के लिए, कितने आई टू मॉलिक्यूल्स चाहिए?",
       "So how many I_2 molecules does one CHI_3 need?")],
    "board": [
     {"at": 0, "type": "fig", "fig": "r2"},
     {"at": 0.2, "type": "show", "ids": ["m1", "n1"]},
     {"at": 0.4, "type": "show", "ids": ["a1"]},
     {"at": 0.6, "type": "show", "ids": ["m2", "n2"]},
     {"at": 2.2, "type": "status", "text": "A + ? I_2 + NaOH → C_6H_5COONa + CHI_3 + …", "tone": "blue"},
     {"at": "ok:0.3", "type": "write", "size": "sm", "color": "blue", "text": "–CH_3 → –CI_3 : substitution of 3 H by I"},
     {"at": "ok:1.2", "type": "status", "text": "3I_2 : 3 I in CHI_3 + 3 I in 3NaI", "tone": "green"}],
    "ask": {"kind": "tiles", "device": "compute", "prompt": "Tap the number of I_2 molecules that react with one molecule of A", "xp": 10,
     "options": [
      {"v": "one", "t": "1", "say": [
        S("Ek I_2 sirf ek hydrogen replace karta hai; CH_3 me teen hain, phir socho.",
          "एक आई टू सिर्फ़ एक हाइड्रोजन रिप्लेस करता है, सी एच थ्री में तीन हैं, फिर सोचो।",
          "One I_2 replaces only one hydrogen; the CH_3 has three, think again.")]},
      {"v": "ok", "t": "3", "ok": True, "say": [
        S("Shabaash!", "शाबाश!", "Well done!"),
        S("Har I_2 ka ek iodine carbon par, doosra NaI me: isliye 3I_2.",
          "हर आई टू का एक आयोडीन कार्बन पर, दूसरा एन ए आई में, इसलिए थ्री आई टू।",
          "One iodine of each I_2 goes to the carbon, the other into NaI: so 3I_2.")]},
      {"v": "half", "t": "{3/2}", "say": [
        S("Teen iodine atoms sahi; par har I_2 ka doosra iodine NaI banta hai, phir socho.",
          "तीन आयोडीन एटम्स सही, पर हर आई टू का दूसरा आयोडीन एन ए आई बनता है, फिर सोचो।",
          "Three iodine atoms is right; but the second iodine of each I_2 becomes NaI, think again.")]}],
     "hint": [S("Substitution me I_2 ka ek hi iodine carbon par jaata hai.", "सब्स्टिट्यूशन में, आई टू का एक ही आयोडीन कार्बन पर जाता है।", "In substitution only one iodine of each I_2 goes to the carbon.")]}},
   {"id": "s06b", "title": "The balanced line",
    "say": [
     S("Ab sodium gino: salt me ek, NaI me teen, isliye 4NaOH.",
       "अब सोडियम गिनो, सॉल्ट में एक, एन ए आई में तीन, इसलिए फ़ोर एन ए ओ एच।",
       "Now count the sodium: one in the salt, three in NaI, so 4NaOH."),
     S("Poori balanced equation: products me CHI_3, 3NaI aur 3H_2O.",
       "पूरी बैलेंस्ड इक्वेशन, प्रोडक्ट्स में सी एच आई थ्री, थ्री एन ए आई, और थ्री एच टू ओ।",
       "The full balanced equation: the products include CHI_3, 3NaI and 3H_2O.")],
    "board": [
     {"at": 0.5, "type": "write", "size": "sm", "color": "blue", "text": "Na : 1 + 3 = 4, so 4NaOH"},
     {"at": 1.2, "type": "write", "wrap": True, "color": "blue", "mark": "½",
      "text": "C_6H_5COCH_3 + 3I_2 + 4NaOH → C_6H_5COONa + CHI_3 + 3NaI + 3H_2O"}]}]},
  {"id": "oxid", "title": "Reaction 3 · drastic oxidation", "scenes": [
   {"id": "s07", "title": "The ring keeps one carbon",
    "say": [
     S("Teesri reaction: ketone easily oxidise nahi hota, isliye drastic oxidation chahiye.",
       "तीसरी रिएक्शन, कीटोन ईज़िली ऑक्सिडाइज़ नहीं होता, इसलिए ड्रास्टिक ऑक्सिडेशन चाहिए।",
       "The third reaction: a ketone is not oxidised easily, so it needs drastic oxidation."),
     S("KMnO_4, C=O aur CH_3 ke beech ka bond todta hai; ring par –COOH bachta hai.",
       "के एम एन ओ फ़ोर, सी डबल बॉन्ड ओ और सी एच थ्री के बीच का बॉन्ड तोड़ता है, रिंग पर सी ओ ओ एच बचता है।",
       "KMnO_4 breaks the bond between the C=O and the CH_3; –COOH stays on the ring."),
     S("Arrow par KMnO_4 likho: ye last half mark hai.",
       "एरो पर के एम एन ओ फ़ोर लिखो, ये लास्ट हाफ़ मार्क है।",
       "Write KMnO_4 on the arrow: this is the last half mark.")],
    "board": [
     {"at": 0, "type": "fig", "fig": "r3"},
     {"at": 0.2, "type": "show", "ids": ["m1", "n1"]},
     {"at": 1.1, "type": "show", "ids": ["a1"]},
     {"at": 1.4, "type": "show", "ids": ["cut", "cutg"]},
     {"at": 1.75, "type": "hide", "ids": ["cutg"]},
     {"at": 1.75, "type": "show", "ids": ["m2", "n2"]},
     {"at": 2.2, "type": "write", "text": "C_6H_5COCH_3 \\to{KMnO_4}{drastic oxidation} C_6H_5COOH", "color": "blue", "mark": "½"}]}]}],
 "remember": ["Yellow precipitate B is CHI_3, not the salt", "Iodoform equation : 3I_2 and 4NaOH"],
 "words": [
  ["2,4-DNP test", "2,4-Dinitrophenylhydrazine gives a precipitate with an aldehyde or a ketone (their C=O group).", "A gives this test."],
  ["Tollens' test", "Ammoniacal silver nitrate solution; aldehydes reduce it, ketones do not.", "The question says A does not give this test."],
  ["precipitate", "A solid that separates out of a solution.", "B is a yellow precipitate."],
  ["drastic oxidation", "Oxidation by a strong oxidising agent, such as KMnO_4, that breaks a carbon–carbon bond.", "This turns A into the acid C."],
  ["molecular formula", "The number of atoms of each element in one molecule.", "A is C_8H_8O and C is C_7H_6O_2."]],
 "end": {"title": "A, B, C and three reactions", "answer": True,
  "say": [
   S("Exam tip: yellow precipitate B me CHI_3 likho, sodium salt nahi.",
     "एग्ज़ाम टिप, येलो प्रेसिपिटेट बी में सी एच आई थ्री लिखो, सोडियम सॉल्ट नहीं।",
     "Exam tip: for the yellow precipitate B write CHI_3, not the sodium salt."),
   S("Aur iodoform equation balance karo: 3I_2 ke saath 4NaOH.",
     "और आयोडोफ़ॉर्म इक्वेशन बैलेंस करो, थ्री आई टू के साथ फ़ोर एन ए ओ एच।",
     "And balance the iodoform equation: 4NaOH with 3I_2.")],
  "remember_at": [0.4, 1.4]},
}

json.dump(lesson, open(os.path.join(D, "lesson.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote lesson.json")
