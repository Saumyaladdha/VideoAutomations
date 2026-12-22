# Plan: c12-bio-molecular-basis-01

Biology · Class 12 · Chapter 5 Molecular Basis of Inheritance · teachers' bank Q2 (page 14) · Assertion–Reason · **1 mark**

- `pattern`: `misconception-check` · `format`: `assertion-reason` · `topic`: "DNA replication: the replicating fork"
- `style`: `{"hook": "trap", "opening": "given-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "next-topic-link"}`
- Title (25 characters): "Replicating fork: A and R"
- Answer of record (teachers' bank, re-verified in `analysis.md`): **(C) Assertion (A) is true, but Reason (R) is false.**
- Length: 1 mark → main path 40 to 100 s, 1 to 2 asks (`subjects/biology/profile.json` → `length`). This plan: **about 95 s, 2 asks, 6 blocks on the copy.**

## 1. The copy (what the board holds at the end)

The guide's order for Assertion–Reason (verdict on A · verdict on R · the corrected fact · the option), with the teachers' sentences word for word. The bank prints the option first; the guide's order is used, as `analysis.md` notes.

| # | Block | Content | Pen | Mark | Written in |
|---|---|---|---|---|---|
| 1 | `row` | label "A" · text "True" | | | s02 |
| 2 | `row` | label "R" · text "False" | | | s04, at `"ans"` |
| 3 | `point` | head "Direction of polymerisation: 5′→3′" · text "DNA polymerases catalyse polymerisation only in the 5′→3′ direction." | | | s04, in the praise line |
| 4 | `point` | head "Continuous and discontinuous synthesis" · text "Because of this, replication is continuous on the template with 3′→5′ polarity and discontinuous on the template with 5′→3′ polarity." | | | s05 |
| 5 | `point` | head "DNA ligase" · text "The discontinuous fragments are later joined by DNA ligase." | | | s05 |
| 6 | `write`, `wrap: true` | "Correct option: (C) Assertion (A) is true, but Reason (R) is false." | green | **1** | s05 |

- Marks on the copy: 1 (block 6) = the question's 1 mark.
- The analysis's block 4 (193 characters) is split into blocks 4 and 5, as the analysis allows: under a pinned figure a 193-character point is too heavy on a phone. No sentence is shortened. Six blocks is the limit for 1 mark.
- The three point texts and the answer line are the teachers' sentences, unchanged (checked in Python, section 9). The heads are ours: NCERT's keywords, not sentences.
- No summary line, no underlined keyword, no "etc.".
- Red pen is not used on the copy. The trap (R's reversed direction) is shown in red on the status line under the figure, at the moment the student answers (s04).

## 2. Marks table

The bank gives one mark, on the answer line. Two decisions stand behind that line; both are the student's.

| Mark step | Marks | Who | How |
|---|---|---|---|
| Verdict on A (true) | 0 | Sir, told | shown on the fork: one new strand unbroken, the other in pieces |
| The direction of polymerisation: the judgement that decides R | (decides the mark) | **student** | ask 1, `tiles` (s03) |
| The option: "Correct option: (C) …" | **1** | **student** | ask 2, `mcq` (s04); the row "R · False" is written only when the student answers, the full line with its mark is written at the end of the copy |
| The corrected fact, "Because of this …", "DNA ligase" | 0 | Sir, told | the teachers' reason sentences |

The only mark-carrying line and the judgement behind it are the student's (2 of 2 decisions).

## 3. The figure: `fork` (one figure, used in sections 2 and 3)

**Source:** NCERT Class 12 Biology, Figure 5.8 "Replicating Fork" (`python3 pipeline/tools/ncert.py svg BIO12L 5 5.8 --max 640` → `viewBox="0 0 589 640"`, the picture as part `art`). I fetched and opened it: the parental duplex is at the top, the fork opens downward; the left arm is the template for continuous synthesis, the right arm for discontinuous synthesis. The question prints no figure.

**Crop:** `viewBox` near `0 262 589 353` (height 0.599 of the width; the junction at y ≈ 300 sits about 38 units below the top edge, the lower ends of the strands at y ≈ 570 to 602 stay inside). The artist confirms by rendering at 330 px width.

**Positions in NCERT's picture** (viewBox units, measured in `analysis.md` section 8): left template from (252, 300) down to (57, 570); right template from (315, 300) down to (511, 570); left new strand from (98, 602) up to (252, 388); right new strand in three pieces (286, 348)→(335, 419), (347, 430)→(401, 509), (416, 525)→(468, 600).

**Parts** (labels at least 22 units, 24 to 26 for the strand ends; true prime marks ′, never an apostrophe):

| Part | What it is | On from the start? |
|---|---|---|
| `art` | NCERT's picture | yes (`data-on`) |
| `mask` | white covers, never removed: (1) the inside of the fork, so that NCERT's red strands, their arrowheads, their printed 5′ and 3′ and the label "Newly synthesised strands" are hidden (roughly the triangle (284, 306), (73, 566), (497, 566), carried down to the lower edge, kept clear of the blue template lines); (2) every small printed label left inside the crop: "Continuous synthesis", "Discontinuous synthesis", the "3′" at the lower end of the left template, the "5′" at the lower end of the right template, the "5′" and "3′" below the new strands | yes (`data-on`) |
| `tL` | the ends of the LEFT template, navy: "5′" beside its stub just above the junction, "3′" at its lower end | no |
| `tR` | the ends of the RIGHT template, navy: "3′" beside its stub just above the junction, "5′" at its lower end | no |
| `nsL` | the left new strand, redrawn on NCERT's line as ONE unbroken red line, drawn as a pen stroke from its lower end up to the fork (`ray dr`); no arrowhead, no end labels | no |
| `nsR` | the right new strand, redrawn on NCERT's lines as THREE red pieces with clear gaps; no arrowheads, no end labels | no |
| `tagC` | "Continuous synthesis" (two lines), left of the left arm, where NCERT prints it | no |
| `tagD` | "Discontinuous synthesis" (two lines), right of the right arm | no |
| `ahL` | a red arrowhead at the upper (fork) end of `nsL`: the strand grows towards the fork | no |
| `eL` | the left new strand's own ends, green: "5′" beside its lower end, "3′" beside its tip (left of the tip, between the strand and the template) | no |
| `ahR` | red arrowheads at the LOWER end of each of the three pieces of `nsR` (each piece grows away from the fork) | no |
| `eR` | the right new strand's own ends, green: "5′" above the top of the first piece (just under the junction), "3′" beside the lower end of the last piece | no |
| `lig` | a small green mark at each of the two gaps (near (341, 425) and (408, 517)) and one label "DNA ligase" in the free space inside the fork (about x 200 to 380, y 550 to 590), with a thin pointer to each gap | no |

No `data-pick` area (there is no pick ask).

**What must not be visible, and when:**
- Before the tiles ask (s03): no 5′ or 3′ on any new strand (`eL`, `eR` hidden) and no arrowheads on the right pieces (`ahR` hidden). Visible on purpose: the template ends (`tL`, `tR`), the two new strands, the two tags, and the one arrowhead `ahL`.
- `lig` appears only with the "DNA ligase" point (s05).
- NCERT's printed labels and red strands stay covered throughout.

**One departure from the analysis, with the reason.** The analysis asks for no arrowhead on any new strand before the direction is asked. This plan shows one: `ahL`, the direction in which the left strand grows (towards the fork). It does not give the answer, because the answer is in the strand's own ends, which stay hidden. It is what makes the ask a deduction and not recall: the student has the template's lower end (3′), the fact that the new strand is anti-parallel to its template, and the direction of growth. Read carelessly, the arrow runs from the template's 3′ to the template's 5′: that is "3′→5′", mistake 2 of the analysis and the very thing the Reason says. Read correctly (the new strand starts at its own 5′ end), it is 5′→3′.

**The figure must agree with the copy:** continuous on the left template (3′→5′ read from its open end towards the fork), discontinuous on the right template (5′→3′), every new strand and every piece 5′→3′.

**Limits to state:** two anti-parallel strands cannot be shown by `write` lines, so the direction lives on the figure only. After the masks, NCERT's picture contributes the two template strands; the new strands are our redrawn parts on NCERT's own lines.

## 4. The question card

```
Assertion (A): Replication on [[one|one of the template strands]] of DNA is [[dis|discontinuous]].
Reason (R): DNA-dependent DNA polymerases catalyse polymerisation [[only|only]] in the [[dir|3′→5′ direction]].
Select the correct answer from the options given below:
```

`question.options`: the four options of `question.json`, full text. Marks in s01: `dis` underlined (what A claims); `only` and `dir` highlighted (the two words of R that must be checked). No circle. `one` is a piece only so that Sir can underline it with `dis` if the writer has time; it is not asked.

## 5. Scenes

Sections: 3. Scenes: 5. Pattern: tell · tell · tiles · mcq · tell.

| Section | Scene | Tell / ask | What Sir explains or shows | Written on the board (when) | Ask kind + prompt | Options (✓ / the mistake each catches) | Why this ask, here |
|---|---|---|---|---|---|---|---|
| (question screen) | intro | tell | Reassures: a 1-mark Assertion–Reason. The Reason sounds like the textbook's own line, and that is where marks are lost. (2 sentences) | hook card | | | |
| 1 · Read A and R | s01 Read the two statements | tell | Reads A, then R, once. As he says "discontinuous" he underlines it; as he says "sirf" and the direction he highlights them: these two words are what will be checked. (2 sentences) | `question` (0) · `mark dis` underline (0.7) · `mark only` highlight (1.45) · `mark dir` highlight (1.7) | | | |
| 2 · Check A and R on the fork | s02 A on the replicating fork | tell | Points at the fork: the two template strands are anti-parallel, the lower end of one is 3′, of the other 5′. On one template the new strand is made as one unbroken line, on the other in fragments. So A is true. (2 sentences) | `fig fork` (0) · `show tL` (0.5) · `show tR` (0.8) · `show nsL, tagC` (1.15) · `show nsR, tagD` (1.5) · `row` A · True (1.85) | | | |
| | s03 Which way is it built? | **ask 1** | Bridge ("Ab R"): the new strand, too, is anti-parallel to its template, and this one grows towards the fork. Then the question: in which direction, by its own ends, is it being built? (1 set-up sentence + the question) | `pulse tL` (0.25) · `show ahL` (0.7) · at `"ans"`: `show eL` · `"ok:1.5"`: `status` "New strand grows 5′→3′" (green) | `tiles` · device `units-or-sign` · "In which direction is the new strand built?" | "3′→5′": read the template's ends, not the new strand's (mistakes 1 and 2; it is what R says) · **"5′→3′" ✓** · "Both ways": corrects R wrongly, drops the "only" (mistake 6) | The one judgement that decides the mark. The answer is a value, and its wrong values are the real mistakes. |
| | s04 Mark the option | **ask 2** | Bridge and question in one sentence: but the Reason says 3′→5′; A is true; which option will you mark? | `status` "New strand: 5′→3′ · R says: 3′→5′" (amber, 0.3) · at `"ans"`: `row` R · False and `status` "R has the direction reversed" (red) · `"ok:2.3"`: `point` 3 (the corrected fact) | `mcq` · device `next-step` · "A is true. Which option do you mark?" | "(A) Both true; R explains A": marks R true by habit, the arrow not compared (mistake 1) · "(B) Both true; R does not explain A": accepts R, doubts only the link (mistake 3) · **"(C) A true, R false" ✓** · "(D) A false, R true": the wrong statement called false (mistake 4) | The mark-carrying line is the student's. It is asked before "R · False" is on the board, so it is not read off the lines above: the student must set the direction just found against R's and name the verdict. |
| 3 · The reason and the option | s05 Because of this | tell | Bridge ("Isi wajah se"): the corrected fact is exactly why A is true. Sir says the teachers' sentence: continuous on the template with 3′→5′ polarity, discontinuous on the other. The figure shows the rest without extra words: an arrowhead and the ends 5′, 3′ appear on each piece of the right strand, every piece built away from the fork. Then: DNA ligase joins the fragments later. Then the last line: the option in full. (3 sentences) | `fig fork` (0) · `pulse tL, tagC` (0.15) · `point` 4 (0.3) · `show ahR, eR` (0.65) · `pulse tR, tagD` (0.8) · `show lig` (1.3) · `point` 5 (1.5) · `write` 6, green, wrap, mark "1" (2.35) | | | |
| (end) | end | tell | Two points to keep, then where the rule comes again: in transcription, RNA polymerase works in the same one direction. (2 sentences) | end title "(C): A is true, R is false" · `remember` 1 (0.2) · `remember` 2 (0.7) · `end.card` "Next: the same 5′→3′ rule in transcription" (`card_at` 1.3) | | | |

**Ask 1 in full** (`tiles`, s03). Tile order: `3′→5′` · `5′→3′` · `Both ways` (the right one second).
- Right: one praise word, then the reason: the template's end here is 3′, so the new strand starts at its 5′ end and grows towards its 3′ end. At `"ans"` the green 5′ and 3′ (`eL`) appear on the strand. The praise does not yet say that R is false: that is ask 2.
- "3′→5′": these are the template's ends; the new strand is anti-parallel, so which end does it start from? "… phir socho."
- "Both ways": the "only" in the Reason is right, the enzyme works in one direction only; find which one from the new strand's ends. "… phir socho."
- `hint`: look at the lower end of the left template; what is the same end of an anti-parallel strand?

**Ask 2 in full** (`mcq`, s04). Options in the question's order, shortened for the card (the full text is on the question card and on the answer line); the right one third.
- Right: praise, "the arrow is reversed, so R is false" (the row "R · False" is written at `"ans"`), then the teachers' sentence as the corrected fact (`point` 3).
- (A): compare the direction you just found with the one in the Reason: are they the same? "… phir socho."
- (B): the question here is not the link; first decide whether the Reason itself is correct. "… phir socho."
- (D): the fork showed fragments on one template, so which statement is the false one? "… phir socho."

**Bridges:** s01→s02 next step ("Ye replicating fork hai …": the two statements are taken to the figure) · s02→s03 "Ab R": recall (anti-parallel) · s03→s04 "Par Reason kehta hai …": bank and point ahead · s04→s05 "Isi wajah se …": next step, and it is the teachers' own "Because of this" · s05→end "Yaad rakho …".

**Remember (2 points, in the order Sir says them):**
1. "Polymerisation: only 5′→3′"
2. "In A–R, check every arrow and every “only”"

**Word cards** (English; none may contain the string "5′→3′", because a word card can be opened before ask 1): Template strand · Polarity (each chain has a 5′ end and a 3′ end) · Anti-parallel (the two chains run in opposite directions) · Polymerisation · Replication fork · DNA ligase. Meanings as in `analysis.md` section 10, without the arrows.

## 6. Explain-before-ask

- **Ask 1 (tiles, the direction).** Before it, Sir has shown on the fork: the two templates with their 5′ and 3′ ends (s02), the new strand on the left template as one unbroken line (s02), and in the set-up sentence of s03 the two facts the student needs: a new strand is anti-parallel to its template, and this one grows towards the fork (the arrowhead `ahL` appears on those words, the template's 3′ end pulses). The student does the last step himself: the template's end is 3′, so the new strand starts at 5′, so it is built 5′→3′. Nothing on the board, the card or the word cards shows "5′→3′" before the ask (checked, section 9).
- **Ask 2 (mcq, the option).** Before it: "A · True" is on the copy, the student has just found the direction, and the status line sets it beside the Reason's ("New strand: 5′→3′ · R says: 3′→5′"), because the question card is in section 1 and no longer in view. The verdict "R · False" is not on the board; it is written when the student answers.

## 7. Variety

| Choice | This lesson | Why |
|---|---|---|
| hook | `trap` (assigned) | One swapped direction in a sentence that reads like NCERT's decides the mark. Ledger: trap 1 of 5, inside the 1-in-3 budget with this lesson. Hook card: "The Reason sounds like NCERT’s own line. One small thing in it decides the mark." It does not name the arrow. |
| opening | `given-first` | fixed for exam-first lessons; the format has no Given block (`given: never`), so the copy opens with the verdict rows |
| skeleton | `exam-copy` | fixed |
| exam | `copy-on-board` | fixed |
| ending | `next-topic-link` (assigned) | 0 of 5 in the ledger. It fits: NCERT, same chapter, transcription: "the DNA-dependent RNA polymerase also catalyse the polymerisation in only one direction, that is, 5′→3′". Sir says only that the same rule returns with RNA polymerase; he does not teach template and coding strand. |
| ask 1 | `tiles` · device `units-or-sign` | the special interaction of this lesson (assigned first choice, and it truly fits: the deciding thing is a value, the direction, and the three tiles are the three things students write). The direction of a strand is this chapter's "sign"; `units-or-sign` is 1 of 5 in the ledger. |
| ask 2 | `mcq` + `bet` · device `confidence-bet` (round 1) | the signature interaction: the student who is *sure* of (A) is the one the swapped arrow catches |

- **Ask kinds and positions:** scenes 3 and 4 of 5 (tell · tell · tiles · mcq · tell). Never the same kind twice. The right option is second in ask 1 and third in ask 2. No slider (nothing here changes continuously), no pick, catch, order or bet (given to the subject's other two lessons, planned at the same moment).
- **Two asks, one after the other.** In a 95-second lesson the two decisions sit together: about 15 s of Sir lie between them (the two praise sentences of ask 1, which give the reason on the figure, and the bridge sentence of s04). They are different kinds with different jobs: ask 1 finds a fact on the figure, ask 2 turns it into the line that carries the mark. A third ask (which template gets the pieces) was left out: it would need a pick on the figure, and it carries no mark.
- **Signature interaction: the bet on ask 2 (changed in review round 1).** The first draft had none and gave its reason here; the content reviewer showed that reason was not a rule (lesson-rules §3: every lesson has at least one signature interaction that teaches the question). Ask 2 is now an `mcq` with `"bet": true`, device `confidence-bet`: the trap of this question is marking (A) because R sounds like NCERT, and the student who is sure of it is the one it catches. `compare.py` now warns that bet and `confidence-bet` are in 2 of the 3 Biology lessons (with `c12-bio-inheritance-01`). Justified: the subject has only three lessons so far, in different chapters (that one is a 4-mark pedigree case, its bet in s08 of 8); across the library bet is 8 of 34 and `confidence-bet` 5, inside the 1-in-3 budget; and fit beats variety (`variety.md` rule 3). The next Biology lesson should not use a bet.
- **How it differs from the others:** no other lesson of Chapter 5 exists, and no other Biology lesson has a `plan.md` or `lesson.json` yet (`c12-bio-inheritance-01`, a 4-mark pedigree case, and `c12-bio-health-disease-01`, a 2-mark antibody diagram, are being planned now with pick, catch, order and bet as their first choices and other hooks and endings). Against the library: the only other `trap` hook is `c10-electricity-parallel-01` ("One forgotten step in part (a) …"), a different sentence and a different trap; no lesson ends with `next-topic-link`; no lesson has the pattern tell · tell · tiles · mcq · tell.
- **Praise openers:** "Sahi pakda!" (ask 1) and "Perfect!" (ask 2): each used once in the library, not repeated inside the lesson.
- **The check:** `python3 pipeline/steps/step05_validate/compare.py` after the first draft.

## 8. Length

Target 40 to 100 s of main-path speech (`validate.py` fails the lesson above 112 s, which is 257 words of `hi`). A lean draft of every main-path sentence was counted in Python (section 9): **219 words, about 95 s**; 45 s of speech before the first ask, with something new on the board in every sentence.

| Part | Sentences | Words (budget) |
|---|---|---|
| intro | 2 | 20 |
| s01 | 2 | 26 |
| s02 | 2 | 32 |
| s03 + right answer | 2 + 2 | 25 + 20 |
| s04 + right answer | 1 + 3 | 15 + 20 |
| s05 | 3 | 35 |
| end | 2 | 26 |
| **Total** | **19** | **219** |

Note for the writer: every spoken "five prime to three prime" costs five words. Say a full direction aloud at most once per scene; the board carries the rest. In s05 Sir says "option C" and the board writes the option in full. Do not add a sentence without cutting one.

## 9. Checks run for this plan

Python, on a lean draft of every main-path sentence and on every line planned for the screen (there is no number to compute in this question):

```
intro      2 sentences  20 words   8.7 s
s01        2 sentences  26 words  11.3 s
s02        2 sentences  32 words  13.9 s
s03        2 sentences  25 words  10.9 s
s03 right  2 sentences  20 words   8.7 s
s04        1 sentences  15 words   6.5 s
s04 right  3 sentences  20 words   8.7 s
s05        3 sentences  35 words  15.2 s
end        2 sentences  26 words  11.3 s
main path: 219 words = 95 s (target 40 to 100 s; validate.py fails above 112 s = 257 words)
speech before the first ask: 45 s
   4 / 44   ok   row A
   5 / 44   ok   row R
  34 / 48   ok   point 3 head
  68 / 200  ok   point 3 text
  38 / 48   ok   point 4 head
 133 / 200  ok   point 4 text
  10 / 48   ok   point 5 head
  59 / 200  ok   point 5 text
  67 / 110  ok   answer line (wrap)
  22 / 44   ok   status, ask 1 right
  33 / 44   ok   status, ask 2 set-up
  28 / 44   ok   status, ask 2 answered
   5 / 9    ok   tile 1
   5 / 9    ok   tile 2 (right)
   9 / 9    ok   tile 3
  43 / 70   ok   prompt, ask 1
  36 / 70   ok   prompt, ask 2
  27 / 44   ok   mcq (A)
  35 / 44   ok   mcq (B)
  19 / 44   ok   mcq (C) (right)
  19 / 44   ok   mcq (D)
  25 / 32   ok   title
  26 / 44   ok   remember 1
  42 / 44   ok   remember 2
  42 / 44   ok   end card
  26 / 44   ok   end title
  80 / 110  ok   hook text
teachers' words, exact: True (the three point texts and the answer line)
apostrophe after 3 or 5 on screen: 0 | words not in NCERT Chapter 5 on screen: []
'5′→3′' anywhere a student can see before ask 1 (question card, options, board, figure labels, prompt, hook, title): False
'False' or '(C)' on the board before ask 2 is answered: False
figure crop 589 × 353: height / width = 0.599 (under 0.6) | smallest label: 22.1 units
```

NCERT (`python3 pipeline/tools/ncert.py text BIO12L 5 --grep "RNA polymerase also"`), for the ending: "… the DNA-dependent RNA polymerase also catalyse the polymerisation in only one direction, that is, 5′→3′, the strand that has the polarity 3′→5′ acts as a template …". The facts of the copy were checked against NCERT in `analysis.md` section 9. I fetched Figure 5.8 (`ncert.py fetch BIO12L 5 5.8`) and opened it: the ends and labels are as section 3 says.

## 10. Notes for the writer and the figure artist

- Sir teaches from the diagram: he points at a strand, names it, says what happens on it. NCERT's words stay English in his Hinglish: template strand, replicating fork, polymerisation, continuous, discontinuous, DNA ligase. He says "five prime to three prime".
- Never on screen and never spoken: Okazaki, leading strand, lagging strand, primer, helicase (not in NCERT Chapter 5).
- Cut, as the analysis lists: Meselson and Stahl, semiconservative replication, origin of replication, rate of polymerisation. Transcription appears only as the one closing sentence.
- True prime marks (′) and the arrow (→) everywhere on screen; `polymerisation` with an s.
- The praise line of ask 1 must not say that R is false, and no board item before the `"ans"` of ask 2 may show "False".
- The status line is the only place for red: "R has the direction reversed", at the `"ans"` of ask 2.
- Source: the teachers' bank gives no exam year: use the label the validator asks for ("Practice question"); never invent a year.
- Section 3 places the figure `fork` again; the player keeps the parts already shown (figure state is kept by figure name).
- Figure artist: render the figure hidden (`--hide`) and fully shown, at 330 px width, and check that no label of NCERT's shows through the masks and that `eL` "3′" and `eR` "5′" near the junction do not touch each other or the strands.

## Changes after review round 1

- Section 4 "Write the answer" (s06, no figure) now holds rows A · True and R · False and the "Correct option: (C) …" line with its mark, so the answer is read in full before the end card at every size. Row A left s02 (a green status "A: True" stays) and row R left s04. The copy now reads: point 1, point 2, point 3, row A, row R, option line.
- s03 writes the anti-parallel fact as a blue status; s04's status is "R says: only 3′→5′" and its prompt "Which option do you mark?".
- The two tags of the figure are 1.4 times larger (fig_fork.py, FS_TAG 34).
- Main path: 229 words, about 100 s.

## Reshaped for rules version 2 (21 December 2026)

After the teachers' review (`pipeline/rules/teacher-review.md`; Biology: "a bit lengthy, lacks engagement, can be concise"; "glitch in voice while tapping some options") and the outsider test added the same day (R7: a person who has not studied the chapter must not be able to answer an ask from the screen). The sections above describe the first version; this section says what the lesson is now. `lesson.json` is written by `make_lesson.py`.

| | Before | Now | Budget (1 mark) |
|---|---|---|---|
| Voice, main path | 115 s recorded (93 s by its words) | 60 s by its words | 75 s |
| Asks | 3: catch, tiles, mcq with a bet | 2: pick, mcq (the paper's own options) | 1 or 2 |
| First ask | 26 s | 16 s | 20 s |
| Longest talk | 45 s | 32 s | 45 s |

**The lesson now:** one sentence on the question card (R's direction is marked, not judged) → the fork with only the two templates and their ends → ask 1: tap the template on which the new strand is built continuously → the two new strands appear → ask 2: the paper's four options, lettered (A) to (D) as printed → only now the directions of synthesis, "R says" against "Built", and the red cross → the exam answer in three points, the marked option line last → end: the one trap.

**The two asks and the chapter knowledge each needs (the outsider test)**

| Ask | What the student does | What it needs from the chapter | What is not on the screen before it |
|---|---|---|---|
| 1 `pick` | taps the left or the right template strand | DNA polymerase polymerises only 5′→3′ and the strands are anti-parallel, so synthesis is continuous only on the template with polarity 3′→5′ | no new strand, no direction of synthesis, no rule in Sir's words |
| 2 `mcq`, the paper's options | marks (A) to (D) | the direction of polymerisation (R says 3′→5′) and how an Assertion–Reason pair is judged | Sir does not say "A is true" or "R is false"; "Built: 5′→3′" and "R says: 3′→5′" appear only after the answer |

The first rules-2 version failed this test: Sir said "the template's lower end is 3′" and "anti-parallel" and then asked for the 5′ end (read off the screen), and before the option card he said "A true" while the figure showed "Built 5′→3′" against "R says 3′→5′". Both asks were replaced. The hook no longer says that the Reason is the weak one. After the ask review (`review/ask-review-1.md`, verdict PASS, both polish points applied) Sir no longer reads A off the figure before the option card ("look at the two new strands", then "judge both yourself"), and the card's prompt says what to do and how many choices there are: "Judge A and R: tap one of the 4".

**What was cut, and why**
- The opening story with the two students' cards (Riya and Aman): it took the first 20 s before the student did anything, and the teachers asked for a Class 12 register (R6, R8).
- The `catch` ask on the question card: a warm-up that earned no mark (R7).
- The `tiles` ask on the direction and the bet on the option card: the card is now the paper's own MCQ, the four options with the paper's letters (`"paper": true`, R3); Sir names the answer by its words and its letter.
- Praise and nudges: each cut to one short line (15 and 18 words at most); every nudge ends "phir socho" (R8).
- The end: 2 sentences, about 8 s, the one trap (R8). The end board draws the model answer (`"end": {"answer": true}`, R10).

**What stayed:** the question and the teachers' model answer word for word; NCERT's replicating fork with our large labels; the three points and the answer line with its 1 mark.

**Figure:** the red mark on R's claim was a stroke through the label "3′→5′". It is now a red cross in its own free space under the label, so nothing in the figure covers anything else (`fig_fork.py`). The two tap spots sit on the two template strands, at the same height, far apart.

**Variety:** hook `trap`, opening `read-and-mark`, ending `exam-tip`; devices `where-on-figure` (pick) and `next-step` (the paper's MCQ).
