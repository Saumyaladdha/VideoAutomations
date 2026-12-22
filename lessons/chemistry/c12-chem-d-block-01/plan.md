# Plan: c12-chem-d-block-01

Chemistry, Class 12 · Chapter 4, The d- and f-Block Elements · 1 mark · teachers' bank Q1 · pattern `situation-application` · format `mcq` · topic "Chromate and dichromate"

**Answer of record:** `Answer : (D) HCl solution` (teachers' model answer; the analysis found no error).

**In one line:** Sir reads the story, turns "yellow potassium chromate" into CrO_4^{2−} on a small test-tube figure, and the student predicts what the few drops gave (one `mcq` with a bet). The tube then turns orange and Sir writes the teachers' four lines, word for word, ending on the answer line.

Where the step guide and `exam-first.md` differ (3 to 7 asks, a separate exam sheet, 3 to 8 minutes), `exam-first.md` wins: a 1-mark lesson has 1 ask, 40 to 100 s on the main path, and the board itself is the copy.

## 1. Marks table

The examiner marks one line. One decision stands behind it.

| Line of the copy | Marks | Decision | Who |
|---|---|---|---|
| L1: yellow chromate changes to orange dichromate when acidified | none | what the change needs, and so what the drops gave: H^{+}, OH^{−} or only a colour | **student**: the ask (`mcq` with a bet). L1 is the write-up of the student's own answer |
| L2: the ionic equation | none | none once L1 is known (2 and 2, then count O and H) | Sir, written in full |
| L3: ∴ must supply H^{+} ions, i.e. HCl solution | none | which of the four liquids is the acid | Sir, one sentence; it follows from the ask |
| L4: `Answer : (D) HCl solution` | **1** | the option with its full text | the consequence of the student's decision; written last |

The only mark-carrying decision is the student's. Marks on the copy: 1 = the question's marks.

## 2. The copy on the board (fixed: do not reword)

| # | Block | Text | Mark | Written |
|---|---|---|---|---|
| L1 | `write`, `wrap`, blue | `The yellow chromate ion changes to the orange dichromate ion when the solution is acidified :` | none | s02, `"ok:1.2"` (after the answer) |
| L2 | `write`, blue | `2CrO_4^{2−} + 2H^{+} → Cr_2O_7^{2−} + H_2O` | none | s03, sentence 0 |
| L3 | `write`, `wrap`, blue | `∴ The liquid present must supply H^{+} ions, i.e. it is HCl solution.` | none | s03, sentence 1 |
| L4 | `write`, green | `Answer : (D) HCl solution` | `"1"` | s03, sentence 2 |

- On screen the lines are 93, 29, 66 and 25 characters: L1 and L3 need `wrap` (limit 110), L2 and L4 fit one row (limit 40).
- The bank's label "Solution :" is not a line of the copy (guide, section 2, "MCQ, 1 mark (Ch 4 Q1)"). The space before each colon stays ("acidified :", "Answer : (D)").
- No `given` block, no `point`, no table, no `sheet`. No condition on the arrow and no state symbols: the bank writes none.
- **All four lines give the answer away** ("acidified", H^{+}, HCl). None is on the board before the ask.
- No red line among L1 to L4. The trap (methyl orange) is named in the wrong option's nudge and as the second point of the end (part 6), so nothing sits inside the teachers' answer that they did not write.

## 3. The question card

```json
"question": {
  "text": "While doing qualitative analysis in the chemistry lab, Abhishek added [[yel|yellow coloured potassium chromate solution]] into a test tube. He was surprised to see the colour of the solution [[org|changing immediately to orange]]. He realised that the test tube was [[dirty|not clean and contained a few drops of some liquid]]. Which of the following substances is [[ask|most likely to be present in the test tube]] before adding potassium chromate solution ?",
  "options": ["(A) Sodium hydrogen carbonate solution", "(B) Methyl orange solution", "(C) Sodium hydroxide solution", "(D) HCl solution"]
}
```

Lesson `source`: `{"label": "Competency-based question · teachers' bank"}`, as `question.json` gives it. No year, no board (the analysis found a past-year twin; its year is not used).

| Piece | Style | When (scene s01) |
|---|---|---|
| `yel` yellow coloured potassium chromate solution | underline | sentence 0, as Sir says "yellow coloured potassium chromate" |
| `org` changing immediately to orange | underline | sentence 0, as he says "orange ho gaya" |
| `dirty` not clean and contained a few drops of some liquid | underline | sentence 1 |
| `ask` most likely to be present in the test tube | highlight | sentence 2 |

Never `circle` (each piece is longer than three words). No tick or colour on option (D) of the card at any time. The card is placed once, in section 1; the ask does not need it, because the figure in section 2 holds the same three facts (what was added, the drops, the unknown).

## 4. The figure: `tube` (one figure, section 2)

One small test tube in two states. The clue and the answer are colours and board ink has no yellow or orange, so the change is drawn (guide, sections 3 and 6). Computed SVG, made by a Python script in the lesson folder; not from NCERT.

| Part | What it shows | Appears |
|---|---|---|
| `tube` | the outline of one upright test tube (`ln`), `data-on` | from the start of s02 |
| `drops` | a few colourless drops at the bottom, a thin leader and the words "a few drops :" to the left | s02, 0.1 |
| `q` | a red "?" after "a few drops :" | s02, 0.1 (with `drops`) |
| `st1` | the liquid in yellow (`lq`, it rises) with the word "yellow" to the right | s02, 0.4 |
| `ion1` | the label CrO_4^{2−} under the word "yellow" | s02, 0.75, as Sir says the ion |
| `st2` | the same liquid shape in orange with the word "orange" in the same place | **only at `"ans"`**: `swap` hide `st1`, `ion1`; show `st2` |
| `hplus` | a green H^{+} in the place of the "?" | **only at `"ok:1.15"`**: `swap` hide `q`, show `hplus` |
| `ion2` | the label Cr_2O_7^{2−} under the word "orange" | **only at `"ok:1.6"`**, as Sir says "dichromate ion" |

- Hidden until the ask is answered: `st2`, `ion2`, `hplus`. Never drawn: the word "acid", a green or red liquid, a second tube.
- The orange colour itself may show at `"ans"`: the story has already said "orange". Its ion label waits for Sir's words.
- Full brief for the artist: part 10.

## 5. Scenes

Two sections, three scenes, one ask. Section titles are this question's own.

| section | scene | tell / ask | what Sir explains or demonstrates | what is written on the board | ask kind + prompt | options (✓ / the mistake each catches) | why this ask, here |
|---|---|---|---|---|---|---|---|
| 1 · `story` "The dirty test tube" | s01 Read the story | tell (3 sentences, at most 38 words) | The story, once and briskly: yellow coloured potassium chromate solution went into the tube and the colour turned orange at once; the tube was not clean, a few drops of some liquid were in it; asked: which liquid. No chemistry yet, no option is judged. | `question` at 0 · underline `yel` at 0.4 · underline `org` at 0.8 · underline `dirty` at 1.3 · highlight `ask` at 2.3 | none | | The three clues and what is asked are marked while reading. Nothing here needs a decision: asking the colour of chromate would only check reading. |
| 2 · `change` "Yellow to orange" | s02 What the drops gave | **ask** (2 set-up sentences, then the question; at most 38 words) | Bridge (next step, "Dekho…"): the story becomes a picture. The drops were in the tube first; on them came yellow potassium chromate, "yaani C r O four, two minus ion". The colour changed at once, and the only other thing in the tube was those drops. Question: what did the drops give the yellow solution? Sir does **not** say "dichromate", "acid", "H plus", "indicator", or that the ion changed. | `fig` `tube` at 0 · show `drops`, `q` at 0.1 · show `st1` at 0.4 · show `ion1` at 0.75 · pulse `q` at 1.6 · `swap` (hide `st1`, `ion1`; show `st2`) at `"ans"` · `swap` (hide `q`; show `hplus`) at `"ok:1.15"` · **L1** at `"ok:1.2"` · show `ion2` at `"ok:1.6"` | `mcq` with `"bet": true`, device `predict-then-see`. Prompt: "What did the few drops give?" | `OH^{−} ions : a base`: the rule the wrong way round, or the two colours swapped (mistake 2; leads to (C) or (A)) · `H^{+} ions : an acid` ✓ · `Its own colour : a dye`: matches "orange" with "methyl orange" (mistake 1, the trap; leads to (B)) | The deciding idea, and the only decision behind the mark. It comes before any line of the copy, so nothing on the board answers it. A bet fits because one wrong option feels certain by its name. |
| | s03 Equation and answer line | tell (3 sentences, at most 54 words) | Bridge (next step, "Ab…"): the same change as an ionic equation, each ion read letter by letter with its charge: two C r O four two minus and two H plus give C r two O seven two minus and H two O. Then: the liquid must supply H plus, and of the four options only HCl solution is an acid. Then the answer line as it is written in the exam: "Answer", option D, the full text. | **L2** at 0.15 · **L3** at 1.15 · pulse `hplus` at 1.3 · **L4** (green, mark `"1"`) at 2.4 | none | | Routine write-up of the student's decision. The equation has no decision left (the analysis: "2 and 2, then count"), and L3 and L4 follow from the ask; asking the option again would repeat it. |

**Three options, not four.** The analysis also offers "Electrons : it reduced chromium" (mistake 4). It is left out: it matches no printed option, and its nudge would need oxidation numbers, which the question does not ask and no line of the copy shows.

**Sir's lines when the student is right** (one sentence per entry; a praise word, then the reason):
- "Waah, sahi socha!" (not among the ledger's praise openers)
- With the H plus of an acid, the yellow chromate ion changes to the orange dichromate ion. (`hplus` appears on "H plus", L1 is written through this sentence, `ion2` appears on "dichromate ion".)

**Nudges** (each names the mistake, ends "phir socho." or "phir dekho.", never gives the answer):
- `OH^{−} ions : a base`: in a base chromate stays as it is, yellow; here the colour changed. Check which colour the question gives to chromate, phir socho.
- `Its own colour : a dye`: a few drops cannot colour a whole tube at once, and the name of a liquid is not its chemistry. Look at what happened to the yellow itself, phir socho.
- `sure_say` (one sentence, names no mistake): "You were sure, so this one is worth a second look."
- `hint`: recall from the chapter what turns chromate into its partner ion.

**Bridges:** s01 → s02 "Dekho, …" (next step: the story as ions) · s02 → s03 "Ab ise equation me likho…" (next step) · s03 → end "Yaad rakho…" (caution).

## 6. Hook, intro and end

- **Title** (header): `Yellow turned orange`
- **Hook** (`predict`): card title "Class 12 · The d- and f-Block Elements · 1 mark"; text: "Yellow went in, orange came out. Guess the liquid in the tube before you solve: how sure are you?"
- **Intro** (2 sentences, at most 24 words): a one-mark lab question, nothing to fear; before solving, guess what was already in the tube. No "Aaj hum padhenge", no hint about names or acids.
- **End** (`what-if-challenge`), title "The colour names the ion". Sir says three sentences (at most 38 words); each point is written as he says it (`remember_at`), and the challenge is written on the card with `card_at`:
  1. `Yellow CrO_4^{2−} + acid : orange Cr_2O_7^{2−}` (37 characters)
  2. `Methyl orange is only an indicator` (34 characters): the trap, named once
  3. the challenge, Sir's last sentence: add NaOH solution to this orange solution; what will the colour be? `end.card`: `What if NaOH is added to the orange tube?` (41 characters), `card_at` about 2.3.
  - The challenge is asked, not solved: no answer, no reverse equation on screen. (For the reviewers: it turns yellow again, NCERT's Cr_2O_7^{2−} + 2OH^{−} → 2CrO_4^{2−} + H_2O.)
- **Word cards** (four; none may answer the ask or judge an option):
  - qualitative analysis · lab tests that find which ions a salt contains, by a colour, a precipitate or a gas · why Abhishek has potassium chromate solution in his hand
  - potassium chromate · K_2CrO_4, a yellow salt; in water it gives K^{+} and CrO_4^{2−} ions · the yellow solution he added
  - chromate ion · CrO_4^{2−}, the ion that makes the solution yellow · the yellow state of the figure
  - most likely · the best of the four choices; no amounts are given · a judgement, not a calculation
  - **No card** for dichromate ion, acidified, "supply H^{+} ions", methyl orange, sodium hydrogen carbonate or sodium hydroxide: word cards can be opened before the ask, and each of these would decide it.

## 7. Explain-before-ask

Before the one ask Sir has read the story with its three clues underlined, and has shown on the figure what the student needs to reason from: the drops with a "?", the yellow liquid, and that yellow potassium chromate means the CrO_4^{2−} ion. He has said that the colour changed at once and that the drops were the only other thing in the tube. What is not on the board and not said: the orange state, Cr_2O_7^{2−}, H^{+}, "acid", "indicator", L1 to L4. The student brings the chapter's rule; the bet makes them weigh how well they remember it.

Never asked: the colour of potassium chromate (printed), the balancing of the equation, the option after the idea is decided, anything on the board. Cut: the structures of the two ions, the oxidising action of dichromate, pH values, why NaHCO_3 is basic, a second example.

## 8. Variety

| Choice | This lesson | Why |
|---|---|---|
| hook | `predict` | assigned; 0 uses in the ledger; true here: the question is a guess-the-liquid story |
| opening | `given-first` | fixed for exam-first lessons (an mcq has no Given block; the first scene reads the story) |
| skeleton | `exam-copy` | fixed |
| exam | `copy-on-board` | fixed |
| ending | `what-if-challenge` | assigned; 2 uses in the ledger, both Physics; the variant (NaOH into the orange tube) is the same rule run backwards |
| the ask | `mcq` + bet · device `predict-then-see` | the special interaction; see below |

- **Special interaction: the bet** (first choice given to this lesson). It fits: the trap option feels certain because of its name, so "how sure are you?" is the honest question, and a sure-and-wrong student hears it. `catch`, the second choice, is weaker as the only ask: it finds the clue "changing immediately to orange" but does not decide the mark (the analysis says the same). `two`, `tiles`, `estimate` and `examine` are left to the other two Chemistry lessons. No slider: one swap of two drawn states shows the change.
- **Device `predict-then-see`, not `confidence-bet`.** The widget is the bet; the move is predicting and then seeing the tube turn orange with the ion named. It suits an `mcq` (`variety.py`), has 0 uses in the ledger (`confidence-bet` has 2), and matches the hook.
- **Budget.** The ledger shows the bet in 4 of 8 lessons across the library. `variety.py` checks a lesson against its own subject: this is the first Chemistry lesson with a bet, so 1 of 3, inside the budget of 1 in 3.
- **Kinds and positions:** tell, ask (`mcq` + bet), tell. One special interaction, on a line of the copy (L1). The right option is second of three.
- **Against the subject's other lessons:** `c12-chem-carbonyl-01` (3 marks, identify A, B, C) and `c12-chem-solutions-01` (5 marks, numerical) are other chapters and had no `plan.md` when this was written; they were given other hooks, endings and special interactions. Against the library's other 1-mark lessons: `c12-bst-nature-of-mgmt-01` is `speed`, catch then mcq, `exam-tip`; `c12-math-integrals-01` is `examiner`, tiles then mcq with a bet at the end, `recap-trap`. Here the single ask comes before any line of the copy and is answered on a figure.
- **Praise opener:** one, "Waah, sahi socha!".
- **Check:** `python3 pipeline/steps/step05_validate/compare.py` after the first draft.

## 9. Length

Limit for 1 mark: 40 to 100 s on the main path, exactly 1 ask (`pipeline/shared/subjects.py`; the Chemistry profile sets no row of its own). `validate.py` warns above 100 s (230 words) and fails above 112 s.

| Part | Sentences | Words (Hinglish), at most |
|---|---|---|
| intro | 2 | 24 |
| s01 | 3 | 38 |
| s02 + its right-answer line | 3 + 2 | 38 + 20 |
| s03 | 3 | 54 |
| end | 3 | 38 |
| **Total** | 16 | **212 words: about 92 s** at 2.3 words a second |

A trial draft of these lines came to 205 words (about 89 s), with "H C l" and the ions spelled out as Sir says them. About 1.5 minutes of voice. Formulas read letter by letter count as many words (the equation alone is about 24): if a draft runs over, cut from s01 and the intro, never from a line of the copy.

## 10. Notes for the writer and the figure artist

- `"topic": "Chromate and dichromate"`, `"pattern": "situation-application"`, `"format": "mcq"`.
- Sir reads ions letter by letter with the charge: "C r O four, two minus", "C r two O seven, two minus", "H plus", "H C l". He says "yellow" and "orange" only while those words are on screen (question card, figure, L1).
- Sir says no name, colour or reagent that is not written: no "sulphuric acid", no "litmus", no pH number.
- Option order in the ask: `OH^{−} ions : a base`, `H^{+} ions : an acid`, `Its own colour : a dye`. All three have the same form, so none gives itself away.
- **Screen check at 360×640:** at the ask, the whole figure is visible above the open card. At the end of s03, L4 with its mark is in view under the figure. If the seven rows of handwriting crowd the figure, give the `fig` item `"size": "s"`; do not drop a line.
- **Figure brief (`tube`):**
  - Computed SVG from a Python script in the lesson folder (for example `fig_tube.py`), `viewBox="0 0 400 160"` (H up to 170), every label 8 px inside the edge, smallest text 15 px.
  - One upright test tube near the centre (about 44 wide, 120 tall, rounded bottom), outline class `ln`, part `tube`, `data-on`.
  - `drops`: two or three small colourless drops at the bottom (light fill, thin navy edge), a thin leader to the left and the words "a few drops :" (`lb sm`). `q`: a "?" (`lb r`) right after the colon. `hplus`: "H" with a raised "+" (`lb g`) in exactly the place of the "?".
  - `st1`: the liquid, fill `#FFD60A`, from the bottom to a little over half the tube, clipped to the inside of the tube, class `lq`; with it the word "yellow" (`lb sm`) to the right of the tube at the liquid's height. `ion1`: CrO_4^{2−} (`lb`) under the word, the 4 lowered and "2−" raised with `tspan`s.
  - `st2`: the same shape, fill `#F77F00`, class `fd` (it changes in place, it does not rise again); with it the word "orange" where "yellow" was. `ion2`: Cr_2O_7^{2−} where `ion1` was, the 2 and 7 lowered and "2−" raised.
  - The two fills differ by 21 L* units and ΔE 48 (checked in the analysis). The colour words are always written beside the liquid: colour alone is not enough.
  - Start state (`--hide`): the tube only. Nothing orange, no Cr_2O_7^{2−}, no H^{+}, no "acid" before the ask.
  - Look at it before it goes in: `node pipeline/tools/render_svg.js fig.svg fig.png` (all parts, then `--hide`), and at phone width.
- Reviewer's list items that apply: 1, 2 (the equation is balanced: Cr 2, O 8, H 2, charge −2 on each side; checked again in Python for this plan), 8 (chromate yellow, dichromate orange), 11.

## Reshaped for rules version 2 (21 December 2026)

After the teachers' review (`pipeline/rules/teacher-review.md`) and the ask review (`review/ask-review-1.md`). The question and the model answer are unchanged, word for word.

- **Length:** 115 s of voice → 58 s recorded on the main path (limit 75 s for 1 mark). **Asks:** 3 (mcq, tiles, sort) → 1 (the paper's own MCQ). First ask at 28 s → 14 s. Longest talk 42 s (limit 45 s).
- **The one ask (mcq, `"paper": true`):** the paper's four options, with the paper's letters and order. Before it Sir tells only the story: yellow potassium chromate went in, the colour turned orange, a few drops were already in the tube. That orange is dichromate, that dichromate forms in acid, and so which liquid it was, is the student's step. Methyl orange stays a live trap.
- **The outsider test:** the first reshaped version asked for the H^{+} in the equation and then for the option with "acidified" and 2H^{+} already on the board. Both could be answered without the chapter (counting atoms; picking the acid), so the gap ask was removed and the NCERT line on pH moved to after the ask.
- **After the ask Sir writes the proof:** CrO_4^{2−} ⇌ Cr_2O_7^{2−} depends on pH (NCERT), the teachers' three lines, the answer line with the mark, and the trap in red. The label Cr_2O_7^{2−} on the orange liquid and the H^{+} of the drops appear only at the answer.
- **Cut:** the warm-up MCQ on the colour change, the closing sort of the four liquids, the gap-in-the-equation ask.
- **No confidence step:** the "Sure / Think so / Guessing" step was removed on the user's instruction for Chemistry (no guessing asks). The lesson has no signature interaction; `compare.py` warns about it.
- **Figure:** redrawn as `fig_tube.py` → `fig_tube.svg` (the old `fig_lab` with a cartoon student, a poster and a shelf is no longer used). Only what the question gives: the test tube, the K_2CrO_4 bottle, yellow then orange, "a few drops : ?". Every label has its own space, 6 px or more from its neighbours at 360 wide.
- **Feedback:** praise is one word and the reason, naming option (D) by its words; each nudge is one true fact about that liquid and ends "phir socho". The end is two sentences: the methyl orange trap.
- **Validator warning kept:** "the lesson should open with Sir talking": the first ask has to come within 20 s, so the first scene carries it.

### Needs

- **Shared player, 360x640:** the card of an MCQ with four options is about 10 px too short when one option wraps to two lines ("Sodium hydrogen carbonate solution"): the bottom edge of option (D) is cut. The prompt bubble has a fixed height and the card height comes from the player (`runtime.js`: four options give the "l" card; 7 text lines are needed for "xl"), so nothing in `lesson.json` changes it; the paper's options cannot be reworded. `test.js --wrong --size 360x640` fails on it; 390x844 and 1280x720 pass.
