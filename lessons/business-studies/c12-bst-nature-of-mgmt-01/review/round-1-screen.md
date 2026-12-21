# Screen review, round 1: c12-bst-nature-of-mgmt-01

Reviewer: screen-reviewer (fresh, did not write the lesson). First round, so there are no earlier fixes to check.

Runs looked at: every screen in `test/1280x720/sheet0-1.png`, `test/390x844/sheet0-1.png` and `test/360x640-wrong/sheet0-1.png`, plus these single screenshots: 360 `06_1-0-ask.png` and `19_1-1-end.png`, 390 `11_after-s04.png`, 1280 `12_1-1-end.png`.
Reports: all three runs finished, with no errors, overflow, hidden items or size changes. Both asks were found. The wrong-first run went through the bud/cost and (A)/(C) paths.

This lesson has no tables, accounts, points, matrices or structures. The board is five `write` lines and the question card. So the review looked mainly at the question card at 360x640 and at where the last two copy lines appear.

## Problems

### 1. The answer line, which carries the mark, is never seen. The "not efficient" line is mostly covered too. (blocking)
- Scene **s04**. Board items `ok:1.2` (the "The team spent ₹ 2,00,000 more than the budget ... **not efficient**." line) and `ok:2.4` (the green line "Answer: (C) Effective but not efficient", mark 1).
- 390x844 `sheet0.png` / `11_after-s04.png`: the "The team spent ..." line is being drawn just above the open tiles card, faint and partly hidden. The answer line falls under the card.
- 390x844 `sheet1.png` / `12_1-1-end.png`: the "Lesson complete" card opens straight away. Only "The team spent ₹ 2,00,000 more than the" shows, and the answer line is under the card.
- 360x640 `sheet1.png` / `18_after-s04.png` → `19_1-1-end.png`: in 19 the end card cuts the answer line through the middle ("Answer: (C) Effective but not efficient" and the red mark, only their top halves showing).
- 1280x720 `sheet1.png` / `12_1-1-end.png`: the "not efficient" line shows in full, but the answer line is under the end card.
- Then `13_end.png` / `20_end.png` move to the end board ("Two words, judged apart"). So in every run the student never sees the green answer line and its mark. That line is the whole 1-mark copy (guide §2: "Marks sit on the answer line").
- **Fix:** take both lines out of the praise. Add a short closing scene **s05 "The answer line"** after s04, with no ask, so the board glides with no card open. Sir says the two lines as they are written, for example:
  - "Copy me likho: team ne budget se do lakh zyada spend kiya, isliye not efficient." Write the "The team spent ₹ 2,00,000 ..." line here at about 0.3.
  - "Aur answer line: option C, Effective but not efficient." Write the green answer line, mark 1, at about 1.3.
  - Hold one more short sentence, e.g. "Letter ke saath option ke poore words likhna." That keeps the line on screen before the end card opens.
- Shorten the s04 `ok` praise to match: drop its third line, or keep only "Perfect!" and the reason. Then the words are not said twice.
- If the writer would rather keep the lines in s04, the player must scroll `ok:` writes above the ask card and wait for the card to close before the end card opens. That is a [player] change, and this lesson cannot wait for it.

### 2. The ₹ sign is split from its amount on the question card at phone widths (should fix)
- Scenes **s01** and **s03** (question card, the `cost` clue).
- 360x640 `sheet0.png` screens `00`–`11` (clearly in `06_1-0-ask.png`): "leading to an additional expense of ₹" ends one line and "2,00,000." starts the next.
- The same split happens on the s03 card, which is the card the student taps in the catch ask. The `cost` piece's underline therefore breaks across two lines, and the second line holds only "2,00,000.".
- At 390x844 the break falls elsewhere ("additional / expense of ₹ 2,00,000"), so only the narrow phone is affected.
- Guide §3 writes rupees as "₹, a space". On a phone, a sign that hangs at the end of a line from its figure looks broken.
- **Fix:** in `lesson.json` `question.source.text`, make the space after each ₹ a no-break space (U+00A0) in "₹ 12,00,000" and "₹ 2,00,000". This changes no word of the teachers' text. Do the same in the two `write` lines that hold ₹ amounts (s04 / s05). This is the same kind of issue as the KNOWN-ISSUES entry "A month torn from its year". A player-level no-break after "₹" would fix it everywhere, so it is worth adding there too.

## Checked and fine
- **Question card at 360x640** (`00_0-0-s01.png`): the six-line case, the ask line and all four options fit on the first screen with Sir's bar below. Nothing is cut off, and the card scrolls away smoothly in later screens.
- **Marks on the card:**
  - s01: `goal` and `bud` are underlined and `ask` is highlighted. The underlines sit on their words, and the highlight wraps cleanly across two lines.
  - s02: `time` is underlined.
  - s03: after the correct answer, `cost` and then `bud` are underlined (`11_after-s03.png`, 360 `sheet1` `12`).
- **Hand-written lines:** the two s02 lines and the s03 definition wrap to two lines at 360 and three at 1280. There is no overlap, and they read cleanly.
- **"The case, again"** (s03 at 390, `05_1-0-s03.png`): it starts a fresh board under the section heading "2 The cost: efficient?", and the earlier board stays reachable through "Earlier boards · 1". There is no jump and no lost line.
- **Catch ask s03:**
  - The prompt is one line.
  - At 390 and 1280 every candidate piece (budget, on time, outsourcing, additional expense) is visible above the card.
  - At 360 (`07_ask-s03.png` to `10_ask-s03.png`), "budget of ₹ 12,00,000" is scrolled just above the visible area. The correct piece and the other two distractors are visible, so this is not blocking.
  - The wrong-answer nudges for `bud` show cleanly in red cards and are not cut off.
- **Tiles ask s04:**
  - The tiles show (A) to (D) only, and the full options stay readable on the card just above at every size, so nothing wraps.
  - Wrong (A) is shown faded and red; correct (C) is green.
- **No answer before its ask:**
  - Before the catch ask, the board shows only the efficiency definition.
  - Before the tiles ask, the board shows "effective" and the efficiency definition, but nothing says "not efficient" or the option letter.
- **Language:** there is no Devanagari anywhere. The subtitles are Roman Hinglish and the board is English.
- **Mid-glide screen:** 360 `06_1-0-ask.png` catches the board while it is still gliding: the second line of the efficiency definition is under the card's top edge. By `07_ask-s03.png` it has settled and both lines are visible, so this is not a fix.
- **Empty board:** no stretch has a blank board while Sir talks. s04's two say lines add nothing to the board, but they are short and the case and definitions are on screen.
- **End board:** "Two words, judged apart" and its numbered tips are still being written when the end card opens (`13_end.png`, `20_end.png`). They sit above the card, so they are not covered. Tip 3 is cut mid-write only because of when the screenshot was taken.

Screen verdict: FIX

1. **s04 / new s05:** the green answer line (mark 1) and the "not efficient" line are written during the s04 praise, under the open tiles card, and the end card covers them at once. The answer line is never visible in any of the three runs. Move both lines into a short scene s05 with no ask, written as Sir says them, and shorten the s04 praise to match.
2. **Question card and ₹ write lines:** put a no-break space after "₹" in "₹ 12,00,000" and "₹ 2,00,000" (U+00A0 in `question.source.text` and in the two ₹ `write` lines). At 360x640 "₹" ends one line and "2,00,000." starts the next. The wording does not change.
