# Analysis: c12-chem-d-block-01

Chemistry, Class 12 · Chapter 4, The d- and f-Block Elements · 1 mark · teachers' bank Q1 (MCQ set in a lab story), page p018

**Status: clear to plan.** The question is not ambiguous, is inside the syllabus (NCERT Chapter 4, "Potassium dichromate"), and the teachers' model answer has **no error**. The equation is balanced in atoms and in charge and is NCERT's own, the two colours are NCERT's, and (D) is the only option that can supply H^{+} ions (part 9). The copy below is the teachers' answer, word for word.

Four notes (none is an error, nothing is changed):

1. **"Solution :" is the bank's label, not a line of the copy.** The guide lays out this very question (section 2, "MCQ, 1 mark (Ch 4 Q1)") in four lines without it. The bank prints the answer line first; on the board it comes last, after the ask.
2. **Source.** `question.json` says "Competency-based question · teachers' bank", and page p018 prints no year. The past-year bank holds a near twin, `chemistry-ch04-q040` (tagged CBSE 2025, Set 56/5/1, same answer (D)), whose last sentence is worded a little differently ("will be the most likely liquid to be present"). The lesson shows only what `question.json` says; no year is added.
3. **Pattern row in the guide.** Section 4 of the guide uses "(methyl orange)" as the trap example in the `direct-fact` row. This question is still `situation-application`: the subject profile names "dirty test tube" under that pattern, and the past-year bank tags the twin the same way. Both rows give the format `mcq`, and the trap is the same.
4. **"A few drops" and "most likely".** The story gives no amounts, so the answer is a judgement between the four options, not a calculation: three of the liquids cannot make chromate orange at any amount, one can. Nothing about amounts or pH values goes on the board.

## 1. Pattern and format

- **Pattern: `situation-application`** (group: Application). A lab story with a surprise; the student must see which idea of the chapter explains it. `question.json`, the subject profile ("a lab or daily-life story (pickle, tarnished silver, dirty test tube) … a 1-mark story is an MCQ") and the past-year bank agree. It is not `direct-fact`: the twin fact question "In aqueous acidified solution, CrO_4^{2−} ion converts to which of the following ?" (`chemistry-ch04-q036`) gives the medium and asks the ion; here neither the ion nor the medium is named, only two colours. It is not `identify-from-case`: there is no chain of compounds A, B, C to name.
- **Format: `mcq`** (guide section 2, row "MCQ"; section 4, "situation-application: case; mcq at 1 mark"). The copy is: deciding sentence · equation · "∴ …" · "Answer : (D) full text". No `given` block (nothing is measured), no `point`, no `table`.
- **Why it is competency-based.** The concept is NCERT's one sentence, "The chromates and dichromates are interconvertible in aqueous solution depending upon pH of the solution", with its equation. The textbook meets it while making potassium dichromate from chromite ore. The question puts it in a dirty test tube: the student must (1) turn the colour words into ions (yellow = CrO_4^{2−}, orange = Cr_2O_7^{2−}), (2) recall which way the change needs H^{+}, and (3) judge four everyday lab liquids as acid, base or neither. A student who has only memorised "chromate is yellow, dichromate is orange" still has to work backwards from the colour change to the unknown liquid.
- **Length.** 1 mark: 40 to 100 s on the main path and exactly 1 ask (`pipeline/shared/subjects.py` → `LENGTH`; the Chemistry profile sets no length of its own), 3 to 6 lines on the copy. The story alone is 71 words, so the reading must be brisk and nothing beyond the four lines fits.

## 2. Answer

**Answer : (D) HCl solution**

The yellow chromate ion, CrO_4^{2−}, changes to the orange dichromate ion, Cr_2O_7^{2−}, only when H^{+} ions are supplied: 2CrO_4^{2−} + 2H^{+} → Cr_2O_7^{2−} + H_2O. Of the four liquids only HCl solution is an acid. Sodium hydroxide and sodium hydrogen carbonate solutions are basic, and methyl orange is an indicator that supplies no H^{+} ions.

## 3. The copy, line by line

The teachers' model answer, in the order the guide gives for this question: their three solution lines, then their answer line. No word, coefficient or charge is changed (part 9 checks each line against `model_answer`).

| # | Block | Text on the board | Mark |
|---|---|---|---|
| 1 | `write wrap` | `The yellow chromate ion changes to the orange dichromate ion when the solution is acidified :` | none |
| 2 | `write` | `2CrO_4^{2−} + 2H^{+} → Cr_2O_7^{2−} + H_2O` | none |
| 3 | `write wrap` | `∴ The liquid present must supply H^{+} ions, i.e. it is HCl solution.` | none |
| 4 | `write green` | `Answer : (D) HCl solution` | **1** |

Marks: 1 on the answer line = 1, the question's marks. The bank prints no step marks for a 1-mark question.

Notes for the writer:

- Lengths as shown on screen: 93, 29, 66 and 25 characters. Lines 1 and 3 need `wrap` (limit 110); lines 2 and 4 fit one row (limit 40).
- Line 2 is an ionic equation: every charge in braces after the subscript (`CrO_4^{2−}`, `Cr_2O_7^{2−}`, `H^{+}`), the real minus −, the arrow →. The bank writes no condition on the arrow and no state symbols: add none. "acidified" is already in line 1.
- The bank puts a space before the colon ("acidified :", "Answer : (D)"). Keep it, as the guide's own layout of this answer does.
- Line 4 carries the letter and the option's full text exactly as printed: "(D) HCl solution".
- All four lines give the answer away (line 1 "acidified", line 2 "H^{+}", line 3 "HCl", line 4). **None of them may be on the board before the ask** (part 7).
- Sir reads the ions letter by letter with the charge: "C r O four, two minus", "C r two O seven, two minus", "H plus". He says "yellow" and "orange" only while those words are on the screen (question card, figure label, line 1).
- **One optional red line, outside the copy and without a mark** (guide section 1: Sir names the trap once, in one red line; `formats.md`, mcq: "why the tempting option fails"): `Methyl orange is only an indicator : it does not supply H^{+} ions.` (`write wrap`, red, 66 characters). The teachers' answer has no such line, so it must not sit between lines 1 to 4 or look like a part of them. The planner decides whether the 100 s allow it; if not, the trap is named in the wrong option's nudge only.

## 4. Concepts

1. **Chromate and dichromate change into each other with pH** (NCERT Class 12 Chemistry, Chapter 4, "Potassium dichromate K_2Cr_2O_7"): "The chromates and dichromates are interconvertible in aqueous solution depending upon pH of the solution. The oxidation state of chromium in chromate and dichromate is the same." NCERT's equations: 2CrO_4^{2−} + 2H^{+} → Cr_2O_7^{2−} + H_2O, and Cr_2O_7^{2−} + 2OH^{−} → 2CrO_4^{2−} + H_2O. Acid takes yellow to orange; alkali takes orange back to yellow.
2. **The colours name the ions.** NCERT, same section: "The yellow solution of sodium chromate is filtered and acidified with sulphuric acid to give a solution from which orange sodium dichromate … can be crystallised", and "Orange crystals of potassium dichromate crystallise out."

What the student must already know: an acid supplies H^{+} ions and a base supplies OH^{−} ions; HCl is an acid, NaOH is a base, a solution of sodium hydrogen carbonate (baking soda) is mildly basic, and methyl orange is an acid–base indicator (Class 10). Nothing else from the chapter is needed. Left out: the structures of the two ions, the oxidising action of dichromate, the preparation from chromite ore, the reverse equation with OH^{−} on the board.

## 5. The trap

The story gives the clue only as colours, and one option carries the same colour word in its name:

> "… the colour of the solution **changing immediately to orange**." · "(B) **Methyl orange** solution"

A student who matches the word "orange" picks (B). Methyl orange is an indicator: it shows whether a solution is acidic or basic by its own colour, it does not turn CrO_4^{2−} into Cr_2O_7^{2−}, and in the basic chromate solution it is in its yellow form anyway (part 9).

Two smaller traps sit beside it:

- "(A) Sodium **hydrogen** carbonate solution": the word "hydrogen" looks like a source of H^{+}, but the solution is basic.
- "**yellow** coloured potassium chromate … to **orange**": the chapter's usual slip is to swap the two colours or the two media (guide section 5, Chapter 4: "colours swapped"), which sends the student to a base, (C) or (A).

## 6. Real mistakes

Every option of the question is covered.

| # | What the student thinks | What it produces |
|---|---|---|
| 1 | Matches the colour word with the name: "it became orange, so methyl orange was in the tube." Takes an indicator for a reagent. | (B) Methyl orange solution |
| 2 | Remembers the rule the wrong way round: "chromate changes to dichromate in alkaline medium" (the reverse of NCERT's pair of equations), or swaps the colours, taking orange for chromate and yellow for dichromate and reading the story as the OH^{−} change. | (C) Sodium hydroxide solution |
| 3 | Reads "hydrogen" in sodium hydrogen carbonate as "it gives H^{+}", or calls NaHCO_3 an "acid salt" and so an acid. Its solution is basic (pH about 8.3). | (A) Sodium hydrogen carbonate solution |
| 4 | Takes any colour change of chromium for a redox change: "HCl reduced the chromate", writes e^{−} or Cr^{3+} in the equation. Cr is +6 on both sides, and Cr^{3+} is not orange. | (D) by luck, with a wrong equation on the copy; no mark is safe in a "give reason" form of the same question |
| 5 | Knows that dichromate can oxidise HCl to Cl_2 and so strikes (D) off: "HCl cannot stay with dichromate." A few drops of dilute HCl in the cold only acidify the solution (E° is 1.33 V against 1.36 V). | (D) rejected; (B) picked as the only liquid left that is not a base |
| 6 | Writes the equation without balancing it or without charges: "CrO_4^{2−} + 2H^{+} → Cr_2O_7^{2−} + H_2O", or "2CrO_4 + 2H → Cr_2O_7 + H_2O". | In the first, chromium, oxygen and charge do not balance (part 9). The second balances in atoms but shows no ion, so it does not show what the acid supplies. The working line is wrong even when the option is right |
| 7 | Writes only "(D)", or "(D) Acid". CBSE wants the letter with the option's text. | The mark at risk on the answer line |

Mistakes 1, 2 and 3 are the three wrong options of the question itself. Mistakes 2 and 4 give wrong options for an ask on the deciding idea ("a base : it gives OH^{−}", "a reducing agent : Cr changes its oxidation state").

## 7. Where marks are won or lost

Only line 4 carries the mark. One decision stands behind it, and it is made before any line of the copy is written: **what the unknown liquid must have supplied.**

| Line | Decision | Ask? |
|---|---|---|
| Reading the story | yellow = CrO_4^{2−}; the unknown is the liquid already in the tube | No. "yellow coloured potassium chromate" is printed; Sir marks it and labels the figure. |
| 1 (yellow chromate → orange dichromate when acidified) | which ion is orange, and what the change needs: H^{+}, OH^{−} or a dye | **Yes: the deciding idea, and the only ask.** Mistakes 1, 2 and 4 live here. |
| 2 (the equation) | none once line 1 is known: 2 and 2, then count O and H | No. Sir writes it in full, saying each ion. |
| 3 (∴ must supply H^{+}, i.e. HCl) | which of the four liquids is an acid | Follows from the ask. Mistake 3 (NaHCO_3) gets one spoken sentence here, not an ask. |
| 4 (the answer line, 1 mark) | the option with its full text | The consequence of the student's own decision; written the moment the ask is answered. |

Facts that fix the ask:

- **Exactly one ask** is allowed at 1 mark. `formats.md` says of an mcq "the deciding idea first (never the options themselves as the first ask)"; `exam-first.md` says the final answer is always the student's. With one ask the two rules are met together only if the ask is on the deciding idea and the answer line follows from it at once: the student decides "an acid, it gives H^{+}", and Sir writes lines 1 to 4 as the write-up of that decision.
- **The ask comes before line 1.** At the ask the board holds the question card with its clues marked and the figure in its yellow state, nothing else.
- **What fits** (the planner chooses with `lessons/VARIETY.md`; the guide's rows for this pattern and for an mcq name `catch`, `mcq` with a bet, and `tiles`):
  - `mcq` with a **bet** on the deciding idea, for example "Yellow turned orange at once. What did the dirty liquid give?" with options that are the real mistakes: "H^{+} ions : it is an acid" (right) · "OH^{−} ions : it is a base" (mistake 2, leads to (C) or (A)) · "Its own orange colour : it is a dye" (mistake 1, leads to (B)) · "Electrons : it reduced chromium" (mistake 4). A bet suits a question whose wrong option looks certain by its name.
  - `two`: one student writes "orange colour, so methyl orange : (B)", the other "yellow CrO_4^{2−} to orange Cr_2O_7^{2−} needs H^{+} : (D)". This is the trap itself, and the student's verdict is then the final answer.
  - `catch` on the question card, for the words that tell what the liquid did: the right piece is "changing immediately to orange", against "yellow coloured potassium chromate solution" and "not clean and contained a few drops of some liquid". Weaker as the only ask: it finds the clue but does not yet decide the mark.
  - `tiles` for the missing ion of line 2 (`H^{+}`, `OH^{−}`, `e^{−}`) works only if line 1 is held back until after the ask, because line 1 says "acidified".
- **Never asked:** the colour of potassium chromate (printed in the question), the balancing of the equation, the name of the student, anything on the board.
- **Cut** (guide section 4, "re-telling the story"; reviewer's list 16): the reverse equation with OH^{−}, the structures of the two ions, the oxidising action of dichromate, the pH range of methyl orange, why NaHCO_3 is basic, any second example.

## 8. Figures and tables

**Table: none.** `answer_tables` is empty and the question prints no data.

**Figure: one small test tube in two states**, as `figure_needs` asks. The clue and the answer are colours, and board ink is only navy, blue, red and green, so the change has to be drawn (guide section 3, "Colours"; section 6, "Colour changes"). Not from NCERT: its Fig. 4.5 (page 103) shows aquated metal ions, not this change. The picture without a number on page 106 (opened and looked at) shows the structures of the chromate ion, drawn in yellow, and the dichromate ion, drawn in orange, with bond lengths and the 126° angle; the two on page 107 are the manganate and permanganate ions. The page 106 picture agrees with the two colours but is a structure, which the question does not ask for, so it is not used.

- **How it is made:** an SVG computed in Python in the lesson folder (`figure-guide.md`): `viewBox="0 0 400 H"` with H between 150 and 240, labels at least 15 px, every label 8 px inside the edge. One tube; each state is its own part, changed with `swap` at the same instant, never a second figure.
- **Parts** (names are suggestions):

| Part | What it shows | From the start? |
|---|---|---|
| `tube` | the outline of one test tube (class `ln`) | yes (`data-on`) |
| `drops` | a few drops at the bottom, colourless, with the label "a few drops : ?" | shown when Sir reads "not clean" |
| `st1` | the liquid in yellow, with the word "yellow" and the label CrO_4^{2−} | shown when Sir reads "yellow coloured potassium chromate" (class `lq`, the liquid rises) |
| `st2` | the same liquid in orange, with the word "orange" and the label Cr_2O_7^{2−} | **hidden until the ask is answered**, then `swap` hide `st1`, show `st2` |
| `hplus` | "H^{+}" in place of the "?" on the drops | **hidden until the ask is answered** |

- **Exact values.** State 1: yellow, CrO_4^{2−}. State 2: orange, Cr_2O_7^{2−}. Suggested fills `#FFD60A` and `#F77F00`: their lightness differs by 21 L* units and ΔE is 48 (part 9), so the two can be told apart on a phone. Colour alone is not enough: the words "yellow" and "orange" are written beside the liquid in each state (guide: colours are written as words).
- **Labels inside the SVG.** The board markup (`_`, `^`) is for board text. Inside the figure the artist lowers the 4, 2 and 7 and raises "2−" and "+" with `tspan`s, and checks the render (`node pipeline/tools/render_svg.js fig.svg fig.png`, then at phone width).
- **What must NOT be visible before the ask:** the orange state `st2` (guide section 6: "the new colour hidden until the ask is answered"; `figure_needs`: "The orange state must not show before the ask"), the label Cr_2O_7^{2−}, the label H^{+}, the word "acid" anywhere, and lines 1 to 4 of the copy. The word "orange" on the question card is the question's own and is of course visible.
- **The figure agrees with the copy:** yellow with CrO_4^{2−} and orange with Cr_2O_7^{2−}, as in line 1 and line 2. No green (Cr^{3+}) and no red (methyl orange in acid) state is drawn.

**Question card.** The story goes on the card as printed, with the four options. Pieces to mark, `underline` for clues and `highlight` for what is asked, never `circle` (each is longer than three words):

- `[[yel|yellow coloured potassium chromate solution]]`: what was added
- `[[org|changing immediately to orange]]`: what was seen (the deciding clue)
- `[[dirty|not clean and contained a few drops of some liquid]]`: where the unknown is
- `[[ask|most likely to be present in the test tube]]`: what is asked

Each piece occurs exactly once in the story (part 9), so no key can land on another "test tube" or on the second "potassium chromate solution".

## 9. Checks

**Sources checked**

| Fact | Checked against | Result |
|---|---|---|
| The question's wording and options | `data/sme-cbq/raw/chemistry.md` lines 460 to 468 and the page image `data/sme-cbq/pages/chemistry/p018.png` (read) | `question.json` is word for word the same: 71 words, four options. The four pieces marked on the question card (part 8) each occur exactly once in it |
| The model answer's four lines | the same page image | the same; "CrO_4^{2−}", "Cr_2O_7^{2−}" and "H^{+}" printed with these charges |
| 2CrO_4^{2−} + 2H^{+} → Cr_2O_7^{2−} + H_2O | `python3 pipeline/tools/ncert.py text CHE12L 4`, line 207: "2 CrO42– + 2H+ → Cr2O72– + H2O ; Cr2O72– + 2 OH– → 2 CrO42– + H2O" | the teachers' equation is NCERT's, coefficient for coefficient |
| "interconvertible … depending upon pH"; "The oxidation state of chromium in chromate and dichromate is the same" | the same look-up, `--grep dichromate` | quoted in part 4 |
| chromate yellow, dichromate orange | the same: "The yellow solution of sodium chromate … acidified with sulphuric acid … orange sodium dichromate"; "Orange crystals of potassium dichromate" | right; also guide, reviewer's list 8 |
| E° (Cr_2O_7^{2−}/Cr^{3+}) = 1.33 V; E° (Cl_2/Cl^{−}) = 1.36 V | `ncert.py text CHE12L 4` line 213; `ncert.py text CHE12L 2` line 473 | used only for mistake 5; not for the board |
| NCERT's figures of Chapter 4 | `ncert.py figures CHE12L 4`: 4.1 to 4.7 and three pictures without a number. The one on page 106 was opened: chromate ion (yellow) and dichromate ion (orange) as structures. None shows the change in a test tube | the figure is computed, as `figure_needs` says |
| The twin in the past-year bank | `data/pyq-bank/out/chemistry.json`, `chemistry-ch04-q040`: answer "(D) HCl solution", tagged `situation-application` | same answer; the year is not used (note 2 at the top) |
| Methyl orange: an acid–base indicator, red below about pH 3.1 and yellow above about pH 4.4; sodium hydrogen carbonate solution is mildly basic | standard data and Class 10 Science (Acids, Bases and Salts). The NCERT look-up holds only Class 12, so these two were **not** checked with the tool | used only to judge options (A) and (B); the numbers never go on the board. A reviewer who wants the page can open the Class 10 PDF |
| pK_a of HCrO_4^{−} (5.9 to 6.5) and the constant for 2HCrO_4^{−} ⇌ Cr_2O_7^{2−} + H_2O (log K 1.5 to 2.2); pK_a of carbonic acid (6.35, 10.33) | literature values, quoted as a range because sources differ; outside NCERT | used only in the Python below, to confirm which options leave the solution yellow. The verdict is the same over the whole range |

**Python** (run from the project root; standard library only, plus the subject's own `checks.py`):

```python
import json, re, math, sys, importlib.util
from collections import Counter
q = json.load(open('lessons/chemistry/c12-chem-d-block-01/question.json'))

# ---- 1. The equation: atoms and charge ---------------------------------------
def atoms(formula):
    c = Counter()
    for sym, n in re.findall(r'([A-Z][a-z]?)(\d*)', formula): c[sym] += int(n or 1)
    return c
def side(species):                       # [(coefficient, formula, charge)]
    a, ch = Counter(), 0
    for k, f, z in species:
        for s, n in atoms(f).items(): a[s] += k * n
        ch += k * z
    return dict(sorted(a.items())), ch
def balanced(name, left, right):
    L, R = side(left), side(right)
    print(f'{name}\n   left  {L[0]} charge {L[1]:+d}\n   right {R[0]} charge {R[1]:+d}\n   balanced: {L == R}')
    return L == R
ok = balanced('teachers: 2CrO4^2- + 2H+ -> Cr2O7^2- + H2O',
              [(2, 'CrO4', -2), (2, 'H', +1)], [(1, 'Cr2O7', -2), (1, 'H2O', 0)])
assert ok
assert balanced('NCERT reverse: Cr2O7^2- + 2OH- -> 2CrO4^2- + H2O',
              [(1, 'Cr2O7', -2), (2, 'OH', -1)], [(2, 'CrO4', -2), (1, 'H2O', 0)])
print('-- the slips students write (must come out NOT balanced):')
assert not balanced('slip a: CrO4^2- + 2H+ -> Cr2O7^2- + H2O', [(1, 'CrO4', -2), (2, 'H', 1)], [(1, 'Cr2O7', -2), (1, 'H2O', 0)])
assert not balanced('slip b: 2CrO4^2- + H+ -> Cr2O7^2- + H2O', [(2, 'CrO4', -2), (1, 'H', 1)], [(1, 'Cr2O7', -2), (1, 'H2O', 0)])
assert not balanced('slip c: 2CrO4^2- + 2H+ -> Cr2O7^2- + 2H2O', [(2, 'CrO4', -2), (2, 'H', 1)], [(1, 'Cr2O7', -2), (2, 'H2O', 0)])

# ---- 2. Oxidation number of Cr: the same on both sides, so no redox ----------
def ox_cr(n_cr, n_o, charge): return (charge - n_o * (-2)) / n_cr
print('\nCr in CrO4^2-  :', f'{ox_cr(1, 4, -2):+.0f}')
print('Cr in Cr2O7^2- :', f'{ox_cr(2, 7, -2):+.0f}')
assert ox_cr(1, 4, -2) == ox_cr(2, 7, -2) == 6
print('same oxidation number -> not a redox change; no e- in the equation')

# ---- 3. Would HCl be oxidised by the dichromate? (NCERT E° values) -----------
E_dichromate, E_chlorine = 1.33, 1.36          # V: NCERT Ch 4 (Cr2O7^2-/Cr^3+) and Ch 2 (Cl2/Cl-)
print(f'\nE°cell for Cr2O7^2- oxidising Cl- = {E_dichromate} - {E_chlorine} = {E_dichromate - E_chlorine:+.2f} V (negative: not spontaneous under standard conditions)')

# ---- 4. The four options: acid, base or neither (approximate data, for the check only) ----
Kw = 1e-14
pH_HCl  = -math.log10(0.1)                              # 0.1 M strong acid
pH_NaOH = 14 + math.log10(0.1)                          # 0.1 M strong base
pH_NaHCO3 = (6.35 + 10.33) / 2                          # amphiprotic salt: (pKa1 + pKa2)/2 of carbonic acid
print(f'\npH of 0.1 M HCl ≈ {pH_HCl:.1f} · 0.1 M NaOH ≈ {pH_NaOH:.1f} · NaHCO3 solution ≈ {pH_NaHCO3:.1f}')
for pKa in (5.9, 6.5):                                  # HCrO4- ⇌ H+ + CrO4^2- ; values quoted in the literature
    Kb = Kw / 10 ** (-pKa)
    for C in (0.1, 1.0):
        oh = math.sqrt(Kb * C)
        print(f'   K2CrO4 {C} M, pKa(HCrO4-) {pKa}: pH ≈ {14 + math.log10(oh):.1f}')
print('   methyl orange: red below pH 3.1, yellow above pH 4.4 -> yellow in the chromate solution (pH about 9)')

def fractions(pH, Ctot, pKa, logKd):
    """Share of chromium as CrO4^2-, HCrO4-, Cr2O7^2- at a fixed pH. 2HCrO4- ⇌ Cr2O7^2- + H2O, Kd."""
    h, Ka, Kd = 10 ** -pH, 10 ** -pKa, 10 ** logKd
    a = 1 + Ka / h                                       # [HCrO4-](1 + Ka/h) + 2 Kd [HCrO4-]^2 = Ctot
    x = 2 * Ctot / (a + math.sqrt(a * a + 8 * Kd * Ctot))  # the positive root, written so that it does not lose digits
    return Ka / h * x / Ctot, x / Ctot, 2 * Kd * x * x / Ctot
print('\nshare of chromium (0.1 M in all) present as chromate (yellow) and as dichromate (orange); the rest is HCrO4-')
for name, pH in (('HCl, pH 1', 1), ('HCl, pH 2', 2), ('NaHCO3, pH 8.3', pH_NaHCO3), ('NaOH, pH 13', 13)):
    row = []
    for pKa in (5.9, 6.5):
        for logKd in (1.5, 2.2):
            c, hc, d = fractions(pH, 0.1, pKa, logKd); row.append((c, hc + d, d))
    lo, hi = min(r[0] for r in row), max(r[0] for r in row)
    dlo, dhi = min(r[2] for r in row), max(r[2] for r in row)
    print(f'   {name:15s} chromate {100*lo:6.2f} to {100*hi:6.2f} %   | dichromate itself {100*dlo:5.1f} to {100*dhi:5.1f} %')

# ---- 5. The copy: the teachers' lines, the order of the guide, lengths, marks ----
copy = [
 ('write wrap',  'The yellow chromate ion changes to the orange dichromate ion when the solution is acidified :', None),
 ('write',       '2CrO_4^{2−} + 2H^{+} → Cr_2O_7^{2−} + H_2O', None),
 ('write wrap',  '∴ The liquid present must supply H^{+} ions, i.e. it is HCl solution.', None),
 ('write green', 'Answer : (D) HCl solution', '1'),
]
def plain(t): return re.sub(r'[_^]\{([^}]*)\}|[_^](\w)', lambda m: m.group(1) or m.group(2), t)   # the line as it shows, markup removed
model = [m['line'] for m in q['model_answer']]
print('\nthe copy:')
for kind, text, mark in copy:
    assert text in model, text
    n = len(plain(text)); limit = 110 if 'wrap' in kind else 40
    assert n <= limit, (text, n)
    print(f'   {kind:12s} "{plain(text)[:34]}…" {n:3d} of {limit:3d} characters · mark {mark or "none"} · word for word in model_answer: True')
left_out = [m for m in model if m not in [c[1] for c in copy]]
print('   model_answer lines not on the copy:', left_out)
marks = sum({'½': 0.5, '1': 1}[m] for _, _, m in copy if m)
print('   marks on the copy:', marks, '· question:', q['marks']); assert marks == q['marks']
assert copy[-1][1] == 'Answer : ' + q['question']['options'][3]
print('   the answer line carries option (D) with its full text as printed: True')

# ---- 6. The subject's own screen rules on these lines and on the question card ----
spec = importlib.util.spec_from_file_location('chem_checks', 'subjects/chemistry/checks.py'); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
L = {'subject': 'Chemistry', 'format': 'mcq', 'pattern': 'situation-application',
     'question': {'text': q['question']['text'], 'options': q['question']['options']},
     'sections': [{'scenes': [{'id': 's1', 'board': [dict(type='write', text=t, **({'wrap': True} if 'wrap' in k else {}), **({'mark': m} if m else {})) for k, t, m in copy] + [
         {'type': 'write', 'color': 'red', 'wrap': True, 'text': 'Methyl orange is only an indicator : it does not supply H^{+} ions.'}]}]}]}
errs, warns = [], []
mod.check(L, lambda w, m: errs.append((w, m)), lambda w, m: warns.append((w, m)))
print('\nsubjects/chemistry/checks.py on the copy, the red line and the question card:', len(errs), 'errors,', len(warns), 'warnings')
for e in errs + warns: print('   ', e)

# ---- 7. The two colours of the figure: far enough apart to tell on a phone ----
def lab(hexc):
    r, g, b = (int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5))
    lin = lambda u: u / 12.92 if u <= 0.04045 else ((u + 0.055) / 1.055) ** 2.4
    r, g, b = lin(r), lin(g), lin(b)
    X, Y, Z = 0.4124 * r + 0.3576 * g + 0.1805 * b, 0.2126 * r + 0.7152 * g + 0.0722 * b, 0.0193 * r + 0.1192 * g + 0.9505 * b
    f = lambda t: t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    fx, fy, fz = f(X / 0.9505), f(Y), f(Z / 1.089)
    return 116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)
yel, org = '#FFD60A', '#F77F00'
Ly, Lo = lab(yel), lab(org)
dE = math.dist(Ly, Lo)
print(f'\nfigure colours: yellow {yel} L* = {Ly[0]:.0f} · orange {org} L* = {Lo[0]:.0f} · difference in lightness {Ly[0] - Lo[0]:.0f} · ΔE = {dE:.0f}')
assert dE > 30 and Ly[0] - Lo[0] > 15

# ---- 8. The question card: length, and each marked piece occurs once ----------
text = q['question']['text']
print(f'\nthe story: {len(text.split())} words · options: {len(q["question"]["options"])}')
for key, piece in (('yel', 'yellow coloured potassium chromate solution'), ('org', 'changing immediately to orange'),
                   ('dirty', 'not clean and contained a few drops of some liquid'), ('ask', 'most likely to be present in the test tube')):
    assert text.count(piece) == 1, piece
    print(f'   [[{key}|{piece}]] occurs {text.count(piece)} time')
```

Output:

```
teachers: 2CrO4^2- + 2H+ -> Cr2O7^2- + H2O
   left  {'Cr': 2, 'H': 2, 'O': 8} charge -2
   right {'Cr': 2, 'H': 2, 'O': 8} charge -2
   balanced: True
NCERT reverse: Cr2O7^2- + 2OH- -> 2CrO4^2- + H2O
   left  {'Cr': 2, 'H': 2, 'O': 9} charge -4
   right {'Cr': 2, 'H': 2, 'O': 9} charge -4
   balanced: True
-- the slips students write (must come out NOT balanced):
slip a: CrO4^2- + 2H+ -> Cr2O7^2- + H2O
   left  {'Cr': 1, 'H': 2, 'O': 4} charge +0
   right {'Cr': 2, 'H': 2, 'O': 8} charge -2
   balanced: False
slip b: 2CrO4^2- + H+ -> Cr2O7^2- + H2O
   left  {'Cr': 2, 'H': 1, 'O': 8} charge -3
   right {'Cr': 2, 'H': 2, 'O': 8} charge -2
   balanced: False
slip c: 2CrO4^2- + 2H+ -> Cr2O7^2- + 2H2O
   left  {'Cr': 2, 'H': 2, 'O': 8} charge -2
   right {'Cr': 2, 'H': 4, 'O': 9} charge -2
   balanced: False

Cr in CrO4^2-  : +6
Cr in Cr2O7^2- : +6
same oxidation number -> not a redox change; no e- in the equation

E°cell for Cr2O7^2- oxidising Cl- = 1.33 - 1.36 = -0.03 V (negative: not spontaneous under standard conditions)

pH of 0.1 M HCl ≈ 1.0 · 0.1 M NaOH ≈ 13.0 · NaHCO3 solution ≈ 8.3
   K2CrO4 0.1 M, pKa(HCrO4-) 5.9: pH ≈ 9.4
   K2CrO4 1.0 M, pKa(HCrO4-) 5.9: pH ≈ 9.9
   K2CrO4 0.1 M, pKa(HCrO4-) 6.5: pH ≈ 9.8
   K2CrO4 1.0 M, pKa(HCrO4-) 6.5: pH ≈ 10.2
   methyl orange: red below pH 3.1, yellow above pH 4.4 -> yellow in the chromate solution (pH about 9)

share of chromium (0.1 M in all) present as chromate (yellow) and as dichromate (orange); the rest is HCrO4-
   HCl, pH 1       chromate   0.00 to   0.00 %   | dichromate itself  67.4 to  83.7 %
   HCl, pH 2       chromate   0.00 to   0.00 %   | dichromate itself  67.4 to  83.7 %
   NaHCO3, pH 8.3  chromate  97.95 to  99.63 %   | dichromate itself   0.0 to   0.6 %
   NaOH, pH 13     chromate 100.00 to 100.00 %   | dichromate itself   0.0 to   0.0 %

the copy:
   write wrap   "The yellow chromate ion changes to…"  93 of 110 characters · mark none · word for word in model_answer: True
   write        "2CrO42− + 2H+ → Cr2O72− + H2O…"  29 of  40 characters · mark none · word for word in model_answer: True
   write wrap   "∴ The liquid present must supply H…"  66 of 110 characters · mark none · word for word in model_answer: True
   write green  "Answer : (D) HCl solution…"  25 of  40 characters · mark 1 · word for word in model_answer: True
   model_answer lines not on the copy: ['Solution :']
   marks on the copy: 1 · question: 1
   the answer line carries option (D) with its full text as printed: True

subjects/chemistry/checks.py on the copy, the red line and the question card: 0 errors, 0 warnings

figure colours: yellow #FFD60A L* = 87 · orange #F77F00 L* = 66 · difference in lightness 21 · ΔE = 48

the story: 71 words · options: 4
   [[yel|yellow coloured potassium chromate solution]] occurs 1 time
   [[org|changing immediately to orange]] occurs 1 time
   [[dirty|not clean and contained a few drops of some liquid]] occurs 1 time
   [[ask|most likely to be present in the test tube]] occurs 1 time
```

What the output shows:

- The teachers' equation is balanced: Cr 2, O 8, H 2 and charge −2 on each side. The three slips of mistake 6 are not.
- Chromium is +6 in both ions, so the change is not a redox change (mistake 4).
- HCl solution (pH about 1) leaves no chromate: the chromium is all in the orange acid forms. Sodium hydrogen carbonate solution (pH about 8.3) leaves 98% or more as yellow chromate, and sodium hydroxide leaves all of it. So (A) and (C) keep the solution yellow.
- Potassium chromate solution is itself basic (pH about 9 to 10), far above pH 4.4, so methyl orange is yellow in it: (B) cannot turn it orange.
- E°_{cell} for dichromate oxidising chloride is −0.03 V: a few drops of dilute HCl acidify the solution and are not oxidised (mistake 5).
- The four lines of the copy are the teachers' lines word for word, fit their limits and carry 1 mark in all. The only `model_answer` line left out is the label "Solution :".
- `subjects/chemistry/checks.py` finds no flat formula, bare charge or wrong arrow in the copy, the optional red line or the question card.

## 10. Words a student may not know

| Word | Meaning | Use in this question |
|---|---|---|
| qualitative analysis | lab tests that find which ions a salt contains, by a colour, a precipitate or a gas; nothing is weighed or measured | why Abhishek has potassium chromate solution in his hand |
| potassium chromate, K_2CrO_4 | a yellow salt; in water it gives K^{+} and CrO_4^{2−} ions | the yellow solution he added |
| chromate ion, CrO_4^{2−} | the ion that makes the solution yellow | state 1 of the figure; the left side of the equation |
| dichromate ion, Cr_2O_7^{2−} | the orange ion with two chromium atoms; it forms from two chromate ions in acid | the orange colour he saw; the right side of the equation |
| acidified | an acid has been added, so the solution has H^{+} ions | line 1: the condition for yellow to turn orange |
| supply H^{+} ions | to give hydrogen ions to the solution, as every acid does | line 3: what the unknown liquid must do |
| methyl orange | an acid–base indicator, a dye that shows by its own colour whether a solution is acidic or basic | option (B): the trap, right only by its name |
| sodium hydrogen carbonate, NaHCO_3 | baking soda; its solution is mildly basic | option (A): "hydrogen" in the name does not make it an acid |
| sodium hydroxide, NaOH | a strong base; it gives OH^{−} ions | option (C): it would keep the chromate yellow |
| most likely | the best of the four choices; no amounts are given | the question asks for a judgement, not a calculation |

Spellings follow the question paper: "Sodium hydrogen carbonate solution", "coloured", "HCl solution". The options stay exactly as printed.
