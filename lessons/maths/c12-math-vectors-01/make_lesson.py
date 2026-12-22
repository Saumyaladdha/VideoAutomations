#!/usr/bin/env python3
"""Writes lesson.json for c12-math-vectors-01 (Chapter 10, Case Based Q3, part (iii) (a) of the teachers' bank).
Rules version 2 (teachers' review, 21 December 2026): 2 marks = at most 120 s of voice and 2 asks, the first within 20 s.
The Maths teacher: "many things that were spoken were not written; every step of the solution should be written."
So every multiplication (2 into vector q), every addition (8 + 1, −2 + 2, 10 − 1), the division by 3 and every reason
("internal division, so +") is a line or a small side working on the board.
The outsider test (R7; ask review 1): nobody who has not studied the chapter can answer an ask from the screen, and no
ask is arithmetic Sir has set up. Ask 1 is the calculation itself, as a prediction: the board has only the figure and
"Let p = …, q = …", no formula; the student finds R on paper and taps it. The wrong options are what the real mistakes
give (the 2 put on p; external division; the mid-point). Ask 2: the student marks Aman's copy; it shows no general
formula, so his wrong line cannot be found by matching letters. Then Sir writes every step, with no ask in between.
The hook and the intro do not say what Aman's slip is.
The copy is the teachers' model answer (question.json -> model_answer), in their order and words, plus the closing
"Hence, …" sentence the Mathematics guide asks for. The figure "route" is made by fig_route.py (fig_route.svg).
usage: python3 lessons/maths/c12-math-vectors-01/make_lesson.py"""
import json, os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))

# ---- the numbers of the answer, checked before anything is written
p, q = (1, 2, -1), (4, -1, 5)
two_q = tuple(2 * x for x in q)
num = tuple(a + b for a, b in zip(two_q, p))
r = tuple(F(x, 3) for x in num)
assert two_q == (8, -2, 10) and num == (9, 0, 9) and r == (3, 0, 3)
assert (8 + 1, -2 + 2, 10 - 1) == (9, 0, 9) and 2 + 1 == 3
assert tuple(a - b for a, b in zip(r, p)) == tuple(2 * (a - b) for a, b in zip(q, r))      # PR = 2 RQ: R is the 2:1 point, nearer Q
assert tuple(F(2 * a + b, 3) for a, b in zip(p, q)) == (2, 1, 1) != r                      # Aman's line 3 (2 on vector p) gives the 1:2 point, not R
SWAP = tuple(F(2 * a + b, 3) for a, b in zip(p, q))                                         # option: the 2 multiplied into vector p
EXT = tuple(F(2 * b - a, 2 - 1) for a, b in zip(p, q))                                      # option: external division, (2q − p)/(2 − 1)
MID = tuple(F(a + b, 2) for a, b in zip(p, q))                                              # option: the mid-point, (p + q)/2
assert SWAP == (2, 1, 1) and EXT == (7, -4, 11) and MID == (F(5, 2), F(1, 2), 2) and len({SWAP, EXT, MID, r}) == 4
# what Sir's nudges say about the wrong points: the 2-on-p point is nearer P; the external point is not between P and Q
_t = lambda X: [F(x - a, b - a) for x, a, b in zip(X, p, q)]                                # X = P + t (Q − P): t in each component
assert set(_t(SWAP)) == {F(1, 3)} and set(_t(EXT)) == {2} and set(_t(MID)) == {F(1, 2)} and set(_t(r)) == {F(2, 3)}


def S(hi, dev, en): return {"hi": hi, "dev": dev, "en": en}


P_VEC = "\\hat{i}+2\\hat{j}−\\hat{k}"
Q_VEC = "4\\hat{i}−\\hat{j}+5\\hat{k}"
TWO_Q = "8\\hat{i}−2\\hat{j}+10\\hat{k}"
ANS = "3\\hat{i}+3\\hat{k}"

question = {
    "text": "A drone starts from a point P and flies in a straight line to a point Q. With respect to its control station at the origin, "
            "the position vectors of P and Q are [[p|" + P_VEC + "]] and [[q|" + Q_VEC + "]] respectively. "
            "Checkpoints are to be marked on the line PQ using the section formula.\nBased on the above information, answer the following questions :",
    "parts": ["(iii) (a) Find the [[ask|position vector of the point R]] which divides PQ [[int|internally]] in the ratio [[ratio|2:1]]."],
}

intro = [
    S("Section formula, 2 marks: pehle R khud nikalo.",
      "सेक्शन फ़ॉर्मूला, टू मार्क्स: पहले आर ख़ुद निकालो।",
      "The section formula, 2 marks: first find R yourself."),
]

# ---------------------------------------------------------------- 1 · Check the formula
SWAP_T = "2\\hat{i}+\\hat{j}+\\hat{k}"
EXT_T = "7\\hat{i}−4\\hat{j}+11\\hat{k}"
MID_T = "{5/2}\\hat{i}+{1/2}\\hat{j}+2\\hat{k}"

s01 = {
    "id": "s01", "title": "The route",
    "say": [
        S("R drone ke route PQ ko internally 2:1 me divide karta hai.",
          "आर, ड्रोन के रूट पी क्यू को इंटरनली, टू इज़ टू वन में डिवाइड करता है।",
          "R divides the drone's route PQ internally in 2:1."),
        S("P aur Q ke position vectors: vector p aur vector q.",
          "पी और क्यू के पोज़िशन वेक्टर्स: वेक्टर पी और वेक्टर क्यू।",
          "The position vectors of P and Q: vector p and vector q."),
    ],
    "board": [
        {"at": 0, "type": "fig", "fig": "route"},
        {"at": 0, "type": "question", "label": "Case-based · teachers' bank"},
        {"at": 0.05, "type": "show", "ids": ["P"]},
        {"at": 0.2, "type": "show", "ids": ["seg"]},
        {"at": 0.3, "type": "show", "ids": ["Q", "O"]},
        {"at": 0.45, "type": "mark", "target": "ask", "style": "highlight"},
        {"at": 0.6, "type": "mark", "target": "int", "style": "underline"},
        {"at": 0.72, "type": "mark", "target": "ratio", "style": "underline"},
        {"at": 0.78, "type": "show", "ids": ["cuts", "R"]},
        {"at": 0.84, "type": "show", "ids": ["two"]},
        {"at": 0.92, "type": "show", "ids": ["one"]},
        {"at": 1.15, "type": "mark", "target": "p", "style": "underline"},
        {"at": 1.3, "type": "mark", "target": "q", "style": "underline"},
        {"at": 1.5, "type": "show", "ids": ["arrP"]},
        {"at": 1.6, "type": "show", "ids": ["arrQ"]},
        # the written line comes after the figure changes: the board follows the newest written line, so it sits just above the card
        {"at": 1.8, "type": "write", "color": "blue", "answer": True, "text": "Let \\vec{p} = " + P_VEC + " and \\vec{q} = " + Q_VEC + "."},
    ],
}

# Ask 1: the calculation itself, before any formula is on the board (the figure, and the "Let …" line just above the card)
s02 = {
    "id": "s02", "title": "Find R yourself",
    "say": [
        S("Section formula se R copy me nikalo: uska position vector kya hai?",
          "सेक्शन फ़ॉर्मूला से आर कॉपी में निकालो: उसका पोज़िशन वेक्टर क्या है?",
          "Find R in your copy with the section formula: what is its position vector?"),
    ],
    "board": [
        {"at": "ans", "type": "show", "ids": ["ans"]},
    ],
    "ask": {
        "kind": "mcq", "device": "predict-then-see", "xp": 10,
        "prompt": "Find R on paper, then tap its position vector (one of 4)",
        "options": [
            {"v": "swap", "t": SWAP_T, "say": [
                S("Ye point P ke paas padta hai; par R, Q ke paas hai, phir socho.",
                  "ये पॉइंट, पी के पास पड़ता है; पर आर, क्यू के पास है, फिर सोचो।",
                  "This point lies near P; but R is near Q; think again.")]},
            {"v": "mid", "t": MID_T, "say": [
                S("Ye PQ ka mid-point hai; 2:1 me R beech me nahi hota, phir socho.",
                  "ये पी क्यू का मिड-पॉइंट है; टू इज़ टू वन में, आर बीच में नहीं होता, फिर सोचो।",
                  "This is the mid-point of PQ; in 2:1, R is not in the middle; think again.")]},
            {"v": "ok", "t": ANS, "ok": True, "say": [
                S("Perfect!", "परफ़ेक्ट!", "Perfect!"),
                S("Ab dekho, Aman ka mark kahan gaya.",
                  "अब देखो, अमन का मार्क कहाँ गया।",
                  "Now see where Aman lost his mark.")]},
            {"v": "ext", "t": EXT_T, "say": [
                S("Ye point PQ ke bahar hai; R, P aur Q ke beech hota hai, phir socho.",
                  "ये पॉइंट, पी क्यू के बाहर है; आर, पी और क्यू के बीच होता है, फिर सोचो।",
                  "This point is outside PQ; R lies between P and Q; think again.")]},
        ],
        "hint": [
            S("Figure dekho: R kis end ke paas hai?",
              "फ़िगर देखो: आर किस एंड के पास है?",
              "Look at the figure: which end is R near?")],
    },
}

s03 = {
    "id": "s03", "title": "Aman’s answer",
    "say": [
        S("Ek student, Aman, ne section formula aise lagaya.",
          "एक स्टूडेंट, अमन, ने सेक्शन फ़ॉर्मूला ऐसे लगाया।",
          "A student, Aman, applied the section formula like this."),
        S("Tum examiner ho: kaunsi line galat hai?",
          "तुम एग्ज़ामिनर हो: कौनसी लाइन ग़लत है?",
          "You are the examiner: which line is wrong?"),
    ],
    "board": [
        {"at": 0.4, "type": "copy", "who": "Aman", "lines": [
            "m : n = PR : RQ = 2 : 1",
            "internal division, so +",
            "\\vec{r} = {2\\vec{p}+1⋅\\vec{q}/2+1}"]},
        {"at": "ok:1.3", "type": "show", "ids": ["w2"]},
        {"at": "ok:1.6", "type": "show", "ids": ["w1"]},
        {"at": "ok:1.8", "type": "status", "text": "R is nearer Q: Q’s vector takes the 2", "tone": "green"},
    ],
    "ask": {
        "kind": "examine", "device": "be-the-examiner", "prompt": "Mark each line of Aman’s answer ✓ or ✗, then tap Done marking", "xp": 15,
        "lines": [
            {"ok": True, "say": [
                S("PQ ko 2:1 me divide karna matlab PR pehle, RQ baad me, phir socho.",
                  "पी क्यू को, टू इज़ टू वन में डिवाइड करना मतलब, पी आर पहले, आर क्यू बाद में, फिर सोचो।",
                  "Dividing PQ in 2:1 means PR first, then RQ; think again.")]},
            {"ok": True, "say": [
                S("R, P aur Q ke beech hai: internal division me plus hi aata hai, phir socho.",
                  "आर, पी और क्यू के बीच है: इंटरनल डिवीज़न में प्लस ही आता है, फिर सोचो।",
                  "R lies between P and Q: internal division always takes plus; think again.")]},
            {"ok": False, "say": [
                S("Figure dekho: R, Q ke paas hai; 2 kis vector par hona chahiye, phir socho.",
                  "फ़िगर देखो: आर, क्यू के पास है; टू किस वेक्टर पर होना चाहिए, फिर सोचो।",
                  "Look at the figure: R is near Q; which vector should the 2 be on; think again.")]},
        ],
        "ok_say": [
            S("Sharp examiner!", "शार्प एग्ज़ामिनर!", "A sharp examiner!"),
            S("Line 3 me 2 galat vector par laga hai.",
              "लाइन थ्री में टू ग़लत वेक्टर पर लगा है।",
              "In line 3 the 2 sits on the wrong vector."),
        ],
        "hint": [
            S("Teeno lines figure se milao: ratio, sign, aur number kis vector par hai?",
              "तीनों लाइन्स फ़िगर से मिलाओ: रेशियो, साइन, और नंबर किस वेक्टर पर है?",
              "Check all three lines against the figure: the ratio, the sign, and which vector each number is on.")],
    },
}

# ---------------------------------------------------------------- 2 · Checkpoint R
s04 = {
    "id": "s04", "title": "The formula line",
    "say": [
        S("Copy me sahi line: 2 vector q plus 1 into vector p, by 2 plus 1.",
          "कॉपी में सही लाइन: टू वेक्टर क्यू, प्लस वन इनटू वेक्टर पी, बाय टू प्लस वन।",
          "The right line in the copy: 2 vector q plus 1 into vector p, by 2 plus 1."),
        S("Internal division, isliye dono plus.",
          "इंटरनल डिवीज़न, इसलिए दोनों प्लस।",
          "Internal division, so both are plus."),
    ],
    "board": [
        {"at": 0, "type": "fig", "fig": "route"},
        {"at": 0.02, "type": "show", "ids": ["O", "seg", "P", "Q", "cuts", "R", "two", "one", "arrP", "arrQ", "w2", "w1", "ans"]},
        {"at": 0, "type": "heading", "text": "(iii) (a)"},
        {"at": 0.25, "type": "write", "wrap": True, "color": "blue", "answer": True, "text": "Position vector of R, dividing PQ internally in the ratio 2:1,"},
        {"at": 0.55, "type": "write", "indent": 1, "color": "blue", "mark": "1", "text": "= {2\\vec{q}+1⋅\\vec{p}/2+1}"},
        {"at": 0.9, "type": "write", "size": "sm", "color": "blue", "text": "(section formula : {m\\vec{q}+n\\vec{p}/m+n}, m = 2, n = 1)"},
        {"at": 1.4, "type": "write", "size": "sm", "color": "blue", "text": "(internal division, so + above and below)"},
        {"at": 1.7, "type": "pulse", "ids": ["w2", "w1"]},
        {"at": 1.8, "type": "write", "size": "sm", "color": "blue", "text": "(R is nearer Q, so 2 goes with \\vec{q})"},
    ],
}

s05 = {
    "id": "s05", "title": "The steps in the copy",
    "say": [
        S("Values rakho: 2 vector q, yaani 8, minus 2, 10.",
          "वैल्यूज़ रखो: टू वेक्टर क्यू, यानी एट, माइनस टू, टेन।",
          "Put in the values: 2 vector q, that is 8, minus 2, 10."),
        S("1 into vector p add karo; neeche 2 plus 1, 3.",
          "वन इनटू वेक्टर पी ऐड करो; नीचे टू प्लस वन, थ्री।",
          "Add 1 into vector p; below, 2 plus 1 is 3."),
        S("i cap me 8 plus 1, 9; j cap me zero; k cap me 9.",
          "आई कैप में एट प्लस वन, नाइन; जे कैप में ज़ीरो; के कैप में नाइन।",
          "In i cap, 8 plus 1 is 9; in j cap, zero; in k cap, 9."),
        S("Ab 3 se divide karo: zero j cap likhte nahi.",
          "अब थ्री से डिवाइड करो: ज़ीरो जे कैप लिखते नहीं।",
          "Now divide by 3: zero j cap is not written."),
    ],
    "board": [
        {"at": 0.1, "type": "write", "indent": 1, "color": "blue", "answer": True, "text": "= {2(" + Q_VEC + ")+1(" + P_VEC + ")/2+1}"},
        {"at": 0.4, "type": "write", "size": "sm", "color": "blue", "text": "(2\\vec{q} = 2(" + Q_VEC + ") = " + TWO_Q + ")"},
        {"at": 1.2, "type": "write", "size": "sm", "color": "blue", "text": "(1⋅\\vec{p} = " + P_VEC + ")"},
        {"at": 1.5, "type": "write", "indent": 1, "color": "blue", "answer": True, "text": "= {(" + TWO_Q + ")+(" + P_VEC + ")/3}"},
        {"at": 1.8, "type": "write", "size": "sm", "color": "blue", "text": "(below : 2+1 = 3)"},
        {"at": 2.2, "type": "write", "size": "sm", "color": "blue", "text": "(\\hat{i} : 8+1 = 9, \\hat{j} : −2+2 = 0, \\hat{k} : 10−1 = 9)"},
        {"at": 2.95, "type": "write", "indent": 1, "color": "blue", "answer": True, "text": "= {9\\hat{i}+0\\hat{j}+9\\hat{k}/3}"},
        {"at": 3.3, "type": "write", "size": "sm", "color": "blue", "text": "({9/3} = 3, {0/3} = 0 : 0\\hat{j} is not written)"},
        {"at": 3.7, "type": "write", "indent": 1, "color": "green", "answer": True, "text": "= " + ANS},
    ],
}

s06 = {
    "id": "s06", "title": "The answer line",
    "say": [
        S("Last me Hence line likho: yahi answer hai.",
          "लास्ट में हेंस लाइन लिखो: यही आंसर है।",
          "Last, write the Hence line: this is the answer."),
    ],
    "board": [
        {"at": 0.3, "type": "write", "color": "green", "mark": "1", "text": "Hence, R's position vector is " + ANS + "."},
        {"at": 0.7, "type": "pulse", "ids": ["ans"]},
    ],
}

end = {
    "title": "Checkpoint R: " + ANS,
    "card": "Try it: ratio 1:2. Where is R now?",
    "card_at": 1.4,
    "answer": True,
    "say": [
        S("Yaad rakho: R jis end ke paas hai, bada number usi ke vector par.",
          "याद रखो: आर जिस एंड के पास है, बड़ा नंबर उसी के वेक्टर पर।",
          "Remember: the end R is near is the one whose vector takes the bigger number."),
        S("Ab socho: ratio 1:2 ho, to R kahan hoga?",
          "अब सोचो: रेशियो वन इज़ टू टू हो, तो आर कहाँ होगा?",
          "Now think: if the ratio were 1:2, where would R be?"),
    ],
    "remember_at": [0.5, 0.9],
}

words = [
    ["position vector", "The vector from the origin to a point.", "Here it runs from the control station to the drone's point."],
    ["with respect to", "Measured from that point.", "P and Q are measured from the control station, which is the origin."],
    ["divides internally", "The point lies on the segment, between its two ends.", "R lies on the path, between P and Q."],
    ["ratio 2:1", "The first part is 2 when the second part is 1.", "PR is 2 parts and RQ is 1 part, so PQ is 3 parts in all."],
    ["respectively", "In the same order.", "The first vector is for P and the second is for Q."],
]

lesson = {
    "id": "c12-math-vectors-01",
    "rules": 2,
    "class": 12,
    "subject": "Mathematics",
    "chapter": "Vector Algebra",
    "topic": "Section formula",
    "title": "Section formula: R at 2:1",
    "marks": 2,
    "pattern": "formula-numerical",
    "format": "numerical",
    "source": {"label": "Competency-based question · teachers' bank"},
    "style": {"hook": "common-mistake", "opening": "read-and-mark", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "what-if-challenge"},
    "question": question,
    "hook": {"title": "Class 12 · Vector Algebra · 2 marks",
             "text": "Find R yourself first. Then find the line where Aman lost a mark."},
    "intro": intro,
    "figures": {"route": open(os.path.join(HERE, "fig_route.svg"), encoding="utf-8").read().strip()},
    "sections": [
        {"id": "formula", "title": "Find R, then Aman’s copy", "scenes": [s01, s02, s03]},
        {"id": "checkpoint", "title": "Checkpoint R", "scenes": [s04, s05, s06]},
    ],
    "remember": ["R nearer Q: \\vec{q} takes the bigger number",
                 "Internal m : n gives {m\\vec{q}+n\\vec{p}/m+n}"],
    "words": words,
    "end": end,
}

# the copy must hold every line of the teachers' model answer, in order
Q = json.load(open(os.path.join(HERE, "question.json"), encoding="utf-8"))
copy = [it.get("text", "") for sec in lesson["sections"] for sc in sec["scenes"] for it in sc["board"] if it["type"] in ("write", "heading")]
pos = 0
for row in Q["model_answer"]:
    i = next((k for k in range(pos, len(copy)) if copy[k] == row["line"]), None)
    assert i is not None, ("model-answer line missing or out of order", row["line"])
    pos = i + 1

with open(os.path.join(HERE, "lesson.json"), "w", encoding="utf-8") as f:
    json.dump(lesson, f, ensure_ascii=False, indent=1)
okl = lambda a: a.get("ok_say") or next((o["say"] for o in a.get("options", []) if o.get("ok")), [])
main = sum(len(s["hi"].split()) for s in intro + end["say"]) + sum(
    len(s["hi"].split()) for sec in lesson["sections"] for sc in sec["scenes"] for s in sc["say"] + okl(sc.get("ask") or {}))
print(f"wrote lesson.json · main path {main} words, about {main / 2.6:.0f} s at 2.6 words a second (limit 120 s)")
