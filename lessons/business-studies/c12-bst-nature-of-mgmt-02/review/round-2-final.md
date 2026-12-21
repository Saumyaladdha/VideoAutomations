# Final review, round 2: c12-bst-nature-of-mgmt-02

Business Studies, Class 12, Ch. 1 Nature and Significance of Management, teachers' bank Q3, 3 marks, identify-from-case, format `case`.
Reviewer: a fresh final reviewer. I did not write or fix this lesson.

Read: step09_review/README.md, the examiner, content-reviewer and screen-reviewer briefs, subjects/business-studies/guide.md (sections 2, 3, 7), question.json, lesson.json, script.md, review/round-1-examiner.md, round-1-content.md, round-1-screen.md, review.md (including "Changes made (round 1)"), plan.md sections 9, 10 and Needs, validate.json, compare.json, dur.json, voice-meta.json, status.json, the three test/*/report.json files and all 10 contact sheets.

## 1. Round-1 fixes: did they land?

| Round-1 fix | In lesson.json now? | Note |
|---|---|---|
| Examiner 1 / Content 2: s03 say[2], the made-up "half ... half" mark split | Yes | "Ye ek poora mark hai: objective, uski line, aur ye sentence, teeno milkar." The `en` and `dev` lines match. Point 1 is still at 1.15. |
| Examiner 2 / Screen 2: s04 say[0], "so the second objective is plain, Profit" | Yes | Now "Ab story aage badhti hai: software ko recognition mila aur company ne profits banane shuru kiye." This is the examiner's exact text. Sir says the case's own words ("started making profits") but never names the objective. The ask is what "It" refers to, and the student still has to work that out. Accepted. |
| Content 1: s05 say[1], cue to "the last part of the story" | Yes | "Dhyan rakho, is story me kai achhi baatein hain, par har achhi baat growth nahi hoti." |
| Content 3: s02 right-answer line and hint, "upar kuch nahi bacha" | Yes | Both are the reviewer's exact text. Neither adds a detail that the case does not print. |
| Content 4: End say[0], stock "Dekha, ..." opener | Yes | "Survival, profit aur growth, teeno ka saboot case ki apni lines me tha." `remember_at` is unchanged. |
| Screen 1: s01, the ask line and highlights never on screen | Yes (lesson workaround) | A `write` at s01 3.4 reads "Quoting lines = case's exact words in " "". Seen at 03_0-0-s01: the ask line and both highlights are fully in view at 390x844, 360x640 and 1280x720. The player bug is written under "Needs" in plan.md. It is **not yet in pipeline/KNOWN-ISSUES.md** (orchestrator item, see below). |
| Screen 3: s04, empty board during the scene | Yes (changed text, good reason) | The `write` at 1.2 holds only the "It was a big incentive ..." sentence, word for word from the case. The writer had a good reason to leave out the reviewer's "... started making profits." validate.py raises an ERROR if that text is on the board before the ask. Checked on the 360x640, 390x844 and 1280x720 screenshots (13 to 17). |
| Screen 4: s06 title `Point 3, with "..."`, optional section rename | Yes | s06 is now "Point 3: Growth". The section is now "Points 2 and 3". The s04 title is now "Where the next line goes". All three read cleanly on screen. |

All 10 round-1 fixes landed, counting the shared ones once. One was changed for a good reason (screen 3). None was refused.

## 2. Checks run now (2026-12-17)

- `validate.py`: PASS, 0 errors, 2 warnings. Both were answered in round 1 and in plan.md §10:
  - "Profit" is in the s03 opening line;
  - the `catch` ask was refused by compare.py, because lesson -01 already has one.
- `compare.py`: PASS. Compared with -01 and -03; 0 errors, 0 warnings.
- File times: index.html and lesson.json are 17:50:36. The sheets were made at 17:51:54 (390x844), 17:53:27 (360x640-wrong) and 17:54:44 (1280x720), all newer than index.html, so nothing was rebuilt.
- Test reports: all three runs finished, with 0 errors, overflow, hidden asks and size changes. Every ask was found: s02 mcq+bet, s04 tiles, s05 mcq. The wrong-first run tapped Profit, Personal and "improved" first, then the right answers.
- Contact sheets: all 10 opened. I also opened 1280x720 `03_0-0-s01` and `26_2-2-s06` at full size.
  - No Devanagari on screen.
  - No line is cut, and no option wraps badly.
  - No answer is visible before its ask: the Survival quote at s02 is the case line itself, not the objective, and the board under ask B holds only the "It ..." line.
  - The finished copy is complete at every size: opening line, then 1) Survival, 2) Profit, 3) Growth, each with ✓1.

## 3. The copy, marked against the model answer (recomputed in Python)

| Model answer line | On the copy? | Note |
|---|---|---|
| Opening: "The case shows the three **organisational objectives** of management: survival, profit and growth." | Yes, s03 at 0.3, identical | No mark, as in the bank. |
| 1) Survival: quote, sentence, mark 1 | Yes, s03 at 1.15 | `n`, `head`, `quote`, `text` and `mark` are all identical. The quote appears once in the case. |
| 2) Profit: quote, sentence, mark 1 | Yes, s04 at `ok:1.3` | All five fields identical. The quote after "..." appears once in the case. |
| 3) Growth: quote, sentence, mark 1 | Yes, s06 at 1.1 | All five fields identical. Both pieces ("decided to make additional capital investment and hired more employees", "expanded their product line") each appear once in the case. |

- **Case and ask:** with the `[[key|...]]` markup removed, the case and the ask on the card match question.json exactly.
- **Marks:** 1 + 1 + 1 = 3, equal to the question's marks.
- **Order:** Survival, Profit, Growth, as the bank gives them.
- **Format:** headings are NCERT terms with no full stop, and every point has a quote. 'Quick Solutions' is in single quotes, and "organisational" uses British spelling.
- **Length:** the copy is 108 words. That is over the guide's 50 to 75, but it is the teachers' text word for word, so it is not cut.
- **Line lengths:**
  - point texts are 91, 78 and 98 characters (under 200);
  - `write` lines are 41, 87, 98 and 101 characters (under 110).
- **Story facts:** "the third line of the story" is sentence 3 of the case (checked). The NCERT list of survival, profit and growth is correct. A personal objective concerns the employees' needs (NCERT).
- **Asks:**
  - The right options are correct.
  - The ask C options are word for word from the case (70, 67 and 67 characters), and each appears once.
  - Every wrong option is a real mistake, and every one is wrong.
- **Length of the main path:** 229.68 s from the recorded clips. With the 6 changed clips estimated from their word counts and recorded speaking rate, it is about 228.8 s. Both are inside 165 to 255 s.

## 4. Audio: is it recorded?

**No. The voice for the round-1 changes has not been recorded yet.**
- Every clip in `audio/` dates from 2026-12-16, 17:51 to 17:53.
- I checked each clip's text hash in `voice-meta.json` against the current words (`voice.current_hashes`). **6 of 19 clips no longer match:**
  - `s02_ok`, `s02_hint`, `s03`, `s04`, `s05`, `end`;
  - 5 of these are on the main path.
- `build.py` therefore plays these 6 clips as subtitles only. The other 13 clips match and play with voice.
- `video/c12-bst-nature-of-mgmt-02.mp4` (2026-12-16 18:22) was recorded from the old words and is out of date.
- `status.json` still shows speech "needs-review".

This is the expected state at this step: CLAUDE.md puts voice after the review passes. It is not a review FIX. Before the video step, run:
- `python3 pipeline/run.py c12-bst-nature-of-mgmt-02 --from voice --to test`, which records only the 6 changed clips;
- then the video step, again.

## 5. Remaining items (none blocking)

1. **[orchestrator] Player bug not in KNOWN-ISSUES.md.** Copy the plan.md "Needs" note into `pipeline/KNOWN-ISSUES.md`: `peek()` does not scroll inside a question card taller than the board, and the caption strip counts as board. This lesson's own symptom is mild: at 360x640 (`02_0-0-s01`) the `obj` highlight at s01 2.4 fires about one sentence before the ask line comes into view at 3.4.
2. **s04, nit.** The working line `"It was a big incentive ... enterprise."` stays above point 2 on the final board, in the same navy as the copy. A student could copy it as an extra line. Optional: give it a lighter or grey colour, if the player has one. No marks are lost: point 2 holds the full quote.
3. **plan.md, nit.** The §4 scene table still has the old wording:
   - s04 "so the second objective is plain: Profit";
   - s05 "the last part of the story";
   - end "Dekha, ...";
   - the s06 title.

   Update it so the next reader is not misled. lesson.json is correct.
4. **Player items from round 1, unchanged.** These are not lesson fixes; check them in the video:
   - the end card covers remember tips 2 and 3;
   - the s05 ask card cuts point 2's quote at 360x640.

No fact or number is wrong, and no mark-earning line is missing. No screen is broken or cut off, and no answer is given away.

Final verdict: PASS (0 fixes)
