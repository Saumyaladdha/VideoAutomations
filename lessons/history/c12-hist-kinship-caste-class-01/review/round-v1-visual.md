# Visual review, round v1: c12-hist-kinship-caste-class-01

Reviewer: fresh agent (not the writer). Rule applied: `pipeline/rules/visual-first.md`, with `figure-guide.md`, `schema.md` and `subjects/history/guide.md`.

## What I checked

- **validate.py:** PASS, 0 errors, 0 warnings. About 9.2 min of speech in all; the main path is about 403 s (target for 8 marks is 400 to 600 s). 9 asks, the most the table allows for 8 marks.
- **Copy vs `question.json`:** a script compared the board lines (`write` with `wrap` and `point` head + text) with `model_answer`. All 17 of 17 lines match word for word and in order. Marks are 1 (opening) + 12 × ½ + 1 (conclusion) = 8. Correct.
- **Figures:** I rendered `fig_test`, `fig_matches`, `fig_reach`, `fig_gotra` and `fig_breaks` and looked at each one.
  - The facts are right: Manusmriti and Xuan Zang (outside the village and the city), patriliny, Satavahana queens and the father's gotra, same gotra against exogamy, Shungas and Kanvas as Brahmanas and Shakas as mlechchhas, Charudatta, the Mandasor silk weavers, Draupadi with "suggests / may", and the Matanga Jataka.
  - No answer is given away before its ask. The gotra figure keeps the queen's name navy and the orange "practice" arrow hidden until the pick. The "? suggests" on the (XI) tile appears only at `ans`. The matched tiles appear only after the s04 ask.
  - The colours stay the same across figures (matched green, broke crimson, father's gotra orange).
- **Screens:** the test sheets (18:40 to 18:41) are newer than `index.html` (18:38).
  - I looked at 390×844 sheets 0 to 4, 360×640-wrong sheet 4 and 1280×720 sheet 2. Every report shows 0 errors, 0 overflow and 0 hidden.
  - Nothing is cut off or overlapping. The gotra figure is readable but small (see nit 8).
- **Opening (section 1 of the rule):** within about 5 s, s01 shows the question card and then a `students` card. Both are text: Riya's and Aman's quotes in boxes.
  - No one is drawn, and the scene kit (`pipeline/tools/scene.py`) is not used anywhere. Sir's s01 say1 and say2 are the question's two quotes said again in Hinglish. This is still close to reading the question.
  - The first tap (`two`) comes about 17 s after the intro. This differs from the other two History lessons (Peasants opens with a real scene; Colonialism opens with read-and-mark), but it is the weakest opening of the three to look at.
- **The rhythm of asks** (main-path seconds from the words, at 2.3 words/s): two at 26 s, catch at 39 s, sort at 107 s, mcq at 127 s, mcq at 183 s, pick at 216 s, mcq at 299 s, lightning at 330 s, mcq at 352 s, then 32 s of end.
  - The gaps are 26, 7, **55**, 7, **47**, 11, **76**, 15 and 17 s. Three stretches are far over the 20 to 30 s the rule sets, and the worst is s06b → s07 → s08 → s09 (76 s with no action).
  - The asks bunch where the lesson is easy (two/catch, sort/mcq) and are missing where Sir is dictating.
- **Repeated prop:** s04 `mcq` is followed directly by s05 `mcq`. The two asks come one after the other, with only s04b between them.
- **Reading aloud:** the History guide names reading the twelve points aloud as the trap ("Sir says the idea, the board holds the sentence"). The lesson does it in several places:
  - s04b say0 to say2 say points (I) to (III) almost word for word, with no student action for 35 s.
  - s07 say1 is (VIII) word for word.
  - s08 say0 and say1 are close to (IX) and (X).
- **0b (explainer feel):**
  - There is no analogy from daily life for the main idea (a rule book compared with real life).
  - Riya and Aman are names only. They are never drawn, and after s05 they leave the board.
  - Every main idea does have a figure: the test, matches, reach, gotra and breaks figures, each shown part by part.
- **3b (memory hook):** the answer is heavy with facts, but nothing is written in green as a hook for the 4 / 8 split. The `remember` points are about method only.
- **Hinglish:** natural; no homophone slips found in the new lines. No slider. Signature kinds: two, catch, sort, pick, lightning.

## Fixes

1. **s01 (opening picture, top priority).** Add Riya and Aman as drawn people, made with the scene kit, and stop restating the quotes.
   - In `fig_board.py`, give the section-1 figure `test` new parts made with `K.student(…, gender='girl')` for `riya` (left) and `K.student(…, gender='boy')` for `aman` (right). Put the existing `scroll` between them, plus two speech bubbles: `bub_r` "exactly how people lived!" and `bub_a` "no connection!".
   - Pin `{"type":"fig","fig":"test"}` at s01 0.2. Show `riya scroll` at 0.4, `bub_r` at 1.3 and `aman bub_a` at 2.3.
   - In s02, `swap` hide `riya aman bub_r bub_a` → show `town`, so the existing test diagram builds where they stood. Alternatively, shrink them to the two lower corners and keep them.
   - Rewrite s01 say1 and say2 as a story, not the quotes. For example: "Riya ne scroll padha aur boli, isme poori zindagi likhi hai, ekdum exactly." / "Aman hansa, ye sirf kagaz ke rules hain, real life se kuch lena dena nahi." (dev and en to match).
   - Keep the `students` card for the `two` ask.
2. **Carry Riya and Aman through the lesson (0b).**
   - In `fig_matches`, add a small Aman bust with a crimson "no connection ✗" label (`aman_x`), shown at s04b say4 after (IV).
   - In `fig_breaks`, add a small Riya bust with a crimson "exactly ✗" label (`riya_x`), shown at s10 0.9.
   - Then Sir's "Aman ko jawab" (s04) and "Riya ke exactly ko kaat-te hain" (s11) point at someone on the board.
3. **s02 (analogy, the same length).** Replace say2 ("Varna, gotra, shaadi, kaam, sab ke rules inme likhe the.") with one school rule-book line, for example: "Socho school ki rule book, likha hai roz tie pehno, par kya isse pata chalta hai ki har bachcha exactly roz tie pehenta tha?"
   - Draw it as a small `rulebook` part (`K.book`) and a student without a tie (`K.student`) beside the scroll, shown at 2.3.
   - Remove the spoken say5 ("Sample split…"). Keep its `write` and retime it to 4.9.
   - This also cuts the 55 s gap before the sort to about 45 s.
4. **s04 (repeated prop: mcq, then mcq).** Change the s04 ask from `mcq` to `tiles`, with two tiles "Riya" and "Aman" and the prompt "The matched pile answers whom?". Keep the same `say` lines. The device stays `next-step`.
5. **s04b, s07, s08 (Sir reads the points).** Sir says the idea, and the board holds the sentence (History guide).
   - s04b: say0 becomes "Point one, doosri traditions bhi in norms ko authoritative maanti thi." say1 becomes "Do, dynasties ne patriliny ka claim kiya, par practice me variations." say2 becomes "Teen, kings aur priests rich dikhte the, par sirf partly." This takes s04b from about 35 s to about 22 s.
   - s07 say1: "Raja sirf Kshatriya? Shungas aur Kanvas to Brahmana the, aur Shakas mlechchha."
   - s08 say0 and say1: shorten in the same way. Keep the names, because they must be heard and spelt the NCERT way.
6. **Move `lightning` from s10 to the end of s07** (this closes the 76 s gap).
   - Rewrite the cards so that none refers to content not yet taught. Keep "Every piece of evidence broke the rules." (false), the Satavahana queens card (true) and "Brahmana influence reached every region equally." (false). Replace the Draupadi card with "The Shungas and Kanvas were Kshatriyas." (false).
   - Change s07 say2 to the lightning lead-in ("Ab ek quick check, sach ya galat?"). The `ok_say` then bridges to occupation: "Shabaash! Ab occupation ke rules dekhte hain."
   - s10 keeps (XII) and ends with "Baarah points ho gaye, ab bas conclusion bacha." No ask follows lightning or comes before s11, so no prop repeats.
   - New gaps: pick → lightning about 50 s, lightning → s09 about 40 s, s09 → s11 about 30 s.
   - Without s10's lightning, s09 `mcq` and s11 `mcq` would come one after the other. Change s09 to `tiles` with short values: "It suggests" (right), "It proves" and "It shows nothing". Keep each option's `say`, and keep the prompt "One epic, one marriage: what may a historian write?".
7. **s10 (memory hook, 3b).** At the end of s10, add a green hook that is not part of the copy, `{"type":"write","size":"sm","color":"green","text":"Hook: 4 matched + 8 broke → both one-sided"}`, timed to the line about the twelve points. s11's mcq then has the count on the board to reason from.
8. **(nit) The `gotra` figure at 390.** It fills only the top third of the board, and the 15 px labels inside the circles read at about 12 px. Make the circles r ≥ 56 with the labels at `lb` 19, or give the figure height 220 to 240 and move the kings box and the same-gotra pair down, so the pick targets are bigger.

After the fixes, rerun validate (asks: two, catch, sort, tiles, mcq, pick, lightning, tiles, mcq; no two of the same kind in a row), compare, build and the three test.js runs. Then check s01 and s07 on the 390 sheets.

Visual verdict: FIX
