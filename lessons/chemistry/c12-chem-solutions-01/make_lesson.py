"""Writes lesson.json for c12-chem-solutions-01 (figures from fig_dimer.svg, fig_ions.svg, fig_s8.svg).

Rules version 2 (teachers' review, 21 December 2026): 5 marks = at most 240 s of voice and 4 asks.
Part (i)   ask 1 (within 20 s): what the acid molecules do in benzene; then the answer in two numbered points [1].
Part (ii)  ask 2: i for K2SO4 (tiles).  ask 3: mark a student's working (C not divided by V; °C in the formula).
           The guess of the osmotic pressure is gone: a far guess proved nothing and earned no mark.
Part (iii) ask 4: M_2 from ΔT_f = K_f × m (tiles: 256, or 2.56 with K_f and ΔT_f swapped, or 0.256 with w_1 left in grams);
           Sir then writes the formula, the working, x = 8 and the last line S_8 (dividing 256 by 32 is not an ask: the outsider test).
Every part ends with its marked exam lines, in the teachers' words.
"""
import json, os
D = os.path.dirname(os.path.abspath(__file__))

def S(hi, dev, en): return {"hi": hi, "dev": dev, "en": en}
def fig(name): return open(os.path.join(D, f"fig_{name}.svg"), encoding="utf-8").read().strip()

lesson = {
 "id": "c12-chem-solutions-01", "rules": 2, "class": 12, "subject": "Chemistry", "chapter": "Solutions",
 "pattern": "multi-step-numerical", "format": "case", "topic": "Van't Hoff factor in colligative numericals",
 "title": "Count the particles first", "marks": 5,
 "source": {"label": "Competency-based question · teachers' bank"},
 "style": {"hook": "common-mistake", "opening": "recall-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "recap-trap"},
 "question": {"text": "Answer the following :", "subs": [
  {"text": "(i) The value of van't Hoff factor for ethanoic acid [[benz|in benzene]] is found to be [[half|close to 0.5]]. [[expl|Explain]]. (1)"},
  {"text": "(ii) Determine the [[op|osmotic pressure]] of a solution prepared by dissolving [[w2|2.32 × 10^{−2} g]] of K_2SO_4 in [[vol|2 L of solution]] at [[temp|25 °C]], assuming that K_2SO_4 is [[diss|completely dissociated]]. ([[rr|R = 0.082 L atm K^{−1} mol^{−1}]], Molar mass of K_2SO_4 = [[mm|174 g mol^{−1}]]) (2)"},
  {"text": "(iii) When [[ws|25.6 g]] of sulphur was dissolved in [[wb|1000 g of benzene]], the freezing point was [[dt|lowered by 0.512 K]]. Calculate the [[mf|molecular formula of sulphur (S_x)]]. (K_f for benzene = [[kf|5.12 K kg mol^{−1}]], Atomic mass of sulphur = [[am|32 g mol^{−1}]]) (2)"}]},
 "hook": {"title": "Class 12 · Solutions · 5 marks",
          "text": "Three parts, five marks. Each part has one place where the mark is usually lost."},
 "intro": [S("Paanch marks, teen parts, aur ek hi idea: particles.", "पाँच मार्क्स, तीन पार्ट्स, और एक ही आइडिया, पार्टिकल्स।", "Five marks, three parts, and one idea: particles.")],
 "figures": {"dimer": fig("dimer"), "ions": fig("ions"), "s8": fig("s8")},
 "parts": [
  {"key": "i", "label": "(i)", "title": "Why i is close to 0.5", "marks": 1},
  {"key": "ii", "label": "(ii)", "title": "Osmotic pressure of the solution", "marks": 2},
  {"key": "iii", "label": "(iii)", "title": "Molecular formula of sulphur", "marks": 2}],
 "sections": [
  # ------------------------------------------------------------------ part (i)
  {"id": "p1", "part": "i", "title": "(i) Why close to 0.5?", "scenes": [
   {"id": "s01", "title": "What i counts",
    "say": [
     S("Part one: benzene me ethanoic acid ka van't Hoff factor sirf 0.5 aaya.",
       "पार्ट वन, बेंज़ीन में एथेनोइक एसिड का वांट हॉफ़ फ़ैक्टर सिर्फ़ ज़ीरो पॉइंट फ़ाइव आया।",
       "Part one: the van't Hoff factor of ethanoic acid in benzene came out at only 0.5."),
     S("i yaani particles after dissolving, divided by particles before.",
       "आई यानी, पार्टिकल्स आफ़्टर डिज़ॉल्विंग, डिवाइडेड बाय पार्टिकल्स बिफ़ोर।",
       "i is the particles after dissolving, divided by the particles before."),
     S("i 1 se kam hai: benzene me acid ke molecules kya karte hain?",
       "आई वन से कम है, बेंज़ीन में एसिड के मॉलिक्यूल्स क्या करते हैं?",
       "i is less than 1: what do the acid molecules do in benzene?")],
    "board": [
     {"at": 0, "type": "fig", "fig": "dimer", "size": "s"},
     {"at": 0, "type": "question", "only": 0},
     {"at": 0.2, "type": "show", "ids": ["m1"]},
     {"at": 0.3, "type": "mark", "target": "benz", "style": "underline"},
     {"at": 0.75, "type": "mark", "target": "half", "style": "underline"},
     {"at": 0.9, "type": "mark", "target": "expl", "style": "highlight"},
     {"at": 1.2, "type": "note", "title": "van't Hoff factor, i", "lines": ["i = {particles after/particles before}"]},
     {"at": 2.3, "type": "pulse", "ids": ["m1"]},
     {"at": "ok:1.1", "type": "show", "ids": ["m2"]},
     {"at": "ok:1.3", "type": "show", "ids": ["hb"]},
     {"at": "ok:1.75", "type": "show", "ids": ["lbl"]},
     {"at": "ok:1.9", "type": "write", "size": "sm", "color": "navy", "text": "after, before : association or dissociation"}],
    "ask": {"kind": "mcq", "device": "why", "prompt": "i = 0.5 : tap what ethanoic acid molecules do in benzene", "xp": 10,
     "options": [
      {"v": "ion", "t": "Ionise, as a weak acid does", "say": [
        S("Ionise hone par particles increase hote hain, i 1 se upar jaata; phir socho.",
          "आयनाइज़ होने पर पार्टिकल्स इनक्रीज़ होते हैं, आई वन से ऊपर जाता, फिर सोचो।",
          "On ionising the particles increase, so i would go above 1; think again.")]},
      {"v": "dim", "t": "Form dimers through hydrogen bonds", "ok": True, "say": [
        S("Sahi pakda!", "सही पकड़ा!", "Well caught!"),
        S("Do molecules hydrogen bonds se judkar ek dimer banate hain: particles half.",
          "दो मॉलिक्यूल्स हाइड्रोजन बॉन्ड्स से जुड़कर एक डाइमर बनाते हैं, पार्टिकल्स हाफ़।",
          "Two molecules join through hydrogen bonds into one dimer: the particles halve.")]},
      {"v": "cov", "t": "Form dimers through covalent bonds", "say": [
        S("Dimer sahi hai; par do molecules ke beech covalent bond nahi banta, phir socho.",
          "डाइमर सही है, पर दो मॉलिक्यूल्स के बीच कोवैलेंट बॉन्ड नहीं बनता, फिर सोचो।",
          "A dimer is right; but no covalent bond forms between the two molecules, think again.")]}],
     "hint": [S("i 1 se kam hai: particles kam kaise ho sakte hain?", "आई वन से कम है, पार्टिकल्स कम कैसे हो सकते हैं?", "i is less than 1: how can the particles become fewer?")]}},
   {"id": "s02", "title": "The answer for (i)",
    "say": [
     S("Benzene non-polar hai, isliye acid ke –COOH groups aapas me hydrogen bond banate hain.",
       "बेंज़ीन नॉन पोलर है, इसलिए एसिड के सी ओ ओ एच ग्रुप्स, आपस में हाइड्रोजन बॉन्ड बनाते हैं।",
       "Benzene is non-polar, so the –COOH groups of the acid hydrogen-bond with each other."),
     S("Exam me point one: association se dimers, isliye solute particles nearly half.",
       "एग्ज़ाम में पॉइंट वन, एसोसिएशन से डाइमर्स, इसलिए सॉल्यूट पार्टिकल्स नियरली हाफ़।",
       "In the exam, point one: association into dimers, so the solute particles are nearly half."),
     S("Point two, hence wali line: van't Hoff factor close to 0.5; dono points, 1 mark.",
       "पॉइंट टू, हेंस वाली लाइन, वांट हॉफ़ फ़ैक्टर क्लोज़ टू ज़ीरो पॉइंट फ़ाइव, दोनों पॉइंट्स, वन मार्क।",
       "Point two, the 'hence' line: the van't Hoff factor is close to 0.5; the two points make 1 mark.")],
    "board": [
     {"at": 0.6, "type": "pulse", "ids": ["hb"]},
     {"at": 1.15, "type": "point", "n": "1.", "text": "Ethanoic acid molecules associate in benzene to form dimers through hydrogen bonding, so the number of solute particles is reduced to nearly half.", "mark": "½"},
     {"at": 2.2, "type": "point", "n": "2.", "text": "Hence, the van't Hoff factor is close to 0.5.", "mark": "½"}]}]},
  # ------------------------------------------------------------------ part (ii)
  {"id": "p2", "part": "ii", "title": "(ii) Osmotic pressure", "scenes": [
   {"id": "s03", "title": "Given, then count the ions",
    "say": [
     S("Part two: K_2SO_4 ke solution ka osmotic pressure nikalna hai.",
       "पार्ट टू, के टू एस ओ फ़ोर के सॉल्यूशन का ऑस्मोटिक प्रेशर निकालना है।",
       "Part two: find the osmotic pressure of the K_2SO_4 solution."),
     S("Pehle Given likho: w, M, V, T aur R, units ke saath.",
       "पहले गिवन लिखो, डब्ल्यू, एम, वी, टी और आर, यूनिट्स के साथ।",
       "First write the Given: w, M, V, T and R, with their units."),
     S("Completely dissociated: har K_2SO_4 apne ions me toot jaata hai.",
       "कम्प्लीटली डिसोसिएटेड, हर के टू एस ओ फ़ोर, अपने आयन्स में टूट जाता है।",
       "Completely dissociated: every K_2SO_4 breaks into its ions."),
     S("To ek K_2SO_4 se kitne particles bante hain?", "तो एक के टू एस ओ फ़ोर से कितने पार्टिकल्स बनते हैं?", "So how many particles does one K_2SO_4 give?")],
    "board": [
     {"at": 0, "type": "fig", "fig": "ions", "size": "s"},
     {"at": 0, "type": "question", "only": 1},
     {"at": 0.2, "type": "show", "ids": ["bk", "salt"]},
     {"at": 0.3, "type": "show", "ids": ["vol"]},
     {"at": 0.7, "type": "mark", "target": "op", "style": "highlight"},
     {"at": 1.15, "type": "mark", "target": "w2", "style": "underline"},
     {"at": 1.25, "type": "mark", "target": "vol", "style": "underline"},
     {"at": 1.35, "type": "given", "given": ["w = 2.32 × 10^{−2} g", "M = 174 g mol^{−1}", "V = 2 L", "T = 25 °C", "R = 0.082 L\u00a0atm\u00a0K^{−1}\u00a0mol^{−1}"], "asked": ["osmotic pressure, π"]},
     {"at": 1.45, "type": "mark", "target": "mm", "style": "underline"},
     {"at": 1.55, "type": "mark", "target": "rr", "style": "underline"},
     {"at": 1.65, "type": "show", "ids": ["th", "tC"]},
     {"at": 1.7, "type": "mark", "target": "temp", "style": "underline"},
     {"at": 2.1, "type": "mark", "target": "diss", "style": "underline"},
     {"at": 2.5, "type": "pulse", "ids": ["salt"]},
     {"at": 3.3, "type": "pulse", "ids": ["salt"]},
     {"at": "ok:1.1", "type": "swap", "hide": ["salt"], "show": ["ions"]},
     {"at": "ok:1.3", "type": "write", "color": "blue", "text": "K_2SO_4 → 2K^{+} + SO_4^{2−} , so i = 3", "answer": True},
     {"at": "ok:1.8", "type": "show", "ids": ["lbl"]}],
    "ask": {"kind": "tiles", "device": "compute", "prompt": "Tap the number of particles one K_2SO_4 gives in water", "xp": 10,
     "options": [
      {"v": "two", "t": "2", "say": [
        S("Tumne ions ke types gine; formula me K ka subscript dekho, phir socho.",
          "तुमने आयन्स के टाइप्स गिने, फ़ॉर्मूले में के का सबस्क्रिप्ट देखो, फिर सोचो।",
          "You counted the kinds of ions; look at the subscript of K in the formula, think again.")]},
      {"v": "three", "t": "3", "ok": True, "say": [
        S("Ekdum sahi!", "एकदम सही!", "Exactly right!"),
        S("Do K^{+}, ek sulphate ion: teen ions, isliye i equal to 3.",
          "दो के प्लस, एक सल्फ़ेट आयन, तीन आयन्स, इसलिए आई इक्वल टू थ्री।",
          "Two K^{+} and one sulphate ion: three ions, so i = 3.")]},
      {"v": "seven", "t": "7", "say": [
        S("Tumne atoms gin liye; sulphate ek hi ion ki tarah rehta hai, phir socho.",
          "तुमने एटम्स गिन लिए, सल्फ़ेट एक ही आयन की तरह रहता है, फिर सोचो।",
          "You counted atoms; sulphate stays together as one ion, think again.")]}],
     "hint": [S("Ions likho: K ke kitne ions, aur sulphate ke kitne?", "आयन्स लिखो, के के कितने आयन्स, और सल्फ़ेट के कितने?", "Write the ions: how many of K, and how many of sulphate?")]}},
   {"id": "s04", "title": "Formula, then be the examiner",
    "say": [
     S("Formula: π equal to i, into w by M, into 1 by V, into R T.",
       "फ़ॉर्मूला, पाई इक्वल टू आई, इनटू डब्ल्यू बाय एम, इनटू वन बाय वी, इनटू आर टी।",
       "The formula: π = i × w/M × 1/V × RT."),
     S("Ek student ne aage ki teen lines aise likhi hain.", "एक स्टूडेंट ने आगे की तीन लाइन्स ऐसे लिखी हैं।", "A student wrote the next three lines like this."),
     S("Examiner bano: kaun si line sahi hai, aur kaun si galat?", "एग्ज़ामिनर बनो, कौन सी लाइन सही है, और कौन सी ग़लत?", "Be the examiner: which line is right, and which is wrong?")],
    "board": [
     {"at": 0, "type": "write", "color": "blue", "text": "Formula : π = i × {w/M} × {1/V} × RT", "mark": "½"},
     {"at": "ok:1.2", "type": "write", "size": "sm", "color": "blue", "text": "C = {n/V} , in mol L^{−1} ; T in kelvin"},
     {"at": "ok:1.6", "type": "swap", "hide": ["tC"], "show": ["tK"]},
     {"at": 1.3, "type": "copy", "lines": ["n = {w/M} = 1.333 × 10^{−4} mol", "C = 1.333 × 10^{−4} mol L^{−1}", "π = 3 × C × 0.082 × 25"]}],
    "ask": {"kind": "examine", "device": "be-the-examiner", "prompt": "Tap ✓ or ✗ on each line of the student's working", "xp": 10,
     "lines": [
      {"ok": True, "say": [
        S("n equal to w by M hi hai, values Given se aayi hain; phir socho.",
          "एन इक्वल टू डब्ल्यू बाय एम ही है, वैल्यूज़ गिवन से आई हैं, फिर सोचो।",
          "n = w/M is correct, and the values come from the Given; think again.")]},
      {"ok": False, "say": [
        S("C per litre hota hai; Given me V equal to 2 L dekho, phir socho.",
          "सी पर लीटर होता है, गिवन में वी इक्वल टू टू लीटर देखो, फिर सोचो।",
          "C is per litre; look at V = 2 L in the Given, think again.")]},
      {"ok": False, "say": [
        S("Formula me T kelvin me jaata hai; Given ki T wali line dekho, phir socho.",
          "फ़ॉर्मूले में टी केल्विन में जाता है, गिवन की टी वाली लाइन देखो, फिर सोचो।",
          "T goes into the formula in kelvin; look at the T line of the Given, think again.")]}],
     "ok_say": [
      S("Zabardast!", "ज़बरदस्त!", "Great!"),
      S("C me 2 litre se divide, aur T kelvin me: yahin marks kat-te hain.",
        "सी में टू लीटर से डिवाइड, और टी केल्विन में, यहीं मार्क्स कटते हैं।",
        "Divide by the 2 litres for C, and T in kelvin: this is where marks are lost.")],
     "hint": [S("Har line ko Given ke V aur T se milao.", "हर लाइन को गिवन के वी और टी से मिलाओ।", "Check each line against V and T in the Given.")]}},
   {"id": "s05", "title": "Working and answer",
    "say": [
     S("Sahi working: n ko 2 litre se divide karo, to C milta hai.",
       "सही वर्किंग, एन को टू लीटर से डिवाइड करो, तो सी मिलता है।",
       "The right working: divide n by the 2 litres to get C."),
     S("Ab i, C, R aur T ki values formula me rakho.", "अब आई, सी, आर और टी की वैल्यूज़ फ़ॉर्मूले में रखो।", "Now put the values of i, C, R and T into the formula."),
     S("π aata hai 4.89 into 10 power minus 3 atm.", "पाई आता है, फ़ोर पॉइंट एट नाइन इनटू टेन पावर माइनस थ्री ए टी एम।", "π comes to 4.89 × 10^{−3} atm."),
     S("Therefore wali line unit ke saath: half mark, aur values wali line par bhi half.",
       "देयरफ़ोर वाली लाइन यूनिट के साथ, हाफ़ मार्क, और वैल्यूज़ वाली लाइन पर भी हाफ़।",
       "The 'therefore' line with its unit: half a mark, and the values line earns half too.")],
    "board": [
     {"at": 0, "type": "write", "color": "blue", "text": "n = {2.32 × 10^{−2}/174} = 1.333 × 10^{−4} mol", "answer": True},
     {"at": 0.6, "type": "pulse", "ids": ["vol"]},
     {"at": 0.7, "type": "write", "color": "blue", "text": "C = {1.333 × 10^{−4}/2} = 6.67 × 10^{−5} mol\u00a0L^{−1}", "mark": "½"},
     {"at": 1.15, "type": "write", "size": "sm", "color": "blue", "text": "T = 25 + 273 = 298 K", "answer": True},
     {"at": 1.3, "type": "pulse", "ids": ["tK"]},
     # T3 (teachers, 22 Dec 2026): marks on the working. Part (ii), 2 marks: formula ½, C ½, the values in the formula ½, the answer with unit ½
     {"at": 1.4, "type": "write", "color": "blue", "text": "π = 3 × 6.67 × 10^{−5} × 0.082 × 298", "answer": True, "mark": "½"},
     {"at": 2.3, "type": "write", "color": "blue", "indent": 1, "text": "= 4.89 × 10^{−3} atm", "answer": True},
     {"at": 3.15, "type": "write", "wrap": True, "color": "green", "mark": "½",
      "text": "∴ Osmotic pressure of the solution =\u00a04.89\u00a0×\u00a010^{−3}\u00a0atm"}]}]},
  # ------------------------------------------------------------------ part (iii)
  {"id": "p3", "part": "iii", "title": "(iii) The formula of sulphur", "scenes": [
   {"id": "s06", "title": "Molar mass of sulphur",
    "say": [
     S("Part three: sulphur benzene me, aur freezing point 0.512 K lowered.",
       "पार्ट थ्री, सल्फ़र बेंज़ीन में, और फ़्रीज़िंग पॉइंट, ज़ीरो पॉइंट फ़ाइव वन टू केल्विन लोअर्ड।",
       "Part three: sulphur in benzene, and the freezing point lowered by 0.512 K."),
     S("Relation yaad karo: ΔT_f equal to K_f into m, jahan m molality hai.",
       "रिलेशन याद करो, डेल्टा टी एफ़ इक्वल टू के एफ़ इनटू एम, जहाँ एम मोलैलिटी है।",
       "Recall the relation: ΔT_f = K_f × m, where m is the molality."),
     S("Molality ke andar hi sulphur ka molar mass, M_2, hai.",
       "मोलैलिटी के अंदर ही सल्फ़र का मोलर मास, एम टू, है।",
       "The molar mass of sulphur, M_2, sits inside the molality."),
     S("To M_2 ka formula kaise banega?", "तो एम टू का फ़ॉर्मूला कैसे बनेगा?", "So how is the formula for M_2 built?")],
    "board": [
     {"at": 0, "type": "fig", "fig": "s8"},
     {"at": 0, "type": "question", "only": 2},
     {"at": 0.15, "type": "show", "ids": ["bk3"]},
     {"at": 0.3, "type": "mark", "target": "ws", "style": "underline"},
     {"at": 0.4, "type": "mark", "target": "wb", "style": "underline"},
     {"at": 0.6, "type": "show", "ids": ["drop"]},
     {"at": 0.7, "type": "mark", "target": "dt", "style": "underline"},
     {"at": 0.75, "type": "mark", "target": "mf", "style": "highlight"},
     {"at": 0.8, "type": "mark", "target": "kf", "style": "underline"},
     {"at": 0.85, "type": "mark", "target": "am", "style": "underline"},
     {"at": 0.9, "type": "given", "given": ["w_2 = 25.6 g", "w_1 = 1000 g", "ΔT_f = 0.512 K", "K_f = 5.12 K kg mol^{−1}"], "asked": ["x in S_x"]},
     {"at": 1.4, "type": "write", "size": "sm", "color": "blue", "text": "ΔT_f = K_f × m (m : molality)"},
     {"at": 2.4, "type": "pulse", "ids": ["bk3"]},
     {"at": "ok:1.2", "type": "write", "color": "blue", "text": "Formula : M_2 = {K_f × w_2 × 1000/ΔT_f × w_1}", "mark": "½"}],
    "ask": {"kind": "sort", "device": "choose-formula", "prompt": "M_2 is a fraction : tap a term, then Top or Bottom", "xp": 10,
     "bins": ["Top", "Bottom"],
     "cards": [
      {"t": "w_1 (benzene)", "bin": 1, "say": [
        S("w_1 solvent hai; molality per kilogram solvent hoti hai, to w_1 neeche, phir socho.",
          "डब्ल्यू वन सॉल्वेंट है, मोलैलिटी पर किलोग्राम सॉल्वेंट होती है, तो डब्ल्यू वन नीचे, फिर सोचो।",
          "w_1 is the solvent; molality is per kilogram of solvent, so w_1 goes below, think again.")]},
      {"t": "K_f", "bin": 0, "say": [
        S("m equal to ΔT_f by K_f hai; M_2 me m neeche jaata hai, phir socho.",
          "एम इक्वल टू डेल्टा टी एफ़ बाय के एफ़ है, एम टू में एम नीचे जाता है, फिर सोचो।",
          "m = ΔT_f / K_f; in M_2 the m goes below, think again.")]},
      {"t": "1000", "bin": 0, "say": [
        S("w_1 gram me hai; use kilogram banane wala 1000 upar aata hai, phir socho.",
          "डब्ल्यू वन ग्राम में है, उसे किलोग्राम बनाने वाला थाउज़ेंड ऊपर आता है, फिर सोचो।",
          "w_1 is in grams; the 1000 that turns it into kilograms goes on top, think again.")]},
      {"t": "ΔT_f", "bin": 1, "say": [
        S("Relation dekho: ΔT_f m ke upar hai, aur m M_2 ke neeche; phir socho.",
          "रिलेशन देखो, डेल्टा टी एफ़ एम के ऊपर है, और एम, एम टू के नीचे, फिर सोचो।",
          "Look at the relation: ΔT_f is on top in m, and m is below in M_2; think again.")]},
      {"t": "w_2 (sulphur)", "bin": 0, "say": [
        S("Molar mass yaani mass by moles; w_2 solute ka mass hai, phir socho.",
          "मोलर मास यानी मास बाय मोल्स, डब्ल्यू टू सॉल्यूट का मास है, फिर सोचो।",
          "Molar mass is mass over moles; w_2 is the mass of the solute, think again.")]}],
     "ok_say": [
      S("Wah, sahi!", "वाह, सही!", "Yes, right!"),
      S("K_f, w_2 aur 1000 upar; ΔT_f aur w_1 neeche.",
        "के एफ़, डब्ल्यू टू और थाउज़ेंड ऊपर, डेल्टा टी एफ़ और डब्ल्यू वन नीचे।",
        "K_f, w_2 and 1000 on top; ΔT_f and w_1 below.")],
     "hint": [S("Molality likho: solute ke moles, divided by solvent ke kilograms.",
                "मोलैलिटी लिखो, सॉल्यूट के मोल्स, डिवाइडेड बाय सॉल्वेंट के किलोग्राम्स।",
                "Write the molality: moles of solute divided by kilograms of solvent.")]}},
   {"id": "s07", "title": "End at what is asked",
    "say": [
     S("Values rakho: thousands cancel, aur M_2 aata hai 256 gram per mole.",
       "वैल्यूज़ रखो, थाउज़ेंड्स कैंसल, और एम टू आता है, टू फ़िफ़्टी सिक्स ग्राम पर मोल।",
       "Put in the values: the thousands cancel, and M_2 comes to 256 g mol^{−1}."),
     S("Par poocha formula S_x hai: ek S atom 32 ka hai.",
       "पर पूछा फ़ॉर्मूला एस एक्स है, एक एस एटम थर्टी टू का है।",
       "But the formula S_x is asked: one S atom is 32."),
     S("32 into x equal to 256, to x equal to 8.",
       "थर्टी टू इनटू एक्स इक्वल टू टू फ़िफ़्टी सिक्स, तो एक्स इक्वल टू एट।",
       "32 × x = 256, so x = 8."),
     S("Last line formula me likho: molecular formula of sulphur, S_8, 1 mark.",
       "लास्ट लाइन फ़ॉर्मूले में लिखो, मॉलिक्यूलर फ़ॉर्मूला ऑफ़ सल्फ़र, एस एट, वन मार्क।",
       "Write the last line as a formula: molecular formula of sulphur, S_8, 1 mark."),
     S("256 par ruk gaye, to ye mark gaya.", "टू फ़िफ़्टी सिक्स पर रुक गए, तो ये मार्क गया।", "Stop at 256, and this mark is gone.")],
    "board": [
     {"at": 0, "type": "write", "color": "blue", "text": "M_2 = {5.12 × 25.6 × 1000/0.512 × 1000} = 256\u00a0g\u00a0mol^{−1}", "mark": "½"},
     {"at": 1.2, "type": "write", "size": "sm", "color": "red", "text": "Asked : formula S_x, not just M_2"},
     {"at": 1.5, "type": "show", "ids": ["zoom", "q"]},
     {"at": 2.15, "type": "write", "wrap": True, "color": "blue", "text": "For S_x : 32 × x = 256 , so x\u00a0=\u00a0{256/32}\u00a0=\u00a08", "answer": True},
     {"at": 2.7, "type": "swap", "hide": ["q"], "show": ["ring", "atoms"]},
     {"at": 2.9, "type": "show", "ids": ["lbl"]},
     {"at": 3.3, "type": "write", "color": "green", "text": "∴ Molecular formula of sulphur =\u00a0S_8", "mark": "1"},
     {"at": 4.3, "type": "pulse", "ids": ["lbl"]}]}]}],
 "remember": ["Count the particles first : i = 0.5, i = 3", "π = iCRT : C in mol L^{−1}, T in K", "End at what is asked : S_8, not 256"],
 "words": [
  ["van't Hoff factor (i)", "Moles of particles after association or dissociation ÷ moles of particles before it.", "Part (i) is about why it is close to 0.5; part (ii) needs it for K_2SO_4."],
  ["completely dissociated", "Every formula unit of the solute has split into its ions.", "Part (ii) says this about K_2SO_4."],
  ["osmotic pressure (π)", "The extra pressure on a solution that just stops the solvent flowing in through a semipermeable membrane.", "Part (ii) asks for it."],
  ["K_f", "The freezing point depression constant (molal depression constant) of a solvent.", "5.12 K kg mol^{−1} for benzene in part (iii)."],
  ["molecular formula", "Which atoms, and how many of each, make one molecule.", "Part (iii) asks for it as S_x."]],
 "end": {"title": "Count the particles first", "answer": True,
  "say": [
   S("Yaad rakho: pehle particles gino, phir formula lagao.", "याद रखो, पहले पार्टिकल्स गिनो, फिर फ़ॉर्मूला लगाओ।", "Remember: count the particles first, then apply the formula."),
   S("Aur answer wahin khatam karo jo poocha hai: S_8, sirf 256 nahi.",
     "और आंसर वहीं ख़त्म करो जो पूछा है, एस एट, सिर्फ़ टू फ़िफ़्टी सिक्स नहीं।",
     "And end the answer at what is asked: S_8, not just 256.")],
  "remember_at": [0.3, 0.75, 1.5]},
}

json.dump(lesson, open(os.path.join(D, "lesson.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote lesson.json")
