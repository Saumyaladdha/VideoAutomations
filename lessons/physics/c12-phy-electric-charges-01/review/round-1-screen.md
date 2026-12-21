# Screen review, round 1: c12-phy-electric-charges-01 (Lightning and a closed car)

Round 1: there is no earlier `review.md` or `review/` file, so no earlier fixes to check.

Looked at: `test/1280x720/sheet0-1`, `test/390x844/sheet0-1`, `test/360x640-wrong/sheet0-1` and single screens `360x640-wrong/08_after-s02.png`, `17_1-0-s03-ok.png`, `18_1-0-end.png`, `1280x720/11_1-0-s03-ok.png`.
All three `report.json`: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes.

The test runs take no screen between "s03-ok" and the end, so the Check R point, the Link point and the Answer line [1] are never in a contact sheet. I recorded extra timed screenshots of the s03 praise with the same build (index.html, 18:44) at 360x640 and 390x844 (a puppeteer script in the scratchpad that taps the right answers and saves a screen every 0.6 s). The finding below comes from those screens.

## Problems

### 1. 360x640 (and partly 1280x720), scene s03, praise: Check R, Link and the Answer line are cut off under the pinned figure (blocking)
- Screens: `360x640-wrong/17_1-0-s03-ok.png` (Link head gone, only its text shows), `1280x720/11_1-0-s03-ok.png` (Link head faded under the figure), plus my timed 360x640 screens of the same praise.
- The board strip left at 360x640 is about 2 handwriting lines tall: under the pinned car and its status line "E = 0 inside: shielded", above the open MCQ card with its four options.
- Every block the praise writes is taller than that strip, so its top is never readable at 360x640:
  - **Check R: true**: only "the field everywhere inside is zero (electrostatic shielding)." shows. The head and "For a closed conducting shell with no charge inside" are hidden.
  - **Link: R explains A**: only the text shows, with no head. On 1280x720 the head is a faded ghost.
  - **Answer line [1]**: only "is the correct explanation of A  ✓1" shows. "Answer: (A) Both A and R are true and R" is hidden under the status line for the whole praise.
- At the end the board turns to the recap board ("Earlier boards · 2"), so on a small phone the full mark-earning answer line is never on screen unless the student opens Earlier boards.
- At 390x844 all three blocks are fully readable, so this happens only on short screens.
- **Fix:** write these blocks with the card closed.
  - Cut the s03 praise to one sentence: "Bilkul! Andar charge nahi, to har point par field zero hai."
  - Add a scene s04 with no ask ("Write the answer"), still under part 2, with the figure pinned. Move the rest of the praise voice there, sentence for sentence:
    - "yahi electrostatic shielding hai: R true hai." writes **Check R: true**;
    - "Person isi zero field se safe hai, to R hi A ka reason hai." writes **Link: R explains A**;
    - "To answer option A ..." writes **Answer: (A) ... [1]**.
  - Keep the `e0` figure state and the status line where they are now.
  - With no card open the strip at 360x640 holds about 8 lines, so all three blocks (about 7 lines) stay readable while Sir says them.
  - If the writer would rather keep them in the praise: at minimum, take the status line "E = 0 inside: shielded" off during the praise (the figure already shows E = 0 inside the car). Then rerun the 360x640 test and check that the whole Answer line shows. That alone frees only one line, so the heads of Check R and Link would still be cut. The s04 route is the real fix.

## Checked and fine
- Question card (assertion, reason, four options) fits at all three sizes with no clipped lines. Underlines and highlights on "closed car", "is safe", "is zero" and "closed conducting shell" sit on the words, and the wrong tap on "electrostatic field" is struck through cleanly (360 `05`–`07`).
- The catch ask (s02): the card does not cover the question it asks about. The question stays above the card at 360x640, 390x844 and 1280x720.
- `08_after-s02` (360): the question card's header band is half off the top edge while the board glides down to make room for **Check A: true**. In `09` the glide has finished, and the Check A point (4 lines) is fully readable under the question. This is the normal glide, so no fix.
- s03 figure and the new part: the part heading "2 CHECK R AND THE LINK" and Earlier boards · 1 work, and the figure keeps its size when the MCQ card opens (no size changes in any report). The car, the bolt, the red charge path over the outer surface and the dashed arrows to the ground do not collide with the labels "lightning", "outer surface" and "ground".
- No answer is given away. "E = 0" appears in the car and in the status line only after the correct MCQ answer (`e0` at praise 1.5). Before the ask the board says only "no charge inside the shell", which is the premise, not the verdict.
- MCQ options are short and on one line at 360x640. The wrong-answer state (B red, then A green) reads cleanly.
- "Even if both are true: test 'A because R'" fits on one line at 360x640 (`12_ask-s03`).
- No Devanagari anywhere on screen.
- End: the recap board (title, three numbered lines, XP chip) fits at all sizes. `18_1-0-end` (360) is a mid-glide capture between boards; the final state (`19_end`, my `z_end`) is clean.
- Colour (the user asked for colourful diagrams): the current car figure is colourful and still readable.
  - light-blue body, yellow bolt, red charge path and "outer surface" label, green "E = 0", dark ground and wheels;
  - the colours carry meaning: red is where the charge goes, green is the shielded result.
  - Note for the video step: `video/c12-phy-electric-charges-01.mp4` (18:13) was recorded before this build (18:44) and still shows the old white car, so it must be recorded again after the fix.

Screen verdict: FIX

1. s03 (360x640, also the faded Link head on 1280x720): the open MCQ card leaves about 2 lines of board under the pinned figure, so the heads of **Check R** and **Link** and the first line of the **Answer: (A) ... [1]** line are hidden. Shorten the s03 praise to one sentence and move Check R, Link and the Answer line, with their voice sentences, into a new no-ask scene s04 written with the card closed. Then rerun the 360x640 test.
