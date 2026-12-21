# Round 1: examiner, c12-pol-bipolarity-03

Question (teachers' bank, Chapter 1, Q6, 6 marks): Examine any three reasons for the friendly and cooperative relations between India and Russia after the disintegration of the Soviet Union.

Read: question.json, lesson.json, script.md, analysis.md, subjects/political-science/guide.md (sections 2, 3, 7), pipeline/rules/exam-first.md, pipeline/rules/formats.md, validate.json, compare.json, test/*/report.json, and the 390x844 sheets 0, 1 and 3.

## The copy as the board shows it at the end

Before the copy (section 1, "Which facts count?", not exam lines): the question card ("Examine" and "any three" underlined, "after the disintegration" highlighted at the answer); rows "Riya: Soviet aid for the Bhilai steel plant" and "Aman: More than 80 bilateral agreements"; a small green note "After December 1991: India and Russia" and a small red line "Before December 1991: India and the USSR".

The copy (sections 2 to 4):

| Scene | Block | Text | Mark |
|---|---|---|---|
| s04 | write wrap | India has maintained good relations with all the post-communist countries, | - |
| s04 | write wrap indent | but its strongest relations are with Russia. The main reasons are: | - |
| s05 | point 1. | head: Shared vision of a multipolar world: / text: Both countries want a world order in which several powers co-exist, security is collective, conflicts are settled through negotiation, | - |
| s06 | write wrap | every country has an independent foreign policy, and bodies like the UN are strengthened and democratised. | 2 |
| s07 | point 2. | head: Strategic and political cooperation: / text: More than 80 bilateral agreements have been signed between India and Russia as part of the Indo-Russian Strategic Agreement of 2001. | - |
| s08 | write wrap | India benefits on issues like Kashmir, energy supplies, sharing information on international terrorism, | - |
| s08 | write wrap indent | access to Central Asia and balancing its relations with China. | 2 |
| s09 | point 3. | head: Cooperation in defence, energy and science: / text: Russia benefits because India is one of the largest markets for its arms, and the Indian military gets most of its hardware from Russia. | - |
| s10 | write wrap | Russia is important for India’s oil needs and nuclear energy plans, | - |
| s10 | write wrap indent | and it helped India’s space industry by giving the cryogenic rocket when India needed it. | 2 |
| s10 | write wrap | Thus, mutual benefit, trust and a history of friendship have kept Indo-Russian relations cooperative. | - |

Total on the copy: 2 + 2 + 2 = 6 = the question's marks. This is the guide's Q6 layout (section 2) line for line, including the split points.

## Model answer line → on the copy? → note

| Model answer line | On the copy? | Note |
|---|---|---|
| Opening: "India has maintained good relations with all the post-communist countries, but its strongest relations are with Russia. The main reasons are:" | Yes, s04, word for word | No mark, as CBSE gives none (guide 2, 7.5). "Ans." left out, correctly. |
| 1. Shared vision of a multipolar world (241-character body) | Yes, s05 + s06, word for word | Split after "negotiation," as the guide shows; mark 2 on the last line. Point text 134 chars, wrap line 106 chars (limits 200 and 110). |
| 2. Strategic and political cooperation (299-character body) | Yes, s07 + s08, word for word | "More than 80" kept with its hedge (guide 7.12); 2001 correct. Mark 2 on the last line. Lines 132 / 103 / 62 chars. |
| 3. Cooperation in defence, energy and science (294-character body) | Yes, s09 + s10, word for word | "one of the largest markets" kept as the bank wrote it (NCERT: "second largest"; reported in analysis.md, not swapped, as guide 7.12 asks). Mark 2 on the last line. Lines 136 / 67 / 89 chars; head 43 chars (limit 48). |
| Closing: "Thus, mutual benefit, trust and a history of friendship have kept Indo-Russian relations cooperative." | Yes, s10, word for word | No mark. |

- Order: opening, 1, 2, 3, closing: same as the bank.
- Headings: numbered "1." "2." "3.", 4 to 6 words, each ends in a colon, identical to the bank (guide 7.3).
- Count: three points for "any three" (guide 7.4); no fourth reason; Sir says in s10 that a fourth earns nothing.
- Nothing on the copy that the question did not ask for: no pre-1991 fact on the copy, no definition, no fourth point. "Russia" used throughout for the after-1991 relation, "USSR" only for the pre-1991 note (guide 7.10).
- Python check: s04 lines joined == model_answer[0] without "Ans."; each point's head == bank head + ":" and its point text + wrap lines joined == bank text; closing == model_answer[4]; marks sum 6.0. All True. Copy 180 words against the bank's 184 (the difference is the bold "Ans." and numbering tokens), inside the guide's 170 to 180 band for 6 marks.

## Facts and numbers

- Years and numbers on the copy: 2001 (Strategic Agreement, NCERT's year) and "More than 80" (hedge kept). Speech and words cards: December 1991, 15 republics, the five Central Asian republics: all correct.
- ‘Shared vision’, ‘multipolar’, ‘democratised’, ‘defence’: NCERT terms, British spelling.
- Bhilai steel plant (Riya's row) is NCERT's own "India and the USSR" fact (analysis.md, section on mistakes, with the NCERT page): a true pre-1991 fact, correctly judged as earning nothing for an "after" question.
- Sir takes no side on a party, a leader or a present-day dispute; Kashmir is named only inside the bank's sentence.

## Asks

- s03 (`mcq`, Riya / Aman / Both): right answer Aman (the 80 agreements are on point 2 of the copy). Riya is the analysis's mistake 1 (a Cold War fact for an "after" question, guide 7.9); "Both" is the real "it is true, so it counts" mistake. Nothing of the answer on the board before the ask (highlight and tick at `ans`). Pass.
- s05 (`mcq`, world order): right "Several powers that co-exist" (NCERT's multipolar). "One superpower leading all" is the unipolar world of after 1991, a real confusion; "A new bloc of the two" is mistake 4 of the analysis (an alliance, not in NCERT). Point 1 written at `ans`; "multipolar" not on the board before. Pass.
- s08 (`mcq`, what point 2 still needs): right "Who benefits, and on which issues"; "Nothing" is the heading-and-one-fact mistake (guide 4, trap "a heading with nothing under it"); "The history of the friendship" is the pre-1991 drift. India's benefit lines written at `ok:`. Pass.
- s09 (`sort`, India benefits / Russia benefits): oil → India, arms market → Russia, cryogenic rocket → India, nuclear energy help → India: all as NCERT and the bank place them. The two-way hardware sentence is left out of the cards, as analysis.md advises. Point 3 written at `ans`. Pass.
- 4 asks, 6.7 min of speech (402 s): inside the 6-mark rows (4 to 6 asks, 330 to 500 s). validate.json: 0 errors, 0 warnings.

## Screens

report.json at 360x640 (wrong first), 390x844, 1280x720: 0 errors, 0 overflow, 0 hidden, 0 size changes. The split points read whole at 390x844 (sheets 1 and 3), marks "✓ 2" beside the last line of each point.

## Problems

None that cost a mark. Every mark-earning line of the teachers' answer is on the copy word for word, in their order, with the marks where CBSE puts them, and the total is 6. No fact or number is wrong.

Observation only (no fix asked): the small green note "After December 1991: India and Russia" in s03 is not a line of the exam copy. It sits in section 1, above the part heading "Reason 1", away from the copy, and pairs with the red "Before" line the guide allows, so a student will not read it as the copy's first line. If the writer touches s03 for another reviewer, colouring it the board's default ink instead of green would keep green for answer lines only.

Examiner verdict: PASS
