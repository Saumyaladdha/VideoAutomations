# Screen review, round 1: c12-hist-colonialism-countryside-01

Reviewer: screen-reviewer (fresh agent, not the writer). Runs read: `test/1280x720` (31 screens, 3 sheets), `test/390x844` (33 screens, 3 sheets), `test/360x640-wrong` (47 screens, 4 sheets, wrong answer tapped first). All three `report.json`: finished, no errors, no overflow, no hidden, no size changes; every ask found. No earlier rounds exist (no `review.md`, no earlier `review/` files), so there are no earlier fixes to check.

## What is fine

- The 174-word source box (s01, s01b) is set out well at every size: the title "Deeds of hire", the three blocks, all four "..." cuts, the bracketed "(this)" and the italic "From the records of the Deccan Riots Commission" line are all there, nothing runs off the edge, and the view scrolls inside the card to each mark Sir makes ("I have sold to you", "the very same two carriages and four bullocks", "In the absence of a receipt ...": 360 `07_0-1-s01b`, `08_0-1-s01b`).
- The (5.2) catch (s03) works on the 360 phone: the target "without animals he could not continue to cultivate" stays above the ask card (`19_2-0-ask` to `24_after-s03`), and the wrong tap is struck through in red without hiding the line.
- The answer is never shown early: (5.1) is written at `ok`, "4 × 12 = 48" and the (5.2) point at `ok`, (5.3) (II) at `ok`, and the "need" underline at `ans`.
- MCQ options wrap cleanly onto two lines at 360 with no word broken (`10_1-0-ask`, `39_3-1-ask`). The Rs 4 / Rs 48 / Rs 192 tiles fit.
- No Devanagari on screen. "Rs 48", "November 1873" and "Sample split" follow the History guide.
- At 1280x720 the player is the same phone-width column, so it behaves like 390x844, with nothing cut off.

## Problems

1. **s04: on the 360 phone the ask card covers the words being asked about.** `360x640-wrong/27_2-1-ask.png` to `32_after-s04.png`. Sir underlines "Rupees four a month" (mark `rate`, at 1.3), and in `26_2-1-s04` it is on screen. When the card "How much hire in one year?" opens, the view jumps back to the top of the question card (27 to 28), and the card then covers everything below "I have sold to you, on account of the debt". The rate the student has to multiply is hidden for the whole ask, including the wrong-answer nudge "Ye to ek mahine ka rate hai, jo deed me likha hai". (At 390, `19_2-1-ask`, the line just stays visible.)
   **Fix:** in s04, add `{"type": "quote", "text": "Rupees four a month", "at": 1.3}` after the `rate` mark. The newest block then sits under the source card, so the view follows it and keeps it above the ask card. This does not give away Rs 48.

2. **s06: on the 360 phone the ask card covers "this clause".** `360x640-wrong/39_3-1-ask.png` to `45_3-1-s06-ok.png`. The prompt "Which complaint of the ryots fits this clause?" points at the receipt quote in point (5.3) (I), but the card cuts that quote off after "In the absence of a receipt I shall not contend". The words "that the hire had been paid." are hidden.
   **Fix:** make the prompt stand on its own: "Which ryots' complaint fits the receipt clause?" Optionally, apply fix 5 as well, so the board starts a fresh part and less sits under the card.

3. **s05: the board is almost empty for three sentences while Sir reads deed lines that are no longer on screen. Point (I) also splits the bank's sentence in two.** `360x640-wrong/34_3-0-s05.png`, `35_3-0-s05.png`; `390x844/23_3-0-s05.png`, `24_3-0-s05.png`; `1280x720/21_3-0-s05.png`, `22_3-0-s05.png`. Under "(5.3) SOURCE, THEN CHAPTER" there is only "Sample split: (I) 1 + (II) 1" while Sir says "obtain a receipt in your own handwriting ..." and "Last line me contend ka matlab ...". The source went under "Earlier boards" two parts ago, so the student cannot see the words Sir is reading. When point (I) finally arrives (at 3.4), its `quote` is drawn between `head` and `text` (`36_3-1-s06.png`): "The peasant had agreed not to claim / “In the absence of a receipt ...” / that the hire was paid if there was no receipt, ...". This breaks the bank's sentence (5.3) (I) in the middle of the exam copy.
   **Fix:** take the `quote` out of the point. Write the deed's words as their own items while Sir reads them: `{"type": "quote", "text": "obtain a receipt in your own handwriting", "at": 1.3}` and `{"type": "quote", "text": "In the absence of a receipt I shall not contend that the hire had been paid.", "at": 2.2}`. Point (5.3) (I) stays at 3.4 with `head` and `text` only, so it reads as one unbroken sentence.

4. **s02: the board is empty for the whole (5.1) scene while Sir compares two deed lines that are not on screen.** `360x640-wrong/09_1-0-s02.png`, `390x844/08_1-0-s02.png`, `1280x720/08_1-0-s02.png`. Under "(5.1) THE VERY SAME" the board is blank while Sir says "Do lines saath rakho: pehle, I have sold to you, phir, on hire, the very same." Both lines are in the source, which has already moved up under "Earlier boards · 1". The ask card then opens over a blank board (`10_1-0-ask` to `16_1-0-ask`).
   **Fix:** in s02, write the two lines Sir puts side by side, word for word: `{"type": "quote", "text": "I have sold to you", "at": 1.1}` and `{"type": "quote", "text": "I have taken from you on hire under (this) deed the very same two carriages and four bullocks", "at": 1.5}`. This does not give away the (5.1) answer, which is the peasant's helplessness.

5. **s06: Sir talks for three sentences while the board stays as it was, and the part label wraps to two lines.** `360x640-wrong/36_3-1-s06.png` to `38_3-1-s06.png`; `390x844/25_3-1-s06.png` to `27_3-1-s06.png`. During "par box me ryots ki ek bhi complaint chhapi nahi hai ... Deccan Riots Commission ne ryots ki petitions jama ki thi" nothing new is written. The label "(5.3) SOURCE, THEN CHAPTER · POINT (II): THE RYOTS' COMPLAINT" takes two lines at 360 and 390.
   **Fix:** add a `heading` at say 2 (at about 2.0): "(5.3) From the chapter". This is the guide's own signpost for the outside-the-box point, and it starts a fresh part before point (II). Shorten the s06 scene title to "Point (II): from the chapter" so the label fits on one line.

## For the player (not lesson fixes: add to `pipeline/KNOWN-ISSUES.md` if they recur)

- As the s04 ask card shrinks after the right answer, its option tiles are cut in half for a moment: `360x640-wrong/33_2-1-ask.png`, `390x844/22_2-1-ask.png`. This is a frame in the middle of the move and nothing is left over, but it looks broken in a still frame.
- When an ask opens on a question card taller than the board, `ensure()` sends the view back to the top of the card ("start at its top"), so a mark Sir has just peeked at below goes back out of view (cause of problem 1).
- End screen: the end card "No receipt, no proof of payment." is half-written ("No" and the pen) under the "Lesson complete" sheet at 360 (`46_end.png`) and not yet drawn at 390 (`32_end.png`). This is probably only the silent-test timing (0 clips with audio). Check it in the video.

Screen verdict: FIX

1. s04: add `quote` "Rupees four a month" (at 1.3), so the rate stays above the ask card at 360x640 (`360x640-wrong/28_ask-s04.png`).
2. s06: change the ask prompt to "Which ryots' complaint fits the receipt clause?", because the card covers the clause at 360x640 (`360x640-wrong/39_3-1-ask.png`).
3. s05: move the receipt quote out of point (5.3) (I) and write `quote` "obtain a receipt in your own handwriting" (1.3) and `quote` "In the absence of a receipt I shall not contend that the hire had been paid." (2.2). This fills the empty board and keeps the bank's sentence (I) unbroken (`34_3-0-s05`, `36_3-1-s06`).
4. s02: add `quote` "I have sold to you" (1.1) and `quote` "I have taken from you on hire under (this) deed the very same two carriages and four bullocks" (1.5), so the board is not blank under "(5.1) THE VERY SAME" (`09_1-0-s02`).
5. s06: add `heading` "(5.3) From the chapter" at about 2.0, and shorten the scene title to "Point (II): from the chapter" (`36_3-1-s06` to `38_3-1-s06`).
