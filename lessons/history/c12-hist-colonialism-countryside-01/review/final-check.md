# Final check: c12-hist-colonialism-countryside-01 (History, 4 marks, source "A deed of hire, 1873")

Checked on 21 December 2026: `lesson.json` (17:56), `index.html` (18:37), screenshots of 18:46 to 18:58 (made after the last change to the lesson). Independent reviewer; nothing was edited except this file.

## Every ask

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s01b | pick: tap Rs 48, Rs 96, Rs 192 or Rs 288 on the figure | The deed (source card), "the very same two carriages and four bullocks" highlighted, "Rupees four a month" underlined, "in one year" highlighted in part (5.2). The figure prints: Hire: "Rupees four a month". Sir has just said: "The deed says Rupees four a month: how much is the hire for one year?" | **fail** | Outsider test. Sir reads out the rate, the figure prints it, and what is left is 4 × 12. Anyone who has never opened the chapter says Rs 48. Rs 96, Rs 192 and Rs 288 are correctly computed (4 × 2 × 12, 4 × 4 × 12, 4 × 6 × 12), but with "Rupees four a month" spoken and written above the boxes nobody multiplies by the carriages or the bullocks. This is "multiply two numbers Sir has set up", and R7 also says a part answered straight from the source gets no ask. |
| s06 | mcq, 3 options | Point (5.3)(I) with its mark; the figure line "No receipt = no claim that hire was paid"; heading "(5.3) From the chapter". Sir: "The second point comes from the chapter: the source prints no complaint. The ryots' petitions made one complaint about receipts: which?" | pass | Every option is about receipts, so the word cannot decide. The right one (moneylenders refused to give receipts) is the chapter fact that earns the mark of point (II); it is not in the source or on the board. The wrong ones are real confusions (fictitious figures were entered in bonds; ryots signed bonds they could not read) and the nudges say so correctly. Key is right. |

Other checks on the asks:
- Numbers recomputed: 4 × 12 = 48; 96, 192, 288 as above. Marks 1 + 1 + 1 + 1 = 4, with "Sample split: (I) 1 + (II) 1".
- Facts against `question.json`: points (5.1), (5.2), (5.3)(I) and (II) are the teachers' sentences word for word; the source and the three parts are copied exactly, with the "..." cuts, "(this)" and the "From the records of the Deccan Riots Commission" line.
- NCERT facts in the nudges are right (receipts refused when loans were repaid; fictitious figures in bonds; documents signed without knowing what was in them).
- Praise 11 words each, nudges 12 to 14 words, each ends "phir socho". No sentence over 16 words. Years in digits (1873). Sir's Hinglish uses the paper's words.

Earlier review (`ask-review-1.md`): fixes 1 (s06 options), 2 (court pick removed), 3 (map scene removed), 4 (sort on (5.1) removed) are applied as written; 6 no longer applies. Fix 5 (the year's hire as the first ask) is applied exactly as that review asked. **I fail the ask that fix 5 created**: see the table. The two reviews disagree on this one point; the brief's first test (finishing arithmetic Sir set up; wrong options nobody would choose) decides it for me.

## Every screen

Looked at: all 30 screens of `test/360x640-wrong/` (three sheets, and `05_ask-s01b.png`, `14_2-0-s03.png`, `17_3-0-s05.png`, `18_3-0-s05.png`, `19_3-1-s06.png`, `21_ask-s06.png`, `29_end.png` singly), the 23 of `test/390x844/` (both sheets), the 21 of `test/1280x720/` (sheet, `20_end.png` singly).

No screen fault that belongs to this lesson.
- No tap-the-words ask is left. The four amounts in s01b are bordered boxes with a dashed ring, about 76 × 64 px at 360 wide, and the card says "Tap one of the 4 marked spots on the figure: Rs 48, Rs 96, Rs 192 or Rs 288" (`05_ask-s01b.png`). The three options of s06 are fully visible (`21_ask-s06.png`).
- Figures are plain: before and after boxes, a strip of twelve months with 4 in each, payer and receipt boxes. No people, no empty boxes. The later lines of the receipt figure ("Ryots' complaint: receipts were refused", "Pay again: the court enforces the deed") come into space kept free for them.
- Each part ends with its point and its mark; the end screen shows the model answer for (5.1), (5.2), (5.3)(I) and (II), "Marks: 4 of 4", no line cut at the right edge (`29_end.png`, `1280x720/20_end.png`).
- No "draft" tag, no Devanagari on any screen.

Two things seen that are the shared player, not this lesson (for `KNOWN-ISSUES.md` if not already there):
- `14_2-0-s03.png`, `17_3-0-s05.png`: while a board scrolls, the "Earlier boards" pill sits on the part heading for a moment ("(5.1) THE VE…", "(5.3) SOURC…").
- `18_3-0-s05.png` (360x640 only): the deed card has slid behind the pinned figure and the board under "(5.3) FROM THE SOURCE" is empty for the last seconds of Sir's third sentence, just before point (I) is written. The receipt line was underlined before that, and at 390x844 the card stays in view (`390x844/13_3-0-s05.png`).

## The numbers

- `validate.py`: PASS, 0 errors, 1 warning (2 asks for 4 marks; the table allows 3 or 4). Voice 82 s of 210 s, first ask at 19 s, longest talk 45 s, 1 choose-one ask.
- `report.json` at the three sizes: finished true; errors, overflow, hidden, sizeChanges, figure all empty. Wrong-first run: Rs 96 then Rs 48; "smaller sum" then "refused to give receipts".

## Fixes

1. **s01b: take the sum away from the student and open with the receipts prediction instead.** The receipts question is the only step of this question that needs the chapter, so it becomes the first ask (a prediction the lesson then proves in (5.3)).
   - s01b, new title: "A prediction: the receipt clause". New single line for Sir: hi "Last line receipts par hai: ryots ki petitions me receipts par kaunsi complaint thi?", en "The last line is about receipts: which complaint did the ryots' petitions make about receipts?" (14 words, so the first ask stays inside 20 s).
   - s01b board: underline `rcpt` ("In the absence of a receipt I shall not contend that the hire had been paid") at 0.3. Nothing else. Remove from s01b the marks on `rate` and `yr`, the figure parts `rate`, `h48`, `h96`, `h192`, `h288`, `res`, and the two written lines.
   - s01b ask: move the mcq of s06 here unchanged (prompt "The ryots’ petitions made one complaint about receipts. Which?", the three options in the same order, their nudges, the praise, the hint).
   - Figure `hire`: delete the parts `h48`, `h96`, `h192`, `h288` and `res`. It keeps "Sold for the debt, then hired back" and nothing that names the complaint.
   - Section title "The deed: a year’s hire" becomes "The deed: a prediction".
2. **s03 now carries the whole of (5.2), written by Sir.** Add to its board, before the point: underline `rate` at 0.3, highlight `yr` at 0.4, and the line "“the hire thereof”: one hire for the set" (small, blue) at 0.45. The month strip already writes 12 months × Rs 4 = Rs 48, so every step Sir says is on the board. Sir's two lines stay as they are.
3. **s06 becomes a teaching scene, with no ask.** Lines: hi "Doosra point chapter se: source me koi complaint nahi." (as now), then hi "Tumhara prediction yahan kaam aaya: moneylenders receipts dene se refuse karte the.", en "Your prediction is used here: moneylenders refused to give receipts." Board: heading "(5.3) From the chapter" at 0.4, pulse `den` at 1.2, show `ref` at 1.4. s08 stays as it is.
4. After 1 to 3 the lesson has 1 ask for 4 marks. R7 allows fewer asks when a further ask would fail the outsider test; the validator's C6 warning stays and is expected. Record the changed clips (s01b, s06 and the moved answer lines) only after the next review passes.

If the owner rules that the paper's own sum may be asked (R7: "when the mark is for a calculation ... the student produces the result"), the lesson can stand as it is: s01b is then the only open point, and there is no other fault.

Verdict: FIX

## Re-check after the fixes

Checked on 21 December 2026 by a fresh reviewer who did not write, review or fix this lesson: `lesson.json` and `index.html` (19:40:12), voice (19:30), screenshots of 19:40:41 to 19:41:40 (made after the last build). `review/writer-notes.md` was checked against `lesson.json`, `dur.json`, `voice-meta.json` and the screens, not taken on trust. Nothing was edited except this file.

### The one ask

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s01b | mcq, 3 options (A smaller sum on receipts / B moneylenders refused to give receipts / C receipts in a script the ryot could not read) | The question screen (source, three parts; hook "Two answers come from the source; the last one needs the chapter too"; intro). The deed card with "I have sold to you" underlined and "the very same two carriages and four bullocks" highlighted. Sir: the 1873 deed, he sold the carriages and bullocks and hired the very same back; then "The last line is about receipts: which complaint did the ryots' petitions make about receipts?" while "In the absence of a receipt I shall not contend that the hire had been paid" is underlined. No figure, no written line, no status line. | **pass** | The answer is the chapter fact that earns (5.3)(II) (NCERT, section 3.6: "In petitions that the Deccan Riots Commission collected, ryots described ... how moneylenders refused to give receipts when loans were repaid"); it is not in the source, on the board, in the hook, the heading ("The deed: a prediction · Receipts") or the prompt. All three options are about receipts and both wrong ones hang on words of the deed itself ("a receipt in your own handwriting": the moneylender writes it, so a smaller sum, or a hand the ryot cannot read), so an outsider has a real three-way choice, and the wrong ones are the chapter's other two complaints moved onto receipts (fictitious figures in bonds; signing documents without knowing what was in them), as the nudges say. One right answer; key B is right. It is the prediction R7 asks for, and s06 proves it ("your prediction, moneylenders refused to give receipts"). |

Wording: prompt "The ryots' petitions made one complaint about receipts. Which?" is clear without Sir. Praise 11 words, with the reason. Nudges 12 and 14 words (Hinglish), both end "phir socho" and are true. Hint ("the complaint that was about the time a loan was repaid") narrows it but does not name it; option A is also about payment. Every spoken sentence is 16 words or fewer. On screen everything is English.

Fixes of the earlier section: 1 to 4 are applied. Where the writer went further, it checks out:
- The figure `hire` is gone from s01 (not trimmed to one line). Verified on the screens: with the deed card alone, its underlined last line stays above the ask card at 360x640 (`02_0-1-ask.png`, `03_ask-s01b.png`, `05_0-1-ask.png`, `08_0-1-ask.png`) and at 1280x720 (`02_0-1-ask.png`). The s01b title is "Receipts", and the heading fits on one line.
- The trims after the ask (s02, s05, s06 one line, s08 one line, end one tip) were checked against the teachers' model answer in `question.json`. Every mark-earning step is still said and written:
  - (5.1): said in s01 (sold, then hired the very same) and s02 ("debt had made him helpless"); written as the full point with its mark.
  - (5.2): "Rs 48" and "without animals he could not continue to cultivate" are said. "Rupees four a month" is underlined, "in one year" highlighted, "12 months × Rs 4 = Rs 48" and "“the hire thereof”: one hire for the set" are written, and the full point has its mark.
  - (5.3)(I): "contend means to claim" and "with no receipt, even a real payment could be denied" are said; the full point has its mark; "Sample split: (I) 1 + (II) 1" is written.
  - (5.3)(II): "moneylenders refused to give receipts" (s06) and "the hire could be demanded again, and the deed enforced through the court" (s08) are said; the full point is written, and the figure lines "Ryots' complaint: receipts were refused" and "Pay again: the court enforces the deed" appear.
- One ask for 4 marks is justified (R7). (5.1), the reason in (5.2) and (5.3)(I) are answered from the source, so they get no ask. The sum failed the outsider test, and the court pick, the sort and the map were removed in earlier rounds for the same reason.
- Lecture or list: it still reads as a lesson, not a list. The source is the opening picture. A prediction comes next. Each part then has its own figure: before and after the debt, twelve months of Rs 4, and the receipt flow. Its lines are drawn as Sir says them, and the ending goes back to the prediction. The figure that was removed was a one-line caption, so the lesson lost nothing by it.

### Every screen

Looked at: both sheets of `test/360x640-wrong/`, and singly `01_0-1-s01b`, `02_0-1-ask`, `03_ask-s01b`, `05_0-1-ask`, `08_0-1-ask`, `09_1-0-ask`, `10_2-0-s03`, `11_3-0-s05`, `12_3-2-s08`, `13_3-2-end`, `14_end`; `test/1280x720/` sheet and singly `02_0-1-ask`, `05_0-1-ask`, `10_3-2-end`, `11_end`; `test/390x844/` sheet (including `11_end`).

No screen fault that belongs to this lesson.
- Nothing covers anything in a figure. The options of the card are fully visible, and only the options look tappable. The question is one tap away (the header's question button; the deed's underlined line stays in view).
- Figures: plain boxes, arrows and a month strip. Every shape carries information from the question; there are no people, no empty boxes, and colour separates the before and after and the payer and the receipt.
- Each part ends with its point and its mark. The model answer is complete: (5.1), (5.2), (5.3)(I) and (II), "Marks: 4 of 4", with no line cut at the right edge (`390x844/11_end.png`, `1280x720/11_end.png`).
- No "draft" tag, no Devanagari.

Seen, but these belong to the shared player, not this lesson (for `KNOWN-ISSUES.md`):
- `360x640-wrong/14_end.png`: on the short phone the end card covers the model answer from point (II) down ("Marks: 4 of 4" and the remember lines are under it), and the board must be scrolled to see them. At 390x844 all of it is above the card; at 1280x720 only the last half line of (II) touches the card.
- `360x640-wrong/11_3-0-s05.png` and `12_3-2-s08.png`: for about a second before point (I), and during s06 before point (II), the board under the new heading is empty. The deed card has glided up behind the pinned figure. This was already noted in the earlier section. The pinned figure shows the line Sir is saying.

### The numbers

- `validate.py`: PASS, 0 errors, 1 warning (C6: 1 ask for 4 marks, allowed by R7 here). Voice 67 s of 210 s. Speech check 15 of 15; every clip has a current recording.
- Measured from `voice-meta.json`: the first ask comes after 20.3 s of speech (the limit is 20 s; with the 10% slack for recorded clips, 22 s). Talk after the answer runs 47.0 s (the limit is 45 s, with slack 49.5 s; 44 s by the words). Both pass the check of record, with very little room.
- `report.json` at the three sizes: finished true; errors, overflow, hidden, sizeChanges and figure all empty. Wrong-first run: A, then B.
- `compare.py`: 3 variety warnings (no signature interaction; "predict-first" opening in 2 of 3 History lessons; device "why" in 2 of 3). These are warnings, not faults a student or teacher would see.

### Polish (does not mislead a student; for the next time these clips are recorded)

1. Intro: "One deed, three parts, four marks: the answer comes from the source's words" is not quite true of (5.3)(II), which the exam tip and the hook say needs the chapter. Better: hi "Ek deed, teen parts, chaar marks: source ke words, aur ek point chapter se.", en "One deed, three parts, four marks: the source's words, and one point from the chapter."
2. s03: the trap of (5.2) is written ("“the hire thereof”: one hire for the set") but Sir never says it. If s03 is recorded again, put it in sentence 1: "(5.2): hire poore set ki, chaar rupaye mahina, baarah mahine: Rs 48." (12 words).
3. To clear the two near-limits, cut about 1 s before the ask (for example, s01 sentence 1 becomes "1873 ki deed: peasant debt me dooba hai.") and about 2 s after it.

Verdict: PASS

## Re-check after the year fix (22 December)

Checked on 22 December 2026 by a fresh reviewer who did not write, review or fix this lesson. The change: the voice reads the years in English (owner's request). Nothing was edited except this file.

- **What changed in `lesson.json`** (structural diff against the last commit): one field, `sections[0].scenes[0].say[0].dev` (clip s01). "नवंबर अट्ठारह सौ तिहत्तर की डीड" became "नवंबर एटीन सेवेंटी थ्री की डीड". `hi` ("November 1873 ki deed: peasant debt me dooba hai.") and `en` are unchanged. Nothing changed in the board, the asks or the timings. The reading matches the digits: 1873 is "eighteen seventy-three".
- **Other files.** `dur.json` changed only for s01 (9.80 to 10.33 s). `index.html` was rebuilt, and its only changes are the new `dev` and `DUR`.
- **No Hindi year is left.** This is the only `dev` whose `hi` holds a year, and no `dev` contains सौ or हज़ार. `validate.py`: PASS, 0 errors, 1 warning (the same C6 note as before: 1 ask for 4 marks, allowed by R7). Voice 68 s of 210 s.
- **Voice.** s01 matches the current words (its `voice-meta.json` hash is one of `voice.valid_hashes`). It was recorded at 11:36:46, after the change to `lesson.json` (11:35:37). No clip of the lesson has an old hash. The stored speech check is for this exact audio: score 1.0, no silence of 1.5 s or more, pace 2.51 words a second. One extra transcription request, asking for numbers in words as pronounced, heard "November eighteen seventy-three ki deed …": the year is said in English.
- **Screens.** All three `test/*/report.json` (11:38:41 to 11:39:52) are newer than `index.html` (11:38:08): finished true; errors, overflow, hidden, sizeChanges, figure, figcut and tapWarnings are all empty. In `test/360x640-wrong/`, `00_0-0-s01.png` and `01_0-0-s01.png` (the s01 scene) show the bubble "A deed of November 1873: the peasant is deep in debt.", then the deed with "the very same two carriages and four bullocks" marked. Nothing is cut off.
- **A near-limit got slightly nearer.** The English year makes s01 0.53 s longer, so the first ask now comes after about 20.8 s of recorded speech (`validate.json` rounds it to 21 s; it was 20.3 s). The limit is 20 s, and 22 s with the 10% slack for recorded clips. It still passes the check of record, with about 1 s of room. The earlier note (fix 3 above: shorten s01's first sentence) still applies and now matters a little more. It is optional.

No new fault. No fix needed.

Verdict: PASS
