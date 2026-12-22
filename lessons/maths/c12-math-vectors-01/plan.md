# Plan · c12-math-vectors-01

Mathematics, Class 12 · Chapter 10 Vector Algebra · teachers' bank, Chapter 10 · Case Based Q3, the whole case · 4 marks (until 22 December 2026: part (iii) (a) alone, 2 marks; the sections below describe that first shape, and the last section the whole case)
Pattern `situation-application` · format `case` (first shape: `formula-numerical`, `numerical`) · answers of record: PQ = **3\hat{i}−3\hat{j}+6\hat{k}**, M = **5/2\hat{i}+1/2\hat{j}+2\hat{k}**, R = **3\hat{i}+3\hat{k}**, S = **7\hat{i}−4\hat{j}+11\hat{k}**

**In one line:** the student is the examiner of Aman's answer and finds the one slip that costs this question its marks (the 2 put on `\vec{p}`), then adds and divides to get the final vector. Sir writes the teachers' seven lines around those two decisions.

- **Figure:** one, "pq": the flat line PQ with R two parts from P and one part from Q (section 5).
- **Special interaction:** `examine` (be the examiner), on the formula line. The other ask is a plain `mcq`.
- **Length:** about 150 s of speech on the main path (2 marks: 80 to 165 s, 6 to 8 lines, 1 to 2 asks).
- Source for the lesson: `{"label": "Practice question"}`. The bank gives no exam year and none is invented (`question.json` calls it "Competency-based question · teachers' bank").
- Title (header, 25 characters): `Section formula: R at 2:1`.

## 1. Marks table

The bank prints "2" on the last line only. The split 1 + 1 is the pipeline's working rule (guide, section 2: the set-up line and the "Hence" line), as in `analysis.md`.

| # | Mark step (the line that carries it) | Marks | Who | How |
|---|---|---|---|---|
| 1 | The formula with its values: `= {2\vec{q}+1⋅\vec{p}/2+1}` | 1 | **student** | Ask 1, `examine`: he decides which vector takes the 2 by marking Aman's lines; Sir then writes the right line |
| 2 | The final value, in the sentence `Hence, the position vector of the checkpoint R is 3\hat{i}+3\hat{k}.` | 1 | **student** | Ask 2, `mcq`: he adds the two brackets and divides by 3 |

Total 2. Both mark steps, and the final answer, are the student's. Sir writes in full, without an ask: the "Let" line, the sentence "Position vector of R, …" and the substitution line.

## 2. The copy (the board), block by block

The teachers' lines, in their order and their words. One line is added and it is said here: the "Hence, …" sentence (guide, section 2 and reviewer's item 14; `analysis.md`, note 2). It carries no new maths.

```
write (wrap)   Let \vec{p} = \hat{i}+2\hat{j}−\hat{k} and \vec{q} = 4\hat{i}−\hat{j}+5\hat{k}.          s01 · 3.4
copy           "Aman's answer", three lines (the special interaction; not a line of the copy)       s02 · 2.3
heading        (iii) (a)                                                                             s03 · 0
write (wrap)   Position vector of R, dividing PQ internally in the ratio 2:1,                        s03 · 0.4
write >        = {2\vec{q}+1⋅\vec{p}/2+1}                                              [1]           s03 · 1.15
write >        = {(8\hat{i}−2\hat{j}+10\hat{k})+(\hat{i}+2\hat{j}−\hat{k})/3}                        s03 · 2.4
write >        = {9\hat{i}+0\hat{j}+9\hat{k}/3}                                                      s04 · "ok:1.2" (never before Ask 2)
write > green  = 3\hat{i}+3\hat{k}                                                                   s04 · "ok:2.5"
write (wrap) green  Hence, the position vector of the checkpoint R is 3\hat{i}+3\hat{k}.   [1]       s04 · "ok:3.4"
```

Marks on the copy: 1 + 1 = 2. Seven lines and one heading. Pens: blue for the working, green for the answer and the "Hence" sentence.

Notes for the writer:

- **No `given` block.** The teachers open with the "Let …" line (`profile.json`: `given` is optional in Mathematics). `style.opening` stays `given-first`: the "Let" line is this copy's Given.
- **The general formula is not a line of the copy** (the teachers do not write it). It is on the board all the same: it is line 1 of Aman's answer, and the student himself puts the ✓ on it. No `(∵ …)` line is added.
- **`1⋅\vec{p}`** is the teachers' way of showing the 1 of 2:1. Sir reads it "one into p". It is plain multiplication, not a dot product.
- **The line with `0\hat{j}` stays** (−2 + 2 = 0 is shown, then it drops out of the answer). Sir says why the zero term is not written in the answer.
- **Widths** (validator's count, from `analysis.md` section 9): every line fits; the substitution line counts 22 of 44 but is the tallest and widest line. Look at it at 360 × 640; if it is cut, give it `"size": "sm"`. Do not break the numerator over two lines. If the wrapped, marked "Hence" line is refused, the short form is `Hence, position vector of R is 3\hat{i}+3\hat{k}.`
- Every vector carries its arrow or cap, also inside the fractions and in Aman's lines. No unit: none is given and a position vector is not a distance.
- Nothing about parts (i), (ii) or the OR part (iii) (b) goes on the copy.

## 3. Question card

`question.text` and the one part exactly as in `question.json`. A long story: it is read in its own scene (s01). Pieces:

```
… the position vectors of P and Q are [[p|\hat{i}+2\hat{j}−\hat{k}]] and [[q|4\hat{i}−\hat{j}+5\hat{k}]] respectively. …
(iii) (a) Find the [[ask|position vector of the point R]] which divides PQ [[int|internally]] in the ratio [[ratio|2:1]].
```

| Key | Words | Mark | When (s01) |
|---|---|---|---|
| `p` | `\hat{i}+2\hat{j}−\hat{k}` | underline | 1.3, "P aur Q ke position vectors" |
| `q` | `4\hat{i}−\hat{j}+5\hat{k}` | underline | 1.6 |
| `ask` | "position vector of the point R" | highlight | 2.2 |
| `int` | "internally" | underline | 2.55 |
| `ratio` | "2:1" | underline | 2.8 |

Underline for data, highlight for what is asked; no `circle`. No `catch` ask, so the keys are only for marking. Each piece is a whole markup unit (the player typesets each piece on its own).

## 4. Scenes

Two sections, four scenes: tell · ask · tell · ask. Two asks (examine, mcq).

| section | scene | tell / ask | what Sir explains or demonstrates | what is written on the board | ask kind + prompt | options (✓ / mistake each one catches) | why this ask, here |
|---|---|---|---|---|---|---|---|
| (question screen) | intro | tell (2 sentences) | Hook `real-life`: a delivery drone has to stop at a checkpoint on its route, and the control station needs the exact position of that point. "Do marks ka sawaal hai; chalo saath me likhte hain." | Hook card: title "Practice · Class 12 · Vector Algebra · 2 marks"; text "A drone flies straight from P to Q. Where exactly is its checkpoint R?" | | | |
| 1 · The drone's story | s01 Read the story | tell (4 sentences) | Reads the story once, in his own words: the drone flies in a straight line from P to Q, and the control station is the origin, so both positions are measured from it. What is asked: the position vector of R, which divides PQ internally in the ratio 2:1. Last sentence starts the copy: name the two vectors p and q. He does not read the numbers aloud here; they are read when they are substituted (s03). | `question` card at 0 · `mark` p, q (underline) · `mark` ask (highlight) · `mark` int, ratio (underline) · the "Let …" line at 3.4 | none | | A long case is read in its own scene; the first line of the copy is the teachers' "Let" line |
| 2 · Checkpoint R | s02 Aman's answer | **ask 1, the special one** (4 sentences) | Bridge (next step): "Ab dekho ye 2:1 line par kaisa dikhta hai." Demonstration on the figure: the path from P to Q; 2:1 is read from P, so PR is 2 parts and RQ is 1 part, three equal parts in all; so R is nearer Q. He stops there: he does NOT say which vector takes the 2. Then: Aman wrote the section formula for this very question and put in m and n. Last sentence is the question: "Ab tum examiner ho: uski kaunsi line sahi hai, aur kaunsi galat?" | `fig` "pq" at 0 · `show` seg, P, Q (0.3 to 0.7) · `show` cuts 1.2, R 1.3, two 1.45, one 1.7 · `copy` (who: "Aman") at 2.3 with the three lines in the next column · after the answer: `show` w2, w1 at "ok:2.4"; `status` "R is nearer Q: Q's vector takes the 2" (green) at "ok:2.6" | `examine` · device `be-the-examiner` · prompt: "Mark each line of Aman’s answer" | Line 1 `\vec{r} = {m\vec{q}+n\vec{p}/m+n}` **✓ right** (it looks crossed, m with `\vec{q}`, and that is exactly why students doubt it) · Line 2 `m : n = PR : RQ = 2 : 1` **✓ right** (the ratio is read from P) · Line 3 `\vec{r} = {2\vec{p}+1⋅\vec{q}/2+1}` **✗ wrong** (mistake M1: the 2 put on `\vec{p}` because P and 2 both come first; this is the 1:2 point, nearer P) | The one real decision of the question and the place where the marks go (analysis, sections 5 and 7). Lines 1 and 3 cannot both be right, so the student must decide where the 2 belongs; the figure (R nearer Q) is what he decides from |
| 2 | s03 Formula, then values | tell (3 sentences) | Bridge (bank and point ahead): "To ab apni copy me sahi line likhte hain." First the teachers' sentence, then the formula with its values: 2 q plus 1 into p, by 2 plus 1; "internally" means R is between P and Q, so plus above and plus below. Then the values: 2 q is 8 i cap minus 2 j cap plus 10 k cap, p as it is, 3 below. One operation per line; nothing skipped. | `heading` "(iii) (a)" at 0 · sentence line at 0.4 · formula line [1] at 1.15 · `pulse` w2, w1 at 1.4 · substitution line at 2.4 | none | | Routine once the formula is decided: Sir writes it in full |
| 2 | s04 Add, then divide | **ask 2** (2 sentences) | Bridge (next step): two brackets above and a 3 below, now it is simplified: i cap with i cap, j cap with j cap, k cap with k cap. He does not say "divide" and does not add anything himself. Last sentence is the question: "To R ka position vector kya aata hai?" | nothing before the ask · during the praise: `= {9\hat{i}+0\hat{j}+9\hat{k}/3}` at "ok:1.2" · `= 3\hat{i}+3\hat{k}` (green) at "ok:2.5" · the "Hence" line [1] (green) at "ok:3.4" · `show` ans at "ok:3.7" | `mcq` (three short options, side by side) · device `compute` · prompt: "What is the position vector of R?" | `9\hat{i}+9\hat{k}` (M4: the brackets added, the 3 below forgotten) · **`3\hat{i}+3\hat{k}` ✓** · `3\hat{i}−{4/3}\hat{j}+3\hat{k}` (M6: −2`\hat{j}`+2`\hat{j}` taken as −4`\hat{j}`) | The final answer is always the student's. He does both operations in his head; the two lines are then written one by one, so the copy still shows one operation per line |
| (end) | end | tell (5 short sentences) | Ending `what-if-challenge`. "To checkpoint R mil gaya, aur dono marks copy par hain." Then the two points in order, then the challenge: if the ratio were 1:2, where would R be? One clue only: "Aman ki line 3 yaad karo." The answer is not said and not written. | end title `Checkpoint R: 3\hat{i}+3\hat{k}` · remember 1 at 1.5, remember 2 at 2.5 · `end.card` "Try it: ratio 1:2. Where is R now?" with `card_at` 3.4 | none | | |

**Ask 1 in full (`examine`, s02).** `xp` 15.
- Aman's three lines, exactly: `\vec{r} = {m\vec{q}+n\vec{p}/m+n}` · `m : n = PR : RQ = 2 : 1` · `\vec{r} = {2\vec{p}+1⋅\vec{q}/2+1}`. `lines`: ok true, ok true, ok false. His answer stops at this line on purpose: lines worked out from a wrong formula would be "right arithmetic, wrong value" and could not be judged ✓ or ✗ fairly.
- Praise (`ok_say`, 3 entries): a praise word; then "Formula theek tha, par values rakhte waqt Aman ne 2 ko p ke saath laga diya."; then the reason, as the tags appear on the figure: "R, Q ke paas hai, isliye 2, q ko milta hai aur 1, p ko."
- Nudges (one per line, each ends "phir socho." or "phir dekho." and none gives the verdict): line 1 marked ✗: "Line 1 ko figure se milao: R jis end ke paas hai, bada number kis vector ko milna chahiye? Phir socho." · line 2 marked ✗: "Ratio P ki taraf se padha jaata hai: pehle PR, phir RQ. Phir dekho." · line 3 marked ✓: "Line 3 me 2 kis vector par laga hai, aur line 1 me m kis par tha? Phir dekho."
- Hint (when the student waits): "Figure dekho: R kis end ke paas hai?"

**Ask 2 in full (`mcq`, s04).** `xp` 10. Right option in position 2 of 3.
- Praise (4 entries): a praise word; "8 aur 1, 9; minus 2 aur plus 2, zero; 10 minus 1, 9." (the `0\hat{j}` line is written on these words); "3 se divide karo: 3 i cap plus 3 k cap; zero j cap answer me nahi likhte." (the answer line); "Aur last line Hence se: checkpoint R ka position vector." (the "Hence" line and its mark).
- Nudges: `9\hat{i}+9\hat{k}`: "Ye sirf upar ka sum hai; neeche bhi kuch likha hai. Phir socho." · `3\hat{i}−{4/3}\hat{j}+3\hat{k}`: "j cap ke dono terms ke signs dekho, phir add karo. Phir socho."
- Hint: "Ek-ek karke add karo: pehle i cap ke terms, phir j cap ke, phir k cap ke."
- Not `tiles`, though the guide names tiles for a final value: a tile splits its text at "/" to stack it (`runtime.js`, `tilesBody`), which breaks an option that has `{4/3}` inside a vector, and three vectors do not fit three tiles at 360 px. Check the three short options side by side at 360 × 640.

**Remember** (in the order Sir says them):
1. `Internal m : n gives {m\vec{q}+n\vec{p}/m+n}`
2. `R nearer Q: \vec{q} takes the bigger number`

**The challenge (ending).** Ratio 1:2 gives `{1⋅\vec{q}+2\vec{p}/1+2}` = `2\hat{i}+\hat{j}+\hat{k}` (computed in `analysis.md`: mistake M1 is exactly this point). So Aman's wrong line is the right line of the challenge; Sir's clue points there. This value never appears on the board or in an option.

**Words** (cards): position vector · with respect to (the origin) · divides internally · ratio 2:1 · respectively. No card says which vector takes the 2, and none contains `3\hat{i}+3\hat{k}`.

**Praise openers**, two different ones, not "Bilkul!", "Bahut badhiya!" or "Ekdum sahi!" (the ledger's most used), and not the ones the other two Mathematics plans name ("Sahi pakda!", "Shabaash!", "Hisaab pakka!"): for example "Wah, sharp examiner!" and "Perfect!".

## 5. The figure "pq" (one figure, section 2 only)

Computed SVG, written by `fig_pq.py` in the lesson folder; viewBox `0 0 400 160`. It carries no marks. A flat picture of the line PQ: the real PQ is a line in space, so no coordinates are read off it.

- Positions (exact, from `analysis.md`): the line on y = 84; P at x = 40, first cut at x = 146.67, R at x = 253.33, Q at x = 360. PR : RQ = 213.33 : 106.67 = 2 : 1.
- Parts (`data-p`), in the order Sir names them: `seg` (the line, drawn as a pen stroke) → `P` (dot, "P", and the name p with a drawn arrow over it) → `Q` (dot, "Q", and q with its arrow) → `cuts` (two small marks at the thirds) → `R` (dot and "R") → `two` (a bracket under PR, "2 parts") → `one` (a bracket under RQ, "1 part") → `w2` (a green "2" just left of q's name, so it reads 2q) and `w1` (a green "1⋅" just left of p's name, so it reads 1⋅p) → `ans` (green, above R: 3 i-cap + 3 k-cap, caps drawn).
- Hidden until asked: `w2`, `w1` until Ask 1 is answered; `ans` until Ask 2 is answered. `R`, `two`, `one` are shown before Ask 1: they only restate "2:1", and R nearer Q is the hint the student works from.
- The script asserts R = (2q+p)/3 = (3, 0, 3) with exact fractions and x_R − x_P = 2(x_Q − x_R) before it writes the file.
- If the working is crowded under it at 360 × 640, pin it with `"size": "s"`.

## 6. Explain-before-ask

- **Ask 1 (s02).** Before it: the question is read and "internally" and "2:1" are underlined (s01). In s02 Sir draws the path, cuts it into three equal parts, names PR as 2 parts and RQ as 1 part, and says R is nearer Q. Aman's three lines are written while Sir says what Aman did. Sir never says which vector takes the 2, and the tags `w2`, `w1` and the status line stay hidden. The right formula with values is nowhere on the board before the ask.
- **Ask 2 (s04).** Before it: the substitution line is on the board (s03), and Sir says how two vectors are added: like terms together. He does not add any pair and does not say "divide by 3". The lines `= {9\hat{i}+0\hat{j}+9\hat{k}/3}` and `= 3\hat{i}+3\hat{k}` and the label `ans` appear only after the answer.

## 7. Variety

| Choice | Value | Reason |
|---|---|---|
| hook | `real-life` | Assigned. The story is a real scene: a drone's route with a checkpoint on it. Ledger: 1 of 5, and not in this chapter |
| opening | `given-first` | Fixed for exam-first lessons |
| skeleton | `exam-copy` | Fixed |
| exam | `copy-on-board` | Fixed |
| ending | `what-if-challenge` | Assigned. The variant (ratio 1:2) is the same trap seen from the other side, and Aman's wrong line answers it. Ledger: 2 of 5, so this choice is at its budget (1 in 2); it stays because it was assigned to keep the three Mathematics lessons different |
| ask 1 | `examine` · `be-the-examiner` | Kind and device both 0 of 5 in the ledger |
| ask 2 | `mcq` · `compute` | A staple |

- **Why `examine` and not `estimate`** (the first choice given to this lesson). An estimate is a number guessed on a number line, and neither of this question's two mark lines is a number: one is a choice of weights and the other is a vector. With two asks at the most, an estimate would either push out the formula decision or become a third ask. The only number that could be guessed is one component of R (the `\hat{i}` part, between 1 and 4), and the player shows "Answer 3" on the card as soon as the guess is locked: a third of the final vector on the screen before the working. Its scale also prints fixed quarter marks (1, 1.75, 2.5, 3.25, 4), which are not thirds and cannot be labelled P and Q. `examine` sits on a line of the copy (the formula line), and the slip is the classic one for this formula.
- **Kinds and positions:** tell · examine · tell · mcq. One special interaction. No slider: nothing in the idea moves continuously. No `pick`, `sort`, `order` or bet: they were given to the other two lessons.
- **Against the other Mathematics lessons** (different chapters): `c12-math-determinants-01` has hook speed, ending real-life-link, special `pick`, asks mcq · tiles · pick · mcq over nine scenes. `c12-math-integrals-01` has hook examiner, ending recap-trap, special bet, asks tiles · mcq-with-bet over five scenes. This lesson shares no hook, ending or special interaction with either, opens on a story instead of an assertion or three bills, and is the only one with a student's copy to mark.
- **Against the Physics lessons that share a choice:** `c12-tir-bulb-tank-01` also has a real-life hook (a pool light); `c12-lens-real-double-01` and `c10-electricity-parallel-01` also end on a what-if. The words and the scene are this question's own.
- The check is `python3 pipeline/steps/step05_validate/compare.py` after the first draft of `lesson.json`.

## 8. Length

Main path (every answer right), in words of speech:

| Part | Sentences | Words |
|---|---|---|
| intro | 2 | 30 |
| s01 Read the story | 4 | 50 |
| s02 set-up + praise | 4 + 3 | 45 + 30 |
| s03 Formula, then values | 3 | 60 |
| s04 set-up + praise | 2 + 4 | 28 + 45 |
| end | 5 | 55 |
| **Total** | | **about 343 words, about 150 s** |

At 2.3 words a second that is 2.5 minutes, inside 80 to 165 s for 2 marks (the validator fails above 185 s). The nudges and hints are not on the main path. If the draft runs long, cut words in s03 first (the numbers are on the board as he says them), never a line of the copy.

## Writer's notes

- Aman's copy is written at s02 3.45 ("ye rahi uski copy"), not 2.3. In an `examine` copy each line's `.hw` fills the row (`.cpl .hw{flex:1}`), so the pen ends at the row's right edge and its tilted tip makes `scrollWidth` about 22 px wider than the row until the ask opens. `test.js` counts that as "too wide" when the copy is on the board for more than about a second before the ask. Nothing is cut off on screen. Writing the copy at the end of the last sentence avoids the false alarm. The real fix is in the shared player (the pen should stop at the end of the text), so it is not done here.
- Round 1 (review fixes): the "Hence" line left the s04 praise for its own short scene s05 "The last line" (no ask, same section, so the figure stays pinned), written on one row without `wrap` as "Hence, R's position vector is 3\hat{i}+3\hat{k}." (36 characters, under the 40 for a marked line; the reviewer's "Hence, the position vector of R is …" is 41). The figure's `ans` label is shown there too. s05 has two sentences, so the finished copy stays on screen, with no card open, before the end card rises. The "Let" line in s01 no longer wraps. The question card carries the shorter label "Case-based · teachers' bank" (the top-level `source` stays as question.json gives it); "Case-based question · teachers' bank" still clipped "2 MARKS" at 360. The figure's answer label draws the i dotless (U+0131) under its cap.

## Needs

Player items from the round-1 screen review (shared player, not changed here; for KNOWN-ISSUES):
- A wrapped `write` should give each row the height its accents (`\hat`, `\vec`) need: row-2 caps land in row 1.
- The question-card head should wrap the marks under the source tag instead of running past the card edge (every bank lesson uses the long label).
- Inline maths and mark spans in the question card need `white-space: nowrap`, so `4\hat{i}−\hat{j}+5\hat{k}` does not break after the 4 at 390.
- Sub-part headings show as "(III) (A)" because of the shared `.slab` uppercase rule; they should keep their own case "(iii) (a)".


## Reshaped for rules version 2 (21 December 2026)

After the teachers' review (`pipeline/rules/teacher-review.md`). The Maths teacher named this lesson's fault: Sir added the three columns aloud (8 + 1, −2 + 2, 10 − 1) and only the result was written; "internal division, so plus" was spoken and not written. The lesson declares `"rules": 2`. This section replaces what sections 4 to 8 above say about the scenes, the asks and the figure.

| | Before | Now | Limit for 2 marks |
|---|---|---|---|
| Voice on the main path | 160 s | 68 s recorded (67 s by its words) | 120 s |
| Asks | 3 (mcq, examine, mcq) | 2 (mcq as a prediction on paper, examine) | 2 |
| First ask | after 34 s | after 16 s | 20 s |
| Longest talk | 46 s | 43 s | 45 s |

What was cut, and why:
- **The opening warm-up ask** and **the last ask "divide by 3"**: the second only finished arithmetic that Sir had set up, which anyone can do without the chapter (the outsider test, R7).
- **Long praise** (up to 16 s) cut to one word and the reason; the working is written in the next scene (R8, R9).
- **The ending** cut from 23 s to two sentences: the trap, and the what-if (ratio 1:2).

The asks, in the order the independent ask review asked for (`review/ask-review-1.md`):
1. **s02, mcq (predict-then-see), 16 s in.** The board holds only the figure (P, Q, O, R, "2 parts", "1 part"; no numbers on the vectors) and "Let p = …, q = …". No formula is written yet. Prompt: "Find R on paper, then tap its position vector (one of 4)". Options: 3î + 3k̂ (right); 2î + ĵ + k̂ (the 2 put on p: a point one third of the way, near P); (5/2)î + (1/2)ĵ + 2k̂ (the mid-point); 7î − 4ĵ + 11k̂ (external division). Each wrong option is computed in `make_lesson.py` and its place on the line PQ is asserted. The praise does not say the formula.
2. **s03, examine (be-the-examiner).** Aman's three lines: "m : n = PR : RQ = 2 : 1" (right), "internal division, so +" (right), "r = (2p + 1·q)/(2 + 1)" (wrong: the 2 is on p). The student marks each line and taps "Done marking". The hook and intro are neutral and do not say which line is wrong.
Then Sir writes every step (s04 formula, s05 working, s06 the "Hence" line).

What was added to the board (R9): the section formula with m = 2, n = 1; "(internal division, so + above and below)"; "(R is nearer Q, so 2 goes with q)"; 2q = 2(4i − j + 5k) = 8i − 2j + 10k; 1·p; "(below : 2+1 = 3)"; i : 8+1 = 9, j : −2+2 = 0, k : 10−1 = 9; (9î + 0ĵ + 9k̂)/3; "(9/3 = 3, 0/3 = 0 : 0j is not written)"; and the closing "Hence, …" line with its mark. The copy holds every line of the teachers' model answer in their order (`make_lesson.py` asserts it); `end.answer` shows the model answer on the end board.

After the final check (`review/final-check.md`): the idle hint of the examine ask no longer names line 3 ("Teeno lines figure se milao: ratio, sign, aur number kis vector par hai?"); the side workings of s05 are bracketed notes ("(2q = 2(4i − j + 5k) = 8i − 2j + 10k)", "(1·p = i + 2j − k)", "(i : 8+1 = 9, j : −2+2 = 0, k : 10−1 = 9)"), so the "=" chain reads straight down; and the Let line, the "Position vector of R…" line and the four "=" lines are flagged `"answer": true`, so the end Model answer is the teachers' full answer.

The figure `route` (redrawn for the figure rule): only what the question needs: P, Q, the segment, the two cut marks, R, "2 parts" and "1 part" brackets, O with the arrows p and q, and after the answer the dashed arrow r with "r = 3î + 3k̂" in a place kept free for it. The drone, the station and the scenery of the old drawing are gone. `fig_route.py` checks that labels are at least 8 units apart (6 px on a 360 px screen), that no line crosses a label, and that the answer's place is empty before it appears. The drawing keeps an empty band of 14 units at its top, so the player's "Earlier boards" chip never sits on the "2 parts" label.

Style: hook `common-mistake`, opening `read-and-mark`, ending `what-if-challenge`; asks `mcq` (predict-then-see) and `examine` (be-the-examiner). `validate.py` 0 errors, `compare.py` passes, the three screen tests pass.


## The whole 4-mark case (22 December 2026, teachers' second review)

The Maths teacher: "Question incomplete hai, CBSE me case based 4 marks me hi aata hai. Iske (i) or (ii) part question me given hi nahi hai." and, on the copy check, "Bas first or last step likhne ke full marks kar rakhe hai, jabki overall calculation par marks distributed hone chahie." So the lesson is now the bank's whole Case Based Q3 (`question.json`, `data/picks/maths.json`): (i) the vector PQ, 1 · (ii) the mid-point M, 1 · (iii) (a) R internal 2:1, 2 · OR (iii) (b) S external 2:1, 2. This section replaces the shape above; the (iii) (a) teaching (s02 to s06) is kept as it passed the final check.

| Section (part) | Scenes | Ask | Marked lines (½ each) |
|---|---|---|---|
| The drone's route (always) | s01 read the case, the "Let" line | | |
| (i) | s01a ask, s01b the copy | **tiles · compute**: find PQ on paper. Wrong tiles: p − q, p + q (three tiles: a fourth, the sign of −1 lost in k, broke inside its tile at 360 px) | PQ = q − p · = 3î−3ĵ+6k̂ |
| (ii) | s01c the copy | none: the average of two vectors is not a chapter step (outsider test); Sir names the trap (q − p)/2 | Position vector of M = (p+q)/2 · = 5/2 î+1/2 ĵ+2k̂ |
| (iii) (a) | s02 ask, s03 ask, s04 to s06 the copy | **mcq · predict-then-see** (find R; the mid-point option became "two-thirds of PQ", since M is now part (ii)'s answer) · **examine · be-the-examiner** (Aman's 2 on p) | (2q+1·p)/(2+1) · ((8î−2ĵ+10k̂)+(î+2ĵ−k̂))/3 · (9î+0ĵ+9k̂)/3 · = 3î+3k̂ |
| (iii) (b), `"alt": "iiia"` | s07 ask, s08 the copy | **cell · where-in-grid**: S's formula as a grid, numerator by row (2q+1·p, 2q−1·p, 2p−1·q), denominator by column (÷(2+1), ÷(2−1)) | (2q−1·p)/(2−1) · (8î−2ĵ+10k̂)−(î+2ĵ−k̂) · (8−1)î+(−2−2)ĵ+(10+1)k̂ (added) · = 7î−4ĵ+11k̂ |

- Main run ((i), (ii), (iii) (a)): 3 asks (tiles, mcq, examine; one choose-one), first ask at 17 s, 108 s of recorded voice (limit 210 s). (iii) (b) adds about 44 s and one ask.
- Every part's board starts with its heading and a side note of the data, "(given : p = …, q = …)", so a part played alone has its numbers in view.
- Figures (fig_route.py): `route` gains `pq` (the head of the route and the name PQ, part (i)) and `M` (part (ii)); each part pins it with its own parts, and the overlap checks look only at parts shown together. A second figure `ext` for (iii) (b): PQ produced beyond Q to S, QS = 1 part above, PS = 2 parts below.
- No line carries more than ½ (T3); the "Hence" lines of (iii) (a) and (iii) (b) carry no mark (`answer: true`). The end card shows the model answer of the parts the student did, with the OR part the student chose.
- End: title "Drone route: PQ, M, then R or S", three remember points (PQ = q − p; R nearer Q takes the bigger number; internal and external formulas); the spoken end and the ratio 1:2 challenge are unchanged.
