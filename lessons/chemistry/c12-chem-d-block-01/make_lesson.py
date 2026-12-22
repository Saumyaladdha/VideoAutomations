"""Writes lesson.json for c12-chem-d-block-01 (the figure comes from fig_tube.svg: run fig_tube.py first).

Rules version 2 (teachers' review, 21 December 2026): 1 mark = at most 75 s of voice and 2 asks.
One ask (within 20 s): the paper's own four options, with the paper's letters. Before it Sir tells only the story (the pour, the colour, the drops);
that orange is dichromate, that it forms in acid, and so which liquid, is the student's step. The NCERT line on pH opens the proof
(the outsider test: nobody who has not studied the chapter can answer it from the screen). Sir then writes the exam answer.
The old gap-in-the-equation ask was removed: after the option is known it only needed counting atoms.
"""
import json, os
D = os.path.dirname(os.path.abspath(__file__))

def S(hi, dev, en): return {"hi": hi, "dev": dev, "en": en}
def fig(n): return open(os.path.join(D, f"fig_{n}.svg"), encoding="utf-8").read().strip()

# the teachers' model answer, word for word (question.json → model_answer)
L1 = "The yellow chromate ion changes to the orange dichromate ion when the solution is acidified :"
L2 = "2CrO_4^{2−} + 2H^{+} → Cr_2O_7^{2−} + H_2O"
L3 = "∴ The liquid present must supply H^{+} ions, i.e. it is HCl solution."
L4 = "Answer : (D) HCl solution"
TRAP = "Not (B) : methyl orange gives no H^{+}"      # the trap, once, in red, after the copy

OPTIONS = ["(A) Sodium hydrogen carbonate solution", "(B) Methyl orange solution", "(C) Sodium hydroxide solution", "(D) HCl solution"]

lesson = {
 "id": "c12-chem-d-block-01", "rules": 2, "class": 12, "subject": "Chemistry",
 "chapter": "The d- and f-Block Elements", "topic": "Chromate and dichromate",
 "title": "Yellow turned orange", "marks": 1,
 "pattern": "situation-application", "format": "mcq",
 "source": {"label": "Competency-based question · teachers' bank"},
 "style": {"hook": "trap", "opening": "read-and-mark", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "recap-trap"},
 "question": {
  "text": "While doing qualitative analysis in the chemistry lab, Abhishek added [[yel|yellow coloured potassium chromate solution]] into a test tube. He was surprised to see the colour of the solution [[org|changing immediately to orange]]. He realised that the test tube was [[dirty|not clean and contained a few drops of some liquid]]. Which of the following substances is [[ask|most likely to be present in the test tube]] before adding potassium chromate solution ?",
  "options": OPTIONS},
 "hook": {"title": "Class 12 · The d- and f-Block Elements · 1 mark",
          "text": "Yellow went in, orange came out. The colour tells you which liquid was in the tube."},
 "intro": [S("Ek mark ka question: yahan colour hi clue hai.", "एक मार्क का क्वेश्चन, यहाँ कलर ही क्लू है।", "A one-mark question: here the colour is the clue.")],
 "figures": {"tube": fig("tube")},
 "sections": [
  {"id": "change", "title": "Yellow to orange", "scenes": [
   {"id": "s01", "title": "Which liquid was in the tube?",
    "say": [
     S("Abhishek ne tube me yellow potassium chromate daala, aur colour turant orange.",
       "अभिषेक ने ट्यूब में यलो पोटैशियम क्रोमेट डाला, और कलर तुरंत ऑरेंज।",
       "Abhishek poured yellow potassium chromate into the tube, and the colour turned orange at once."),
     S("Tube me pehle se kuch drops the.", "ट्यूब में पहले से कुछ ड्रॉप्स थे।", "A few drops were already in the tube."),
     S("To un drops me kaun sa liquid tha?", "तो उन ड्रॉप्स में कौन सा लिक्विड था?", "So which liquid were those drops?")],
    "board": [
     {"at": 0, "type": "fig", "fig": "tube"},
     {"at": 0, "type": "show", "ids": ["name", "tube"]},
     {"at": 0.05, "type": "question", "label": "Competency-based question", "sub": "1 mark"},
     {"at": 0.3, "type": "show", "ids": ["bottle"]},
     {"at": 0.4, "type": "mark", "target": "yel", "style": "underline"},
     {"at": 0.45, "type": "show", "ids": ["pour", "st1", "ion1"]},
     {"at": 0.8, "type": "swap", "hide": ["st1", "ion1", "pour"], "show": ["st2"]},
     {"at": 0.85, "type": "mark", "target": "org", "style": "underline"},
     {"at": 1.2, "type": "mark", "target": "dirty", "style": "underline"},
     {"at": 1.4, "type": "show", "ids": ["drops", "q"]},
     {"at": 1.7, "type": "mark", "target": "ask", "style": "highlight"},
     {"at": 2.5, "type": "pulse", "ids": ["q"]},
     {"at": "ok:1.1", "type": "show", "ids": ["ion2"]},
     {"at": "ok:1.15", "type": "swap", "hide": ["q"], "show": ["hplus"]},
     {"at": "ok:1.3", "type": "pulse", "ids": ["drops", "hplus"]}],
    "ask": {"kind": "mcq", "paper": True, "device": "why", "prompt": "Tap the liquid that was in the test tube", "xp": 10,
     "options": [
      {"v": "a", "t": OPTIONS[0], "say": [
        S("Sodium hydrogen carbonate ka solution basic hai; basic me chromate yellow hi rehta hai, phir socho.",
          "सोडियम हाइड्रोजन कार्बोनेट का सॉल्यूशन बेसिक है, बेसिक में क्रोमेट यलो ही रहता है, फिर सोचो।",
          "A solution of sodium hydrogen carbonate is basic; in a base chromate stays yellow, think again.")]},
      {"v": "b", "t": OPTIONS[1], "say": [
        S("Methyl orange sirf indicator hai; ye chromate ko dichromate nahi banata, phir socho.",
          "मिथाइल ऑरेंज सिर्फ़ इंडिकेटर है, ये क्रोमेट को डाइक्रोमेट नहीं बनाता, फिर सोचो।",
          "Methyl orange is only an indicator; it does not turn chromate into dichromate, think again.")]},
      {"v": "c", "t": OPTIONS[2], "say": [
        S("Sodium hydroxide OH^{−} deta hai; OH^{−} se dichromate wapas yellow chromate banta hai, phir socho.",
          "सोडियम हाइड्रॉक्साइड, ओ एच माइनस देता है, ओ एच माइनस से डाइक्रोमेट वापस यलो क्रोमेट बनता है, फिर सोचो।",
          "Sodium hydroxide supplies OH^{−}; with OH^{−} dichromate goes back to yellow chromate, think again.")]},
      {"v": "d", "t": OPTIONS[3], "ok": True, "say": [
        S("Bilkul!", "बिल्कुल!", "Exactly!"),
        S("Acid me yellow chromate, orange dichromate banta hai: option D, HCl solution.",
          "एसिड में यलो क्रोमेट, ऑरेंज डाइक्रोमेट बनता है, ऑप्शन डी, एच सी एल सॉल्यूशन।",
          "In acid, yellow chromate becomes orange dichromate: option (D), HCl solution.")]}],
     "hint": [S("Orange dichromate ka colour hai; chromate kis medium me dichromate banta hai?",
                "ऑरेंज डाइक्रोमेट का कलर है, क्रोमेट किस मीडियम में डाइक्रोमेट बनता है?",
                "Orange is the colour of dichromate; in which medium does chromate become dichromate?")]}}]},
  {"id": "copy", "title": "The answer in the exam", "scenes": [
   {"id": "s02", "title": "The reason and the equation",
    "say": [
     S("NCERT: chromate aur dichromate interconvertible hain, pH ke hisaab se.",
       "एन सी ई आर टी, क्रोमेट और डाइक्रोमेट इंटरकन्वर्टिबल हैं, पी एच के हिसाब से।",
       "NCERT: chromate and dichromate are interconvertible, depending upon the pH."),
     S("Exam ka answer: acidify karne par yellow chromate ion, orange dichromate ion banta hai.",
       "एग्ज़ाम का आंसर, एसिडिफ़ाई करने पर यलो क्रोमेट आयन, ऑरेंज डाइक्रोमेट आयन बनता है।",
       "The exam answer: on acidifying, the yellow chromate ion becomes the orange dichromate ion."),
     S("Equation: do chromate ions aur do H^{+} se, ek dichromate ion aur water.",
       "इक्वेशन, दो क्रोमेट आयन्स और दो एच प्लस से, एक डाइक्रोमेट आयन और वॉटर।",
       "The equation: two chromate ions and two H^{+} give one dichromate ion and water.")],
    "board": [
     {"at": 0.4, "type": "write", "size": "sm", "color": "navy", "text": "CrO_4^{2−} and Cr_2O_7^{2−} interconvert : depends on pH"},
     {"at": 1.25, "type": "write", "wrap": True, "color": "blue", "text": L1},
     {"at": 2.15, "type": "write", "color": "blue", "text": L2}]},
   {"id": "s03", "title": "The answer line",
    "say": [
     S("Copy me therefore wali line: liquid ne H^{+} supply kiya, yaani HCl solution.",
       "कॉपी में देयरफ़ोर वाली लाइन, लिक्विड ने एच प्लस सप्लाई किया, यानी एच सी एल सॉल्यूशन।",
       "In the copy, the 'therefore' line: the liquid supplied H^{+}, that is, HCl solution."),
     S("Answer line: option D, HCl solution.", "आंसर लाइन, ऑप्शन डी, एच सी एल सॉल्यूशन।", "The answer line: option (D), HCl solution."),
     S("Option B, methyl orange solution, sirf ek indicator hai.",
       "ऑप्शन बी, मिथाइल ऑरेंज सॉल्यूशन, सिर्फ़ एक इंडिकेटर है।",
       "Option (B), methyl orange solution, is only an indicator.")],
    "board": [
     {"at": 0.2, "type": "write", "wrap": True, "color": "blue", "text": L3},
     {"at": 1.3, "type": "write", "color": "green", "mark": "1", "text": L4},
     {"at": 2.2, "type": "write", "color": "red", "size": "sm", "text": TRAP}]}]}],
 "remember": ["Methyl orange is only an indicator", "Yellow CrO_4^{2−} + acid : orange Cr_2O_7^{2−}"],
 "words": [
  ["qualitative analysis", "Lab tests that find which ions a salt contains, by a colour, a precipitate or a gas.", "Why Abhishek has potassium chromate solution in his hand."],
  ["potassium chromate", "K_2CrO_4, a yellow salt; in water it gives K^{+} and CrO_4^{2−} ions.", "The yellow solution he added."],
  ["chromate ion", "CrO_4^{2−}, the ion that makes the solution yellow.", "The yellow state of the tube."],
  ["most likely", "The best of the four choices; no amounts are given.", "A judgement, not a calculation."]],
 "end": {"title": "The colour names the ion", "answer": True,
  "say": [
   S("Yaad rakho: naam me orange hone se methyl orange answer nahi banta.",
     "याद रखो, नाम में ऑरेंज होने से मिथाइल ऑरेंज आंसर नहीं बनता।",
     "Remember: having orange in its name does not make methyl orange the answer."),
   S("Chromate ko orange sirf acid karta hai.", "क्रोमेट को ऑरेंज सिर्फ़ एसिड करता है।", "Only an acid turns chromate orange.")],
  "remember_at": [0.5, 1.4]},
}

json.dump(lesson, open(os.path.join(D, "lesson.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote lesson.json")
