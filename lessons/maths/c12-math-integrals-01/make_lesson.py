#!/usr/bin/env python3
"""Writes lesson.json for c12-math-integrals-01 (Chapter 7, Assertion-Reason Q1 of the teachers' bank).
Rules version 2 (teachers' review, 21 December 2026): 1 mark = at most 75 s of voice and 2 asks; every step Sir
speaks is a written line or a small side working; the last ask shows the paper's own four options.
The copy on the board is the teachers' model answer (question.json -> model_answer), in their order and words;
the small lines in brackets are side working added beside it.
The outsider test (R7): the first ask no longer gives a = 2, b = 8 and asks for 2 + 8 − x (anyone can add). The student
applies the Reason's property to I: what the numerator √(10−x) becomes. That needs a and b read off the limits, the
replacement x → a+b−x and the bracket opened. The wrong tiles are what the real mistakes give (x replaced by b − x;
x not replaced at all). The figures are plain diagrams (fig_integrals.py).
usage: python3 lessons/maths/c12-math-integrals-01/make_lesson.py"""
import json, os, sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fig_integrals import FIGS          # mirror (Test the claim), verdict (The letter)

# the numbers of the answer, checked before anything is written
a, b = 2, 8
assert a + b == 10 and b - a == 6 and F(b - a, 2) == 3
assert 10 - (10 - 7) == 7                       # 10 − (10 − x) = x
# the integral itself, by Simpson's rule: it must be 3
def _f(x): return (10 - x) ** .5 / (x ** .5 + (10 - x) ** .5)
_n = 2000; _h = (b - a) / _n
_I = _h / 3 * (_f(a) + _f(b) + sum((4 if i % 2 else 2) * _f(a + i * _h) for i in range(1, _n)))
assert abs(_I - 3) < 1e-9, _I
# the options of the first ask: what f(x) becomes when x is replaced by 10 − x (right) and by 8 − x (the b − x mistake)
# the tiles of the first ask: the numerator √(10 − x) with x replaced by 10 − x is √x (right); by 8 − x it is √(2 + x)
for _x in (2.5, 3, 4.75, 7):
    assert abs((10 - (10 - _x)) ** .5 - _x ** .5) < 1e-12 and abs((10 - (8 - _x)) ** .5 - (2 + _x) ** .5) < 1e-12
    assert len({round(_x ** .5, 6), round((2 + _x) ** .5, 6), round((10 - _x) ** .5, 6)}) == 3

def S(hi, dev, en): return {"hi": hi, "dev": dev, "en": en}

FRAC1 = "{√{10−x}/√{x}+√{10−x}}"
PROP = "∫_{a}^{b} f(x) dx = ∫_{a}^{b} f(a+b−x) dx"
OPTIONS = [
    "(A) Both (A) and (R) are true and (R) is the correct explanation of (A).",
    "(B) Both (A) and (R) are true, but (R) is not the correct explanation of (A).",
    "(C) (A) is true and (R) is false.",
    "(D) (A) is false, but (R) is true.",
]

question = {
    "text": "Assertion (A) : [[lim|∫_{2}^{8}]] " + FRAC1 + " dx [[val|= 3]]\nReason (R) : ∫_{a}^{b} f(x) dx = ∫_{a}^{b} [[prop|f(a+b−x)]] dx",
    "options": OPTIONS,
}

intro = [
    S("Ek letter, ek mark: Assertion ko khud test karo.",
      "एक लेटर, एक मार्क: असर्शन को ख़ुद टेस्ट करो।",
      "One letter, one mark: test the Assertion yourself."),
]

# ---------------------------------------------------------------- 1 · Test the claim
s01 = {
    "id": "s01", "title": "The claim",
    "say": [
        S("Assertion: ye integral, 2 se 8 tak, 3 hai.",
          "असर्शन: ये इंटीग्रल, टू से एट तक, थ्री है।",
          "The Assertion: this integral, from 2 to 8, is 3."),
        S("Ise I bolo, equation 1.",
          "इसे आई बोलो, इक्वेशन वन।",
          "Call it I, equation (1)."),
    ],
    "board": [
        {"at": 0, "type": "fig", "fig": "mirror"},
        {"at": 0, "type": "question", "label": "Competency-based question", "sub": "1 mark"},
        {"at": 0.15, "type": "show", "ids": ["nl"]},
        {"at": 0.55, "type": "mark", "target": "lim", "style": "highlight"},   # an underline does not show under an integral sign with limits
        {"at": 0.85, "type": "mark", "target": "val", "style": "highlight"},
        {"at": 1.1, "type": "write", "text": "Assertion (A) :", "color": "blue", "answer": True},
        {"at": 1.4, "type": "write", "id": "e1", "text": "Let I = ∫_{2}^{8} " + FRAC1 + " dx …(1)", "color": "blue", "answer": True},
    ],
}

FRAC2 = "{√{x}/√{10−x}+√{x}}"

s02 = {
    "id": "s02", "title": "Apply the property",
    "say": [
        S("Reason ki property x ko a plus b minus x banati hai.",
          "रीज़न की प्रॉपर्टी, एक्स को, ए प्लस बी माइनस एक्स बनाती है।",
          "The property in the Reason turns x into a+b−x."),
        S("I par lagao: numerator, root 10 minus x, kya banega?",
          "आई पर लगाओ: न्यूमरेटर, रूट टेन माइनस एक्स, क्या बनेगा?",
          "Apply it to I: what does the numerator, root 10 minus x, become?"),
    ],
    "board": [
        {"at": 0.4, "type": "mark", "target": "prop", "style": "highlight"},
        {"at": 0.5, "type": "show", "ids": ["x"]},
        # the written line comes after the figure change: the board follows the newest written line, so I and this line sit just above the card
        {"at": 0.7, "type": "write", "size": "sm", "text": "(by (R) : x is replaced by a+b−x)", "color": "blue"},
        {"at": "ans", "type": "show", "ids": ["ab", "mid", "mx"]},
        {"at": "ans", "type": "write", "size": "sm", "text": "(limits : a = 2, b = 8)", "color": "blue"},
        {"at": "ans", "type": "write", "size": "sm", "text": "(x → a+b−x = 2+8−x = 10−x)", "color": "blue"},
    ],
    "ask": {
        "kind": "tiles", "device": "next-step",
        "prompt": "Replace x by a+b−x: tap what √(10−x) becomes (one of 3)", "xp": 10,
        "options": [
            {"v": "b", "t": "√{2+x}", "say": [
                S("Ye x ko 8 minus x bana raha hai; property me a bhi hai, phir socho.",
                  "ये एक्स को, एट माइनस एक्स बना रहा है; प्रॉपर्टी में ए भी है, फिर सोचो।",
                  "This turns x into 8 minus x; the property has a in it too; think again.")]},
            {"v": "same", "t": "√{10−x}", "say": [
                S("x badla hi nahi: pehle x ko a plus b minus x banao, phir socho.",
                  "एक्स बदला ही नहीं: पहले एक्स को, ए प्लस बी माइनस एक्स बनाओ, फिर सोचो।",
                  "x has not changed at all: first turn x into a+b−x; think again.")]},
            {"v": "ab", "t": "√{x}", "ok": True, "say": [
                S("Sahi!", "सही!", "Right!"),
                S("a plus b, yaani 2 plus 8, 10 hai.",
                  "ए प्लस बी, यानी टू प्लस एट, टेन है।",
                  "a plus b, that is 2 plus 8, is 10.")]},
        ],
        "hint": [
            S("Limits dekho: a aur b kya hain, a plus b kitna?",
              "लिमिट्स देखो: ए और बी क्या हैं, ए प्लस बी कितना?",
              "Look at the limits: what are a and b, and what is a plus b?")],
    },
}

s03 = {
    "id": "s03", "title": "Equation (2)",
    "say": [
        S("To x ko 10 minus x se replace karo.",
          "तो एक्स को, टेन माइनस एक्स से रिप्लेस करो।",
          "So replace x by 10 − x."),
        S("10 minus, 10 minus x: bracket khola to wapas x.",
          "टेन माइनस, टेन माइनस एक्स: ब्रैकेट खोला तो वापस एक्स।",
          "10 minus (10 minus x): open the bracket and it is x again."),
        S("Ye equation 2 hai, aur bracket me reason: wahi property.",
          "ये इक्वेशन टू है, और ब्रैकेट में रीज़न: वही प्रॉपर्टी।",
          "This is equation (2), and in brackets the reason: the same property."),
    ],
    "board": [
        {"at": 0.45, "type": "write", "text": "I = ∫_{2}^{8} {√{10−(10−x)}/√{10−x}+√{10−(10−x)}} dx", "color": "blue", "answer": True},
        {"at": 1.1, "type": "pulse", "ids": ["x"]},
        {"at": 1.45, "type": "write", "size": "sm", "text": "(10−(10−x) = 10−10+x = x)", "color": "blue"},
        {"at": 2.15, "type": "write", "id": "e2", "indent": 1, "text": "= ∫_{2}^{8} " + FRAC2 + " dx …(2)", "color": "blue", "answer": True},
        {"at": 2.65, "type": "write", "size": "sm", "text": "(∵ " + PROP + ")", "color": "blue", "answer": True},
    ],
}

s04 = {
    "id": "s04", "title": "Add (1) and (2)",
    "say": [
        S("Ab equation 1 aur 2 add karo: denominator same hai.",
          "अब इक्वेशन वन और टू ऐड करो: डिनॉमिनेटर सेम है।",
          "Now add equations (1) and (2): the denominator is the same."),
        S("Numerators ka sum bhi wahi hai, to fraction 1 ban gaya.",
          "न्यूमरेटर्स का सम भी वही है, तो फ़्रैक्शन वन बन गया।",
          "The numerators add up to the same thing, so the fraction becomes 1."),
        # final check round 2, fix 1: the card opens before the value of the integral is on the board
        S("Ab 2 se 8 tak 1 ka integral nikalo, I nikalo, phir option chuno.",
          "अब टू से एट तक, वन का इंटीग्रल निकालो, आई निकालो, फिर ऑप्शन चुनो।",
          "Now find the integral of 1 from 2 to 8, find I, then pick the option."),
    ],
    "board": [
        {"at": 0.3, "type": "write", "text": "Adding (1) and (2),", "color": "blue", "answer": True},
        # ask review 1, fix 1: the sum itself is a line of the copy; the teachers' line "2I = ∫ 1 dx" follows it word for word
        {"at": 0.75, "type": "write", "text": "2I = ∫_{2}^{8} {√{10−x}+√{x}/√{x}+√{10−x}} dx", "color": "blue", "answer": True},
        {"at": 1.4, "type": "write", "size": "sm", "text": "(numerator = denominator : fraction = 1)", "color": "blue"},
        {"at": 1.75, "type": "write", "text": "2I = ∫_{2}^{8} 1 dx", "color": "blue", "answer": True},
        {"at": "ans", "type": "write", "size": "sm", "text": "(∵ ∫_{2}^{8} 1 dx = [x]_{2}^{8})", "color": "blue"},
        {"at": "ans", "type": "write", "indent": 1, "text": "= 8−2", "color": "blue", "answer": True},
        {"at": "ans", "type": "write", "text": "⇒ 2I = 6", "color": "blue", "answer": True},
        {"at": "ans", "type": "write", "size": "sm", "text": "(2I = 6, so I = {6/2})", "color": "blue"},
        {"at": "ans", "type": "write", "text": "⇒ I = 3", "color": "blue", "answer": True},
        {"at": "ok:1.6", "type": "write", "text": "Hence, Assertion (A) is true.", "color": "green", "answer": True},
    ],
    "ask": {
        # no confidence step (Sure / Think so / Guessing): removed 21 Dec 2026 at the owner's request
        "kind": "mcq", "paper": True, "device": "why",
        # the paper's four options make the card tall: at 360x640 it covers every line of working, so the prompt carries the last line
        "prompt": "2I = ∫_{2}^{8} 1 dx. Find I, then tap the correct option (one of 4)", "xp": 10,
        "options": [
            {"v": "A", "t": OPTIONS[0], "ok": True, "say": [
                S("Shabaash!", "शाबाश!", "Well done!"),
                S("1 ka integral x: 8 minus 2, yaani 6; to I 3, A true.",
                  "वन का इंटीग्रल एक्स: एट माइनस टू, यानी सिक्स; तो आई थ्री, ए ट्रू।",
                  "The integral of 1 is x: 8 minus 2 is 6, so I is 3: A is true.")]},
            {"v": "B", "t": OPTIONS[1], "say": [
                S("Equation 2 kis property se bana, aur Reason me kaunsi property likhi hai, phir socho.",
                  "इक्वेशन टू किस प्रॉपर्टी से बना, और रीज़न में कौनसी प्रॉपर्टी लिखी है, फिर सोचो।",
                  "Which property made equation (2), and which property does the Reason state; think again.")]},
            {"v": "C", "t": OPTIONS[2], "say": [
                S("Equation 2 isi property se bana aur sahi nikla: R false kaise, phir socho.",
                  "इक्वेशन टू इसी प्रॉपर्टी से बना और सही निकला: आर फ़ॉल्स कैसे, फिर सोचो।",
                  "Equation (2) came from this very property and worked: how can R be false; think again.")]},
            {"v": "D", "t": OPTIONS[3], "say": [
                S("Left side 2I hai: integral ki value ko half karke hi I milta hai, phir socho.",
                  "लेफ़्ट साइड टू आई है: इंटीग्रल की वैल्यू को हाफ़ करके ही आई मिलता है, फिर सोचो।",
                  "The left side is 2I: halve the integral's value to get I; think again.")]},
        ],
        "hint": [
            S("Pehle I nikalo, phir dekho A kis property se mila.",
              "पहले आई निकालो, फिर देखो ए किस प्रॉपर्टी से मिला।",
              "Find I first, then see which property gave A.")],
    },
}

# ---------------------------------------------------------------- 2 · The letter
s05 = {
    "id": "s05", "title": "Write the answer",
    "say": [
        S("Reason ek standard property hai, isliye true.",
          "रीज़न एक स्टैंडर्ड प्रॉपर्टी है, इसलिए ट्रू।",
          "The Reason is a standard property, so it is true."),
        S("A isi property se mila, to R uska correct explanation hai.",
          "ए इसी प्रॉपर्टी से मिला, तो आर उसका करेक्ट एक्सप्लेनेशन है।",
          "A came from this very property, so R is its correct explanation."),
        S("Isliye option A: dono true, aur R correct explanation hai.",
          "इसलिए ऑप्शन ए: दोनों ट्रू, और आर करेक्ट एक्सप्लेनेशन है।",
          "So it is option (A): both are true, and R is the correct explanation of A."),
    ],
    "board": [
        {"at": 0, "type": "fig", "fig": "verdict"},
        {"at": 0.05, "type": "show", "ids": ["ca", "ta"]},
        {"at": 0.15, "type": "show", "ids": ["cr"]},
        {"at": 0.4, "type": "point", "head": "Reason (R)", "text": PROP + " is a standard property of definite integrals.", "answer": True},
        {"at": 0.8, "type": "write", "text": "Hence, Reason (R) is true.", "color": "green", "answer": True},
        {"at": 0.85, "type": "show", "ids": ["tr"]},
        {"at": 1.3, "type": "write", "wrap": True, "color": "blue", "answer": True,
         "text": "Since Assertion (A) has been obtained by applying this property, Reason (R) is the correct explanation of Assertion (A)."},
        {"at": 1.4, "type": "show", "ids": ["link"]},
        {"at": 2.2, "type": "write", "wrap": True, "color": "blue", "answer": True,
         "text": "Hence, both (A) and (R) are true and (R) is the correct explanation of (A)."},
        {"at": 2.7, "type": "write", "text": "Answer : (A)", "color": "green", "mark": "1"},
        {"at": 2.85, "type": "show", "ids": ["ans"]},
    ],
}

end = {
    "title": "Where this mark is lost",
    "card": "Find a+b first. Halve 2I last.",
    "answer": True,
    "say": [
        S("Yaad rakho: x banta hai a plus b minus x, sirf b minus x nahi.",
          "याद रखो: एक्स बनता है, ए प्लस बी माइनस एक्स, सिर्फ़ बी माइनस एक्स नहीं।",
          "Remember: x becomes a+b−x, not just b−x."),
        S("Aur 2 I ko half karke hi A judge karo.",
          "और टू आई को हाफ़ करके ही ए जज करो।",
          "And judge A only after halving 2I."),
    ],
    "remember_at": [0.5, 1.5],
}

words = [
    ["Definite integral", "An integral with a lower and an upper limit. Its value is a number, so it has no + C.", "Here the integral runs from 2 to 8."],
    ["Limits of integration", "The two numbers on the integral sign.", "Here 2 is the lower limit and 8 is the upper limit."],
    ["Integrand", "The function written between ∫ and dx.", "Here it is the fraction with the two roots."],
    ["Property of definite integrals", "A rule that changes the look of a definite integral but not its value.", "The Reason states one such property."],
    ["f(a+b−x)", "The same function with every x replaced by a+b−x.", "The limits a and b stay as they are."],
    ["Correct explanation", "R is the correct explanation of A when A is obtained by using R.", "Look at how the Assertion was worked out."],
]

lesson = {
    "id": "c12-math-integrals-01",
    "rules": 2,
    "class": 12,
    "subject": "Mathematics",
    "chapter": "Integrals",
    "topic": "Properties of definite integrals",
    "title": "Is this integral really 3?",
    "marks": 1,
    "pattern": "misconception-check",
    "format": "assertion-reason",
    "source": {"label": "Competency-based question · teachers' bank"},
    "style": {"hook": "examiner", "opening": "predict-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "recap-trap"},
    "question": question,
    "hook": {"title": "Class 12 · Integrals · 1 mark",
             "text": "The examiner reads one letter. Right letter: 1 mark. Wrong letter: 0."},
    "intro": intro,
    "figures": {k: FIGS[k] for k in ("mirror", "verdict")},
    "sections": [
        {"id": "test", "title": "Test the claim", "scenes": [s01, s02, s03, s04]},
        {"id": "letter", "title": "The letter", "scenes": [s05]},
    ],
    "remember": ["Limits a to b: replace x by a+b−x, not b−x",
                 "Adding gives 2I: halve it, then judge (A)"],
    "words": words,
    "end": end,
}

# the copy must hold every line of the teachers' model answer, in order
Q = json.load(open(os.path.join(HERE, "question.json"), encoding="utf-8"))
assert Q["question"]["options"] == OPTIONS
copy = []
for sec in lesson["sections"]:
    for sc in sec["scenes"]:
        for it in sc["board"]:
            if it["type"] == "write": copy.append(it["text"])
            if it["type"] == "point": copy.append(it["head"] + " : " + it["text"])
joined = " ".join(copy)
pos = 0
for row in Q["model_answer"]:
    for piece in [p.strip() for p in row["line"].replace("Assertion (A) : Let I", "Assertion (A) :\x00Let I").replace("dx (∵", "dx\x00(∵").replace("dx) …(2)", "dx)\x00…(2)").replace(". Hence, Reason", ".\x00Hence, Reason").split("\x00")]:
        i = joined.find(piece, pos) if piece != "…(2)" else joined.find("…(2)")
        assert i >= 0, ("model-answer piece missing or out of order", piece)
        if piece != "…(2)": pos = i

with open(os.path.join(HERE, "lesson.json"), "w", encoding="utf-8") as f:
    json.dump(lesson, f, ensure_ascii=False, indent=1)
main = sum(len(s["hi"].split()) for s in intro + end["say"]) + sum(
    len(s["hi"].split()) for sec in lesson["sections"] for sc in sec["scenes"]
    for s in sc["say"] + next((o["say"] for o in (sc.get("ask") or {}).get("options", []) if o.get("ok")), []))
print(f"wrote lesson.json · main path {main} words, about {main / 2.6:.0f} s at 2.6 words a second (limit 75 s)")
