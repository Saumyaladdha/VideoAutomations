# Plan: c12-geo-world-population-01

Geography, CBSE Class 12 · Chapter 2 The World Population: Distribution, Density and Growth · 1 mark · teachers' bank Q1, page 1 · pattern `identify-from-case` · format `mcq` · topic "Demographic transition: reading the curve"

**Answer of record:** the teachers' model answer, word for word: "Ans. (D) S" and their reason line (the analysis found no error and checked the reason against NCERT, Reprint 2026-27).

**In one line:** The question IS the diagram. Sir reads the legend and the case; the student decides what "almost stable" looks like on a birth-rate/death-rate curve (`mcq`), Sir adds the second clue, and the student taps the one position where both clues hold (`pick` on the figure: the special interaction). Only then do the stage bands appear and the five copy lines get written.

## 1. Marks table

| Mark step | Mark | The decision behind it | Who |
|---|---|---|---|
| The position (answer line, L5 "Ans. (D) S") | 1 | Both clues together: lines almost meet (stable) **and** birth rate low (family size controlled). One clue alone gives P or R | **student**: ask 2, `pick` |
| (no mark) "almost stable" on the curve | 0 | Stable = growth near zero = the two lines almost meet, not "a flat line" and not "low lines" | **student**: ask 1, `mcq` (the deciding idea, `formats.md`: never the options as the first ask) |
| (no mark) the reason lines L1 to L4 | 0 | The teachers' reason + what the diagram shows at S and R | Sir, after the pick |

The one mark-carrying decision and the final answer are the student's.

## 2. The copy on the board (fixed: the analysis's five lines; do not reword)

All five lines are written **after** the pick (s04). Nothing of them, and no stage name, is on screen before ask 2: "last stage" before the pick turns it into "tap the last letter" (analysis, section 7).

| # | Block | Text | Mark | Chars |
|---|---|---|---|---|
| L1 | `write`, `wrap` | `Country Z is in the **last stage**, where both fertility and mortality have declined considerably` | | 93 |
| L2 | `write`, `wrap`, `indent: 1` | `and the population is either stable or grows slowly.` | | 52 |
| L3 | `write`, `wrap` | `At S, both the birth rate and the death rate are low (near 15) and almost equal.` | | 80 |
| L4 | `write`, `wrap`, `color: red` | `At R, the birth rate is still above the death rate, so the population is still growing.` | | 87 |
| L5 | `write`, `wrap`, `color: green` | `Ans. (D) S` | `"1"` | 10 |

- L1 + L2 joined = the teachers' reason line exactly. "**last stage**" bold once. Never "third stage", "Stage III" or "fourth stage" on the copy (profile regex blocks the fourth).
- L3 and L4 add no outside fact; they say what the question's own diagram shows (guide: the position it picks; why the tempting option fails).
- No Given block (`profile.json`: `mcq.given = never`). No sheet. 5 lines (limit 3 to 6). Marks on the copy: 1 = the question's marks.

## 3. The question card

```json
"question": {
  "text": "Study the given diagram. P, Q, R and S show the [[four|positions of four countries]] on the demographic transition curve.\nCountry Z is [[urb|highly urbanised and literate]]. Its people [[fam|deliberately control the family size]] and its population is [[stb|almost stable]]. [[ask|Which position on the diagram best represents Country Z?]]",
  "options": ["(A) P", "(B) Q", "(C) R", "(D) S"],
  "figure": "curve"
}
```

- Words exactly as the bank prints them (checked in the analysis); the pieces only mark them.
- `source`: `{"label": "Competency-based question · teachers' bank"}`. No year, no board.
- Marks (never `circle`):

| Piece | Style | When |
|---|---|---|
| `ask` | highlight | s01, sentence 2, as Sir says "poocha hai" |
| `stb` almost stable | underline | s02, sentence 0 |
| `fam` deliberately control the family size | underline | s03, sentence 0 |
| `urb` highly urbanised and literate | underline | s03, sentence 1 (Sir: it agrees, but it cannot be seen on a graph) |
| `four` | underline | s03 `"ok:1.3"`, as Sir says "chaar letters, teen stages" |

## 4. Scenes

Two sections (allowed for 1 mark; `validate.py`), four scenes, two asks. The figure `curve` is pinned at the top of **both** sections (the pick needs it in its own section, as in `c12-bio-health-disease-01`). The question card is in section 1 only.

| section | scene | tell / ask | what Sir explains or demonstrates | what is written on the board | ask kind + prompt | options (✓ / mistake each one catches) | why this ask, here |
|---|---|---|---|---|---|---|---|
| 1 · `clue` "What stable looks like" | s01 Read the diagram | tell (3 sentences) | The legend: solid blue = birth rate, dashed red = death rate, per thousand (CBR/CDR). P, Q, R, S are four countries. What is asked: the position that **best** represents Country Z. | `question` at 0 · `fig` curve at 0.1 · pulse `birth` at 0.3, pulse `death` at 0.7 · pulse `colP`,`colQ`,`colR`,`colS` at 1.5 · highlight `ask` at 2.5 | none | | The givens of this question are the two lines and four positions; mixing up the lines is mistake 5 of the analysis, so the legend is named first. No stage, no value read out. |
| | s02 The first clue | **ask 1** (3 sentences) | Bridge (next step): "Pehla clue". Underlines "almost stable". Recall: a population grows when births exceed deaths, so the growth is the **gap** between the two lines. Question: how does "almost stable" look on this curve? | underline `stb` at 0.5 · `status` "Growth = gap between the two lines" (blue) at 1.6 · `status` "Almost stable: the two lines almost meet" (green) at `"ok:1.4"` | `mcq`, device `next-step`. Prompt: `How does "almost stable" look on this curve?` (44) | (A) `The birth rate line runs flat`: "stable" read as a level line (that part of the curve is the fast-growing stretch near Q) · (B) `Both lines are low`: the family-size clue taken for the stability clue · (C) `The two lines almost meet` ✓ · (D) `The death rate has fallen`: mistake 4, "urbanised, so the death rate fell" | The deciding idea of the question (`formats.md`, mcq: the idea first). It is a real graph-reading step, not on the board: the status line only says growth is the gap. Correct option third. |
| 2 · `find` "Find Country Z" | s03 Both clues | **ask 2** (3 sentences) | Bridge (caution): "Ab doosra clue". Underlines "deliberately control the family size": people choose fewer children, so the **birth rate is low**. Half a sentence on "urbanised and literate": it agrees, but only these two clues show on a graph. Question: where are **both** true together? Sir does **not** say the lines meet at two places: that is the hunt. | `fig` curve at 0 · underline `fam` at 0.4 · underline `urb` at 1.3 · `status` "Look for: lines almost meet + low birth rate" (blue, 44) at 1.7 · at `"ok:0.5"` show `ringS` · at `"ok:1.2"` show `bands` · underline `four` at `"ok:1.3"` | **`pick`**, device `where-on-figure`. Prompt: `Which position best represents Country Z?` (41) | `P`: lines meet, but both near 35: only the stable clue (mistake 3) · `Q`: birth rate still 35, gap wide (mistakes 4, 5) · `R`: birth rate low, but the gap is still open: only the family-size clue, or "third letter = third stage" (mistakes 1, 2: the tempting one) · `S` ✓ | The answer is a place on the figure: the question's own act ("Which position on the diagram"). Each wrong tap is one clue alone, which is the trap of the question. |
| | s04 Write it the exam way | tell (4 sentences) | Bridge (bank): now the copy. Sir links once aloud: fertility = birth rate, mortality = death rate. Writes the teachers' reason, then what S shows, then why not R (pulses the gap at R), then the answer line. | `heading` "The exam copy" at 0 · **L1** at 0.4 · **L2** at 0.85 · **L3** at 1.4 · show `gapR` at 2.2 · **L4** (red) at 2.5 · **L5** (green, mark 1) at 3.4 | none | | The copy, in the teachers' order; the 1 mark lands on L5 as Sir says "D, S". |

**Right-answer lines** (praise word, then the reason; one sentence per entry; openers not in the ledger's top list and not used by the other Geography lesson):
- s02: "Kamaal!" · "Gap lagbhag zero, matlab dono lines almost meet karti hain." (status written here)
- s03: "Wah!" · "S par dono lines low hain aur almost meet karti hain: dono clues ek saath." · "Aur dekho, chaar letters hain, par NCERT ke stages teen hi hain: S last stage me hai." (`ringS` on S at ok:0.5, the three bands at ok:1.2, the `four` underline at ok:1.3)

**Nudges** (name the mistake; end "phir socho." / "phir dekho."; never the answer):
- s02 (A): "Ek line flat ho to bhi doosri gir sakti hai; growth kis cheez se banti hai, phir socho."
- s02 (B): "Low hona doosre clue ki baat hai; stable growth ke baare me hai, aur growth kahan dikhti hai, phir socho."
- s02 (D): "Death rate girne se gap khulta hai ya band hota hai? phir socho."
- s02 hint: "Births aur deaths equal hon to population kitni badhegi?"
- s03 `P`: "Yahan lines milti hain, par dono 35 par hain; kya yahan log family size control kar rahe hain? phir dekho."
- s03 `Q`: "Yahan birth rate abhi bhi top par hai aur lines ke beech bada gap hai; ye stable hai? phir dekho."
- s03 `R`: "Birth rate gira hai, theek; par R par dono lines ke beech gap abhi khula hai, phir dekho."
- s03 hint: "Do cheezein ek saath chahiye: lines milein, aur dono neeche hon."

**Bridges:**
- s02 → s03: "Ab doosra clue…" (caution: one clue is not enough).
- s03 → s04: "To ab ise exam copy me likhte hain…" (bank).
- s04 → end: "Dekha, position tumne khud curve se padhi."

## 5. Hook, intro and end

- **Title** (≤ 32): `Country Z on the curve` (22).
- **Hook** (`real-life`): card title "Class 12 · World Population · 1 mark"; text: "Big families in your grandparents' time, small families today. One curve draws that change. Where on it is Country Z?"
- **Intro** (2 sentences, reassuring, no "Aaj hum padhenge"): "Ghabrao mat, ye curve tumhari apni family ki kahani hai." · "Dada-dadi ki badi families se aaj ki small families tak, sab isi par bana hai."
- **End** (`next-topic-link`), title "Read the gap, not one line". Three sentences, one point each (`remember_at` ≈ [0.4, 0.8, 1.6]):
  1. `Almost stable: the two lines almost meet` (40)
  2. `Family size controlled: low birth rate` (38)
  3. `Three stages only: S is in the last stage` (41)
  - The link: the same gap between birth rate and death rate (natural growth) comes back in the India book's population chapter (Population: Distribution, Density, Growth and Composition), where India's growth is read the same way. Do not name another question.
  - `end.card` with `card_at` in the last sentence: `Next: the same gap in India's population` (40).
- **Word cards** (analysis, section 10): demographic transition, fertility, mortality, CBR / CDR, urbanised, deliberately, stable population. The "use in this question" field never names a letter or a stage.

## 6. Explain-before-ask

- **Ask 1 (mcq):** Sir has named the two lines, underlined "almost stable", and said that growth is the gap between the lines (status line). Not visible: any stage, any value besides the printed 35 and 15, any copy line. The student still has to turn "stable" into "gap near zero".
- **Ask 2 (pick):** The status line now holds both rules. Sir has given the meaning of the second clue (low birth rate) and said both must hold together. Not visible: stage bands, the ring on S, the gap mark at R, "last stage", any copy line. The student must find on the curve the one place where both hold; P and R each satisfy one rule, so it is a real hunt.
- **Never asked:** the values 35 and 15, stage names, anything about the first and second stages beyond one phrase in a nudge.

## 7. Figures

One figure, `curve`: the question's own diagram, an SVG computed by `fig_curve.py` in the lesson folder (guide section 6; NCERT's figure is not used: it prints the stage names, country examples and the shaded gap). Brief for the figure artist:

- **Curves** over t = 0 to 1: birth rate = 15.5 + 19.5 ÷ (1 + e^(18(t − 0.57))); death rate = 15 + 20 ÷ (1 + e^(17(t − 0.32))); a gentle ripple of ± 0.7 where t < 0.15 or t > 0.85 (the two ripples cross each other at the start, as printed). Birth rate solid blue, label "Birth rate" in blue above the level part between Q and R. Death rate dashed red, label "Death rate" in red under the curve between Q and R. Lines at least 2.5 px so they read on a 330 px wide figure; the dash must stay visible.
- **Axes:** vertical axis with an arrow, "CBR/CDR" written along it, ticks only at 35 and 15; horizontal axis with an arrow, "Time". No title, no units, no other number.
- **Positions:** four grey dotted vertical columns from the time axis to the top, bold letters P, Q, R, S above them, at t = 0.10, 0.33, 0.66, 0.94. Each a part `colP` … `colS` with `data-pick` = `P`, `Q`, `R`, `S` and a transparent tap `<rect>` at least 36 px wide at 360 px (columns are about 60 px apart at P–Q and Q–R; S's rect must not overlap R's).
- **Check print** (the script prints the rates at the four columns): P 35.0 / 34.5 · Q 34.7 / 24.2 · R 18.7 / 15.1 · S 15.5 / 15.0 (re-run for this plan). The gap at R (3.7, five times the ripple) must look clearly open: the lines must not touch at R. The death rate starts falling before the birth rate (t ≈ 0.15 against 0.41).
- **Hidden parts, shown after the pick:**
  - `ringS`: a green ring where the two lines meet on column S.
  - `bands`: three pale bands with edges at t = 0.15 and 0.85, labelled at the top "Stage I", "Stage II", "Stage III" (no NCERT stage names: they will not fit band I at 330 px, and Sir does not use them). Three bands, never four. Behind the lines, light enough that the curves stay readable.
  - `gapR`: a small red bracket between the two lines on column R (shown in s04 with L4).
- **Never on the figure:** country examples, the shading "Natural Increase in Population", a fourth band, any value other than 35 and 15.
- Size: a viewBox of about 340 × 210 so the pinned figure leaves room for the card and the copy at 360 × 640.

## 8. Variety

| Choice | This lesson | Why |
|---|---|---|
| hook | `real-life` | assigned. 4 of 25 in the ledger (tied most used with `trap`, but inside the 1-in-3 budget). It truly fits: the curve is the story of family size going from big to small, which every student has seen in their own family. Differs from `c12-geo-human-settlements-01` (`trap`) |
| opening | `given-first` | fixed for exam-first lessons (no Given block in Geography; the first scene reads the diagram) |
| skeleton | `exam-copy` | fixed |
| exam | `copy-on-board` | fixed |
| ending | `next-topic-link` | assigned; 4 of 25, tied least used. Fits: the birth-rate/death-rate gap is how the India population chapter reads growth. Differs from human-settlements (`exam-tip`) |
| ask 1 | `mcq` · `next-step` | plain kind, staple device |
| ask 2 | **`pick`** · `where-on-figure` | the special interaction, as assigned; pick 5 of 25 (budget 1 in 2), where-on-figure 4 of 25 |

- **Special interaction: `pick`, as assigned and as the guide names it** ("Transition curve: `pick` a stage"). The answer is literally a place on the diagram. `bet` (the fallback) was not needed. `catch` would also fit the clue words (the analysis suggests it), but it is given to `c12-geo-human-settlements-01`, and one special per lesson is the rule; so the clue words are underlined by Sir and the deciding idea is a plain `mcq`. No slider (nothing moves).
- **Kinds and positions:** tell, mcq, pick, tell. Correct options: ask 1 third (C); ask 2 the last letter (S, fixed by the question). No kind twice in a row.
- **Against the subject's other lessons:** `c12-geo-human-settlements-01` (trap · exam-tip · catch, 3 asks, table card) and `c12-geo-primary-activities-01` (no plan yet; given sort / examine first). This lesson shares none of their hooks, endings or special kinds. All three are in different chapters.
- **Praise openers:** "Kamaal!" and "Wah!" (not in the ledger's top list; not used by human-settlements). Avoid "Shabaash!" (×9) and "Bilkul!" (×8).
- **Check:** `python3 pipeline/steps/step05_validate/compare.py` after the first draft.

## 9. Length

1 mark: 40 to 100 s on the main path (profile), 1 to 2 asks. The validator fails above 112 s (258 words); the target is about 92 s.

| Part | Sentences | Words (Hinglish), at most |
|---|---|---|
| intro | 2 | 22 |
| s01 | 3 | 30 |
| s02 + right line | 3 + 2 | 28 + 12 |
| s03 + right line | 3 + 3 | 32 + 30 |
| s04 | 4 | 40 |
| end | 3 | 32 |
| **Total** | 26 | **about 215 words: about 93 s** at 2.3 words a second |

A first draft of these lines ran to 262 words (114 s), so every part above is capped. If the draft still runs over 230 words, cut in this order: the intro's second sentence, the s03 sentence on "urbanised and literate" (keep the underline), then fold ask 1 into Sir's words (he says the meaning of "almost stable" himself and the pick stays). Never cut a copy line or the legend.

## 10. Notes for the writer

- Spoken: "per thousand", "pandrah", "paintees"; "CBR" as "C B R". Everyday English words: "equal", "position", "small families", "last stage" (never "aakhri").
- On screen: English only; British spelling (urbanised); no `%`, no arrows ("+" in the status line is fine; never "→"); never "fourth stage" or "Stage IV".
- The status line is the live line under the figure, not the copy: it carries the rules so the copy stays the teachers' five lines.
- Screen check at 360 × 640: during ask 2 the whole figure (all four columns and letters) is visible above the pick card; in s04 the `heading` moves the board so L1 to L5 sit under the pinned figure.

## Writer's notes (step 4)

- **Sections:** s01, s02 and s03 are in section 1 ("Find Country Z"); section 2 ("The exam copy") holds s04 only, with `curve` pinned again. Reason: `validate.py` needs the question card in the same section as a `mark`, and s03 underlines `fam`, `urb` and `four`. The pick works there because `curve` is pinned in section 1. The new section also moves the board on, so s04 needs no `heading`.
- **Question screen figure:** `question.figure` is `curve_q`, a copy of `curve` that has only the parts on from the start. The player shows every part of the question-screen figure, so `curve` there would show the stage bands, the ring on S and the gap mark before the asks. `make_lesson.py` builds it.
- **Length:** the main path is 207 words (about 90 s). I made the cuts the plan lists in section 9: the intro is one sentence, and the lines are shortened.
- **Timing changes:** the ring on S is at `ok:1.4`, the `four` underline at `ok:2.15` and the bands at `ok:2.5`, each on the word where Sir says it.

## Needs

- **[player] The pinned figure grows when end mode starts (screen review round 1, fix 3).** At 360x640 the s04 curve widens from about 435 px to about 540 px (on the 720 px screenshot) as the end card opens, and the "Stage II" label goes under the "Earlier boards · 2" pill. It is the player re-fitting the pinned figure in end mode, not lesson data, so this lesson cannot fix it. Wanted: keep the figure at its last size in end mode ("sizes never jump"). Not logged in `pipeline/KNOWN-ISSUES.md` by the writer (writers do not edit `pipeline/`); the orchestrator should add it there.
- **[player] The end card covers the lower half of the copy.** In end mode the board is not scrolled so that its last line sits above the end card, so "Ans. (D) S" is hidden under the card once the lesson ends (it is on screen, above the bubble, for the whole last sentence, about 2.5 s at 360x640 without audio). Wanted: in end mode, scroll the board so that its last written line stays above the card.

## Reshaped for rules version 2 (21 December 2026)

The teachers' review (`pipeline/rules/teacher-review.md`) sets 1 mark = at most 75 s of voice and 1 or 2 asks, the first within 20 s.

- **Before:** 115 s of recorded voice, 3 asks (estimate, mcq, pick), the first after about 30 s.
- **Now:** 63 s of recorded voice, 1 ask, at 18 s. Pattern: tell, ask (the paper's own MCQ), proof, exam copy.
- **Cut:** the story figure (`fig_story`) and its scenes; the estimate ask (a guess at a number the curve does not give);
  the pick ask "where is the population growing the fastest" (the outsider test: anyone can see the widest gap on the screen);
  the long recap. The trap (R, where the birth rate has fallen but the gap is still open) stays as one red line in the copy.
- **The one ask** is the paper's question, with the paper's options (A) P to (D) S, asked *before* Sir translates the clues.
  The student must link "family size controlled" to a low birth rate and "almost stable" to births and deaths almost equal:
  that is the chapter (the stages of demographic transition). The two rows that prove it are written after the answer.
- **Figure:** the labels of `fig_curve.py` were moved apart (stage names higher, P to S lower and smaller, "Stage III" kept inside the
  frame, "Birth rate" and "Death rate" away from the dotted columns) so that no two labels are closer than 6 px on a 360 px phone.
- **Taps:** the card says "Which position best represents Country Z? Tap one option." The curve and the two clues
  ("Z: family size controlled · almost stable", the status line) stay in view above the card.
- compare.py warns that the lesson has no signature interaction: with one ask that must be the paper's MCQ, there is none to give.
- Ask review 1 (`review/ask-review-1.md`): PASS. Its optional point 1 is applied (the nudge for Q now says where to read: under the figure).
  Point 2 (one more spoken line on P in the proof) is not: it would take the talk after the ask past 45 s; the nudge for P already says it.
