#!/usr/bin/env python3
"""Writes lesson.json for c12-math-determinants-01 (Chapter 4, Case Based Q2 of the teachers' bank), path (iii) (a).
Rules version 2 (teachers' review, 21 December 2026): 4 marks = at most 210 s of voice and 3 or 4 asks, the first
within 20 s, no talk over 45 s. The Maths teacher: "many things that were spoken were not written; every step of the
solution should be written." So every expansion line, each of the nine cofactors with its working, the transpose that
makes adj A, the division by |A| and the sign change are lines or small side workings on the board; each product
inside a minor (3×4 − 1×2) is shown on the figure as that row and column are deleted.
The copy is the teachers' model answer (question.json -> model_answer), in their order; the small lines are side working.
Marks sit on the lines that make the model answer on the end board ("end": {"answer": true}): the matrix equation (1),
the expansion and the value of |A| (½ + ½), adj A (1: the nine cofactors, transposed), the formula and the inverse (½ + ½).
The outsider test (R7; ask review 1): nobody who has not studied the chapter can answer an ask from the screen, and no
ask is the arithmetic Sir has set up. Every ask comes BEFORE the line or the rule appears; the working is the proof.
Ask 1 (cell, the build): where Vikram's 3 boxes go in A, before "one row for each bill" is said; the bills stand side by
side on the figure, so A cannot be read off it. Ask 2 (mcq, 4 options): |A|, expanded on paper before any working is on
the board; the wrong options are a sign slip on the middle term, on the last term, and every minor worked as bc − ad.
Ask 3 (tiles): the cofactor A23 worked out on paper, with no sign row and no shaded row or column shown for it; the
wrong tiles are the minor without its sign and A32. Ask 4 (mcq): row 1 of adj A, before the transpose is said, written
or shown; the wrong options are row 1 of the cofactors copied and the minors with the signs dropped.
Figures: fig_scene.py (three, expand, minor), fig_adj.py (adj) and fig_sq.py (sq) write fig_<name>.svg; this script reads them.
They are plain diagrams: no shop scene, and a deleted row and column are a band behind the numbers, never a line through them.

The teachers' second review (22 December 2026). The Maths teacher: "Agar 3rd question ka 'OR' wala solve kiya … solution me
uske bare me pucha hi nahi or marks kat lie" and "3(b) choose krne ka koi option nahi dikh rha". So:
- T4: (iii) (b) "Determine P = A^2 − 5A" is a part of its own ("alt": "iiia"), section `sq`, with a carry of A, its own exam
  copy (the bank's lines after "OR", each checked below against question.json) and one ask: the entry in row 1, column 1 of
  A^2, worked on paper before any row or column is named (32; wrong: 25 = 5 squared, 35 = row 1 with row 1, 30 = column 1
  with column 1). A full run plays (iii) (a); the student picks (iii) (b) in "Or choose only the parts you need".
- T3: marks on the working, ½ a line, no line over 1. (i): the three equations ½ (on the last of them), the matrix form ½.
  (ii): the expansion ½, the value ½. (iii) (a): |A| ≠ 0 so A^{−1} exists ½, the matrix of cofactors ½ (the nine cofactor
  workings are side notes in brackets above it), adj A ½, A^{−1} ½. (iii) (b): the row-by-column sums ½, A^2 ½, 5A ½, P ½.
usage: python3 lessons/maths/c12-math-determinants-01/make_lesson.py"""
import json, os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))

# ---- the numbers of the answer, checked before anything is written
A = [[5, 3, 1], [2, 1, 3], [1, 2, 4]]
B = [160, 190, 250]
def minor(i, j):
    m = [[A[r][c] for c in range(3) if c != j] for r in range(3) if r != i]
    return m[0][0] * m[1][1], m[0][1] * m[1][0]
PROD = [[minor(i, j) for j in range(3)] for i in range(3)]                 # the two products inside each minor
COF = [[(-1) ** (i + j) * (PROD[i][j][0] - PROD[i][j][1]) for j in range(3)] for i in range(3)]
assert PROD[0] == [(4, 6), (8, 3), (4, 1)] and PROD[1] == [(12, 2), (20, 1), (10, 3)] and PROD[2] == [(9, 1), (15, 2), (5, 6)]
assert COF == [[-2, -5, 3], [-10, 19, -7], [8, -13, -1]]
DET = sum(A[0][j] * COF[0][j] for j in range(3))
assert DET == 5 * (4 - 6) - 3 * (8 - 3) + 1 * (4 - 1) == 5 * (-2) - 3 * 5 + 1 * 3 == -10 - 15 + 3 == -22
assert 5 * (4 - 6) + 3 * (8 - 3) + 1 * (4 - 1) == 8                        # wrong option: the middle term taken +
assert 5 * (4 - 6) - 3 * (8 - 3) - 1 * (4 - 1) == -28                      # wrong option: the last term taken −
assert 5 * (6 - 4) - 3 * (3 - 8) + 1 * (1 - 4) == 22                       # wrong option: every minor worked as bc − ad
assert COF[1][2] == -7 and PROD[1][2][0] - PROD[1][2][1] == 7 and COF[2][1] == -13      # ask 3: A23; the minor without its sign; A32
MINORS = [[PROD[i][j][0] - PROD[i][j][1] for j in range(3)] for i in range(3)]
ADJ = [[COF[j][i] for j in range(3)] for i in range(3)]
assert ADJ == [[-2, -10, 8], [-5, 19, -13], [3, -7, -1]]
INV22 = [[-x for x in row] for row in ADJ]                                 # A inverse = (1/22) × this
assert INV22 == [[2, 10, -8], [5, -19, 13], [-3, 7, 1]]
for i in range(3):                                                         # A × A inverse = I
    for j in range(3):
        assert sum(F(A[i][k] * INV22[k][j], 22) for k in range(3)) == (1 if i == j else 0)
X = [sum(F(INV22[i][k] * B[k], 22) for k in range(3)) for i in range(3)]
assert X == [10, 20, 50]                                                   # the end card: pen ₹ 10, bag ₹ 20, box ₹ 50
assert [sum(A[i][k] * X[k] for k in range(3)) for i in range(3)] == B

# ---- (iii) (b), the OR alternative: P = A^2 − 5A, row by column
TERMS = [[[A[i][k] * A[k][j] for k in range(3)] for j in range(3)] for i in range(3)]   # the three products inside each entry
A2 = [[sum(t) for t in row] for row in TERMS]
assert A2 == [[32, 20, 18], [15, 13, 17], [13, 13, 23]]
FIVEA = [[5 * x for x in row] for row in A]
assert FIVEA == [[25, 15, 5], [10, 5, 15], [5, 10, 20]]
PM = [[A2[i][j] - FIVEA[i][j] for j in range(3)] for i in range(3)]
assert PM == [[7, 5, 13], [5, 8, 2], [8, 3, 3]]
assert all(sum(A[i][k] * A[k][j] for k in range(3)) - 5 * A[i][j] == PM[i][j] for i in range(3) for j in range(3))
# the ask: the entry in row 1, column 1 of A^2; every wrong tile is what a real mistake gives
assert TERMS[0][0] == [25, 6, 1] and A2[0][0] == 32
assert A[0][0] ** 2 == 25                                                  # each entry squared
assert sum(A[0][k] * A[0][k] for k in range(3)) == 35                      # row 1 with row 1
assert sum(A[k][0] * A[k][0] for k in range(3)) == 30                      # column 1 with column 1
assert len({32, 25, 35, 30}) == 4


def S(hi, dev, en): return {"hi": hi, "dev": dev, "en": en}
def n(v): return str(v).replace("-", "−")
def mat(M): return "\\mat{" + ";".join(",".join(n(x) for x in row) for row in M) + "}"
def cof_line(i, j):
    """one cofactor with the products inside its minor, a side working in brackets: (A_{21} = −(3×4−1×2) = −(12−2) = −10).
    The marked copy line under the nine is the matrix of cofactors (T3: no run of unmarked working lines before a mark)."""
    m = [[A[r][c] for c in range(3) if c != j] for r in range(3) if r != i]
    a, b = PROD[i][j]; sg = "+" if (i + j) % 2 == 0 else "−"
    assert (m[0][0] * m[1][1], m[0][1] * m[1][0]) == (a, b)
    return f"(A_{{{i + 1}{j + 1}}} = {sg}({m[0][0]}×{m[1][1]}−{m[0][1]}×{m[1][0]}) = {sg}({a}−{b}) = {n(COF[i][j])})"
def row(v): return ", ".join(n(x) for x in v)


MA = mat(A)
MX = "\\mat{x;y;z}"
MB = "\\mat{160;190;250}"
MCOF = "Matrix of cofactors = " + mat(COF)
# (iii) (b): the bank's lines after "OR" (question.json model_answer), each built from the numbers above and checked against it
SQ_SET = "A^2 = " + MA + MA
SQ_SUMS = "= \\mat{" + ";".join(",".join("+".join(str(t) for t in TERMS[i][j]) for j in range(3)) for i in range(3)) + "}"
SQ_VAL = "= " + mat(A2)
SQ_5A = "5A = " + mat(FIVEA)
SQ_P = "∴ P = A^2−5A"
SQ_DIFF = "= \\mat{" + ";".join(",".join(f"{A2[i][j]}−{FIVEA[i][j]}" for j in range(3)) for i in range(3)) + "}"
SQ_ANS = "= " + mat(PM)
_bank = [x["line"] for x in json.load(open(os.path.join(HERE, "question.json"), encoding="utf-8"))["model_answer"]]
_or = _bank[_bank.index("OR") + 2:]
assert _bank[_bank.index("OR") + 1] == "(iii) (b)"
assert _or == [SQ_SET, SQ_SUMS, SQ_VAL, SQ_5A, SQ_P, SQ_DIFF, SQ_ANS], (_or, [SQ_SET, SQ_SUMS, SQ_VAL, SQ_5A, SQ_P, SQ_DIFF, SQ_ANS])

question = {
    "text": "Gautam buys [[g|5 pens, 3 bags and 1 instrument box and pays a sum of ₹ 160]]. From the same shop, Vikram buys "
            "[[v|2 pens, 1 bag and 3 instrument boxes and pays a sum of ₹ 190]]. Also Ankur buys "
            "[[a|1 pen, 2 bags and 4 instrument boxes and pays a sum of ₹ 250]].\nBased on the above information, answer the following questions :",
    "parts": ["(i) Convert the given above situation into a [[p1|matrix equation of the form AX = B]].",
              "(ii) [[p2|Find |A|]].",
              "(iii) (a) [[p3|Find A^{−1}]].",
              "OR",
              "(iii) (b) [[p4|Determine P = A^2 − 5A]]."],
}

parts = [
    {"key": "i", "label": "(i)", "title": "Bills to AX = B", "marks": 1},
    {"key": "ii", "label": "(ii)", "title": "The value of |A|", "marks": 1,
     "carry": ["From (i): A = " + MA],
     "say": [S("Part one se A mila tha: teeno bills ke coefficients ka grid.",
               "पार्ट वन से ए मिला था, तीनों बिल्स के कोएफ़िशिएंट्स का ग्रिड।",
               "Part (i) gave us A: the grid of the coefficients of the three bills.")]},
    {"key": "iiia", "label": "(iii) (a)", "title": "The inverse by the adjoint", "marks": 2,
     "carry": ["From (i): A = " + MA, "From (ii): |A| = 5(4−6)−3(8−3)+1(4−1)", "= −22"],
     "say": [S("Part two se determinant A mila: minus 22.",
               "पार्ट टू से डिटर्मिनेंट ए मिला: माइनस ट्वेंटी टू।",
               "Part (ii) gave |A|: minus 22.")]},
    # T4 (teachers' second review): the OR alternative is a part of its own; a full run plays (iii) (a)
    {"key": "iiib", "label": "(iii) (b)", "title": "P = A² − 5A", "marks": 2, "alt": "iiia",
     "carry": ["From (i): A = " + MA],
     "say": [S("Part one se A mila tha; ab isi A ka square chahiye.",
               "पार्ट वन से ए मिला था; अब इसी ए का स्क्वेयर चाहिए।",
               "Part (i) gave us A; now we need the square of this A.")]},
]

intro = [
    S("Teen bills, teen unknown prices.",
      "तीन बिल्स, तीन अननोन प्राइसेज़।",
      "Three bills, three unknown prices."),
]

THREE = ["gau", "vik", "ank", "tx", "ty", "tz"]

# ---------------------------------------------------------------- the three bills (shared opening)
s01 = {
    "id": "s01", "title": "Three bills",
    "say": [
        S("Gautam, Vikram aur Ankur: teeno ke bills dekho.",
          "गौतम, विक्रम और अंकुर: तीनों के बिल्स देखो।",
          "Gautam, Vikram and Ankur: look at the three bills."),
        S("Pen, bag aur box ke prices: x, y, z.",
          "पेन, बैग और बॉक्स के प्राइसेज़: एक्स, वाई, ज़ेड।",
          "The prices of a pen, a bag and a box: x, y and z."),
    ],
    "board": [
        {"at": 0, "type": "fig", "fig": "three"},
        {"at": 0, "type": "question", "label": "Case-based · teachers' bank"},
        {"at": 0.1, "type": "show", "ids": ["gau"]},
        {"at": 0.12, "type": "mark", "target": "g", "style": "underline"},
        {"at": 0.3, "type": "show", "ids": ["vik"]},
        {"at": 0.32, "type": "mark", "target": "v", "style": "underline"},
        {"at": 0.5, "type": "show", "ids": ["ank"]},
        {"at": 0.52, "type": "mark", "target": "a", "style": "underline"},
        {"at": 1.5, "type": "show", "ids": ["tx"]},
        {"at": 1.65, "type": "show", "ids": ["ty"]},
        {"at": 1.8, "type": "show", "ids": ["tz"]},
        {"at": 1.85, "type": "write", "wrap": True, "color": "blue",
         "text": "Let the cost of one pen, one bag and one instrument box be ₹ x, ₹ y and ₹ z respectively."},
    ],
}

# ---------------------------------------------------------------- (i) Bills to AX = B
s02 = {
    "id": "s02", "title": "Where does it go in A?",
    "say": [
        S("Teeno bills ek matrix equation banenge: A X equal to B.",
          "तीनों बिल्स एक मैट्रिक्स इक्वेशन बनेंगे: ए एक्स इक्वल टू बी।",
          "The three bills will make one matrix equation: AX = B."),
        S("Vikram ke 3 boxes ka 3, matrix A me kahan jayega?",
          "विक्रम के थ्री बॉक्सेज़ का थ्री, मैट्रिक्स ए में कहाँ जाएगा?",
          "Vikram's 3 boxes: where does this 3 go in the matrix A?"),
    ],
    "board": [
        {"at": 0, "type": "fig", "fig": "three"},
        {"at": 0.02, "type": "show", "ids": THREE},
        {"at": 0.05, "type": "heading", "text": "(i)"},
        {"at": 0.5, "type": "write", "color": "blue", "size": "sm", "text": "(to find : A, X and B, with AX = B)"},
        {"at": 1.2, "type": "pulse", "ids": ["vik"]},
        {"at": "ans", "type": "write", "color": "blue", "size": "sm", "text": "(A : one row a bill; columns x, y, z)"},
    ],
    "ask": {
        "kind": "cell", "device": "where-in-grid", "xp": 10,
        "prompt": "Vikram bought 3 instrument boxes. Tap the cell of A where this 3 goes",
        "rows": 3, "cols": 3, "ok": [2, 3], "name": "A =", "bracket": "mat", "value": "3",
        "wrong": [
            {"cell": [3, 2], "say": [
                S("Yahan bill column ban gaya; A me har bill ek row hai, phir socho.",
                  "यहाँ बिल कॉलम बन गया; ए में हर बिल एक रो है, फिर सोचो।",
                  "Here the bill became a column; in A each bill is a row; think again.")]},
            {"cell": [1, 3], "say": [
                S("Column 3 sahi hai; par row 1 Gautam ka bill hai, phir socho.",
                  "कॉलम थ्री सही है; पर रो वन गौतम का बिल है, फिर सोचो।",
                  "Column 3 is right; but row 1 is Gautam's bill; think again.")]},
        ],
        "ok_say": [
            S("Bilkul sahi!", "बिल्कुल सही!", "Exactly right!"),
            S("Vikram ki row 2 hai, aur z ka column 3.",
          "विक्रम की रो टू है, और ज़ेड का कॉलम थ्री।",
          "Vikram’s row is 2, and the column of z is 3."),
        ],
        "hint": [
            # final check fix 1: the hint no longer states the rule the ask tests
            S("Pehle Vikram ka bill x, y aur z ki equation me likho.",
              "पहले विक्रम का बिल, एक्स, वाई और ज़ेड की इक्वेशन में लिखो।",
              "First write Vikram's bill as an equation in x, y and z.")],
    },
}

s03 = {
    "id": "s03", "title": "The matrix equation",
    "say": [
        S("Har bill ek equation: Gautam ka 5 x plus 3 y plus z equal to 160.",
          "हर बिल एक इक्वेशन: गौतम का, फ़ाइव एक्स प्लस थ्री वाई प्लस ज़ेड, इक्वल टू वन सिक्सटी।",
          "Each bill is one equation: Gautam's is 5x + 3y + z = 160."),
        S("Isi tarah Vikram aur Ankur ke bills: do aur equations.",
          "इसी तरह विक्रम और अंकुर के बिल्स: दो और इक्वेशन्स।",
          "In the same way Vikram's and Ankur's bills: two more equations."),
        S("Matrix form: coefficients ka grid, into column x, y, z, equal to amounts ka column.",
          "मैट्रिक्स फ़ॉर्म: कोएफ़िशिएंट्स का ग्रिड, इनटू कॉलम एक्स, वाई, ज़ेड, इक्वल टू अमाउंट्स का कॉलम।",
          "In matrix form: the grid of coefficients, times the column x, y, z, equals the column of amounts."),
        S("Yaani AX equal to B; A, X, B alag bhi likho.",
          "यानी ए एक्स इक्वल टू बी; ए, एक्स, बी अलग भी लिखो।",
          "That is, AX = B; write A, X and B separately too."),
    ],
    "board": [
        {"at": 0.15, "type": "write", "color": "blue", "text": "According to the given information,"},
        {"at": 0.3, "type": "pulse", "ids": ["gau"]},
        {"at": 0.4, "type": "write", "color": "blue", "text": "5x+3y+z = 160"},
        {"at": 1.2, "type": "pulse", "ids": ["vik"]},
        {"at": 1.3, "type": "write", "color": "blue", "text": "2x+y+3z = 190"},
        {"at": 1.5, "type": "pulse", "ids": ["ank"]},
        {"at": 1.6, "type": "write", "color": "blue", "mark": "½", "text": "x+2y+4z = 250", "check_text": "The three equations: 5x+3y+z = 160, 2x+y+3z = 190, x+2y+4z = 250"},      # the three equations: ½
        {"at": 2.1, "type": "write", "color": "blue", "text": "In matrix form,"},
        {"at": 2.45, "type": "write", "color": "blue", "mark": "½", "text": MA + MX + " = " + MB},   # the matrix form: ½
        {"at": 3.15, "type": "write", "color": "blue", "text": "that is, AX = B,"},
        {"at": 3.5, "type": "write", "color": "blue", "text": "where A = " + MA + ","},
        {"at": 3.8, "type": "write", "color": "blue", "text": "X = " + MX + ", B = " + MB},
    ],
}

# ---------------------------------------------------------------- (ii) |A|: the student expands it first
s04 = {
    "id": "s04", "title": "Find |A| yourself",
    "say": [
        S("Ab determinant A: copy me row 1 se expand karo.",
          "अब डिटर्मिनेंट ए: कॉपी में रो वन से एक्सपैंड करो।",
          "Now |A|: expand it along row 1 in your copy."),
        S("Poora solve karo: determinant A kitna hai?",
          "पूरा सॉल्व करो: डिटर्मिनेंट ए कितना है?",
          "Work it out fully: what is |A|?"),
    ],
    "board": [
        {"at": 0, "type": "fig", "fig": "expand"},
        {"at": 0.05, "type": "heading", "text": "(ii)"},
    ],
    "ask": {
        "kind": "mcq", "device": "compute", "prompt": "Expand |A| along row 1 on paper, then tap its value (one of 4)", "xp": 10,
        "options": [
            {"v": "plus", "t": "8", "say": [
                S("Yahan beech wala term plus ho gaya; row 1 ke signs plus, minus, plus, phir socho.",
                  "यहाँ बीच वाला टर्म प्लस हो गया; रो वन के साइन्स, प्लस, माइनस, प्लस, फिर सोचो।",
                  "Here the middle term was taken plus; the signs of row 1 are plus, minus, plus; think again.")]},
            {"v": "ok", "t": "−22", "ok": True, "say": [
                S("Bilkul!", "बिल्कुल!", "Exactly!"),
                S("Row 1 ke signs sahi lagaye, isliye minus 22.",
                  "रो वन के साइन्स सही लगाए, इसलिए माइनस ट्वेंटी टू।",
                  "You put the signs of row 1 correctly, so minus 22.")]},
            {"v": "last", "t": "−28", "say": [
                S("Last term ka sign plus hai: plus 1 into uska minor, phir socho.",
                  "लास्ट टर्म का साइन प्लस है: प्लस वन इनटू उसका माइनर, फिर सोचो।",
                  "The sign of the last term is plus: plus 1 into its minor; think again.")]},
            {"v": "rev", "t": "22", "say": [
                S("Har minor opposite order me subtract hua: pehle main diagonal ka product, phir socho.",
                  "हर माइनर ऑपोज़िट ऑर्डर में सबट्रैक्ट हुआ: पहले मेन डायगनल का प्रोडक्ट, फिर सोचो।",
                  "Every minor was subtracted in the opposite order: the main diagonal's product comes first; think again.")]},
        ],
        "hint": [
            S("5 ki row aur column delete karo: bache chaar numbers uska minor.",
              "फ़ाइव की रो और कॉलम डिलीट करो: बचे चार नंबर्स उसका माइनर।",
              "Delete the row and column of 5: the four numbers left are its minor.")],
    },
}

s05 = {
    "id": "s05", "title": "The steps in the copy",
    "say": [
        S("Copy me row 1 se expand karo.",
          "कॉपी में रो वन से एक्सपैंड करो।",
          "In the copy, expand along row 1."),
        S("5 ka minor: 1 into 4 minus 3 into 2.",
          "फ़ाइव का माइनर: वन इनटू फ़ोर, माइनस थ्री इनटू टू।",
          "The minor of 5: 1 into 4 minus 3 into 2."),
        S("Baaki do minors bhi isi tarah.",
          "बाक़ी दो माइनर्स भी इसी तरह।",
          "The other two minors in the same way."),
        S("To minus 10, minus 15, plus 3: minus 22.",
          "तो माइनस टेन, माइनस फ़िफ़्टीन, प्लस थ्री: माइनस ट्वेंटी टू।",
          "So minus 10, minus 15, plus 3: minus 22."),
    ],
    "board": [
        {"at": 0.5, "type": "show", "ids": ["sg1"]},
        {"at": 0.6, "type": "write", "color": "blue", "size": "sm", "text": "(expanding along R_1 : signs +, −, +)"},
        {"at": 1.15, "type": "show", "ids": ["h11", "x11"]},
        {"at": 1.3, "type": "write", "color": "blue", "size": "sm", "text": "|A| = 5\\det{1,3;2,4}−3\\det{2,3;1,4}+1\\det{2,1;1,2}"},
        {"at": 2.15, "type": "swap", "hide": ["h11", "x11"], "show": ["h12", "x12"]},
        {"at": 1.7, "type": "write", "color": "blue", "size": "sm", "indent": 1, "text": "= 5(1×4−3×2)−3(2×4−3×1)+1(2×2−1×1)"},
        {"at": 2.5, "type": "swap", "hide": ["h12", "x12"], "show": ["h13", "x13"]},
        {"at": 2.7, "type": "write", "color": "blue", "mark": "½", "text": "|A| = 5(4−6)−3(8−3)+1(4−1)"},
        {"at": 3.2, "type": "write", "color": "blue", "size": "sm", "indent": 1, "text": "= 5(−2)−3(5)+1(3)"},
        {"at": 3.5, "type": "write", "color": "blue", "indent": 1, "text": "= −10−15+3"},
        {"at": 3.8, "type": "write", "color": "green", "indent": 1, "mark": "½", "text": "= −22"},
    ],
}

# ---------------------------------------------------------------- (iii) (a) nine cofactors
# In s06 to s08 every change of the figure is followed at once by a written line: the board follows the newest written
# line, and after a figure change alone the player may glide back to the top of this long part and cover the last lines.
s06 = {
    "id": "s06", "title": "Does the inverse exist?",
    "say": [
        S("Determinant A zero nahi, isliye A inverse exists.",
          "डिटर्मिनेंट ए ज़ीरो नहीं, इसलिए ए इनवर्स एग्ज़िस्ट्स।",
          "|A| is not zero, so A inverse exists."),
        S("Cofactor A i j: minus 1 ki power i plus j, into minor.",
          "कोफ़ैक्टर ए आई जे: माइनस वन की पावर आई प्लस जे, इनटू माइनर।",
          "The cofactor A_ij: minus 1 to the power i + j, times the minor."),
        S("Row 1 ke cofactors: minus 2, minus 5, 3.",
          "रो वन के कोफ़ैक्टर्स: माइनस टू, माइनस फ़ाइव, थ्री।",
          "The cofactors of row 1: minus 2, minus 5, 3."),
    ],
    "board": [
        {"at": 0, "type": "fig", "fig": "minor"},
        {"at": 0.05, "type": "heading", "text": "(iii) (a)"},
        {"at": 0.45, "type": "write", "color": "blue", "mark": "½", "text": "Since |A| = −22 ≠ 0, A^{−1} exists."},
        {"at": 1.05, "type": "write", "color": "blue", "text": "Cofactors of the elements of A:"},
        {"at": 1.5, "type": "write", "color": "blue", "size": "sm", "text": "(A_{ij} = (−1)^{i+j} M_{ij}, M_{ij} : minor of a_{ij})"},
        {"at": 2.1, "type": "show", "ids": ["sr1", "h11", "x11"]},
        {"at": 2.15, "type": "write", "color": "blue", "size": "sm", "text": cof_line(0, 0)},
        {"at": 2.5, "type": "swap", "hide": ["h11", "x11"], "show": ["h12", "x12"]},
        {"at": 2.55, "type": "write", "color": "blue", "size": "sm", "text": cof_line(0, 1)},
        {"at": 2.8, "type": "swap", "hide": ["h12", "x12"], "show": ["h13", "x13"]},
        {"at": 2.85, "type": "write", "color": "blue", "size": "sm", "text": cof_line(0, 2)},
    ],
}

s07 = {
    "id": "s07", "title": "Row 2 of cofactors",
    "say": [
        S("A 2 1: 12 minus 2, sign minus, to minus 10.",
          "ए टू वन: ट्वेल्व माइनस टू, साइन माइनस, तो माइनस टेन।",
          "A21: 12 minus 2, the sign is minus, so minus 10."),
        S("A 2 2: 20 minus 1, sign plus, 19.",
          "ए टू टू: ट्वेंटी माइनस वन, साइन प्लस, नाइनटीन।",
          "A22: 20 minus 1, the sign is plus, 19."),
        S("Ab A 2 3 copy me nikalo: kitna hai?",
          "अब ए टू थ्री कॉपी में निकालो: कितना है?",
          "Now work out A23 in your copy: what is it?"),
    ],
    "board": [
        {"at": 0.2, "type": "swap", "hide": ["h13", "x13"], "show": ["h21", "x21"]},
        {"at": 0.25, "type": "write", "color": "blue", "size": "sm", "text": cof_line(1, 0)},
        {"at": 1.2, "type": "swap", "hide": ["h21", "x21"], "show": ["h22", "x22"]},
        {"at": 1.25, "type": "write", "color": "blue", "size": "sm", "text": cof_line(1, 1)},
        {"at": 2.1, "type": "hide", "ids": ["h22", "x22"]},          # nothing is shaded for A23: the student deletes the row and column
        {"at": "ans", "type": "show", "ids": ["sr2", "h23", "x23"]},
        {"at": "ans", "type": "write", "color": "blue", "size": "sm", "text": cof_line(1, 2)},
    ],
    "ask": {
        "kind": "tiles", "device": "units-or-sign", "prompt": "Work out the cofactor A_{23} on paper. Tap its value (one of 3)", "xp": 10,
        "options": [
            {"v": "ok", "t": n(COF[1][2]), "ok": True, "say": [
                S("Sahi, sign bhi pakda!", "सही, साइन भी पकड़ा!", "Right, and you caught the sign too!"),
                S("10 minus 3, 7; sign minus, to minus 7.",
          "टेन माइनस थ्री, सेवन; साइन माइनस, तो माइनस सेवन।",
          "10 minus 3 is 7; the sign is minus, so minus 7.")]},
            {"v": "sign", "t": n(MINORS[1][2]), "say": [
                S("Minor 7 sahi hai; ab position 2, 3 ka sign lagao, phir socho.",
                  "माइनर सेवन सही है; अब पोज़िशन टू, थ्री का साइन लगाओ, फिर सोचो।",
                  "The minor 7 is right; now put the sign of position 2, 3; think again.")]},
            {"v": "rc", "t": n(COF[2][1]), "say": [
                S("Ye A 3 2 hai; yahan row 2 aur column 3 delete karo, phir socho.",
                  "ये ए थ्री टू है; यहाँ रो टू और कॉलम थ्री डिलीट करो, फिर सोचो।",
                  "This is A32; here delete row 2 and column 3; think again.")]},
        ],
        "hint": [
            S("Row 2 aur column 3 delete karo; phir sign lagao.",
              "रो टू और कॉलम थ्री डिलीट करो; फिर साइन लगाओ।",
              "Delete row 2 and column 3; then put the sign.")],
    },
}

s08 = {
    "id": "s08", "title": "Row 3 of cofactors",
    "say": [
        S("Row 3 ke signs: plus, minus, plus.",
          "रो थ्री के साइन्स: प्लस, माइनस, प्लस।",
          "The signs of row 3: plus, minus, plus."),
        S("Cofactors: 8, minus 13, minus 1.",
          "कोफ़ैक्टर्स: एट, माइनस थर्टीन, माइनस वन।",
          "The cofactors: 8, minus 13, minus 1."),
        S("Ab nau cofactors unki position par ek matrix me likho.",
          "अब नौ कोफ़ैक्टर्स उनकी पोज़िशन पर एक मैट्रिक्स में लिखो।",
          "Now write the nine cofactors in their places, as one matrix."),
    ],
    "board": [
        {"at": 0.3, "type": "show", "ids": ["sr3"]},
        {"at": 1.1, "type": "swap", "hide": ["h23", "x23"], "show": ["h31", "x31"]},
        {"at": 1.15, "type": "write", "color": "blue", "size": "sm", "text": cof_line(2, 0)},
        {"at": 1.4, "type": "swap", "hide": ["h31", "x31"], "show": ["h32", "x32"]},
        {"at": 1.45, "type": "write", "color": "blue", "size": "sm", "text": cof_line(2, 1)},
        {"at": 1.7, "type": "swap", "hide": ["h32", "x32"], "show": ["h33", "x33"]},
        {"at": 1.75, "type": "write", "color": "blue", "size": "sm", "text": cof_line(2, 2)},
        {"at": 2.5, "type": "write", "color": "blue", "mark": "½", "text": MCOF, "check_text": "The nine cofactors (as a list or as one matrix): A_{11} = −2, A_{12} = −5, A_{13} = 3, A_{21} = −10, A_{22} = 19, A_{23} = −7, A_{31} = 8, A_{32} = −13, A_{33} = −1"},
    ],
}

# ---------------------------------------------------------------- (iii) (a) adj A: asked before the transpose is said or shown
assert ADJ[0] == [COF[k][0] for k in range(3)] == [-2, -10, 8]            # right: column 1 of the cofactors
assert COF[0] == [-2, -5, 3]                                               # wrong: row 1 of the cofactors copied
assert [MINORS[k][0] for k in range(3)] == [-2, 10, 8]                     # wrong: the minors of column 1, signs dropped
s09 = {
    "id": "s09", "title": "adj A",
    "say": [
        S("Ab in nau cofactors se adjoint A banao.",
          "अब इन नौ कोफ़ैक्टर्स से ऐडजॉइंट ए बनाओ।",
          "Now make adj A from these nine cofactors."),
        S("Uski row 1 kaunsi hai?",
          "उसकी रो वन कौनसी है?",
          "Which is its row 1?"),
    ],
    "board": [
        {"at": 0, "type": "fig", "fig": "adj"},
        {"at": "ans", "type": "show", "ids": ["hc1", "r1"]},
        {"at": "ans", "type": "write", "color": "blue", "size": "sm", "text": "(adj A : transpose of the cofactor matrix)"},
        {"at": "ok:1.3", "type": "show", "ids": ["r2", "r3"]},
        {"at": "ok:1.6", "type": "status", "text": "Columns of cofactors → rows of adj A", "tone": "green"},
    ],
    "ask": {
        "kind": "mcq", "device": "next-step", "prompt": "Tap row 1 of adj A (one of 3)", "xp": 10,
        "options": [
            {"v": "copy", "t": row(COF[0]), "say": [
                S("Ye cofactors ki row 1 hi hai; adjoint me transpose hota hai, phir socho.",
                  "ये कोफ़ैक्टर्स की रो वन ही है; ऐडजॉइंट में ट्रांसपोज़ होता है, फिर सोचो।",
                  "This is just row 1 of the cofactors; the adjoint takes the transpose; think again.")]},
            {"v": "ok", "t": row(ADJ[0]), "ok": True, "say": [
                S("Sahi row!", "सही रो!", "The right row!"),
                S("Cofactors ka column 1, adjoint A ki row 1 banta hai.",
                  "कोफ़ैक्टर्स का कॉलम वन, ऐडजॉइंट ए की रो वन बनता है।",
                  "Column 1 of the cofactors becomes row 1 of adj A.")]},
            {"v": "minors", "t": row([MINORS[k][0] for k in range(3)]), "say": [
                S("Yahan A 2 1 ka sign nahi laga: cofactor minus 10 hai, phir socho.",
                  "यहाँ ए टू वन का साइन नहीं लगा: कोफ़ैक्टर माइनस टेन है, फिर सोचो।",
                  "Here A21 has lost its sign: the cofactor is minus 10; think again.")]},
        ],
        "hint": [
            # final check fix 2: the hint asks for the definition, it does not give it
            S("Adjoint A ki definition yaad karo: cofactors ki matrix se ye kaise banta hai?",
              "ऐडजॉइंट ए की डेफ़िनिशन याद करो: कोफ़ैक्टर्स की मैट्रिक्स से ये कैसे बनता है?",
              "Recall the definition of adj A: how is it made from the matrix of cofactors?")],
    },
}

# ---------------------------------------------------------------- (iii) (a) the inverse
s10 = {
    "id": "s10", "title": "Divide by |A|",
    "say": [
        S("To adjoint A ye raha.",
          "तो ऐडजॉइंट ए ये रहा।",
          "So this is adj A."),
        S("A inverse equal to 1 by determinant A, into adjoint A.",
          "ए इनवर्स इक्वल टू, वन बाय डिटर्मिनेंट ए, इनटू ऐडजॉइंट ए।",
          "A inverse equals 1 by |A|, times adj A."),
        S("Determinant A minus 22 hai, to aage minus 1 by 22.",
          "डिटर्मिनेंट ए, माइनस ट्वेंटी टू है, तो आगे माइनस वन बाय ट्वेंटी टू।",
          "|A| is minus 22, so minus 1 by 22 comes in front."),
        S("Minus andar le jao: har entry ka sign change, aur yahi answer hai.",
          "माइनस अंदर ले जाओ: हर एंट्री का साइन चेंज, और यही आंसर है।",
          "Take the minus inside: every entry changes its sign, and this is the answer."),
    ],
    "board": [
        {"at": 0.3, "type": "write", "color": "blue", "mark": "½", "text": "adj A = " + mat(ADJ)},
        {"at": 1.3, "type": "write", "color": "blue", "text": "∴ A^{−1} = {1/|A|} adj A"},
        {"at": 2.2, "type": "write", "color": "blue", "size": "sm", "text": "(∵ |A| = −22)"},
        {"at": 2.5, "type": "write", "color": "blue", "indent": 1, "text": "= −{1/22} " + mat(ADJ)},
        {"at": 3.25, "type": "write", "color": "blue", "size": "sm", "text": "(−1 into every entry : each sign changes)"},
        {"at": 3.6, "type": "write", "color": "green", "indent": 1, "mark": "½", "text": "= {1/22} " + mat(INV22)},
    ],
}

# ---------------------------------------------------------------- (iii) (b) OR: P = A^2 − 5A (T4, the teachers' second review)
# The ask comes before any row or column is named, written or lit on the figure: the student works the entry in row 1,
# column 1 of A^2 on paper. An outsider squares the 5 (25); the other wrong tiles are row 1 with row 1 (35) and column 1
# with column 1 (30). The working on the answer (the lit row and column, the side note) is the proof.
s11 = {
    "id": "s11", "title": "One entry of A²",
    "say": [
        S("OR wala part: P equal to A square minus 5 A.",
          "ऑर वाला पार्ट: पी इक्वल टू, ए स्क्वेयर माइनस फ़ाइव ए।",
          "The OR part: P = A^2 − 5A."),
        S("A square yaani A into A: do matrices ka product.",
          "ए स्क्वेयर यानी ए इनटू ए: दो मैट्रिसेज़ का प्रोडक्ट।",
          "A^2 means A times A: the product of two matrices."),
        S("Copy me nikalo: A square ki row 1, column 1 wali entry kitni hai?",
          "कॉपी में निकालो: ए स्क्वेयर की रो वन, कॉलम वन वाली एंट्री कितनी है?",
          "Work it out in your copy: what is the entry in row 1, column 1 of A^2?"),
    ],
    "board": [
        {"at": 0, "type": "fig", "fig": "sq"},
        {"at": 0.05, "type": "heading", "text": "(iii) (b)"},
        {"at": 0.5, "type": "write", "color": "blue", "size": "sm", "text": "(to find : P = A^2 − 5A)"},
        {"at": 1.45, "type": "write", "color": "blue", "text": SQ_SET},
        {"at": "ans", "type": "show", "ids": ["rw1", "cl1"]},
        {"at": "ans", "type": "write", "color": "blue", "size": "sm", "text": "(R_1 × C_1 : 5×5+3×2+1×1 = 25+6+1 = 32)"},
    ],
    "ask": {
        "kind": "tiles", "device": "compute", "prompt": "Work out A^2, row 1, column 1, on paper. Tap its value (one of 4)", "xp": 10,
        "options": [
            {"v": "sq", "t": "25", "say": [
                S("Ye sirf 5 ka square hai; matrix ka square entry by entry nahi hota, phir socho.",
                  "ये सिर्फ़ फ़ाइव का स्क्वेयर है; मैट्रिक्स का स्क्वेयर एंट्री बाय एंट्री नहीं होता, फिर सोचो।",
                  "This is just 5 squared; a matrix is not squared entry by entry; think again.")]},
            {"v": "ok", "t": n(A2[0][0]), "ok": True, "say": [
                S("Sahi!", "सही!", "Right!"),
                S("Row 1 into column 1: 25 plus 6 plus 1, yaani 32.",
                  "रो वन इनटू कॉलम वन: ट्वेंटी फ़ाइव प्लस सिक्स प्लस वन, यानी थर्टी टू।",
                  "Row 1 into column 1: 25 + 6 + 1, that is 32.")]},
            {"v": "rr", "t": "35", "say": [
                S("Ye row 1 into row 1 ho gaya; doosre A se row nahi lete, phir socho.",
                  "ये रो वन इनटू रो वन हो गया; दूसरे ए से रो नहीं लेते, फिर सोचो।",
                  "That is row 1 times row 1; from the second A you do not take a row; think again.")]},
            {"v": "cc", "t": "30", "say": [
                S("Ye column 1 into column 1 hai; pehle A se column nahi lete, phir socho.",
                  "ये कॉलम वन इनटू कॉलम वन है; पहले ए से कॉलम नहीं लेते, फिर सोचो।",
                  "That is column 1 times column 1; from the first A you do not take a column; think again.")]},
        ],
        "hint": [
            S("A into A: pehle A se kya lete ho, aur doosre A se kya?",
              "ए इनटू ए: पहले ए से क्या लेते हो, और दूसरे ए से क्या?",
              "A times A: what do you take from the first A, and what from the second?")],
    },
}

s12 = {
    "id": "s12", "title": "A², 5A and P",
    "say": [
        S("Baaki entries bhi isi tarah: har row into har column.",
          "बाक़ी एंट्रीज़ भी इसी तरह: हर रो इनटू हर कॉलम।",
          "The other entries the same way: each row into each column."),
        S("Inko jodo: ye raha A square.",
          "इनको जोड़ो: ये रहा ए स्क्वेयर।",
          "Add them up: here is A^2."),
        S("5 A me A ki har entry 5 se multiply hoti hai.",
          "फ़ाइव ए में ए की हर एंट्री फ़ाइव से मल्टिप्लाई होती है।",
          "In 5A, every entry of A is multiplied by 5."),
        S("Ab A square se 5 A ki corresponding entries subtract karo.",
          "अब ए स्क्वेयर से फ़ाइव ए की कॉरेस्पॉन्डिंग एंट्रीज़ सबट्रैक्ट करो।",
          "Now subtract the corresponding entries of 5A from A^2."),
        S("Ye raha P, aur yahi answer hai.",
          "ये रहा पी, और यही आंसर है।",
          "Here is P, and this is the answer."),
    ],
    "board": [
        {"at": 0.45, "type": "write", "color": "blue", "indent": 1, "mark": "½", "text": SQ_SUMS},
        {"at": 1.45, "type": "write", "color": "blue", "indent": 1, "mark": "½", "text": SQ_VAL},
        {"at": 2.4, "type": "write", "color": "blue", "mark": "½", "text": SQ_5A},
        {"at": 3.1, "type": "write", "color": "blue", "text": SQ_P},
        {"at": 3.55, "type": "write", "color": "blue", "indent": 1, "text": SQ_DIFF},
        {"at": 4.4, "type": "write", "color": "green", "indent": 1, "mark": "½", "text": SQ_ANS},
    ],
}

end = {
    "title": "Three bills, one matrix, its inverse",
    "card": "Write first: |A| ≠ 0, so A^{−1} exists.",
    "answer": True,
    "say": [
        S("Yaad rakho: adjoint A me cofactors ke columns, rows bante hain.",
          "याद रखो: ऐडजॉइंट ए में कोफ़ैक्टर्स के कॉलम्स, रोज़ बनते हैं।",
          "Remember: in adj A the columns of cofactors become rows."),
        S("Aur determinant A ka sign har entry tak jaata hai.",
          "और डिटर्मिनेंट ए का साइन हर एंट्री तक जाता है।",
          "And the sign of |A| reaches every entry."),
    ],
    "remember_at": [0.5, 1.4],
}

words = [
    ["instrument box", "A geometry box: compass, divider, set squares and protractor.", "One of the three items on every bill."],
    ["respectively", "In the same order.", "The three letters follow the order of the three items in the question."],
    ["coefficient", "The number that multiplies an unknown.", "“1 bag” has coefficient 1, so the equation shows just y."],
    ["minor", "The determinant obtained by deleting the row and the column in which the element lies.", "For the element 5, the numbers 1, 3, 2, 4 are left."],
    ["cofactor", "The minor with the sign of its place: plus or minus.", "Along the first row the signs go plus, minus, plus."],
    ["adjoint (adj A)", "The transpose of the matrix of cofactors: its rows are written as columns.", "It is the grid that 1 by |A| multiplies to give the inverse."],
    ["non-singular", "A square matrix whose determinant is not zero.", "Only such a matrix has an inverse; that is why the “Since …” line is written."],
]

figures = {k: open(os.path.join(HERE, f"fig_{k}.svg"), encoding="utf-8").read().strip() for k in ("three", "expand", "minor", "adj", "sq")}

lesson = {
    "id": "c12-math-determinants-01",
    "rules": 2,
    "class": 12,
    "subject": "Mathematics",
    "chapter": "Determinants",
    "topic": "Inverse of a matrix by the adjoint",
    "title": "Three bills, one matrix",
    "marks": 4,
    "pattern": "situation-application",
    "format": "case",
    "source": {"label": "Competency-based question · teachers' bank"},
    "style": {"hook": "real-life", "opening": "real-scene-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "exam-tip"},
    "parts": parts,
    "question": question,
    "hook": {"title": "Class 12 · Determinants · 4 marks",
             "text": "Three shop bills, three unknown prices. One matrix equation holds them all."},
    "intro": intro,
    "figures": figures,
    "sections": [
        {"id": "read", "title": "The three bills", "scenes": [s01]},
        {"id": "part1", "title": "Bills to AX = B", "part": "i", "scenes": [s02, s03]},
        {"id": "part2", "title": "The value of |A|", "part": "ii", "scenes": [s04, s05]},
        {"id": "cof", "title": "Nine cofactors", "part": "iiia", "scenes": [s06, s07, s08]},
        {"id": "adj", "title": "Cofactors to adj A", "part": "iiia", "scenes": [s09]},
        {"id": "inv", "title": "The inverse", "part": "iiia", "scenes": [s10]},
        {"id": "sq", "title": "P = A² − 5A", "part": "iiib", "scenes": [s11, s12]},
    ],
    "remember": ["adj A: columns of cofactors become rows",
                 "{1/|A|}: the sign of |A| reaches every entry"],
    "words": words,
    "end": end,
}

# the end card's Model answer is the teachers' whole answer, in order (as in the vectors lesson's final check): the marked
# lines are there already; these unmarked lines of the copy are flagged "answer" so no step is missing from it
ANSWER_LINES = ["Let the cost of one pen, one bag and one instrument box be ₹ x, ₹ y and ₹ z respectively.",
                "According to the given information,", "5x+3y+z = 160", "2x+y+3z = 190",
                "In matrix form,", "that is, AX = B,", "where A = " + MA + ",", "X = " + MX + ", B = " + MB,
                "= −10−15+3", "Cofactors of the elements of A:"] + \
               [cof_line(i, j) for i in range(3) for j in range(3)] + ["∴ A^{−1} = {1/|A|} adj A", "= −{1/22} " + mat(ADJ),
                SQ_SET, SQ_P, SQ_DIFF]
_found = set()
for sec in lesson["sections"]:
    for sc in sec["scenes"]:
        for it in sc["board"]:
            if it["type"] == "write" and it["text"] in ANSWER_LINES and not it.get("mark"):
                it["answer"] = True; _found.add(it["text"])
assert _found == set(ANSWER_LINES), set(ANSWER_LINES) - _found

MV = {"½": F(1, 2), "1": F(1)}
_pm = {}
for sec in lesson["sections"]:
    for sc in sec["scenes"]:
        for it in sc["board"]:
            if it.get("mark"):
                assert it["mark"] in MV, it; _pm[sec.get("part")] = _pm.get(sec.get("part"), 0) + MV[it["mark"]]
assert _pm == {p["key"]: F(p["marks"]) for p in parts}, _pm
assert sum(F(p["marks"]) for p in parts if not p.get("alt")) == lesson["marks"]
print("marks by part:", {k: str(v) for k, v in _pm.items()})

with open(os.path.join(HERE, "lesson.json"), "w", encoding="utf-8") as f:
    json.dump(lesson, f, ensure_ascii=False, indent=1)
okl = lambda a: a.get("ok_say") or next((o["say"] for o in a.get("options", []) if o.get("ok")), [])
main = sum(len(s["hi"].split()) for s in intro + end["say"]) + sum(
    len(s["hi"].split()) for sec in lesson["sections"] if sec.get("part") != "iiib" for sc in sec["scenes"] for s in sc["say"] + okl(sc.get("ask") or {}))
alt = sum(len(s["hi"].split()) for s in parts[-1]["say"]) + sum(
    len(s["hi"].split()) for sec in lesson["sections"] if sec.get("part") == "iiib" for sc in sec["scenes"] for s in sc["say"] + okl(sc.get("ask") or {}))
print(f"(iii) (b) alone: {alt} words, about {alt / 2.6:.0f} s (limit 120 s for 2 marks)")
print(f"wrote lesson.json · main path {main} words, about {main / 2.6:.0f} s at 2.6 words a second (limit 210 s)")
