"""Writes lesson.json for c12-chem-d-block-01 (figures from fig_lab.svg and fig_shelf.svg: run fig_lab.py and fig_shelf.py first).

Visual rework: the lesson opens on the story picture (fig_lab) and a bet ("guess first": acid, base or dye?), checked at the
end; the H+ is found by filling the gap in the equation (tiles); the four bottles on the shelf are sorted into acid, base and indicator (sort).
"""
import json, os
D = os.path.dirname(os.path.abspath(__file__))

def S(hi, dev, en): return {"hi": hi, "dev": dev, "en": en}
def fig(n): return open(os.path.join(D, f"fig_{n}.svg")).read().strip()

L1 = "The yellow chromate ion changes to the orange dichromate ion when the solution is acidified :"
L2 = "2CrO_4^{2−} + 2H^{+} → Cr_2O_7^{2−} + H_2O"
L3 = "∴ The liquid present must supply H^{+} ions, i.e. it is HCl solution."
L4 = "Answer : (D) HCl solution"
TRAP = "Not (B) : methyl orange gives no H^{+}"   # the trap, once in red, after the copy (not a line of the copy)

lesson = {
 "id": "c12-chem-d-block-01", "class": 12, "subject": "Chemistry",
 "chapter": "The d- and f-Block Elements", "topic": "Chromate and dichromate",
 "title": "Yellow turned orange", "marks": 1,
 "pattern": "situation-application", "format": "mcq",
 "source": {"label": "Competency-based question · teachers' bank"},
 "style": {"hook": "predict", "opening": "predict-first", "skeleton": "exam-copy",
           "exam": "copy-on-board", "ending": "what-if-challenge"},
 "question": {
  "text": "While doing qualitative analysis in the chemistry lab, Abhishek added [[yel|yellow coloured potassium chromate solution]] into a test tube. He was surprised to see the colour of the solution [[org|changing immediately to orange]]. He realised that the test tube was [[dirty|not clean and contained a few drops of some liquid]]. Which of the following substances is [[ask|most likely to be present in the test tube]] before adding potassium chromate solution ?",
  "options": ["(A) Sodium hydrogen carbonate solution", "(B) Methyl orange solution",
              "(C) Sodium hydroxide solution", "(D) HCl solution"]},
 "hook": {"title": "Class 12 · The d- and f-Block Elements · 1 mark",
          "text": "A lab mystery: yellow went in, orange came out. Guess the hidden liquid first, then prove it!"},
 "intro": [
  S("Ek mark ka lab mystery hai.", "एक मार्क का लैब मिस्ट्री है।", "A one-mark lab mystery."),
  S("Pehle guess, phir proof.", "पहले गेस, फिर प्रूफ़।", "Guess first, then the proof.")],
 "figures": {"lab": fig("lab"), "shelf": fig("shelf")},
 "sections": [
  {"id": "story", "title": "The mystery tube", "scenes": [
   {"id": "s01", "title": "The story",
    "say": [
     S("Abhishek ki tube clean nahi thi, neeche kuch drops thin.",
       "अभिषेक की ट्यूब क्लीन नहीं थी, नीचे कुछ ड्रॉप्स थीं।",
       "Abhishek's tube was not clean; a few drops sat at the bottom."),
     S("Usne yellow potassium chromate daala, aur colour turant orange!",
       "उसने यलो पोटैशियम क्रोमेट डाला, और कलर तुरंत ऑरेंज!",
       "He poured in yellow potassium chromate, and the colour turned orange at once!"),
     S("Wo drops kya thin, yahi poocha hai.",
       "वो ड्रॉप्स क्या थीं, यही पूछा है।",
       "What those drops were is the question.")],
    "board": [
     {"at": 0, "type": "fig", "fig": "lab"},
     {"at": 0, "type": "show", "ids": ["name", "abhi"]},
     {"at": 0.05, "type": "question", "label": "Competency-based question", "sub": "1 mark"},
     {"at": 0.15, "type": "show", "ids": ["tube"]},
     {"at": 0.45, "type": "mark", "target": "dirty", "style": "underline"},
     {"at": 0.7, "type": "show", "ids": ["drops", "q"]},
     {"at": 1.05, "type": "show", "ids": ["bottle"]},
     {"at": 1.3, "type": "mark", "target": "yel", "style": "underline"},
     {"at": 1.35, "type": "show", "ids": ["pour", "st1", "ion1"]},
     {"at": 1.75, "type": "swap", "hide": ["st1", "ion1", "pour"], "show": ["st2", "wow"]},
     {"at": 1.8, "type": "mark", "target": "org", "style": "underline"},
     {"at": 2.3, "type": "mark", "target": "ask", "style": "highlight"},
     {"at": 2.5, "type": "pulse", "ids": ["q"]}]},
   {"id": "s02", "title": "Guess first",
    "say": [
     S("Pehle guess karo, drops acid thin, base ya dye?",
       "पहले गेस करो, ड्रॉप्स एसिड थीं, बेस या डाई?",
       "Guess first: were the drops an acid, a base or a dye?")],
    "board": [{"at": 0.3, "type": "pulse", "ids": ["drops"]}],
    "ask": {
     "kind": "mcq", "bet": True, "device": "confidence-bet",
     "prompt": "Guess first: the few drops were…", "xp": 10,
     "options": [
      {"v": "acid", "t": "An acid", "ok": True, "say": [
        S("Achha guess, acid!", "अच्छा गेस, एसिड!", "Good guess, an acid!"),
        S("End me check karenge.",
          "एंड में चेक करेंगे।",
          "We will check it at the end.")]},
      {"v": "base", "t": "A base", "say": [
        S("Base me chromate yellow hi rehta hai, colour badalta nahi; phir socho.",
          "बेस में क्रोमेट यलो ही रहता है, कलर बदलता नहीं, फिर सोचो।",
          "In a base chromate stays yellow, the colour does not change; think again.")]},
      {"v": "dye", "t": "A dye", "say": [
        S("Dye chromate ion ko nahi badalta, aur methyl orange jaisa indicator is basic solution me khud yellow dikhta hai; phir socho.",
          "डाई क्रोमेट आयन को नहीं बदलता, और मिथाइल ऑरेंज जैसा इंडिकेटर इस बेसिक सॉल्यूशन में ख़ुद यलो दिखता है, फिर सोचो।",
          "A dye does not change the chromate ion, and an indicator like methyl orange is itself yellow in this basic solution; think again.")]}],
     "sure_say": [S("Tum sure the, par ek baar aur dekho.",
                    "तुम श्योर थे, पर एक बार और देखो।",
                    "You were sure, but take one more look.")],
     "hint": [S("Colour turant badla, to drops ne chromate ion ko hi badla; kaun si cheez aisa karti hai?",
                "कलर तुरंत बदला, तो ड्रॉप्स ने क्रोमेट आयन को ही बदला, कौन सी चीज़ ऐसा करती है?",
                "The colour changed at once, so the drops changed the chromate ion itself; what does that?")]}},
   {"id": "s03", "title": "Fill the gap",
    "say": [
     S("Orange isliye aaya, kyunki yellow chromate ion, orange dichromate ion me badal gaya.",
       "ऑरेंज इसलिए आया, क्योंकि यलो क्रोमेट आयन, ऑरेंज डाइक्रोमेट आयन में बदल गया।",
       "Orange came because the yellow chromate ion changed into the orange dichromate ion."),
     S("Ab equation ka khaali ghar bharo, drops ne kya diya?",
       "अब इक्वेशन का ख़ाली घर भरो, ड्रॉप्स ने क्या दिया?",
       "Now fill the gap in the equation: what did the drops give?")],
    "board": [
     {"at": 0.55, "type": "show", "ids": ["ion2"]},
     {"at": 1.6, "type": "pulse", "ids": ["drops"]},
     {"at": "ok:0.2", "type": "swap", "hide": ["q"], "show": ["hplus"]},
     {"at": "ok:0.3", "type": "pulse", "ids": ["drops", "hplus"]}],
    "ask": {
     "kind": "tiles", "device": "next-step",
     "prompt": "2CrO_4^{2−} + 2 ? → Cr_2O_7^{2−} + H_2O", "xp": 10,
     "options": [
      {"v": "h", "t": "H^{+}", "ok": True, "say": [
        S("Waah, H plus!", "वाह, एच प्लस!", "Wow, H^{+}!"),
        S("Do H plus se H two O bana, charge dono taraf two minus.",
          "दो एच प्लस से एच टू ओ बना, चार्ज दोनों तरफ़ टू माइनस।",
          "Two H^{+} make the H_2O, and the charge is 2− on both sides.")]},
      {"v": "oh", "t": "OH^{−}", "say": [
        S("O H minus se left me do oxygen zyada ho jaate, aur charge bhi nahi milta; phir socho.",
          "ओ एच माइनस से लेफ़्ट में दो ऑक्सीजन ज़्यादा हो जाते, और चार्ज भी नहीं मिलता, फिर सोचो।",
          "With OH^{−} the left gets two extra oxygens and the charge does not match; think again.")]},
      {"v": "na", "t": "Na^{+}", "say": [
        S("Na plus me hydrogen hi nahi, to right ka H two O kaise banega; phir socho.",
          "एन ए प्लस में हाइड्रोजन ही नहीं, तो राइट का एच टू ओ कैसे बनेगा, फिर सोचो।",
          "Na^{+} has no hydrogen, so how would the H_2O on the right form; think again.")]}],
     "hint": [S("Right side pe H two O hai; left me hydrogen kaun laayega?",
                "राइट साइड पे एच टू ओ है, लेफ़्ट में हाइड्रोजन कौन लाएगा?",
                "There is H_2O on the right; who brings the hydrogen on the left?")]},
    }]},
  {"id": "copy", "title": "Which bottle?", "scenes": [
   {"id": "s04", "title": "The copy and the bottle",
    "say": [
     S("Shelf pe chaar bottles, A, B, C, D.",
       "शेल्फ़ पे चार बॉटल्स, ए, बी, सी, डी।",
       "Four bottles on the shelf: A, B, C, D."),
     S("Copy me likho: acid me yellow chromate ion, orange dichromate ion ban jaata hai.",
       "कॉपी में लिखो, एसिड में यलो क्रोमेट आयन, ऑरेंज डाइक्रोमेट आयन बन जाता है।",
       "In the copy, write: in acid, the yellow chromate ion becomes the orange dichromate ion."),
     S("Aur equation wahi, jo tumne abhi bhara.",
       "और इक्वेशन वही, जो तुमने अभी भरा।",
       "And the equation is the one you just filled in."),
     S("Ab sort karo: acid, base ya indicator?",
       "अब सॉर्ट करो, एसिड, बेस या इंडिकेटर?",
       "Now sort them: acid, base or indicator?")],
    "board": [
     {"at": 0, "type": "fig", "fig": "shelf"},
     {"at": 0.45, "type": "show", "ids": ["b1"]},
     {"at": 0.6, "type": "show", "ids": ["b2"]},
     {"at": 0.75, "type": "show", "ids": ["b3"]},
     {"at": 0.9, "type": "show", "ids": ["b4"]},
     {"at": 1.25, "type": "write", "wrap": True, "color": "blue", "text": L1},
     {"at": 2.1, "type": "write", "color": "blue", "text": L2},
     {"at": 3.1, "type": "pulse", "ids": ["b1", "b2", "b3", "b4"]}],
    "ask": {
     "kind": "sort", "device": "why",
     "prompt": "Sort the bottles", "xp": 10,
     "bins": ["Acid", "Base", "Indicator"],
     "cards": [
      {"t": "(A) NaHCO_3", "bin": 1, "say": [
        S("Sodium hydrogen carbonate ka solution basic hota hai; phir socho.",
          "सोडियम हाइड्रोजन कार्बोनेट का सॉल्यूशन बेसिक होता है, फिर सोचो।",
          "A solution of sodium hydrogen carbonate is basic; think again.")]},
      {"t": "(B) methyl orange", "bin": 2, "say": [
        S("Methyl orange ka kaam sirf colour se acid ya base batana hai; phir socho.",
          "मिथाइल ऑरेंज का काम सिर्फ़ कलर से एसिड या बेस बताना है, फिर सोचो।",
          "Methyl orange only shows acid or base by its colour; think again.")]},
      {"t": "(C) NaOH", "bin": 1, "say": [
        S("N a O H pani me O H minus deta hai; phir socho.",
          "एन ए ओ एच पानी में ओ एच माइनस देता है, फिर सोचो।",
          "NaOH gives OH^{−} in water; think again.")]},
      {"t": "(D) HCl", "bin": 0, "say": [
        S("H C l pani me H plus deta hai; phir socho.",
          "एच सी एल पानी में एच प्लस देता है, फिर सोचो।",
          "HCl gives H^{+} in water; think again.")]}],
     "ok_say": [
      S("Bilkul, sirf H C l acid hai, wahi H plus deta hai.",
        "बिल्कुल, सिर्फ़ एच सी एल एसिड है, वही एच प्लस देता है।",
        "Exactly, only HCl is an acid, and it is the one that gives H^{+}.")],
     "hint": [S("Socho, kaun H plus deta hai, kaun O H minus, aur kaun sirf colour dikhata hai.",
                "सोचो, कौन एच प्लस देता है, कौन ओ एच माइनस, और कौन सिर्फ़ कलर दिखाता है।",
                "Think: which gives H^{+}, which gives OH^{−}, and which only shows a colour.")]}},
   {"id": "s05", "title": "Guess checked",
    "say": [
     S("To liquid ko H plus dena hi tha, yaani H C l solution.",
       "तो लिक्विड को एच प्लस देना ही था, यानी एच सी एल सॉल्यूशन।",
       "So the liquid had to supply H^{+}, that is, HCl solution."),
     S("Answer, option D, H C l solution.",
       "आंसर, ऑप्शन डी, एच सी एल सॉल्यूशन।",
       "Answer, option (D), HCl solution."),
     S("B nahi, methyl orange H plus nahi deta.",
       "बी नहीं, मिथाइल ऑरेंज एच प्लस नहीं देता।",
       "Not (B): methyl orange gives no H^{+}."),
     S("Aur tumhara guess, acid, ekdum sahi nikla!",
       "और तुम्हारा गेस, एसिड, एकदम सही निकला!",
       "And your guess, an acid, turned out exactly right!")],
    "board": [
     {"at": 0, "type": "show", "ids": ["okD"]},
     {"at": 0.2, "type": "write", "wrap": True, "color": "blue", "text": L3},
     {"at": 1.15, "type": "write", "color": "green", "mark": "1", "text": L4},
     {"at": 2.1, "type": "write", "color": "red", "text": TRAP},
     {"at": 2.25, "type": "show", "ids": ["noB"]},
     {"at": 3.3, "type": "stamp", "text": "Guess ✓", "tone": "green"}]}]}],
 "remember": ["Yellow CrO_4^{2−} + acid : orange Cr_2O_7^{2−}",
              "Methyl orange is only an indicator"],
 "words": [
  ["qualitative analysis", "Lab tests that find which ions a salt contains, by a colour, a precipitate or a gas.", "Why Abhishek has potassium chromate solution in his hand."],
  ["potassium chromate", "K_2CrO_4, a yellow salt; in water it gives K^{+} and CrO_4^{2−} ions.", "The yellow solution he added."],
  ["chromate ion", "CrO_4^{2−}, the ion that makes the solution yellow.", "The yellow state of the tube."],
  ["most likely", "The best of the four choices; no amounts are given.", "A judgement, not a calculation."]],
 "end": {
  "title": "The colour names the ion",
  "card": "What if NaOH is added to the orange tube?",
  "say": [
   S("Yaad rakho, chromate me acid daalo, to orange dichromate banta hai.",
     "याद रखो, क्रोमेट में एसिड डालो, तो ऑरेंज डाइक्रोमेट बनता है।",
     "Remember: add acid to chromate and orange dichromate forms."),
   S("Methyl orange sirf indicator hai.",
     "मिथाइल ऑरेंज सिर्फ़ इंडिकेटर है।",
     "Methyl orange is only an indicator."),
   S("Socho, orange tube me N a O H daalo, to colour kya hoga?",
     "सोचो, ऑरेंज ट्यूब में एन ए ओ एच डालो, तो कलर क्या होगा?",
     "Think: add NaOH to the orange tube, and what will the colour be?")],
  "remember_at": [0.6, 1.3],
  "card_at": 2.4}}

json.dump(lesson, open(os.path.join(D, "lesson.json"), "w"), ensure_ascii=False, indent=1)
print("wrote lesson.json")
