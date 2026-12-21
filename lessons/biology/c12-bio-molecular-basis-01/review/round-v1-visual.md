# Visual review, round v1: c12-bio-molecular-basis-01

I am a fresh reviewer and did not write this lesson. I read `pipeline/rules/visual-first.md`, `figure-guide.md`, `schema.md`, `subjects/biology/guide.md`, and the lesson's `question.json`, `lesson.json`, `plan.md`, `review.md`, `script.md` and `fig_fork.py`. I ran `validate.py`, which gives PASS with 1 warning (3 asks for 1 mark, which visual-first §3 allows), about 2.9 min of speech in total, and a main path of 227 words, about 99 s. The test sheets are newer than `index.html`: index.html is 18:15:47, and the first 390x844 shot is 18:15:49. I looked at every frame of 390x844 and 360x640-wrong, and at the 1280x720 sheets plus single frames 13 and 16.

## What I checked

**Opening (§1).** The intro lasts about 6 s. About 2 s into s01, the Riya/Aman `students` cards appear, which is a playable "two students disagree" moment. Sir does not read A and R aloud: he tells it as a story and highlights "one", "dis", "only" and "3′→5′" on the card. The other two Biology lessons open differently: health-disease is draw-first/common-mistake and inheritance is recall-first/surprise, so this opening is its own. OK.

**Hands busy (§3).** Main-path ask times: `two` at about 18 s, `tiles` at about 45 s (27 s later), `mcq+bet` at about 60 s (15 s later). After that comes about 28 s of speech (s06 and s07) before the end card. There are 3 asks of 3 different kinds and no prop repeats twice in a row. OK on count and spacing.

**Something to see (§2).** The fork carries every idea: the template ends, continuous and discontinuous synthesis, the anti-parallel growth arrow, the found direction against R's claim with R's claim struck out, the Okazaki pieces, and ligase. It builds part by part. No text-only stretch is longer than 20 s. OK.

**Discovery (§0).** This is where it fails. The opening vote is graded at once ("Sahi vote!"), and a wrong vote is sent back with "phir socho" before anything has been taught. This confirms "R is false" at about 20 s. Aman's card already says "One way, yes, but not that way", so the tiles answer (5′→3′) and the option (C) are both given away before the fork proves anything. The student taps three times but discovers once, at the start, by recall. See fix 1.

**Copy.** All four model-answer lines are on the board word for word:
- s05 point: "DNA polymerases catalyse polymerisation only in the 5′→3′ direction."
- s06 point: "Because of this, replication is continuous on the template with 3′→5′ polarity and discontinuous on the template with 5′→3′ polarity."
- s06 point: "The discontinuous fragments are later joined by DNA ligase."
- s07 rows A True / R False, then "Correct option: (C) Assertion (A) is true, but Reason (R) is false." with mark 1.

The marks equal the question's single mark. OK.

**Science.** The fork opens toward the top. On the left template, the upper end is 5′ and the lower end 3′. The new left strand runs 5′ (bottom) to 3′ (top) and grows toward the fork, so it is continuous. On the right template, the upper end is 3′ and the lower end 5′. The new right pieces run 5′ (top) to 3′ (bottom) and grow away from the fork, so they are discontinuous, and ligase sits at the gaps. This matches NCERT 5.8 and the teachers' answer. The end line "RNA polymerase bhi isi direction me" is NCERT (5′→3′). One spoken line is imprecise (fix 4).

**Giveaways.** The left strand's green ends (eL) stay hidden until the tiles ask is right. However, R's claim `rR` is drawn in trap red beside the green "Built" before the option ask (fix 3). The s02 verdict gives away the most (fix 1).

**Screens.** All three runs report 0 errors, overflow, hidden items or size changes. By eye:
- During the option ask, at 360x640 (`18_ask-s05`, `21_ask-s05`) and 1280x720 (`13_ask-s05`), the board scrolls so that the figure's top strip holding "R says: 3′→5′" and "Built: 5′→3′" is off screen. Those two labels are exactly what the student must compare, and the s05 hint points there. At 390x844 they just fit. See fix 2.
- "DNA ligase" is very small at 360 (`24_2-0-s06`). See fix 5.
- At 390x844 `17_3-0-s07`, the "Earlier boards · 3" pill sits on top of the section-3 heading. This is a player issue, not a lesson issue: add it to KNOWN-ISSUES.

**Length and Hinglish.** The main path is about 99 s against the 1-mark limit of 100 s, so every fix below must keep the word count the same. The Hinglish is natural and short, with no Devanagari on screen.

**Not a fix, noted.** §0b asks for one daily-life analogy, and there is none. The 1-mark time limit leaves no room for one, so I am not asking for it.

## Fixes

1. **s01/s02: do not settle the dispute before the proof.**
   - Keep the Riya/Aman `students` block in s01 as the hook, with no verdict.
   - Replace the s02 `two` ask with a `catch` on the question card (device `trap-word`), prompt "Tap the words Riya and Aman disagree about", with the right target being the "3′→5′ direction" mark (`dir`). Remove s02's two highlight marks (`only` at 0.45, `dir` at 0.7) so the target is not pre-lit. Highlight `dir` on the right answer instead.
   - Right praise, about 8 words with no verdict: "Haan, yahi direction test karni hai. Fork par dekhte hain."
   - Wrong nudge: "Riya aur Aman dono one way maante hain, jhagda kis direction ka hai, phir socho."
   - Delete "Sahi vote!". The verdict "Aman sahi tha" stays only in the s05 praise, so tiles and the option become real discoveries.
   - Update `style.opening` and `hook` to match. Run compare.py, which also clears one of the two bet/two variety pressures.
2. **s04/s05: keep the comparison on screen during the option ask.**
   - Delete the s04 status at `ok:1.65`, "New strand grows 5′→3′". It repeats `rOK` "Built: 5′→3′" (shown at ok:1.8), and its extra line is what pushes the figure's top off screen.
   - Re-run the three test.js runs and confirm that `rR` and `rOK` are both fully visible in `ask-s05` at 360x640, 390x844 and 1280x720.
   - If they are still cut at 360, move `rOK`/`rR` lower in `fig_fork.py`, beside the tags at about y 440, instead of the y 300 strip.
3. **s05 / fig_fork.py line 180: no trap red before the ask.**
   - Draw `rR` ("R says: 3′→5′") in a neutral colour, `lb t2` (orange), not `lb r`.
   - The red strike `rX`, drawn when (C) is marked, is the verdict.
   - Rebuild the figure with `--write`.
4. **s04 sentence 0: say which strand.** "naya strand … fork ki taraf grow karta hai" is true only for the left (continuous) strand, while s06 says the pieces grow away from the fork. Change it to "Ab proof, left ka naya strand template se anti-parallel hai, fork ki taraf grow karta hai." (+2 words). To stay within 100 s, trim 2 words elsewhere, for example s06 sentence 0 "doosre par discontinuous" → "doosre par pieces me", or drop "Ab" here.
5. **fig_fork.py: ligase label size.** Raise `FS_LIG` from 24 to 30, keeping the pointers to both gaps, so "DNA ligase" can be read at 360x640. Rebuild, re-test, and check `2-0-s06` at 360.

Visual verdict: FIX
