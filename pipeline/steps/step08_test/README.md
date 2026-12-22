# Step 8 · Test

**Who:** script, then Claude looks at the screens.

```
node pipeline/steps/step08_test/test.js <id>                        # phone 390×844, right answers
node pipeline/steps/step08_test/test.js <id> --wrong --size 360x640 # small phone, one wrong answer per ask first (plays every wrong-answer line)
node pipeline/steps/step08_test/test.js <id> --size 1280x720        # desktop
node pipeline/steps/step08_test/copycheck.js <id>                   # "I solved it → Check your copy", played and marked (360×640)
# and, for each OR alternative <k> (parts with "alt"), the run with <k> in place of its partner (run.py does this by itself):
node pipeline/steps/step08_test/test.js <id> --from part=<main keys with k> --size 360x640 --wrong --out lessons/<subject>/<id>/test/360x640-or-<k>
node pipeline/steps/step08_test/test.js <id> --from part=<main keys with k> --size 1280x720 --out lessons/<subject>/<id>/test/1280x720-or-<k>
```

**OR runs** (added 22 December 2026, after the final check of the Maths drone case found its OR part's ask, figure and end had never
been on a screen): the three runs above play only the main run. For a lesson with an OR alternative, `run.py`'s test step also plays each
alternative's run (`common.or_runs`: the main parts with the alternative in place of its partner) at 360×640 with wrong answers first and
at 1280×720, into `test/<size>-or-<key>/`. The review page (`build_hub.py --finished`) needs them clean and newer than the page, and the
final check looks at them (its point 9).

`copycheck.js` (added after the teachers' second review, `pipeline/rules/teacher-review.md` R13, check C15) plays the copy check for the
main run and for each OR alternative, three ways: every line "Yes" (must score the full marks), none (0), and "half" where it is offered.
It fails when an MCQ or assertion–reason line offers anything but right or wrong, a choice reads "Half / wrong", a half is offered on a
line that does not name it, the score is wrong, the lines do not add up to the question's marks, the OR question is missing, a label shows
raw markup, or a choice is cut off or hidden at 360×640. It writes `test/copy-check/` (screenshots, `question.png` of the question screen with the hook and the parts menu, and `report.json`); `run.py` runs it in
the test step, and the review page (`build_hub.py --finished`) needs it clean and newer than the page.

- Plays the whole lesson by itself at 3× speed and answers every ask.
- Writes, in `test/<size>/`:
  - a screenshot of each screen;
  - contact sheets `sheet0.png`, `sheet1.png`…;
  - `report.json`.
- **It FAILS** when:
  - the lesson does not reach the end, or a page error happens;
  - a board line runs past the edge;
  - something already written is cut off at the bottom of the board or hidden under the subtitle bar for more than about half a second, with no card open (screenshot `NN_hidden.png`);
  - the pinned figure changes size.
  - a figure covers its own labels (check C13, "figure: nothing covered"; the line shows `figure=N`, the report lists them under `figure`, screenshot `NN_figure-<name>.png`): a label under another part of the figure (a stamp drawn over numbers), two labels on top of each other, or a label running outside the figure. Fix the figure (`pipeline/rules/figure-guide.md`, "Nothing covers anything"): give the stamp its own space, or `hide` the part it replaces.
- `run.py` runs all three and stops at the first failure.
- After it passes, open every contact sheet. The reviewer (step 9) does this too, but look first: overlapping labels, a crowded screen, a figure part in the wrong place.

`--out DIR` writes the screenshots and `report.json` to another folder and leaves the lesson's own `test/<size>/` alone (a second look while someone else is working on the lesson).

What C13 looks at, and what it leaves alone:
- Every visible `<text>` of every figure on the board, on every sampled screen. A finding counts when it is there on two samples in a row, so a part still fading in is not reported.
- Covered = at two of three points on its letters, the topmost painted thing is another part of the same figure. A label drawn on its own filled background is fine (the text is on top). A see-through tap area, the player's tap rings, a highlight under 35% opacity and one thin line across a label do not count. A point under the answer card or a bar of the player says nothing.
- Overlapping = the boxes of two labels share more than a quarter of the smaller one (rotated labels and lone accents such as a vector's hat are left out; the same words drawn twice for an outline are one label).
- Outside = more than 2 px beyond the figure's own box (rotated labels left out).
- It does not judge shapes without text (a stamp over an empty box), or taste. The screen reviewer does.
