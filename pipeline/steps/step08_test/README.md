# Step 8 · Test

**Who:** script, then Claude looks at the screens.

```
node pipeline/steps/step08_test/test.js <id>                        # phone 390×844, right answers
node pipeline/steps/step08_test/test.js <id> --wrong --size 360x640 # small phone, one wrong answer per ask first (plays every wrong-answer line)
node pipeline/steps/step08_test/test.js <id> --size 1280x720        # desktop
```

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
- `run.py` runs all three and stops at the first failure.
- After it passes, open every contact sheet. The reviewer (step 9) does this too, but look first: overlapping labels, a crowded screen, a figure part in the wrong place.
