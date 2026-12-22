# Plan · c12-hist-peasants-zamindars-01

History, Class 12 · Chapter 8 Peasants, Zamindars and the State · 1 mark · Assertion–Reason (teachers' bank, Q1, page 30)
Pattern `misconception-check` · format `assertion-reason` · topic "Deserting the village as resistance" · title "Peasants who left the village" (29 characters)
Source label: "Competency-based question · teachers' bank". No exam year anywhere.
Answer of record: **Ans. D. (A) is false, but (R) is true.** The analysis found no error in the teachers' answer; every line of the copy below is their sentence.

**In one line:** the examiner reads one option. The student makes the two decisions behind it: the verdict on (A), with a confidence bet at the moment the textbook-sounding line bites, and then the option, after Sir has said aloud the doubt "(R) is true and is about desertion, so is it the correct explanation?".

- **Figures:** none (analysis, section 8; guide, section 6). Nothing for the figure artist.
- **Special interaction:** the **bet** (`mcq` with `"bet": true`) on the verdict on (A). The other ask is a plain `mcq`. `lightning` was the first choice and does not fit this question: the reasons are in section 6.
- **Length:** about 106 s of speech on the main path (History, 1 mark: 45 to 110 s, 1 or 2 asks). Two asks.

## 1. Marks table

The bank gives the mark to the question as a whole. It sits on the option line (guide, section 2), so no "sample split" is written.

| Mark step | Marks | Who | How |
|---|---|---|---|
| `Ans. D. (A) is false, but (R) is true.` (block 4) | 1 | **Student** | Ask 2, plain mcq on the four printed options |

The decisions behind that one mark (no marks of their own):

| Decision | Block | Who | How |
|---|---|---|---|
| (R) is true | 1 | Sir | told in the bank's words: the easy verdict, and the bank judges it first (analysis, section 7, point 3) |
| With (R) true, did leaving the village work? | 2 | **Student** | Ask 1 (first half of each option) |
| What (A) says about it, so (A) is false | 2 | **Student** | Ask 1 (second half of each option), with the bet |
| The link: (R) shows why (A) is false; it is not "the correct explanation" | 3 | **Student** | Ask 2: option A is the lure, and Sir voices the doubt before asking |
| The option | 4 | **Student** | Ask 2 |

The student does the only mark step and 4 of the 5 decisions, including the final answer.

## 2. The copy on the board

Four blocks (a 1-mark copy has 3 to 6). The order is the guide's: the checks in the bank's order ((R) first), the link, the option line. Checked in Python against page 30 of the bank: every sentence is the bank's, word for word; marks 1 = 1.

| # | Block | Head / text | Pen | Mark | Scene · when it is written |
|---|---|---|---|---|---|
| 1 | `point` (no `n`) | head `Check (R): true` · text `Peasants who left a village could find uncultivated land elsewhere, and their labour was in demand.` | | | s02 · 0.8, as Sir says "(R) true" |
| 2 | `point` (no `n`) | head `Check (A): false` · text `So desertion was an effective weapon in their hands. They used it when the panchayat failed to bring about a compromise over excessive revenue demands.` | | | s02 · `"ans"` (never before Ask 1) |
| 3 | `point` (no `n`) | head `Link` · text `(R) is true, and it shows why (A) is false.` | | | s03 · `"ans"` (never before Ask 2) |
| 4 | `write` | `Ans. D. (A) is false, but (R) is true.` | green | **1** | s03 · `"ok:2.4"` |

- Lengths: heads 15, 16 and 4 characters; texts 99, 151 and 43 (limit 200); block 4 is 38 characters (a plain marked `write`, no `wrap`).
- Block 1 is written as Sir says it, not at `"ans"`: its verdict is Sir's, not asked. Blocks 2 and 3 are written at the answers of the asks that decide them (guide, section 2).
- No `given` block (`assertion-reason`: never). No heading items, no red line, no summary line after the answer.
- The word "effective" reaches the board only inside block 2. Never write "(R) explains (A)" or "correct explanation" on the board.
- The heads must stay exactly "Check (R): true" and "Check (A): false": `subjects/history/checks.py` rule 7 reads them against option D.

## 3. Question card

Shown as printed, with the four options (`question.options`, letters "A." to "D."; nothing shortened). The bank's space before each colon is kept. Checked in Python: with the markup removed, the text equals `question.json`.

```
"text": "Two statements are given below as Assertion (A) and Reason (R). Read them carefully and choose the correct option :\nAssertion (A) : [[desert|Deserting the village]] was an [[ineff|ineffective]] form of resistance for peasants in Mughal India.\nReason (R) : [[land|Uncultivated land was relatively easy to get]] and there was [[labour|competition over labour resources]]."
```

| Piece | Style | When Sir marks it |
|---|---|---|
| `desert` ("Deserting the village") | underline | s01 · 0.3, as he says what the term means; marked again at s02 · 2.6 so the view returns to the Assertion before Ask 1 |
| `land` ("Uncultivated land was relatively easy to get") | underline | s01 · 1.3 |
| `labour` ("competition over labour resources") | underline | s01 · 1.7 |
| `ineff` ("ineffective") | highlight | s02 · `"ok:1.5"`, in the praise line. **Never before the answer of Ask 1.** |

- No `circle` anywhere (guide, section 3).
- A `mark` works only on a question card in the same section (`runtime.js`, `lastCard`; `engine.js`, `peek`). So the read scene and Ask 1 share section 1.

## 4. Scenes

Two sections, three scenes: tell · ask · ask (two sections are enough for 1 mark).

| Section | Scene | Tell / ask | What Sir explains or does | Written on the board | Ask kind + prompt | Options (✓ / the mistake each catches) | Why this ask, here |
|---|---|---|---|---|---|---|---|
| (question screen) | intro | tell | Hook `two-students`: two students who have both read the chapter disagree about the Assertion. Reassures first. Two sentences. Sir takes no side. | Hook card: title "Class 12 · History · 1 mark" · text "Neha says (A) is true. Rohan says (A) is false. Both have read the chapter. Who is right?" | | | |
| 1 · Two statements, two checks | s01 Read | tell | Reads each statement once, in his own Hinglish. Says what "deserting the village" means: leaving the village to cultivate somewhere else. Names the two halves of (R). He says "ineffective" as he reads, with no stress and no mark. Two sentences. | `question` card at 0; `mark` desert 0.3; `mark` land 1.3; `mark` labour 1.7 | | | |
| 1 · Two statements, two checks | s02 Check (R), then (A) | **ask 1** | Bridge "To option baad me, pehle Reason" (next step). (R) is a direct fact of the chapter, so it is true. What it means, in the bank's words: a peasant who left could find uncultivated land elsewhere, and his labour was in demand. Then the test: with this, did leaving work, and what does the Assertion say? Last sentence: "Kitne sure ho?" Four sentences. He does not say "effective", "weapon" or any verdict on (A). | Block 1 at 0.8; `mark` desert again at 2.6. Block 2 at `"ans"`; `mark` ineff (highlight) at `"ok:1.5"` | `mcq` + `"bet": true` · device `confidence-bet` · "Did leaving the village work? Is (A) true?" | "It failed, and (A) agrees: true": mistakes 2 and 3 (labour "competition" read as peasants being easy to replace; leaving seen as giving up) · "It worked, and (A) agrees: true": mistake 1, the commonest (knows the textbook line, misses "in-") · **✓ "It worked, but (A) denies it: false"** · "It failed, but (A) denies it: false": both slips together | The verdict on (A) is where the mark is decided (analysis, section 7, point 1). The Assertion sounds like NCERT's own line, so the student who recognises it is sure: the bet makes that confidence part of the answer. The four options are a 2 × 2 (worked or failed; (A) true or false), so none stands out by its wording. |
| 2 · The link and the option | s03 The option | **ask 2** | Bridge "Ab link" (pre-empt a doubt): (R) is true and is about desertion itself, so is it the correct explanation? He leaves the doubt open and asks which option goes on the answer line. Two sentences. He does not read the four options aloud. | Nothing before the ask. Block 3 at `"ans"`; block 4 at `"ok:2.4"`, the mark "1" beside it | `mcq` (plain) · device `next-step` · "Which option goes on the answer line?" | "A. Both true; (R) explains (A)": mistake 5 ((R) is linked to (A), so by habit "correct explanation") · "B. Both true; (R) does not explain (A)": mistake 3 · "C. (A) true, (R) false": the mirror of the answer, mistake 6 · **✓ "D. (A) false, (R) true"** | The final answer, and the only mark. The verdicts are on the board, so this ask must carry the link (analysis, section 7, point 2): Sir has just voiced the pull towards A, and block 3 is not written until the answer. C against D is the slip of a hurried copy. |
| (end) | end | tell | Ending `recap-trap`: the two places where this mark is lost, in the order of the points. Two sentences. | End title "A true Reason, a false Assertion" · remember 1 at 0.5 · remember 2 at 1.5 · `end.card` "Two checks first. The option last." | | | |

**Ask 1 in full (`mcq` + bet, s02).** Correct option in position 3. `xp` 10.
- Praise (3 entries): "Kya baat hai!" · desertion was an effective weapon in the peasants' hands, but the Assertion calls it ineffective, so (A) is false: Rohan was right (this closes the hook; `ineff` is highlighted here) · they used it when the panchayat could not bring about a compromise over excessive revenue demands (the second sentence of block 2, so the board holds nothing Sir has not said).
- `sure_say` (one sentence, names no mistake): "Itne sure the, yahin par marks kat-te hain."
- Nudges, each ending "phir socho." and none giving the answer:
  - "It failed, and (A) agrees": look at Check (R) on the board; he had land to go to and his labour was in demand, so how was leaving of no use?
  - "It worked, and (A) agrees": yes, it worked; now read the Assertion word by word and see what it says.
  - "It failed, but (A) denies it": look at both again; first what Check (R) says about leaving, then every word of the Assertion.
- Hint: two steps; first use Check (R) to decide what leaving did, then match it with the words of the Assertion.

**Ask 2 in full (plain `mcq`, s03).** Correct option in position 4 (the printed order cannot change).
- The card shows the short forms above, each with its letter; the full sentences are on the question card, and the full text of D is written as block 4. Options A and B are 71 and 76 characters in full and would crowd a phone card.
- Praise (3 entries): "Ekdum sahi!" · the Reason is true, and it is the very thing that shows why the Assertion is false (reviewer's list, item 9; block 3 is written at the answer) · in the copy write the letter and the whole option, not only "D" (block 4 is written as he reads it out).
- Nudges, each ending "phir socho." or "phir dekho.":
  - A: the Reason is about desertion, yes, but this option says both are true; look at your second check.
  - B: this option also takes both as true; look at the head of Check (A).
  - C: true and false have changed places; which statement did you find false?
- Hint: read the two heads on the board, then match them with the words of each option.

**Draft of Sir's lines** (244 words; the writer may polish the words, but keeps the sentence count and what each sentence does):

| Clip | Sentences |
|---|---|
| intro | "Theek hai, ghabrao mat, ek mark ka Assertion–Reason hai." · "Neha kehti hai Assertion true hai, Rohan kehta hai false: sahi kaun?" |
| s01 | "Assertion kehta hai: deserting the village, yaani gaon chhodkar kahin aur kheti karna, peasants ke liye resistance ka ineffective form tha." · "Reason me do baatein hain: uncultivated land relatively easy milti thi, aur labour resources par competition tha." |
| s02 | "To option baad me, pehle Reason: ye chapter ka direct fact hai, isliye (R) true." · "Matlab, gaon chhodne wale peasant ko doosri jagah uncultivated land mil jaati thi, aur uski labour ki demand thi." · "Ab isi se Assertion ko test karo: gaon chhodna kaam karta tha ya nahi, aur Assertion kya kehta hai?" · "Kitne sure ho?" |
| s02 praise | "Kya baat hai!" · "Desertion peasants ke haath me effective weapon tha, par Assertion use ineffective kehta hai, isliye (A) false: Rohan sahi tha." · "Ye tab use hota tha jab panchayat excessive revenue demands par compromise nahi kara paati thi." |
| s03 | "Ab link: Reason true hai aur desertion ki hi baat karta hai, to kya ye correct explanation hai?" · "Board ke dono checks dekhkar batao, answer line par kaunsa option jayega?" |
| s03 praise | "Ekdum sahi!" · "Reason true hai, aur wahi dikhata hai ki Assertion false kyun hai." · "Copy me sirf letter nahi, poora option likho: Ans. D, (A) is false, but (R) is true." |
| end | "Yaad rakho: Assertion ka har word padho, yahan ek ineffective ne line ulat di." · "Aur true Reason bhi dikha sakta hai ki Assertion false kyun hai: tab option D." |

**Remember (2 points, in the order Sir says them):**
1. `Read every word of (A): “ineffective”` (37 characters)
2. `A true (R) can show why (A) is false: D` (39 characters)

**Word cards** (analysis, section 10): deserting the village · resistance · uncultivated land · labour resources · panchayat · compromise · revenue demand. The card for "ineffective" is left out: a card on that one word points at the trap. No card says "effective", "weapon", or that (A) is false.

## 5. Explain-before-ask

- **Ask 1 (s02).** Before it: Sir has read both statements and said what "deserting the village" means (s01). In s02 he judges (R) himself, writes Check (R) with the bank's sentence, and says it in plain words: land elsewhere, labour in demand. Then he sets the test in two steps: did leaving work, and what does the Assertion say? The student makes the deduction (the bank's "So desertion was an effective weapon") and reads (A) against it. Neither the deduction nor the verdict is on the board, in a word card or in Sir's words before the ask: block 2 and the highlight on "ineffective" come only with the answer.
- **Ask 2 (s03).** Before it: both checks are on the board, written at their moments. Sir says the doubt a student has at this point ((R) is true and is about the same event, so "correct explanation"?) and does not resolve it. The student resolves it by choosing the option; the Link and the answer line are written only then. Sir does not say the letter, and the words "shows why (A) is false" are not on the board before the answer.

## 6. Variety

| Choice | Value | Reason |
|---|---|---|
| hook | `two-students` | Assigned. It fits: this question really splits students who have read the same page, one who recognises the textbook line and one who reads the word "ineffective". The two disagree about (A), not about the letter, so the hook gives no option away. |
| opening | `given-first` | Fixed for exam-first lessons (not counted as a repeat). This format has no Given block; the first scene reads the two statements. |
| skeleton | `exam-copy` | Fixed for exam-first lessons. |
| exam | `copy-on-board` | Fixed for exam-first lessons. |
| ending | `recap-trap` | Assigned. It fits: the mark is lost at two exact places, one word of (A) and the direction of the link. |
| Ask 1 device | `confidence-bet` (mcq + bet) | The special interaction. |
| Ask 2 device | `next-step` (mcq) | A staple: the next line of the copy is the option. |

- **Special interaction: the bet, not `lightning`.** Lightning was the first choice given to this lesson. It does not fit this question, for four reasons:
  1. It is an end-of-lesson recall round (`variety.md`: "the end of a lesson", not "in the middle of solving"). A 1-mark History lesson has at most two asks and the guide fixes both: the check, then the link and the option. Lightning would be a third ask, outside the 1 to 2 asks and the 110 s.
  2. If it replaced one of the two asks, the mark-deciding judgement would lose its teaching. The player gives a lightning card no voiced nudge and no second try (`asks.js`; `KNOWN-ISSUES.md`): a wrong tap shows "It was false", and Sir would then write the check or the answer line himself. The final answer must be the student's.
  3. A timer rewards fast reading. The trap here is fast reading: "ineffective" skimmed as "effective".
  4. Only one of the two statements needs a real decision; (R) is NCERT's own line and is Sir's. A round of three or more cards would be mostly read-offs from the board.
- **Why the bet fits.** `variety.md`: a bet is for "a rule students half-remember: confidence matters". The Assertion is a half-remembered textbook line with one word turned round, so the student who is wrong is usually sure. "Sure and wrong" is this question's trap, and the bet lets the student feel it before Sir names it. It is the second choice given to this lesson.
- **`catch` is left to the other lessons.** The analysis suggested a `catch` on "ineffective". Catch, sort, order and examine were given to the other two History lessons. Here the same word is found through Ask 1 (the option that reads (A) correctly) and Sir highlights it at the answer.
- **Ask kinds and positions:** scene 2 `mcq` with a bet, scene 3 plain `mcq`. Pattern T · A · A. Correct options in positions 3 and 4. No slider, tiles, pick or catch.
- **Against the other lessons.** Chapter 8 has no other lesson. The other two History lessons (`c12-hist-colonialism-countryside-01`, `c12-hist-kinship-caste-class-01`) are being planned at the same moment, so no `plan.md` of theirs exists; they are other chapters with other hooks, endings and interactions. In the ledger (9 lessons, other subjects): `two-students` is used once and `recap-trap` three times, both inside their budgets. The bet is in 4 of 9 across the library, but `variety.py` counts a subject by itself: 1 of 3 in History.
- **Check:** `python3 pipeline/steps/step05_validate/compare.py` after the first draft of `lesson.json`.

## 7. Length

Main path = intro + every scene + the two praise lines + the end. The draft in section 4 is 244 words, about 106 s at 2.3 words per second. The validator warns above 110 s (253 words) and fails above 123 s (283 words). Keep the final script between 235 and 250 words.

| Part | Sentences | Words (draft) |
|---|---|---|
| intro | 2 | 21 |
| s01 Read | 2 | 38 |
| s02 set-up | 4 | 56 |
| s02 praise | 3 | 39 |
| s03 set-up | 2 | 30 |
| s03 praise | 3 | 31 |
| end | 2 | 29 |
| **Total** | 18 | **244** |

The first ask comes about 40 s after "Solve with Sir". Timed items with a sentence position: 6, of which 5 are mid-sentence.

## 8. Notes for the writer

1. **Hidden until their answers:** block 2 and the `ineff` highlight (Ask 1); blocks 3 and 4 (Ask 2). Before Ask 1 Sir never says "effective", "weapon", "true" or "false" about (A).
2. **The Assertion must be readable when Ask 1 opens.** The card with its four options is tall. The second `mark` on `desert` (s02 · 2.6) brings the view back to the Assertion as far as Check (R) stays on screen. Check the 360×640 sheet: if the Assertion is not in view with the ask card open, move that mark later in the sentence, but do not copy (A)'s words into the prompt and do not mark `ineff`.
3. **Ask cards.** Ask 1 has four options of 31 to 35 characters and the bet row: check that the card does not cover Check (R). Ask 2 uses the short forms with letters; do not put the 71 and 76 character sentences on the card.
4. **Names.** Neha and Rohan appear on the hook card, in the intro and once in the praise of Ask 1. They hold views about (A) only; they are never shown with a letter.
5. **Sir's words.** He keeps "relatively" when he says (R). He says "dikhata hai" for "shows", never "proves" or "saabit". He adds nothing the bank does not have: no Babur Nama, no khud-kashta or pahi-kashta, no "little republic" (analysis, section 7, "Cut").
6. **Screen rules.** Curly quotes only (in remember point 1); British spelling; "Ans." as the bank prints it; the bank's space before ":" on the question card. Our own prompts take normal punctuation.
7. **Praise openers** differ: "Kya baat hai!" (Ask 1), "Ekdum sahi!" (Ask 2). Each is its own sentence entry.
8. **`lesson.json` fields:** `"subject": "History"`, `"chapter": "Peasants, Zamindars and the State"`, `"pattern": "misconception-check"`, `"format": "assertion-reason"`, `"topic": "Deserting the village as resistance"`, `"marks": 1`, `"title": "Peasants who left the village"`, `"source": {"label": "Competency-based question · teachers' bank"}`, `"style": {"hook": "two-students", "opening": "given-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "recap-trap"}`, `"end": {"title": "A true Reason, a false Assertion", "card": "Two checks first. The option last.", "remember_at": [0.5, 1.5]}`. No `figures`.

## Writer's notes (step 4)

- **One section, not two (validate warns "1 sections"; justified).** With the option ask in a second section, the new section started on an empty board and both checks had scrolled into "Earlier boards", while Sir says "Board ke dono checks dekhkar batao". In one section (title "Two checks, then the option"; s03's scene title "The link and the option") the two checks sit right above the open Ask 2 card at all three sizes, and the marks of s02 still work on the question card.
- **Ask 2 options carry no letter in their text.** The player prints its own A to D badge on each option; "A. Both true…" showed as "A A. Both true…". The order is the printed one, so the badge letters are the bank's letters.
- **The second `mark` on `desert`** was dropped in round 1 (examiner note: it repeated s01's underline and the view moved away when the card opened). Instead the Ask 1 prompt now carries the Assertion's claim (screen review round 1, fix 1), so the student can judge (A) with the card open; the `ineff` highlight still comes only at `ok:1.5`.

## Needs

- When Ask 1's card (prompt + four options) opens, the player keeps the last written block (Check (R)) in view above it, so on a phone (360×640 and 390×844) the Assertion line sits above the visible area. The player could keep the last `mark` target on the question card in view when an ask card opens (content review round 1, fix 3). For now the prompt carries the Assertion's claim. For pipeline/KNOWN-ISSUES.md.
- The question card's marks badge is pushed outside the card's right border by the long source label ("Competency-based question · teachers' bank") at 360, 390 and 1280 (the same for every bank question). The card head should wrap the marks under the tag. This lesson now gives the `question` item a shorter `label` ("Assertion–Reason · teachers' bank"), and the marks fit. The badge also reads "1 MARKS" (it should be "1 MARK"). For pipeline/KNOWN-ISSUES.md.
- Ask option badges are lettered A to D even when the ask's options are not the question's printed options. In Ask 1 the right badge is "C" on a question whose answer is D, so a student could carry "C" into the copy (content review round 1, fix 4). Badges 1 to 4, or none, would suit such asks. For pipeline/KNOWN-ISSUES.md.

## Reshaped for rules version 2 (21 December 2026)

Rules: `pipeline/rules/teacher-review.md`. No History teacher has reviewed yet, so the common rules from the other subjects' teachers apply.

| | Before | After | Limit (1 mark) |
|---|---|---|---|
| Voice on the main path | 116 s recorded | 47 s by its words, 49 s recorded | 75 s |
| Asks | 3: pick, mcq, mcq | 2: sort, the paper's own mcq | 1 or 2 |
| First ask | about 45 s | 16 s | 20 s |
| Longest talk | about 45 s (up to the first ask) | 19 s by its words, 20 s recorded | 45 s |

What was cut, and why:
- **The story opening** (a peasant walks out: "smart move ya galti?") and the names Neha and Rohan. R8: Class 12 register; the question's own two statements open the lesson.
- **The pick on the picture** ("who competes for the peasant?"). R7: a warm-up that earned no mark. Its idea, that (R) is true, is now one card of the sort.
- **The separate mcq on the verdict on (A)** became the sort: the student judges the two halves of (R) and the claim of (A) as true or false. These are the two checks the copy shows before the option.
- **The last ask is the paper's own MCQ** (`"paper": true`): the four options in the paper's words, letters and order (R3). Sir names the answer by its words and its letter: "option D: (A) is false, but (R) is true".
- **Feedback.** Each line after a right answer is one sentence of 15 words at most; each nudge is one sentence that points to a check on the board and ends "phir socho" (R8). The end is two sentences: the trap, and "write the full option with its letter".
- **The end board** shows the model answer (`"end": {"answer": true}`): "Ans. D. (A) is false, but (R) is true." with its mark.

Kept: the figure of the flight (village, panchayat, the land and the landholders who want workers), the two checks and the link in the bank's own sentences, one section (the checks stay in view above the option card).

## Second pass, same day: the outsider test, the figure rule, ask review 1

This section replaces what the section above says about the asks and the figure. The lesson is rebuilt by `patch_r7.py` (run on the first rules-2 lesson) and then `python3 fig_flight.py --write`.

| | First rules-2 version | Now | Limit (1 mark) |
|---|---|---|---|
| Voice on the main path | 49 s recorded | 41 s recorded, and 8.5 s for the end (rules2.py: 45 s) | 75 s |
| Asks | 2: sort, the paper's own mcq | 1: sort | 1 or 2 |
| First ask | 16 s | 17 s | 20 s |
| Longest talk | 20 s | 28 s | 45 s |

- **The paper's own mcq is removed (outsider test, R7).** After the sort the board reads "Check (R): true" and "Check (A): false", so option D could be read off the screen. Sir now writes the link and the answer line himself: "Ans. D. (A) is false, but (R) is true."
- **The one ask (sort, 3 cards under True or False)** needs the chapter: land was easy to get and landholders competed for labour, so desertion was an effective weapon. The hook and the intro no longer say which statement is false.
- **Ask review 1** (`review/ask-review-1.md`): fix 1, the prompt is "Put each of the 3 statements under True or False."; fix 2, the cards carry their statement: "(R) Easy land", "(R) Labour competition", "(A) Desertion ineffective" (shorter than the reviewer's wording, because a 360 px phone shows two rows of cards and the reviewer's three need three); fix 3, "village" and "cultivation" in Sir's Hinglish.
- **The figure** is redrawn as a plain diagram: no people, no icons, no stamp, no picture swap. A "Village" box, the cause above it, the panchayat below it, the arrow "desert", two boxes in the words of (R), and the verdict on its own line at the bottom, empty until it is shown.
