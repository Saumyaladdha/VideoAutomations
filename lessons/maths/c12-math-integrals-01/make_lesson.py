#!/usr/bin/env python3
"""Writes lesson.json for c12-math-integrals-01 (Chapter 7, Assertion-Reason Q1 of the teachers' bank).
The copy on the board is the teachers' model answer (question.json -> model_answer), in their order and words.
usage: python3 lessons/maths/c12-math-integrals-01/make_lesson.py"""
import json, os, sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fig_integrals import FIGS          # desk (opening), mirror (Riya or Aman?), verdict (The letter)

# the numbers of the answer, checked before anything is written
a, b = 2, 8
assert a + b == 10 and b - a == 6 and F(b - a, 2) == 3

def S(hi, dev, en): return {"hi": hi, "dev": dev, "en": en}

FRAC1 = "{√{10−x}/√{x}+√{10−x}}"
PROP = "∫_{a}^{b} f(x) dx = ∫_{a}^{b} f(a+b−x) dx"

question = {
    "text": "Assertion (A) : [[lim|∫_{2}^{8}]] " + FRAC1 + " dx [[val|= 3]]\nReason (R) : ∫_{a}^{b} f(x) dx = ∫_{a}^{b} [[prop|f(a+b−x)]] dx",
    "options": [
        "(A) Both (A) and (R) are true and (R) is the correct explanation of (A).",
        "(B) Both (A) and (R) are true, but (R) is not the correct explanation of (A).",
        "(C) (A) is true and (R) is false.",
        "(D) (A) is false, but (R) is true.",
    ],
}

intro = [
    S("Yahan examiner sirf ek letter padhta hai: sahi letter par 1 mark, galat par zero.",
          "यहाँ एग्ज़ामिनर सिर्फ़ एक लेटर पढ़ता है, सही लेटर पर वन मार्क, ग़लत पर ज़ीरो।",
          "Here the examiner reads just one letter: 1 mark for the right letter, zero for a wrong one."),
]

s01 = {
    "id": "s01", "title": "The claim",
    "say": [
        S("Riya exam hall me hai, ek minute bacha hai; paper kehta hai: ye integral, 2 se 8 tak, 3 hai.",
          "रिया एग्ज़ाम हॉल में है, एक मिनट बचा है, पेपर कहता है, ये इंटीग्रल, टू से एट तक, थ्री है।",
          "Riya is in the exam hall with one minute left; the paper says: this integral, from 2 to 8, is 3."),
        S("Reason ek shortcut deta hai: x ko a plus b minus x banao.",
          "रीज़न एक शॉर्टकट देता है, एक्स को, ए प्लस बी माइनस एक्स बनाओ।",
          "The Reason offers a shortcut: turn x into a+b−x."),
    ],
    "board": [
        {"at": 0, "type": "fig", "fig": "desk"},
        {"at": 0.05, "type": "show", "ids": ["clock"]},
        {"at": 0.3, "type": "question", "label": "Competency-based question", "sub": "1 mark"},
        {"at": 0.45, "type": "show", "ids": ["paper"]},
        {"at": 0.75, "type": "mark", "target": "lim", "style": "highlight"},   # an underline does not show under an integral sign with limits
        {"at": 0.92, "type": "mark", "target": "val", "style": "highlight"},
        {"at": 1.3, "type": "show", "ids": ["omr"]},
        {"at": 1.7, "type": "mark", "target": "prop", "style": "highlight"},
    ],
}

s02 = {
    "id": "s02", "title": "Replace x",
    "say": [
        S("Is integral ko I bolo, ise equation 1 maan lo.",
          "इस इंटीग्रल को आई बोलो, इसे इक्वेशन वन मान लो।",
          "Call this integral I, and take it as equation (1)."),
        S("Ab x ko kya banaye?",
          "अब एक्स को क्या बनाएँ?",
          "Now what should x become?"),
        S("Riya aur Aman alag-alag likhte hain: kaun sahi hai?",
          "रिया और अमन अलग-अलग लिखते हैं, कौन सही है?",
          "Riya and Aman write different things: who is right?"),
    ],
    "board": [
        {"at": 0, "type": "fig", "fig": "mirror"},
        {"at": 0.05, "type": "write", "text": "Assertion (A) :", "color": "blue"},
        {"at": 0.25, "type": "show", "ids": ["nl"]},
        {"at": 0.4, "type": "write", "id": "e1", "text": "Let I = ∫_{2}^{8} " + FRAC1 + " dx …(1)", "color": "blue"},
        {"at": 1.0, "type": "show", "ids": ["x"]},
        {"at": 1.3, "type": "students", "students": [
            {"name": "Riya", "lines": ["b = 8, so", "x → 8−x"]},
            {"name": "Aman", "lines": ["a+b = 10, so", "x → 10−x"]}]},
        {"at": "ans", "type": "show", "ids": ["ab"]},
        {"at": "ans", "type": "show", "ids": ["mid"]},
        {"at": "ans", "type": "show", "ids": ["mx"]},
        {"at": "ans", "type": "write", "text": "I = ∫_{2}^{8} {√{10−(10−x)}/√{10−x}+√{10−(10−x)}} dx", "color": "blue"},
    ],
    "ask": {
        "kind": "two", "device": "compare-answers", "prompt": "Who changed x correctly?", "xp": 10,
        "options": [
            {"v": "riya", "t": "Riya", "say": [
                S("Limits 2 se 8 hain, sirf 8 nahi; property me a plus b aata hai, phir socho.",
                  "लिमिट्स टू से एट हैं, सिर्फ़ एट नहीं, प्रॉपर्टी में ए प्लस बी आता है, फिर सोचो।",
                  "The limits are 2 to 8, not just 8; the property uses a+b; think again.")]},
            {"v": "aman", "t": "Aman", "ok": True, "say": [
                S("Aman sahi hai!", "अमन सही है!", "Aman is right!"),
                S("a plus b, 2 plus 8, 10 hai, isliye x ko 10 minus x banao.",
                  "ए प्लस बी, टू प्लस एट, टेन है, इसलिए एक्स को टेन माइनस एक्स बनाओ।",
                  "Since a + b = 2 + 8 = 10, turn x into 10−x.")]},
            {"v": "both", "t": "Both", "say": [
                S("Dono ne x ko alag-alag badla hai, dono sahi nahi ho sakte, phir socho.",
                  "दोनों ने एक्स को अलग-अलग बदला है, दोनों सही नहीं हो सकते, फिर सोचो।",
                  "They changed x in two different ways, so both cannot be right; think again.")]},
        ],
        "hint": [
            S("Reason ki property dobara dekho: usme x ko kya banaya hai?",
              "रीज़न की प्रॉपर्टी दोबारा देखो, उसमें एक्स को क्या बनाया है?",
              "Look at the Reason's property again: what does it turn x into?")],
    },
}

s03 = {
    "id": "s03", "title": "Equation (2)",
    "say": [
        S("Ab simplify karte hain: 10 minus, 10 minus x, wapas x hai; ye equation 2.",
          "अब सिंप्लिफ़ाई करते हैं, टेन माइनस, टेन माइनस एक्स, वापस एक्स है, ये इक्वेशन टू।",
          "Now let's simplify: 10 − (10 − x) is x again; this is equation (2)."),
        S("Bracket me reason likho: wahi Reason wali property.",
          "ब्रैकेट में रीज़न लिखो, वही रीज़न वाली प्रॉपर्टी।",
          "In brackets, write the reason: the very property given in the Reason."),
    ],
    "board": [
        {"at": 0.3, "type": "pulse", "ids": ["x"]},
        {"at": 0.5, "type": "write", "id": "e2", "indent": 1, "text": "= ∫_{2}^{8} {√{x}/√{10−x}+√{x}} dx …(2)", "color": "blue"},
        {"at": 1.4, "type": "write", "size": "sm", "text": "(∵ " + PROP + ")", "color": "blue"},
    ],
}

s04 = {
    "id": "s04", "title": "Add (1) and (2)",
    "say": [
        S("Ab equation 1 aur 2 add karo.",
          "अब इक्वेशन वन और टू ऐड करो।",
          "So now add equations (1) and (2)."),
        S("Dono ka denominator same hai, root x plus root 10 minus x.",
          "दोनों का डिनॉमिनेटर सेम है, रूट एक्स प्लस रूट टेन माइनस एक्स।",
          "Both have the same denominator, √x + √(10−x)."),
        S("Ab batao, dono fractions milkar kya bante hain?",
          "अब बताओ, दोनों फ़्रैक्शन्स मिलकर क्या बनते हैं?",
          "Now tell me, what do the two fractions add up to?"),
    ],
    "board": [
        {"at": 0.3, "type": "write", "text": "Adding (1) and (2),", "color": "blue"},
        {"at": 1.4, "type": "show", "ids": ["den"]},
        {"at": "ans", "type": "swap", "hide": ["den"], "show": ["j1", "j2", "one"]},
        {"at": "ans", "type": "write", "text": "2I = ∫_{2}^{8} 1 dx", "color": "blue"},
    ],
    "ask": {
        "kind": "tiles", "device": "compute", "prompt": "(1) + (2): the two fractions add up to ?", "xp": 10,
        "options": [
            {"v": "half", "t": "½", "say": [
                S("Denominator same ho to sirf numerators add hote hain, phir socho.",
                  "डिनॉमिनेटर सेम हो तो सिर्फ़ न्यूमरेटर्स ऐड होते हैं, फिर सोचो।",
                  "When the denominator is the same, only the numerators are added; think again.")]},
            {"v": "one", "t": "1", "ok": True, "say": [
                S("Bilkul!", "बिल्कुल!", "Exactly!"),
                S("Numerators add karo to wahi denominator ban jaata hai, isliye 1.",
                  "न्यूमरेटर्स ऐड करो तो वही डिनॉमिनेटर बन जाता है, इसलिए वन।",
                  "Add the numerators and you get that same denominator, so the sum is 1.")]},
            {"v": "two", "t": "2", "say": [
                S("Har fraction 1 se small hai, phir socho.",
                  "हर फ़्रैक्शन वन से स्मॉल है, फिर सोचो।",
                  "Each fraction is smaller than 1; think again.")]},
        ],
        "hint": [
            S("Dono numerators add karo, phir denominator se milao.",
              "दोनों न्यूमरेटर्स ऐड करो, फिर डिनॉमिनेटर से मिलाओ।",
              "Add the two numerators, then compare the sum with the denominator.")],
    },
}

s05 = {
    "id": "s05", "title": "Put in the limits",
    "say": [
        S("To ab limits lagao: 8 minus 2, yaani 6.",
          "तो अब लिमिट्स लगाओ, एट माइनस टू, यानी सिक्स।",
          "So now put in the limits: 8 − 2, that is 6."),
        S("Ab A aur R judge karo: kaunsa option, aur kitne sure ho?",
          "अब ए और आर जज करो, कौनसा ऑप्शन, और कितने श्योर हो?",
          "Now judge A and R: which option, and how sure are you?"),
    ],
    "board": [
        {"at": 0.3, "type": "write", "indent": 1, "text": "= 8−2", "color": "blue"},
        {"at": 0.65, "type": "write", "indent": 1, "text": "= 6", "color": "blue"},
        {"at": "ans", "type": "write", "text": "⇒ I = 3", "color": "blue"},
        {"at": "ok:1.6", "type": "write", "text": "Hence, Assertion (A) is true.", "color": "green"},
    ],
    "ask": {
        "kind": "mcq", "bet": True, "device": "confidence-bet", "prompt": "Which option gets the 1 mark?", "xp": 10,
        "options": [
            {"v": "A", "t": "Both true; R explains A", "ok": True, "say": [
                S("Shabaash!", "शाबाश!", "Well done!"),
                S("2 I equal to 6, to I equal to 3: Assertion true.",
          "टू आई इक्वल टू सिक्स, तो आई इक्वल टू थ्री, असर्शन ट्रू।",
          "2I equals 6, so I equals 3: the Assertion is true.")]},
            {"v": "B", "t": "Both true; R does not explain A", "say": [
                S("Tumne R ko sirf ek formula maan liya; equation 2 ke neeche bracket me kya likha hai, wo dekho, phir socho.",
                  "तुमने आर को सिर्फ़ एक फ़ॉर्मूला मान लिया, इक्वेशन टू के नीचे ब्रैकेट में क्या लिखा है, वो देखो, फिर सोचो।",
                  "You took R to be only a formula; look at what is written in brackets under equation (2), and think again.")]},
            {"v": "C", "t": "A true, R false", "say": [
                S("Property dono integrals ko equal kehti hai, f of x aur f of a plus b minus x ko nahi, phir socho.",
                  "प्रॉपर्टी दोनों इंटीग्रल्स को इक्वल कहती है, एफ़ ऑफ़ एक्स और एफ़ ऑफ़ ए प्लस बी माइनस एक्स को नहीं, फिर सोचो।",
                  "The property says the two integrals are equal, not f(x) and f(a+b−x); think again.")]},
            {"v": "D", "t": "A false, R true", "say": [
                S("Board par dekho, 6 kiski value hai, I ki ya 2 I ki, phir socho.",
                  "बोर्ड पर देखो, सिक्स किसकी वैल्यू है, आई की, या टू आई की, फिर सोचो।",
                  "Look at the board: is 6 the value of I or of 2I; think again.")]},
        ],
        "sure_say": [
            S("Itne sure the, isliye board ko ek baar aur dhyan se dekho.",
              "इतने श्योर थे, इसलिए बोर्ड को एक बार और ध्यान से देखो।",
              "You were so sure, so look at the board carefully once more.")],
        "hint": [
            S("Teen cheezein check karo: I kitna hai, property true hai ya nahi, aur Assertion kaise mila.",
              "तीन चीज़ें चेक करो, आई कितना है, प्रॉपर्टी ट्रू है या नहीं, और असर्शन कैसे मिला।",
              "Check three things: how much I is, whether the property is true, and how the Assertion was obtained.")],
    },
}

s06 = {
    "id": "s06", "title": "Write the answer",
    "say": [
        S("Reason ek standard property hai, isliye true hai.",
          "रीज़न एक स्टैंडर्ड प्रॉपर्टी है, इसलिए ट्रू है।",
          "The Reason is a standard property, so it is true."),
        S("Assertion isi property se mila, isliye Reason uska correct explanation hai.",
          "असर्शन इसी प्रॉपर्टी से मिला, इसलिए रीज़न उसका करेक्ट एक्सप्लेनेशन है।",
          "The Assertion came from this very property, so the Reason is its correct explanation."),
        S("Dono true, aur R explain karta hai.",
          "दोनों ट्रू, और आर एक्सप्लेन करता है।",
          "Both true, and R explains A."),
        S("Answer A, poora 1 mark.",
          "आंसर ए, पूरा वन मार्क।",
          "Answer (A), the full 1 mark."),
    ],
    "board": [
        {"at": 0, "type": "fig", "fig": "verdict"},
        {"at": 0.05, "type": "show", "ids": ["ca", "ta"]},
        {"at": 0.15, "type": "show", "ids": ["cr"]},
        {"at": 0.4, "type": "point", "head": "Reason (R)", "text": PROP + " is a standard property of definite integrals."},
        {"at": 0.8, "type": "write", "text": "Hence, Reason (R) is true.", "color": "green"},
        {"at": 0.85, "type": "show", "ids": ["tr"]},
        {"at": 1.4, "type": "show", "ids": ["link"]},
        {"at": 1.3, "type": "write", "wrap": True, "color": "blue",
         "text": "Since Assertion (A) has been obtained by applying this property, Reason (R) is the correct explanation of Assertion (A)."},
        {"at": 2.0, "type": "write", "wrap": True, "color": "blue",
         "text": "Hence, both (A) and (R) are true and (R) is the correct explanation of (A)."},
        {"at": 3.0, "type": "write", "text": "Answer : (A)", "color": "green", "mark": "1"},
        {"at": 3.2, "type": "show", "ids": ["ans"]},
    ],
}

lesson = {
    "id": "c12-math-integrals-01",
    "class": 12, "subject": "Mathematics", "chapter": "Integrals",
    "topic": "Properties of definite integrals",
    "title": "Is this integral really 3?",
    "marks": 1,
    "pattern": "misconception-check",
    "format": "assertion-reason",
    "source": {"label": "Competency-based question · teachers' bank"},
    "style": {"hook": "examiner", "opening": "wrong-answer-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "recap-trap"},
    "question": question,
    "hook": {"title": "Class 12 · Integrals · 1 mark", "text": "The examiner reads one letter. Right letter: 1 mark. Wrong letter: 0."},
    "intro": intro,
    "figures": FIGS,
    "sections": [
        {"id": "read", "title": "Riya's last minute", "scenes": [s01]},
        {"id": "test", "title": "Riya or Aman?", "scenes": [s02, s03, s04, s05]},
        {"id": "letter", "title": "The letter", "scenes": [s06]},
    ],
    "remember": [
        "Limits a to b: replace x by a+b−x, not b−x",
        "Adding gives 2I: halve it, then judge (A)",
    ],
    "words": [
        ["Definite integral", "An integral with a lower and an upper limit. Its value is a number, so it has no + C.", "Here the integral runs from 2 to 8."],
        ["Limits of integration", "The two numbers on the integral sign.", "Here 2 is the lower limit and 8 is the upper limit."],
        ["Integrand", "The function written between ∫ and dx.", "Here it is the fraction with the two roots."],
        ["Property of definite integrals", "A rule that changes the look of a definite integral but not its value.", "The Reason states one such property."],
        ["f(a+b−x)", "The same function with every x replaced by a+b−x.", "The limits a and b stay as they are."],
        ["Correct explanation", "R is the correct explanation of A when A is obtained by using R.", "Look at how the Assertion was worked out."],
    ],
    "end": {
        "title": "Where this mark is lost",
        "card": "Find a+b first. Halve 2I last.",
        "say": [
            S("Yaad rakho: a plus b minus x, sirf b minus x nahi.",
          "याद रखो, ए प्लस बी माइनस एक्स, सिर्फ़ बी माइनस एक्स नहीं।",
          "Remember: it is a+b−x, not just b−x."),
            S("Aur add karne par 2 I milta hai: pehle half, phir judge.",
          "और ऐड करने पर टू आई मिलता है, पहले हाफ़, फिर जज।",
          "And adding gives 2I: halve first, then judge."),
        ],
        "remember_at": [0.5, 1.5],
    },
}

# scene ids in board order: s01, s02, …
for k, sc in enumerate((sc for sec in lesson["sections"] for sc in sec["scenes"]), 1):
    sc["id"] = f"s{k:02d}"

with open(os.path.join(HERE, "lesson.json"), "w", encoding="utf-8") as f:
    json.dump(lesson, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("wrote", os.path.join(HERE, "lesson.json"))
