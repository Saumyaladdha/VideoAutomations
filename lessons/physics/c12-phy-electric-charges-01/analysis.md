# Analysis · c12-phy-electric-charges-01

Physics, Class 12 · Chapter 1 Electric Charges and Fields · Assertion–Reason · 1 mark
Source: Competency-based question · teachers' bank (Q2, page 1). No exam year: do not print one.

## Status: go ahead. Three things to know first

1. **No error in the teachers' answer.** All three checks and the answer (A) are right. Each sentence was checked against NCERT (section 9) and the physics of R was checked with a calculation.
2. **The four options are not in the bank: to be confirmed by the teachers.** The bank prints only the two statements and "Answer: (A)" (page image `data/sme-cbq/pages/physics/p001.png` checked). The question card needs four options, so they are taken from past board papers. I counted the 127 Assertion–Reason questions in `data/pyq-bank/out/physics.json`:
   - (A), (B), (C) mean the same in every one.
   - (D) is "Both … are false" in 70 of them and "A is false and R is also false" in 56 (one could not be read). Same meaning. None has "A is false but R is true".
   - Wording to use on the card and in the answer line: the short form printed in four of them (for example 2024, Set 55/5/1, `physics-ch01-q029`), which is also the form in `subjects/physics/guide.md` §2:
     - (A) Both A and R are true and R is the correct explanation of A.
     - (B) Both A and R are true and R is not the correct explanation of A.
     - (C) A is true but R is false.
     - (D) Both A and R are false.
   - The long form ("Both Assertion (A) and Reason (R) are true and Reason (R) is the correct explanation of Assertion (A).") makes the answer line 114 characters. A wrapped line holds 110, so it does not fit. `question.json` says `physics-ch01-q029` prints the long form; it prints the short form. The long form is from other questions of the bank.
3. **Two small differences that are not errors.**
   - The guide's printed copy of this answer (§2) leaves out the last words of Check A, "and does not enter the inside". The teachers wrote them, they fit (157 characters, limit 200), and they are the words that make "safe" true. The copy below keeps them.
   - The bank files this question under Chapter 1. NCERT teaches electrostatic shielding in Chapter 2, section 2.9 (Electrostatics of conductors, Figure 2.18). Chapter 1 has only the special case: the field inside a uniformly charged thin spherical shell is zero. The question is in the syllabus; past papers also ask shielding under Chapter 1 (`physics-ch01-q016`, 2023; `physics-ch01-q056`, 2025).

## 1. Pattern and format

- **Pattern: `misconception-check`** (Reasoning group). Two statements are given and the student judges each, then judges whether one is the reason for the other. In Physics this pattern is 5.4% of past-year questions and nearly all of them carry 1 mark.
- **Format: `assertion-reason`.** The copy is Check A → Check R → Link → the answer line with the option's words. This is how the teachers wrote it and what the guide's §2 lays down. No Given block, no formula, no number.
- **Why it is competency-based.** The concept is electrostatic shielding: the field in a charge-free cavity of a conductor is zero, whatever happens outside. NCERT applies it to "protecting sensitive instruments". The question puts it in a thunderstorm. The student has to see for himself that the metal body of a closed car **is** a closed conducting shell, and that the person is sitting in its cavity. Nothing in the question says "shielding" or "cavity". A memorised reason does not help either, because the common belief (rubber tyres) is wrong.
- **Length:** 40 to 100 s of main path, 1 or 2 asks (`subjects/physics/profile.json`), 3 to 6 lines on the copy.

## 2. Answer

**Answer: (A) Both A and R are true and R is the correct explanation of A.** [1]

## 3. The copy, line by line

The teachers' model answer, in their order and their words. Each check is a `point`: the head is the verdict, the text is their sentence. The verdict words "So A is true", "So R is true", "So R correctly explains A" move into the heads, as the guide does.

| # | Block | Head | Text | Mark |
|---|---|---|---|---|
| 1 | `point` | Check A: true | The metal body of the car is a **closed conducting shell**. The charge of the lightning flows over its **outer surface** to the ground and does not enter the inside. | |
| 2 | `point` | Check R: true | For a closed conducting shell with **no charge inside**, the field everywhere inside is **zero** (**electrostatic shielding**). | |
| 3 | `point` | Link: R explains A | The person is safe exactly because the field inside the shell is zero. | |
| 4 | `write`, `"wrap": true` | | Answer: (A) Both A and R are true and R is the correct explanation of A | 1 |

- Marks: 0 + 0 + 0 + 1 = **1**. The board scheme gives the mark for the correct option only; the three checks carry no part marks.
- 4 lines. Heads are 13, 13 and 18 characters (limit 48). Texts are 157, 115 and 70 characters (limit 200). The answer line is 71 characters (limit 110).
- Bold marks the keywords an examiner looks for. They are a suggestion; the words themselves are the teachers'.
- The heads must begin "Check A", "Check R", "Link", in this order (`subjects/physics/checks.py`). The question card must carry the four options.

## 4. Concepts

Two ideas, both from NCERT Chapter 2, section 2.9:

1. **Excess charge on a conductor with a cavity stays on its outer surface.** So the charge that the lightning puts on the car runs over the outside of the metal body and goes to the ground. This is Check A.
2. **Electrostatic shielding.** In a cavity of a conductor with no charge in it, the electric field is zero, whatever the charge on the conductor and whatever the field outside. This is Check R, and it is also the Link.

What the student must already know: a metal is a conductor; the field inside a conductor is zero in the static situation; Gauss's law (Chapter 1), from which both results follow.

How to test the Link, the way the guide's reviewer list asks (item 11): read it as one sentence, "A **because** R". "A person inside a closed car is safe **because** the field inside a closed conducting shell is zero." It reads true, and R is the very fact that keeps the person safe. So it is (A), not (B).

Two condition words do the work, and both are checked in section 9:
- **closed** (in A and in R): a shell with an opening lets the field in. An open jeep or a convertible is not this question.
- **no charge inside** (the teachers add it in Check R): R as printed does not say it. It is the normal reading, since a charge inside would make its own field. R is not false for leaving it out.

Not for the board, only so that Sir does not over-claim: a lightning stroke is a moving charge, not a static one. At this level NCERT's shielding result is the accepted explanation, and the teachers' sentence "the charge flows over its outer surface to the ground" already covers the motion. Say nothing more about it: no skin effect, no Faraday's name (NCERT does not use "Faraday cage").

## 5. The trap

For this pattern the trap is always the same: **both statements are true, and the student must still decide whether R is the reason for A.** Here it bites on these words:

- **"is safe"** in A. Everyone knows a car is safe in a storm, but most students believe the reason is the rubber tyres. With that belief, R looks true but beside the point, and the student marks (B).
- **"electrostatic field … is zero"** in R. The student has to connect "field is zero" with "safe": no field inside means no force on any charge inside, so no charge moves through the person.
- **"closed conducting shell"** in R against **"closed car"** in A. The match between these two phrases is the whole question. The word "metal" is never printed; the student supplies it.

There is no trap word that makes a statement false. Both A and R are true, and the answer is the plain (A). The danger is talking oneself out of it.

## 6. Real mistakes

| # | What the student thinks | What it produces |
|---|---|---|
| 1 | "The car is safe because its **rubber tyres** are insulators, so the charge cannot pass." R is true but it is not the reason. | **(B)** |
| 2 | "R is about **electrostatics**, charges at rest. Lightning is a current. So R has nothing to do with A." | **(B)** |
| 3 | "The car has just been given a huge charge, and a charged body has a field. So the field inside **cannot be zero**." Or: "R does not say 'no charge inside', so it is not always true." | **(C)** |
| 4 | "Metal is a **conductor**, so the charge passes through the body of the car to the person. A metal car is the worst place to be." A is taken as false. If R is kept true, no option fits (there is no "A false, R true"), and the student falls back on (D). | **(D)** |
| 5 | "Field is zero inside, so the **potential** inside is zero, and that is why the person is safe." The option comes out right by luck, but the Link sentence is wrong: the potential inside is constant and equal to that of the shell, not zero. | (A) with a wrong Link; a wrong option for an ask on the Link |
| 6 | "R is the Chapter 1 result for a **uniformly charged spherical shell**. A car is not a sphere and is not charged uniformly, so R does not apply to it." | **(B)** |

Facts behind the nudges, all checked in section 9:
- Mistake 1: the stroke has already crossed the air from the cloud to the car; the small gap of air from the metal body to the road does not stop it. The tyres are insulators, which is true, but they are not what protects the person.
- Mistake 3: the charge is on the outer surface. Its field is outside the shell; inside it adds up to zero.
- Mistake 4: the charge does go through the metal, but along the outer surface, not into the space inside.
- Mistake 6: for any shape of conductor the field in a charge-free cavity is zero (NCERT §2.9). Only the Chapter 1 proof needs a sphere.

## 7. Where marks are won or lost

Only line 4 carries the mark, so the final option must be the student's. The three decisions behind it are: is A true, is R true, does R explain A. The profile allows 1 or 2 asks in 40 to 100 s; the guide's row for this pattern says two asks at most.

| Line | Ask? | Why |
|---|---|---|
| 1 and 2: A true, R true | **One ask for both** (the guide suggests `sort` into True / False, or `lightning`) | Two quick verdicts. Mistakes 3 and 4 live here. Extra cards make it a real decision; verified ones are listed below. |
| 3: Link | Decided inside the last ask | This is where the question is won or lost: (A) against (B). Mistakes 1, 2 and 6. |
| 4: Answer | **The student's, always** (`mcq` on the four options) | It is the only marked line. Wrong options map to the mistakes: (B) tyres, (C) "the field cannot be zero", (D) "metal conducts, so unsafe". |

Do not ask what "electrostatic shielding" is called, and do not ask anything after R's truth is on the board that the board already answers.

Statements checked for a True / False ask (each one is on the copy or is a real mistake):

| Statement | Verdict | Source |
|---|---|---|
| The metal body of a closed car is a closed conducting shell. | True | the teachers' Check A |
| Charge given to a hollow conductor stays on its outer surface. | True | NCERT §2.9, Figure 2.18 caption |
| The electrostatic field inside a closed conducting shell is zero. (R) | True | NCERT §2.9 |
| The rubber tyres are what keep the person safe. | False | mistake 1 |
| The potential inside a closed conducting shell is always zero. | False | NCERT Chapter 2, Summary: "Potential is constant within and on the surface of a conductor"; constant is not zero |
| The field inside the shell stays zero even with a charge placed inside it. | False | NCERT Chapter 2, Points to Ponder 7; Gauss's law |

Because the bank has only an (A) answer, the guide asks for (B), (C) and (D) cases to be planned too. Verified changes of R, with A kept as printed, in case a card or a closing line needs them:
- R′: "The rubber tyres of a car are insulators." True, but not the reason → (B).
- R′: "The electric potential inside a closed conducting shell is zero." False → (C).
- A′: "A person inside a closed car is in more danger than a person standing in the open", with R′ as in the line above. Both false → (D).

## 8. Figures and tables

- **Tables:** none. The question has no data.
- **Figure:** the bank has none, and none is needed for the mark. One small sketch is worth having, because the whole question is seeing a car as a shell. Computed SVG, 400 wide, from a Python script in the lesson folder (`pipeline/rules/figure-guide.md`). No numbers on it. Parts, in the order they appear:

| Part | What it shows | Appears |
|---|---|---|
| `car` | the body of the car as one closed outline, two wheels, the road line, a seated figure or a dot inside | with the reading of the question |
| `bolt` | the lightning stroke meeting the roof | with the reading of the question |
| `flow` | arrows along the **outer** edge of the body, down both sides, and on to the road | only after the student has judged A |
| `e0` | the label "E = 0" inside the body | only after the student has judged R |

- **Must stay hidden:** `flow` before the verdict on A, and `e0` before the verdict on R. Each one gives its answer away.
- **Rules for the script:** the body outline must be a closed path (assert that it starts and ends at one point), because "closed" is the condition word. Every `flow` arrow lies on or outside the outline, none inside. No field lines: curved field lines cannot be drawn well yet (guide §6), and the sketch does not need them.
- **Convention check:** NCERT Figure 2.18 (Class 12 Physics, Chapter 2, page 64: "The electric field inside a cavity of any conductor is zero. All charges reside only on the outer surface of a conductor with cavity"). Use it to check the label and where the charges sit: `python3 pipeline/tools/ncert.py fetch PHY12L 2 2.18 out.png`. Draw the sketch; do not put the NCERT picture on the board.
- If the time does not allow a figure, the lesson works without one. The copy is complete as four lines.

## 9. Checks

**The teachers' answer, sentence by sentence, against NCERT** (`python3 pipeline/tools/ncert.py text PHY12L 2 --grep <word>`; words used: cavity, shield, static situation):

| The teachers' sentence | NCERT Class 12 Physics, Chapter 2, §2.9 | Verdict |
|---|---|---|
| "The charge of the lightning flows over its outer surface … and does not enter the inside." | "even if the conductor is charged or charges are induced on a neutral conductor by an external field, all charges reside only on the outer surface of a conductor with cavity." | right |
| "For a closed conducting shell with no charge inside, the field everywhere inside is zero" | "Consider a conductor with a cavity, with no charges inside the cavity. A remarkable result is that the electric field inside the cavity is zero, whatever be the size and shape of the cavity and whatever be the charge on the conductor and the external fields in which it might be placed." | right |
| "(electrostatic shielding)" | "any cavity in a conductor remains shielded from outside electric influence: the field inside the cavity is always zero. This is known as electrostatic shielding." | right, NCERT's own term |
| "The person is safe exactly because the field inside the shell is zero." | the same paragraph: "The effect can be made use of in protecting sensitive instruments from outside electrical influence." | right |
| the condition "no charge inside" | Points to Ponder 7: "electrostatic shielding does not work the other way round; that is, if you put charges inside the cavity, the exterior of the conductor is not shielded from the fields by the inside charges." | right |

Other facts used in sections 6 and 7: "Potential is constant within and on the surface of a conductor" (Chapter 2 summary); "the field due to a uniformly charged thin shell is zero at all points inside the shell" (Chapter 1, §1.14, Figure 1.28: the spherical case). NCERT Chapters 1 and 2 do not mention a car in lightning or the words "Faraday cage" (grep for lightning, car, cage: only the chapter's opening paragraph on sparks).

**The physics of R, by calculation.** The answer has no number, so the check is on the statement itself. A car-shaped box (not a sphere) is placed between a cloud at V = 1 and the ground at V = 0, and Laplace's equation is solved on a grid. The field is read as the largest potential step between neighbouring cells. Two-dimensional, arbitrary units: it shows the result, NCERT states it in general.

```python
N = 61
X0, X1, Y0, Y1 = 18, 42, 22, 34          # the shell: a box 24 cells long, 12 cells high, 1 cell thick

def solve(v_shell, gap=False, charge_inside=False):
    V = [[0.0] * N for _ in range(N)]
    fixed = [[False] * N for _ in range(N)]
    for i in range(N):
        for j in range(N):
            if j == N - 1: V[j][i], fixed[j][i] = 1.0, True            # cloud
            elif j == 0:   V[j][i], fixed[j][i] = 0.0, True            # ground
            elif i in (0, N - 1): V[j][i], fixed[j][i] = j / (N - 1), True   # far sides: uniform field
    for i in range(X0, X1 + 1):
        for j in range(Y0, Y1 + 1):
            if i in (X0, X1) or j in (Y0, Y1):
                if gap and j == Y1 and 26 <= i <= 34: continue        # a hole in the roof: not closed
                V[j][i], fixed[j][i] = v_shell, True
    if charge_inside:                                                  # a small charged body in the cavity
        V[28][30], fixed[28][30] = v_shell + 0.5, True
    w = 1.9
    for it in range(20000):
        big = 0.0
        for j in range(1, N - 1):
            for i in range(1, N - 1):
                if fixed[j][i]: continue
                new = 0.25 * (V[j][i-1] + V[j][i+1] + V[j-1][i] + V[j+1][i])
                d = new - V[j][i]
                V[j][i] += w * d
                if abs(d) > big: big = abs(d)
        if big < 1e-13: break
    inside = [(i, j) for i in range(X0 + 1, X1) for j in range(Y0 + 1, Y1)]
    e_in = max(max(abs(V[j][i] - V[j][i+1]) for i, j in inside if i + 1 < X1),
               max(abs(V[j][i] - V[j+1][i]) for i, j in inside if j + 1 < Y1))
    e_out = abs(V[Y1 + 1][30] - V[Y1 + 2][30])                         # just above the roof
    vs = [V[j][i] for i, j in inside if not fixed[j][i]]
    return e_in, e_out, min(vs), max(vs)

for name, kw in [("closed shell, earthed (V = 0)        ", dict(v_shell=0.0)),
                 ("closed shell, raised to V = 0.8      ", dict(v_shell=0.8)),
                 ("shell with a hole in the roof        ", dict(v_shell=0.0, gap=True)),
                 ("closed shell with a charge inside    ", dict(v_shell=0.0, charge_inside=True))]:
    e_in, e_out, lo, hi = solve(**kw)
    print(f"{name} E inside (max step) = {e_in:.2e}   E just above roof = {e_out:.2e}   V inside from {lo:.4f} to {hi:.4f}")
print("free field without the car (step per cell) =", f"{1/(N-1):.2e}")
```

```
closed shell, earthed (V = 0)         E inside (max step) = 0.00e+00   E just above roof = 4.50e-02   V inside from 0.0000 to 0.0000
closed shell, raised to V = 0.8       E inside (max step) = 8.77e-15   E just above roof = 5.52e-03   V inside from 0.8000 to 0.8000
shell with a hole in the roof         E inside (max step) = 2.31e-02   E just above roof = 2.97e-02   V inside from 0.0003 to 0.0807
closed shell with a charge inside     E inside (max step) = 2.16e-01   E just above roof = 4.50e-02   V inside from 0.0016 to 0.2851
free field without the car (step per cell) = 1.67e-02
```

What it shows:
- Closed shell, whatever its potential: the field inside is zero (the second row is the real test, the inside starts at 0 and settles at 0.8 everywhere) while the field just outside is not. R is true for a shape that is not a sphere (mistake 6).
- The potential inside is 0.8, not 0, with zero field. "Field zero" does not mean "potential zero" (mistake 5).
- A hole in the roof: field inside 2.31 × 10^{−2} per cell, more than the free field of 1.67 × 10^{−2}. "Closed" matters.
- A charge inside: field inside is not zero. "No charge inside" matters.

**The copy: lengths, wording and marks.**

```python
import json, re, sys
q = json.load(open(sys.argv[1]))
copy = [
 ("point", "Check A: true", "The metal body of the car is a closed conducting shell. The charge of the lightning flows over its outer surface to the ground and does not enter the inside.", None),
 ("point", "Check R: true", "For a closed conducting shell with no charge inside, the field everywhere inside is zero (electrostatic shielding).", None),
 ("point", "Link: R explains A", "The person is safe exactly because the field inside the shell is zero.", None),
 ("write wrap", None, "Answer: (A) Both A and R are true and R is the correct explanation of A", "1"),
]
bank = " ".join(re.sub(r"\*\*", "", l["line"]) for l in q["model_answer"])
total = 0
for kind, head, text, mark in copy:
    if kind == "point":
        assert len(head) <= 48 and len(text) <= 200
        assert text in bank, text                      # the teachers' sentence, word for word
        print(f"{kind:10} head {len(head):2} chars   text {len(text):3} chars   word for word in the bank: yes")
    else:
        assert len(text) <= 110
        print(f"{kind:10} {len(text)} chars   mark {mark}")
    total += float(mark) if mark else 0
print("lines on the copy:", len(copy), "(a 1-mark copy has 3 to 6)")
print("marks on the copy:", total, " question marks:", q["marks"]); assert total == q["marks"]
print("bank answer line:", q["model_answer"][-1]["line"], q["model_answer"][-1]["mark"])
long_form = "Answer: (A) Both Assertion (A) and Reason (R) are true and Reason (R) is the correct explanation of Assertion (A)."
print("long form of the answer line:", len(long_form), "chars (limit 110)")
```

```
point      head 13 chars   text 157 chars   word for word in the bank: yes
point      head 13 chars   text 115 chars   word for word in the bank: yes
point      head 18 chars   text  70 chars   word for word in the bank: yes
write wrap 71 chars   mark 1
lines on the copy: 4 (a 1-mark copy has 3 to 6)
marks on the copy: 1.0  question marks: 1
bank answer line: **Answer: (A)** 1
long form of the answer line: 114 chars (limit 110)
```

**The options in past papers** (`data/pyq-bank/out/physics.json`, 127 Assertion–Reason questions):

```
option (D):  58  Both Assertion (A) and Reason (R) are false.
             56  Assertion (A) is false and Reason (R) is also false.
              8  If both Assertion (A) and Reason (R) are false.
              4  Both A and R are false.
              1  not read (the options ran into the question text)
option (A), short form "Both A and R are true and R is the correct explanation of A.": 4 questions (2023, 2023 Comptt, 2024, 2025 Comptt)
correct letters over the 127: A 45, B 26, C 27, D 29
```

The bank's own page (`data/sme-cbq/pages/physics/p001.png`) was read: the question, the three checks and "Answer: (A) [1]" match `question.json` word for word, and no options are printed.

## 10. Words a student may not know

| Word | Meaning for the word card |
|---|---|
| Assertion | a statement that is claimed to be true |
| Reason | a second statement, offered as the cause of the first |
| correct explanation | R is why A happens: "A because R" reads true |
| electrostatic field | the electric field of charges at rest |
| conducting shell | a hollow body made of metal, such as the body of a car |
| closed | with no opening: the metal goes all the way round |
| electrostatic shielding | the space inside a hollow conductor is protected from electric fields outside it |
| cavity | the hollow space inside a conductor (NCERT's word; the copy says "inside") |
| lightning | a very large electric discharge between a cloud and the ground |
