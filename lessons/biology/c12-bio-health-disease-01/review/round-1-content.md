# Content review, round 1: c12-bio-health-disease-01

Antibody: name P, Q and R · Biology Class 12 · Ch 7 Human Health and Disease · 2 marks · standard-diagram

Read: review-checklist, lesson-rules, exam-first, subjects/biology/guide.md (§1, §7), question.json, lesson.json, script.md, analysis.md, plan.md, validate.json, compare.json, the three test runs (contact sheets 390×844 and 360×640-wrong), fig_antibody.py, fig_ncert74.svg and the bank's page p022.png. First round: there is no earlier `review.md` or `review/` to carry over.

## 1. Re-solving the question

- (a) P's pointer ends on the stem of a long chain → **heavy chain**; Q's ends on the short grey chain outside the right arm → **light chain**. NCERT: "four peptide chains, two small called light chains and two longer called heavy chains".
- (b) R's pointer ends in the open gap at the tip of the left arm, on neither chain → **antigen-binding site** (NCERT Fig 7.4 label). 2 heavy + 2 light → **H_2L_2**. Produced by **B-lymphocytes** (NCERT: "The T-cells themselves do not secrete antibodies but help B cells to produce them").
- The copy equals the teachers' `model_answer` line for line (checked in Python: the four `write` texts == `model_answer[*].line`).
- Marks on the copy: 1 + ½ + ½ = 2 = question marks (Python). The ½ + ½ inside (b) is a sample split, as guide §2 allows.
- Chain count: 2 + 2 = 4, H_2L_2 (Python).
- Figure `antibody` checked against a crop of p022.png: same Y, grey short chains outside the arms, ticks, two cross-bars, P on the right stem, Q on the right grey chain, R ending in the gap beyond the left tip. Matches.
- Every wrong option is a fact NCERT states: T-cells help but do not secrete (NCERT); macrophages phagocytose and destroy microbes (NCERT); mast cells release histamine and serotonin in allergy (NCERT). No outside term (variable region, plasma cell, immunoglobulin, IgG...) in voice or on screen.
- Main path (intro + scenes + right-answer lines + end, `hi` words): 48 + 40 + 34 + 56 + 50 + 33 + 33 + intro 31 + end 47 = **372 words ≈ 162 s** at 2.3 words/s. The 2-mark limit is 80 to 165 s; the plan budgeted 334 to 350 words. Inside the limit, but at 98% of it (s03 is 56 words against a budget of 48).

## 2. Checklist

### Blocking: correctness (the subject's version of the physics block)

- ✓ Final answer correct and equal to the teachers' model answer.
- ✗ **Every number in the voice is correct.** s05, right-answer sentence 3: "Part (b) ki teeno cheezein aa gayin: sample split me half aur half, poore do marks." Read as heard, it says half plus half is the full two marks. The ½ + ½ belongs to (b), and the 1 for (a) is missing from the sentence. A lesson about where the marks sit must not get the mark sum wrong in the voice. The board itself is right (✓1, ½, ½). → Fix 1.
- ✓ Each wrong option is a real mistake (pick: long chain = heavy/light swapped; tip = mistake 2 from the analysis. MCQ: T-lymphocytes, the chapter's trap; macrophages; mast cells). Each nudge names the mistake and does not give the answer.
- ✓ Figures are right: `antibody` matches the bank's drawing; `ncert74` has every printed label covered (plates m1 to m4) and rewritten at 25 units (guide needs ≥ 24 at width 640). NCERT's unlabelled right pointer now carries a second "Light chain" label, so no pointer ends in empty space.
- ✓ Both parts covered: (a) and (b) labelled on the copy; all three things of (b) are on the copy.

### Blocking: the student's experience

- ✓ No answer visible before its ask. Before the pick, the board has only the status line "4 peptide chains: 2 long, 2 small", and the labels nL and nH are hidden; the question card uses `antibody_q` without the hidden parts. Before the MCQ, "B-lymphocytes" appears nowhere: not on the figure, the status line ("cells ?") or the word cards.
- ✓ Explain before each ask: s02 counts the chains and gives NCERT's two names; s05 says what the cells do (they send an army of proteins into the blood). Bridges are at s03 ("Ab part (b)…"), s04 ("To R ho gaya…") and s05 ("Ab part (b) ki last cheez…").
- ✓ The student does the mark-winning decisions: line 1 (1 mark) and line 4 (the final answer). That is 2 of the 3 marked lines, 1½ of the 2 marks. Sir writes R and H_2L_2 and shows the reason on the figure.
- ✓ No Devanagari on screen (checked on the contact sheets; the `dev` fields contain no Latin letters or digits).
- n/a Readability at 390/360: the screen reviewer covers this. One note passed to them: at 390×844 (19_after-s05, 20_2-1-s05-ok) the answer line wraps at the hyphen, "B-" / "lymphocytes", which splits the answer term across two lines.
- ✓ Nothing jumps: the labels come in as `show` parts and the board only grows.
- ✓ All three test runs finished with no errors (`test/*/report.json`).
- ✓ No invented year or source: "Competency-based question · teachers' bank".

### Important: quality

- ✓ What Sir says is written as he says it. The line-1 write is at ok:2.75 (on "to P heavy chain"), nL and nH are on "light" and "heavy", nS and line 2 are on "To R hai antigen-binding site", and line 3 is on "H two L two". Small timing nit in s04 (see Nits).
- ✗ **The Hinglish sounds like a teacher, with English words where a Hinglish teacher uses them.** Mostly good, but "sira/sire" (Hindi for tip or end) is used three times while the same lesson says "tip" elsewhere ("isi tip par", "arm ki tip", "Tip of the arm" in `remember`):
  - s03, sentence 1: "wo arm ke sire par…";
  - s02, wrong-answer line for `heavy`: "stem se arm ke sire tak";
  - s02, wrong-answer line for `site`: "Ye arm ka sira hai".

  lesson-rules §1 asks for the everyday English word, and here the board's own word is "tip". → Fix 2.
- ✓ Each ask is the last sentence of a short scene; the prompts are one line; the options are short.
- ✓ Praise is a word plus the reason ("Sahi pehchana!" + NCERT's sentence; "Shabaash, bilkul theek!" + B against T). Every wrong nudge ends "phir socho".
- ✓ Asks: 2 for 2 marks (exam-first: 1 to 2), of different kinds (pick, mcq). The correct MCQ option is third.
- ✓ Bridging after both answers (s03: caution; s05 → end).
- ✗ **The trap is told in context, in red, once.** The red status line "Pointer R touches no chain" is right and appears once. But the spoken trap is said nearly word for word twice: the intro ("P aur Q chains hain, to bachche R ko bhi chain likh dete hain, aur wahin mark kat-ta hai") and s03, sentence 0 ("…yahin par marks kat-te hain: bachche R ko bhi chain likh dete hain"), and the hook card says it a third time. The repeat is also why s03 runs 8 words over its budget and the main path sits at 98% of the 165 s cap; Fix 1 adds about 5 words. → Fix 3 (shortens s03 and keeps the main path inside the limit after Fix 1).
- ✓ The copy shows the marking lines in order, with the sample split labelled as a sample in the voice.
- ✓ Length fits the marks: about 162 s, inside 80 to 165 s, but tight (see Fix 3).

### Important: variety

- ✓ `compare.json`: 0 errors and 0 warnings against `c12-bio-inheritance-01` and `c12-bio-molecular-basis-01`.
- ✓ `style` and devices are honest. The hook `common-mistake` is the intro's R-as-a-chain warning; the ending `exam-tip` is the end line "letter, dash, naam… teeno cheezein alag likho"; `pick` is `where-on-figure` (the answer is a place on the drawing); `mcq` is `next-step` (the last line of the copy).
- ✓ The `pick` is there because the answer to (a) is literally a place on the figure. plan.md justifies that it brings `pick` to its budget limit (3 of 6) and steers the next Biology lessons away from it.
- ✓ The hook, opening, closing and real-life connection differ: Chapter 7 has no other lesson, and the subject's two other lessons use different hooks and asks.
- ✓ The explanation device is chosen for this question: the pointer-end reading for R, and counting on NCERT Fig 7.4 for H_2L_2.

### Biology reviewer's list (guide §7)

1 n/a (no scientific name) · 2 ✓ NCERT terms, British spelling · 3 n/a · 4 n/a · 5 n/a · 6 ✓ B- and T-lymphocytes kept apart; the MCQ makes the student face that pair · 7 n/a · 8 n/a · 9 ✓ no "etc.", no extra points · 10 ✓ no label visible before its ask; NCERT's printed labels covered · 11 ✓ redrawn figure matches p022 · 12 ✓ (a), (b) labelled; marks add up to 2 · 13 n/a · 14 ✓ every point is in NCERT Ch 7 or the teachers' answer.

## 3. Fixes (exact)

1. **s05, ask option `b` (✓), `say[2]`: the mark sum in the voice.** Replace with:
   - hi: `Part (b) ki teeno cheezein aa gayin: sample split me (b) ke half aur half, aur (a) ka ek, yaani poore do marks.`
   - dev: `पार्ट बी की तीनों चीज़ें आ गईं, सैंपल स्प्लिट में, बी के हाफ़ और हाफ़, और ए का एक, यानी पूरे दो मार्क्स।`
   - en: `All three things of part (b) are on the copy: in our sample split, half and half for (b) and one for (a), so the full two marks.`

2. **Replace "sira/sire" with "tip"** (three lines):
   - s03 `say[1]`, hi: `Dekho, R ka pointer kisi chain ko nahi chhoota, wo arm ki tip par dono chains ke beech gap me rukta hai.` dev: `देखो, आर का पॉइंटर किसी चेन को नहीं छूता, वो आर्म की टिप पर, दोनों चेन्स के बीच गैप में रुकता है।` (en unchanged). Keep pulse pR at 1.15 and status at 1.45.
   - s02 option `heavy`, `say[0]`, hi: `Ye chain stem se arm ki tip tak jaati hai, Y ki sabse long chain yahi hai.` dev: `ये चेन स्टेम से आर्म की टिप तक जाती है, वाई की सबसे लॉन्ग चेन यही है।`
   - s02 option `site`, `say[0]`, hi: `Ye arm ki tip hai, yahan dono chains khatam hoti hain, ye khud chain nahi hai.` dev: `ये आर्म की टिप है, यहाँ दोनों चेन्स खत्म होती हैं, ये खुद चेन नहीं है।` en: `This is the tip of an arm, where both chains end; it is not a chain itself.`

3. **s03 `say[0]`: do not repeat the intro's trap sentence; shorten s03.** Replace with:
   - hi: `Ab part (b), aur yahin par mark kat-ta hai.`
   - dev: `अब पार्ट बी, और यहीं पर मार्क कटता है।`
   - en: `Now part (b), and this is exactly where the mark is lost.`

   This saves 8 words, which pays for Fix 1, and keeps the main path at about 369 words (about 160 s). The trap stays explicit: the intro names it, the red status line "Pointer R touches no chain" shows it, and sentence 2 ("Isiliye ise region kaha") explains it. No board timing changes (nothing is timed in sentence 0).

After the fixes, rerun `validate.py`, `compare.py`, `build.py` and the three `test.js` runs.

## Nits (optional, not required for PASS)

- s04 board timing: `l1` at 2.55 lands on "ye" and `l2` at 2.64 on "ek", each one word before the spoken count; `h1` and `h2` are on time. Use `l1` 2.62 ("ek") and `l2` 2.70 ("do").
- s01 `say[2]`: "part (b) me ek mark me teen cheezein hain" has two "me" in a row. "Par part (b) ke ek hi mark me teen cheezein hain: …" reads more naturally.
- The end title "Antibody: three names, one symbol" leaves out the cells, the fifth thing on the copy. Not wrong, just incomplete.

Content verdict: FIX

1. s05, right-answer sentence 3: the voice says "half aur half, poore do marks". Name (a)'s 1 mark so the sum is 2 (exact text in Fix 1).
2. Replace Hindi "sira/sire" with "tip" in s03 sentence 1 and in two s02 wrong-answer lines (Fix 2).
3. s03 sentence 0: drop the near-verbatim repeat of the intro's trap. This shortens the main path back from the 165 s edge (Fix 3).
