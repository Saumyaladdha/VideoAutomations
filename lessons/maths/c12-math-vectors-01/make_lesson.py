#!/usr/bin/env python3
"""Writes lesson.json for c12-math-vectors-01: the whole of Chapter 10, Case Based Q3 of the teachers' bank (4 marks):
(i) the vector PQ (1), (ii) the mid-point M (1), (iii) (a) R, internal 2:1 (2) OR (iii) (b) S, external 2:1 (2).

22 December 2026, the teachers' second review. The Maths teacher: "Question incomplete hai, CBSE me case based 4 marks me hi aata
hai. Iske (i) or (ii) part question me given hi nahi hai." and, on the copy check, "Bas first or last step likhne ke full marks kar
rakhe hai, jabki overall calculation par marks distributed hone chahie." So:
- T5: the question card is the whole case, every part and the OR line, in the bank's words.
- T3: the marks are spread over the working, ½ a line: (i) the method line and the answer; (ii) the formula line and the answer;
  (iii) (a) the formula, the substitution, the main working line and the answer, ½ each; (iii) (b) the formula ½, the
  substitution ½ and the answer 1 (the teachers' answer has no expanded line, so the expanded line carries no mark: a student
  who wrote their answer gets the full 2). No line carries more than 1.
- T4: (iii) (b) is a part of its own with "alt": "iiia", its own section, its own copy with marks and its own ask.
Rules version 2, 4 marks: at most 210 s of voice on the main run ((i), (ii), (iii) (a)), 3 or 4 asks, the first within 20 s.

The asks (the outsider test, R7: the student does the step that needs the chapter; every wrong option is a computed real mistake):
1. (i) tiles, before any method is on the board: find PQ on paper. Wrong: p − q (the reverse), p + q. Three tiles: four vectors
   do not fit one line of a tile each at 360 px.
2. (iii) (a) mcq, before any formula is on the board: find R on paper. Wrong: the 2 on p (the 1:2 point), two-thirds of PQ (not
   started from P), external division. (The mid-point option of the 2-mark lesson went: it is now the answer of part (ii).)
3. (iii) (a) examine: Aman's copy puts the 2 on p (kept from the 2-mark lesson, which passed an independent check).
4. (iii) (b) cell, the OR part: the formula for S as a grid, numerator by row, denominator by column (the sign of external division
   and the weights). Wrong cells: R's formula, mixed signs (two ways), the 2 on p (two ways). Each nudge is computed below.
(ii) has no ask: once (i) is done, the mid-point is the average of the two vectors, which a student without the chapter can find;
Sir writes it and names the trap ((q − p)/2 is half of PQ, not M). Main run: tiles, mcq, examine: one choose-one in three.

The copy is the teachers' model answer (question.json -> model_answer), in their order and words, plus two lines said here:
the closing "Hence, …" sentence of (iii) (a) (as before) and of (iii) (b), and one working line of (iii) (b),
"= (8−1)î+(−2−2)ĵ+(10+1)k̂", unmarked (final check, 22 Dec: a mark on a line the teachers' answer lacks would cut a mark
from a student who wrote their answer). Figures: fig_route.py (route, ext).
usage: python3 lessons/maths/c12-math-vectors-01/make_lesson.py"""
import json, os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))

# ---- the numbers of the answer, checked before anything is written
p, q = (1, 2, -1), (4, -1, 5)
add = lambda a, b: tuple(x + y for x, y in zip(a, b))
sub = lambda a, b: tuple(x - y for x, y in zip(a, b))
mul = lambda k, a: tuple(k * x for x in a)
# (i) PQ = q − p
PQ = sub(q, p)
assert PQ == (3, -3, 6) and (4 - 1, -1 - 2, 5 + 1) == PQ and 5 - (-1) == 5 + 1
QP_, SUM_ = sub(p, q), add(p, q)                                                       # wrong tiles: p − q (the reverse), p + q
assert QP_ == (-3, 3, -6) and SUM_ == (5, 1, 4) and len({PQ, QP_, SUM_}) == 3
# (ii) M = (p + q)/2
M = tuple(F(x, 2) for x in add(p, q))
assert add(p, q) == (1 + 4, 2 - 1, -1 + 5) == (5, 1, 4) and M == (F(5, 2), F(1, 2), 2)
assert tuple(F(x, 2) for x in PQ) != M                                                 # (q − p)/2 is half of PQ, not M
# (iii) (a) R = (2q + 1·p)/(2 + 1)
two_q = mul(2, q)
num = add(two_q, p)
r = tuple(F(x, 3) for x in num)
assert two_q == (8, -2, 10) and num == (9, 0, 9) and r == (3, 0, 3)
assert (8 + 1, -2 + 2, 10 - 1) == (9, 0, 9) and 2 + 1 == 3
assert sub(r, p) == mul(2, sub(q, r))                                                    # PR = 2 RQ: R is the 2:1 point, nearer Q
SWAP = tuple(F(2 * a + b, 3) for a, b in zip(p, q))                                      # option: the 2 multiplied into vector p
FRAC = tuple(F(2 * x, 3) for x in PQ)                                                    # option: two-thirds of PQ, not started from P
EXT = tuple(F(2 * b - a, 2 - 1) for a, b in zip(p, q))                                   # option: external division, (2q − p)/(2 − 1)
assert SWAP == (2, 1, 1) and FRAC == (2, -2, 4) and EXT == (7, -4, 11) and len({SWAP, FRAC, EXT, r}) == 4
assert add(p, FRAC) == r                                                                 # p + (2/3)PQ is R: FRAC only forgot to start from P
_t = lambda X: [F(x - a, b - a) for x, a, b in zip(X, p, q)]                             # X = P + t (Q − P): t in each component
assert set(_t(SWAP)) == {F(1, 3)} and set(_t(EXT)) == {2} and set(_t(r)) == {F(2, 3)} and len(set(_t(FRAC))) > 1   # FRAC is not on PQ
# (iii) (b) S = (2q − 1·p)/(2 − 1)
s = tuple(F(x, 1) for x in sub(two_q, p))
assert s == (7, -4, 11) and (8 - 1, -2 - 2, 10 + 1) == (7, -4, 11) and 10 - (-1) == 10 + 1 and 2 - 1 == 1
assert sub(s, p) == mul(2, sub(s, q)) and set(_t(s)) == {2}                              # PS = 2 QS, S beyond Q
# the cell grid of (iii) (b): rows = the numerator, columns = the denominator; each cell's point, so each nudge says what it is
ROWS = [add(two_q, p), sub(two_q, p), sub(mul(2, p), q)]                                 # 2q + 1·p, 2q − 1·p, 2p − 1·q
COLS = [3, 1]                                                                            # 2 + 1, 2 − 1
CELL = {(i + 1, j + 1): tuple(F(x, c) for x in row) for i, row in enumerate(ROWS) for j, c in enumerate(COLS)}
assert CELL[(2, 2)] == s and CELL[(1, 1)] == r and len(set(CELL.values())) == 6
assert CELL[(3, 2)] == (-2, 5, -7) and set(_t(CELL[(3, 2)])) == {-1}                     # 2p − q: the external 1:2 point, beyond P
assert CELL[(1, 2)] == (9, 0, 9) and CELL[(2, 1)] == (F(7, 3), F(-4, 3), F(11, 3)) and CELL[(3, 1)] == (F(-2, 3), F(5, 3), F(-7, 3))


def S(hi, dev, en): return {"hi": hi, "dev": dev, "en": en}


P_VEC = "\\hat{i}+2\\hat{j}−\\hat{k}"
Q_VEC = "4\\hat{i}−\\hat{j}+5\\hat{k}"
TWO_Q = "8\\hat{i}−2\\hat{j}+10\\hat{k}"
ANS = "3\\hat{i}+3\\hat{k}"
PQ_T = "3\\hat{i}−3\\hat{j}+6\\hat{k}"
M_T = "{5/2}\\hat{i}+{1/2}\\hat{j}+2\\hat{k}"
S_T = "7\\hat{i}−4\\hat{j}+11\\hat{k}"
GIVEN = "(given : \\vec{p} = " + P_VEC + ", \\vec{q} = " + Q_VEC + ")"         # each part's board: the data, as a side note

question = {
    "text": "A drone starts from a point P and flies in a straight line to a point Q. With respect to its control station at the origin, "
            "the position vectors of P and Q are [[p|" + P_VEC + "]] and [[q|" + Q_VEC + "]] respectively. "
            "Checkpoints are to be marked on the line PQ using the section formula.\nBased on the above information, answer the following questions :",
    "parts": [
        "(i) Find the vector \\vec{PQ}.",
        "(ii) Find the position vector of the mid-point M of PQ.",
        "(iii) (a) Find the position vector of the point R which divides PQ internally in the ratio 2:1.",
        "OR",
        "(iii) (b) Find the position vector of the point S which divides PQ externally in the ratio 2:1.",
    ],
}

intro = [
    S("Drone ka case, 4 marks: har point pehle khud nikalo.",
      "ड्रोन का केस, फ़ोर मार्क्स: हर पॉइंट पहले ख़ुद निकालो।",
      "The drone case, 4 marks: find each point yourself first."),
]

ROUTE_GIVEN = ["P", "seg", "Q", "O", "arrP", "arrQ"]

# ---------------------------------------------------------------- the case (always played)
s01 = {
    "id": "s01", "title": "The route",
    "say": [
        S("Drone P se Q tak straight line me udta hai; control station origin par hai.",
          "ड्रोन, पी से क्यू तक स्ट्रेट लाइन में उड़ता है; कंट्रोल स्टेशन ओरिजिन पर है।",
          "The drone flies straight from P to Q; the control station is at the origin."),
        S("P aur Q ke position vectors: vector p aur vector q.",
          "पी और क्यू के पोज़िशन वेक्टर्स: वेक्टर पी और वेक्टर क्यू।",
          "The position vectors of P and Q: vector p and vector q."),
    ],
    "board": [
        {"at": 0, "type": "fig", "fig": "route"},
        {"at": 0, "type": "question", "label": "Case-based · teachers' bank"},
        {"at": 0.05, "type": "show", "ids": ["P"]},
        {"at": 0.2, "type": "show", "ids": ["seg"]},
        {"at": 0.3, "type": "show", "ids": ["Q"]},
        {"at": 0.75, "type": "show", "ids": ["O"]},
        {"at": 1.15, "type": "mark", "target": "p", "style": "underline"},
        {"at": 1.3, "type": "mark", "target": "q", "style": "underline"},
        {"at": 1.5, "type": "show", "ids": ["arrP"]},
        {"at": 1.6, "type": "show", "ids": ["arrQ"]},
        # the written line comes after the figure changes: the board follows the newest written line
        {"at": 1.8, "type": "write", "color": "blue", "answer": True, "text": "Let \\vec{p} = " + P_VEC + " and \\vec{q} = " + Q_VEC + "."},
    ],
}

# ---------------------------------------------------------------- (i) the vector PQ: 1 mark = ½ the method line + ½ the answer
s01a = {
    "id": "s01a", "title": "Find PQ yourself",
    "say": [
        S("Part one: vector PQ copy me nikalo; wo kya aata hai?",
          "पार्ट वन: वेक्टर पी क्यू कॉपी में निकालो; वो क्या आता है?",
          "Part (i): find vector PQ in your copy; what does it come to?"),
    ],
    "board": [
        {"at": 0, "type": "fig", "fig": "route"},
        {"at": 0.02, "type": "show", "ids": ROUTE_GIVEN},
        {"at": 0.02, "type": "heading", "text": "(i)"},
        {"at": 0.05, "type": "write", "size": "sm", "color": "blue", "text": GIVEN},
        {"at": 0.4, "type": "show", "ids": ["pq"]},
    ],
    # no method on the board before the ask: which vector minus which is the student's step (the outsider test)
    "ask": {
        "kind": "tiles", "device": "compute", "xp": 10,
        "prompt": "Find \\vec{PQ} on paper, then tap it (one of 3)",
        "options": [
            {"v": "rev", "t": "−3\\hat{i}+3\\hat{j}−6\\hat{k}", "say": [
                S("Ye Q se P wala vector hai, opposite direction; phir socho.",
                  "ये क्यू से पी वाला वेक्टर है, ऑपोज़िट डायरेक्शन; फिर सोचो।",
                  "This is the vector from Q to P, the reverse direction; think again.")]},
            {"v": "sum", "t": "5\\hat{i}+\\hat{j}+4\\hat{k}", "say": [
                S("Do position vectors jodne se PQ nahi banta; phir socho.",
                  "दो पोज़िशन वेक्टर्स जोड़ने से पी क्यू नहीं बनता; फिर सोचो।",
                  "Adding the two position vectors does not give PQ; think again.")]},
            {"v": "ok", "t": PQ_T, "ok": True, "say": [
                S("Sahi direction!", "सही डायरेक्शन!", "Right direction!"),
                S("PQ matlab Q ka vector minus P ka.",
                  "पी क्यू मतलब क्यू का वेक्टर माइनस पी का।",
                  "PQ means Q's vector minus P's.")]},
        ],
        "hint": [
            S("Vector p me kya add karein ki vector q mile?",
              "वेक्टर पी में क्या ऐड करें कि वेक्टर क्यू मिले?",
              "What must be added to vector p to give vector q?"),
            S("Wahi vector PQ hai.", "वही वेक्टर पी क्यू है।", "That is vector PQ.")],
    },
}

s01b = {
    "id": "s01b", "title": "PQ in the copy",
    "say": [
        S("Triangle law se: PQ equal hai q minus p ke.",
          "ट्रायंगल लॉ से: पी क्यू इक्वल है, क्यू माइनस पी के।",
          "By the triangle law: PQ equals q minus p."),
        S("4 minus 1, minus 1 minus 2, aur 5 minus minus 1.",
          "फ़ोर माइनस वन, माइनस वन माइनस टू, और फ़ाइव माइनस माइनस वन।",
          "4 minus 1, minus 1 minus 2, and 5 minus minus 1."),
        S("To PQ: 3 i cap, minus 3 j cap, plus 6 k cap.",
          "तो पी क्यू: थ्री आई कैप, माइनस थ्री जे कैप, प्लस सिक्स के कैप।",
          "So PQ is 3 i cap, minus 3 j cap, plus 6 k cap."),
    ],
    "board": [
        {"at": 0.45, "type": "write", "color": "blue", "mark": "½", "text": "\\vec{PQ} = \\vec{q}−\\vec{p}"},
        {"at": 0.8, "type": "write", "size": "sm", "color": "blue", "text": "(\\vec{p}+\\vec{PQ} = \\vec{q} : triangle law)"},
        {"at": 1.15, "type": "write", "indent": 1, "color": "blue", "answer": True, "text": "= (4−1)\\hat{i}+(−1−2)\\hat{j}+(5+1)\\hat{k}"},
        {"at": 1.7, "type": "write", "size": "sm", "color": "blue", "text": "(\\hat{k} : 5−(−1) = 5+1)"},
        {"at": 2.45, "type": "write", "indent": 1, "color": "green", "mark": "½", "text": "= " + PQ_T},
    ],
}

# ---------------------------------------------------------------- (ii) the mid-point M: 1 mark = ½ the formula line + ½ the answer
s01c = {
    "id": "s01c", "title": "The mid-point M",
    "say": [
        S("Part two: mid-point M ka position vector, p plus q by 2.",
          "पार्ट टू: मिड-पॉइंट एम का पोज़िशन वेक्टर, पी प्लस क्यू बाय टू।",
          "Part (ii): the position vector of the mid-point M is p plus q over 2."),
        S("q minus p by 2 nahi: wo aadha PQ hai.",
          "क्यू माइनस पी बाय टू नहीं: वो आधा पी क्यू है।",
          "Not q minus p over 2: that is half of PQ."),
        S("p plus q: 5, 1, 4; phir har ek ko 2 se divide.",
          "पी प्लस क्यू: फ़ाइव, वन, फ़ोर; फिर हर एक को टू से डिवाइड।",
          "p plus q is 5, 1, 4; then divide each by 2."),
    ],
    "board": [
        {"at": 0, "type": "fig", "fig": "route"},
        {"at": 0.02, "type": "show", "ids": ROUTE_GIVEN},
        {"at": 0.02, "type": "hide", "ids": ["pq"]},
        {"at": 0.02, "type": "heading", "text": "(ii)"},
        {"at": 0.05, "type": "write", "size": "sm", "color": "blue", "text": GIVEN},
        {"at": 0.3, "type": "show", "ids": ["M"]},
        {"at": 0.65, "type": "write", "color": "blue", "mark": "½", "text": "Position vector of M = {\\vec{p}+\\vec{q}/2}"},
        {"at": 1.45, "type": "write", "size": "sm", "color": "blue", "text": "(not {\\vec{q}−\\vec{p}/2} : that is half of \\vec{PQ})"},
        {"at": 2.3, "type": "write", "size": "sm", "color": "blue", "text": "(\\vec{p}+\\vec{q} : 1+4 = 5, 2−1 = 1, −1+5 = 4)"},
        {"at": 2.55, "type": "write", "indent": 1, "color": "blue", "answer": True, "text": "= {5\\hat{i}+\\hat{j}+4\\hat{k}/2}"},
        {"at": 2.9, "type": "write", "indent": 1, "color": "green", "mark": "½", "text": "= " + M_T},
    ],
}

# ---------------------------------------------------------------- (iii) (a) R, internal 2:1: 2 marks = ½ formula + ½ substitution + ½ working + ½ answer
SWAP_T = "2\\hat{i}+\\hat{j}+\\hat{k}"
FRAC_T = "2\\hat{i}−2\\hat{j}+4\\hat{k}"
EXT_T = "7\\hat{i}−4\\hat{j}+11\\hat{k}"

# Ask: the calculation itself, before any formula is on the board (the figure with R at 2 parts : 1 part)
s02 = {
    "id": "s02", "title": "Find R yourself",
    "say": [
        S("Part three a: R, PQ ko internally 2:1 me divide karta hai.",
          "पार्ट थ्री ए: आर, पी क्यू को इंटरनली, टू इज़ टू वन में डिवाइड करता है।",
          "Part (iii)(a): R divides PQ internally in 2:1."),
        S("Section formula se R copy me nikalo: uska position vector kya hai?",
          "सेक्शन फ़ॉर्मूला से आर कॉपी में निकालो: उसका पोज़िशन वेक्टर क्या है?",
          "Find R in your copy with the section formula: what is its position vector?"),
    ],
    "board": [
        {"at": 0, "type": "fig", "fig": "route"},
        {"at": 0.02, "type": "show", "ids": ROUTE_GIVEN},
        {"at": 0.02, "type": "hide", "ids": ["pq", "M"]},
        {"at": 0.02, "type": "heading", "text": "(iii) (a)"},
        {"at": 0.05, "type": "write", "size": "sm", "color": "blue", "text": GIVEN},
        {"at": 0.55, "type": "show", "ids": ["cuts", "R"]},
        {"at": 0.75, "type": "show", "ids": ["two"]},
        {"at": 0.9, "type": "show", "ids": ["one"]},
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
            {"v": "frac", "t": FRAC_T, "say": [
                S("Ye sirf PQ ka two-third hai; position vector O se shuru hota hai, phir socho.",
                  "ये सिर्फ़ पी क्यू का टू-थर्ड है; पोज़िशन वेक्टर, ओ से शुरू होता है, फिर सोचो।",
                  "This is only two-thirds of PQ; a position vector starts from O; think again.")]},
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
        {"at": 0.55, "type": "write", "indent": 1, "color": "blue", "mark": "½", "text": "= {2\\vec{q}+1⋅\\vec{p}/2+1}", "check_text": "Position vector of R = {2\\vec{q}+1⋅\\vec{p}/2+1}"},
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
        {"at": 1.5, "type": "write", "indent": 1, "color": "blue", "mark": "½", "text": "= {(" + TWO_Q + ")+(" + P_VEC + ")/3}"},
        {"at": 1.8, "type": "write", "size": "sm", "color": "blue", "text": "(below : 2+1 = 3)"},
        {"at": 2.2, "type": "write", "size": "sm", "color": "blue", "text": "(\\hat{i} : 8+1 = 9, \\hat{j} : −2+2 = 0, \\hat{k} : 10−1 = 9)"},
        {"at": 2.95, "type": "write", "indent": 1, "color": "blue", "mark": "½", "text": "= {9\\hat{i}+0\\hat{j}+9\\hat{k}/3}"},
        {"at": 3.3, "type": "write", "size": "sm", "color": "blue", "text": "({9/3} = 3, {0/3} = 0 : 0\\hat{j} is not written)"},
        {"at": 3.7, "type": "write", "indent": 1, "color": "green", "mark": "½", "text": "= " + ANS},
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
        {"at": 0.3, "type": "write", "color": "green", "answer": True, "text": "Hence, R's position vector is " + ANS + "."},
        {"at": 0.7, "type": "pulse", "ids": ["ans"]},
    ],
}

# ---------------------------------------------------------------- (iii) (b) S, external 2:1 (the OR part): 2 marks: formula ½, substitution ½, answer 1
# Ask: the formula for S, before any of it is on the board: a grid, numerator by row, denominator by column
ROWH = ["2\\vec{q}+1⋅\\vec{p}", "2\\vec{q}−1⋅\\vec{p}", "2\\vec{p}−1⋅\\vec{q}"]
COLH = ["÷ (2+1)", "÷ (2−1)"]
s07 = {
    "id": "s07", "title": "S, outside PQ",
    "say": [
        S("Part three b: S, PQ ko externally 2:1 me divide karta hai.",
          "पार्ट थ्री बी: एस, पी क्यू को एक्सटर्नली, टू इज़ टू वन में डिवाइड करता है।",
          "Part (iii)(b): S divides PQ externally in 2:1."),
        S("S, PQ ke bahar, Q ke aage hai: PS 2 parts, QS 1 part.",
          "एस, पी क्यू के बाहर, क्यू के आगे है: पी एस टू पार्ट्स, क्यू एस वन पार्ट।",
          "S is outside PQ, beyond Q: PS is 2 parts, QS is 1 part."),
        S("S ka formula grid me dhundho: upar kya, neeche kya?",
          "एस का फ़ॉर्मूला ग्रिड में ढूँढो: ऊपर क्या, नीचे क्या?",
          "Find S's formula in the grid: what goes above, and what below?"),
    ],
    "board": [
        {"at": 0, "type": "fig", "fig": "ext"},
        {"at": 0.02, "type": "show", "ids": ["P", "seg", "Q"]},
        {"at": 0.02, "type": "heading", "text": "(iii) (b)"},
        {"at": 0.05, "type": "write", "size": "sm", "color": "blue", "text": GIVEN},
        {"at": 1.1, "type": "show", "ids": ["ext", "S"]},
        {"at": 1.55, "type": "show", "ids": ["ps"]},
        {"at": 1.8, "type": "show", "ids": ["qs"]},
    ],
    "ask": {
        "kind": "cell", "device": "where-in-grid", "xp": 10,
        "prompt": "S's formula: row = top of the fraction, column = bottom",
        "label": "Tap one of the 6 boxes",
        "rows": 3, "cols": 2, "rowh": ROWH, "colh": COLH, "ok": [2, 2], "value": "✓", "bracket": "none",
        "wrong": [
            {"cell": [1, 1], "say": [
                S("Ye R ka formula hai, internal division ka; S kahan hai, phir socho.",
                  "ये आर का फ़ॉर्मूला है, इंटरनल डिवीज़न का; एस कहाँ है, फिर सोचो।",
                  "This is R's formula, for internal division; where is S; think again.")]},
            {"cell": [1, 2], "say": [
                S("Upar plus, neeche minus: signs ka mix ho gaya; phir socho.",
                  "ऊपर प्लस, नीचे माइनस: साइन्स का मिक्स हो गया; फिर सोचो।",
                  "Plus above, minus below: the signs are mixed; think again.")]},
            {"cell": [2, 1], "say": [
                S("Upar minus, neeche plus: ye bhi mix hai; phir socho.",
                  "ऊपर माइनस, नीचे प्लस: ये भी मिक्स है; फिर सोचो।",
                  "Minus above, plus below: this is mixed too; think again.")]},
            {"cell": [3, 1], "say": [
                S("Yahan 2, vector p par hai, aur neeche plus; phir socho.",
                  "यहाँ टू, वेक्टर पी पर है, और नीचे प्लस; फिर सोचो।",
                  "Here the 2 is on vector p, and plus below; think again.")]},
            {"cell": [3, 2], "say": [
                S("Yahan 2, vector p par hai; S kis end ke paas hai, phir socho.",
                  "यहाँ टू, वेक्टर पी पर है; एस किस एंड के पास है, फिर सोचो।",
                  "Here the 2 is on vector p; which end is S near; think again.")]},
        ],
        "ok_say": [
            S("Formula pakka!", "फ़ॉर्मूला पक्का!", "Formula locked!"),
            S("External me upar minus, neeche bhi minus.",
              "एक्सटर्नल में ऊपर माइनस, नीचे भी माइनस।",
              "External: minus above, and minus below too."),
        ],
        "hint": [
            S("Figure dekho: S kis end ke paas hai, aur PQ ke andar ya bahar?",
              "फ़िगर देखो: एस किस एंड के पास है, और पी क्यू के अंदर या बाहर?",
              "Look at the figure: which end is S near, and is it inside or outside PQ?")],
    },
}

s08 = {
    "id": "s08", "title": "S in the copy",
    "say": [
        S("Copy me: 2 vector q minus 1 into vector p, by 2 minus 1.",
          "कॉपी में: टू वेक्टर क्यू, माइनस वन इनटू वेक्टर पी, बाय टू माइनस वन।",
          "In the copy: 2 vector q minus 1 into vector p, over 2 minus 1."),
        S("Neeche 2 minus 1, yaani 1: divide karne ko kuch nahi.",
          "नीचे टू माइनस वन, यानी वन: डिवाइड करने को कुछ नहीं।",
          "Below, 2 minus 1 is 1: there is nothing to divide."),
        S("2 vector q yaani 8, minus 2, 10; usme se p subtract karo.",
          "टू वेक्टर क्यू यानी एट, माइनस टू, टेन; उसमें से पी सब्ट्रैक्ट करो।",
          "2 vector q is 8, minus 2, 10; subtract p from it."),
        S("i cap: 8 minus 1; j cap: minus 2 minus 2.",
          "आई कैप: एट माइनस वन; जे कैप: माइनस टू माइनस टू।",
          "i cap: 8 minus 1; j cap: minus 2 minus 2."),
        S("k cap: 10 minus minus 1, yaani 11.",
          "के कैप: टेन माइनस माइनस वन, यानी इलेवन।",
          "k cap: 10 minus minus 1, that is 11."),
        S("To S: 7 i cap, minus 4 j cap, plus 11 k cap.",
          "तो एस: सेवन आई कैप, माइनस फ़ोर जे कैप, प्लस इलेवन के कैप।",
          "So S is 7 i cap, minus 4 j cap, plus 11 k cap."),
    ],
    "board": [
        {"at": 0.1, "type": "write", "wrap": True, "color": "blue", "answer": True, "text": "Position vector of S, dividing PQ externally in the ratio 2:1,"},
        {"at": 0.45, "type": "write", "indent": 1, "color": "blue", "mark": "½", "text": "= {2\\vec{q}−1⋅\\vec{p}/2−1}", "check_text": "Position vector of S = {2\\vec{q}−1⋅\\vec{p}/2−1}"},
        {"at": 0.9, "type": "write", "size": "sm", "color": "blue", "text": "(external division, so − above and below)"},
        {"at": 1.5, "type": "write", "size": "sm", "color": "blue", "text": "(below : 2−1 = 1)"},
        {"at": 2.3, "type": "write", "size": "sm", "color": "blue", "text": "(2\\vec{q} = 2(" + Q_VEC + ") = " + TWO_Q + ")"},
        {"at": 2.75, "type": "write", "indent": 1, "color": "blue", "mark": "½", "text": "= (" + TWO_Q + ")−(" + P_VEC + ")"},
        {"at": 3.5, "type": "write", "indent": 1, "color": "blue", "text": "= (8−1)\\hat{i}+(−2−2)\\hat{j}+(10+1)\\hat{k}"},
        {"at": 4.4, "type": "write", "size": "sm", "color": "blue", "text": "(\\hat{k} : 10−(−1) = 10+1)"},
        {"at": 5.35, "type": "write", "indent": 1, "color": "green", "mark": "1", "text": "= " + S_T},
        {"at": 5.85, "type": "write", "color": "green", "answer": True, "text": "Hence, S's position vector is " + S_T + "."},
        {"at": 5.9, "type": "pulse", "ids": ["S"]},
    ],
}

end = {
    "title": "Drone route: PQ, M, then R or S",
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
    "remember_at": [0.2, 0.5, 0.85],
}

words = [
    ["position vector", "The vector from the origin to a point.", "Here it runs from the control station to the drone's point."],
    ["with respect to", "Measured from that point.", "P and Q are measured from the control station, which is the origin."],
    ["respectively", "In the same order.", "The first vector is for P and the second is for Q."],
    ["mid-point", "The point that divides a segment in the ratio 1:1.", "M is halfway between P and Q."],
    ["divides internally", "The point lies on the segment, between its two ends.", "R lies on the path, between P and Q."],
    ["ratio 2:1", "The first part is 2 when the second part is 1.", "PR is 2 parts and RQ is 1 part, so PQ is 3 parts in all."],
    ["divides externally", "The point lies on the line produced, outside the segment.", "S lies beyond Q, with PS : QS = 2 : 1."],
]

lesson = {
    "id": "c12-math-vectors-01",
    "rules": 2,
    "class": 12,
    "subject": "Mathematics",
    "chapter": "Vector Algebra",
    "topic": "Section formula",
    "title": "Drone route: PQ, M, R, S",
    "marks": 4,
    "pattern": "situation-application",
    "format": "case",
    "source": {"label": "Competency-based question · teachers' bank"},
    "style": {"hook": "common-mistake", "opening": "read-and-mark", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "what-if-challenge"},
    "question": question,
    "hook": {"title": "Class 12 · Vector Algebra · 4 marks",
             "text": "(i), (ii), then (iii) (a) or (b): one route. Find each answer yourself, then the line where Aman lost his mark."},
    "intro": intro,
    "figures": {"route": open(os.path.join(HERE, "fig_route.svg"), encoding="utf-8").read().strip(),
                "ext": open(os.path.join(HERE, "fig_ext.svg"), encoding="utf-8").read().strip()},
    "parts": [
        {"key": "i", "label": "(i)", "title": "The vector PQ", "marks": 1},
        {"key": "ii", "label": "(ii)", "title": "The mid-point M", "marks": 1},
        {"key": "iiia", "label": "(iii) (a)", "title": "R divides PQ internally", "marks": 2},
        {"key": "iiib", "label": "(iii) (b)", "title": "S divides PQ externally", "marks": 2, "alt": "iiia"},
    ],
    "sections": [
        {"id": "read", "title": "The drone's route", "scenes": [s01]},
        {"id": "pq", "part": "i", "title": "(i) The vector PQ", "scenes": [s01a, s01b]},
        {"id": "mid", "part": "ii", "title": "(ii) The mid-point M", "scenes": [s01c]},
        {"id": "formula", "part": "iiia", "title": "(iii) (a) Find R, then Aman’s copy", "scenes": [s02, s03]},
        {"id": "checkpoint", "part": "iiia", "title": "(iii) (a) Checkpoint R", "scenes": [s04, s05, s06]},
        {"id": "external", "part": "iiib", "title": "(iii) (b) Checkpoint S", "scenes": [s07, s08]},
    ],
    "remember": ["\\vec{PQ} = \\vec{q}−\\vec{p}: Q's vector minus P's",
                 "R nearer Q: \\vec{q} takes the bigger number",
                 "Internal {m\\vec{q}+n\\vec{p}/m+n}, external {m\\vec{q}−n\\vec{p}/m−n}"],
    "words": words,
    "end": end,
}

# "I solved it → Check your copy" gives a line that starts with "=" the left side of the last written line with "=" in its section
# (runtime.js copySteps). Here that would be a bracketed side note ("(k̂ : 5−(−1) = 5+1)"), so every marked "=" line says what the
# check shows: (i)'s answer as "PQ = …", the others as written in the copy.
for sec in lesson["sections"]:
    for sc in sec["scenes"]:
        for it in sc["board"]:
            if it.get("mark") and it["type"] == "write" and it["text"].startswith("=") and "check_text" not in it:   # a line that names its own check text keeps it
                it["check_text"] = "\\vec{PQ} " + it["text"] if it["text"] == "= " + PQ_T else it["text"]

# the copy must hold every line of the teachers' model answer, in order ("OR" is the paper's line between the two alternatives:
# the student writes one of them, so it is not a line of the copy)
Q = json.load(open(os.path.join(HERE, "question.json"), encoding="utf-8"))
copy = [it.get("text", "") for sec in lesson["sections"] for sc in sec["scenes"] for it in sc["board"] if it["type"] in ("write", "heading")]
pos = 0
for row in Q["model_answer"]:
    if row["line"] == "OR": continue
    i = next((k for k in range(pos, len(copy)) if copy[k] == row["line"]), None)
    assert i is not None, ("model-answer line missing or out of order", row["line"])
    pos = i + 1
# the question card is the bank's question, word for word
assert [x.replace("[[p|", "").replace("[[q|", "").replace("]]", "") for x in [question["text"]] + question["parts"]] == [Q["question"]["text"]] + Q["question"]["parts"]
# T3: the marks of each part, at most 1 a line, add up to the part's marks
mv = lambda m: {"½": 0.5}.get(m, None) or float(m)
for part in lesson["parts"]:
    got = sum(mv(it["mark"]) for sec in lesson["sections"] if sec.get("part") == part["key"] for sc in sec["scenes"] for it in sc["board"] if it.get("mark"))
    assert got == part["marks"], (part["key"], got)
    assert all(mv(it["mark"]) <= 1 for sec in lesson["sections"] if sec.get("part") == part["key"] for sc in sec["scenes"] for it in sc["board"] if it.get("mark"))

with open(os.path.join(HERE, "lesson.json"), "w", encoding="utf-8") as f:
    json.dump(lesson, f, ensure_ascii=False, indent=1)
okl = lambda a: a.get("ok_say") or next((o["say"] for o in a.get("options", []) if o.get("ok")), [])
main_secs = [sec for sec in lesson["sections"] if sec.get("part") != "iiib"]
main = sum(len(s["hi"].split()) for s in intro + end["say"]) + sum(
    len(s["hi"].split()) for sec in main_secs for sc in sec["scenes"] for s in sc["say"] + okl(sc.get("ask") or {}))
alt = sum(len(s["hi"].split()) for sec in lesson["sections"] if sec.get("part") == "iiib" for sc in sec["scenes"] for s in sc["say"] + okl(sc.get("ask") or {}))
print(f"wrote lesson.json · main run {main} words, about {main / 2.6:.0f} s at 2.6 words a second (limit 210 s) · (iii) (b) adds {alt} words, about {alt / 2.6:.0f} s")
