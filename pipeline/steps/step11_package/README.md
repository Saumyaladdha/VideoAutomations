# Step 11 · Package

**Who:** script.

```
python3 pipeline/steps/step11_package/package.py <id>          # or: python3 pipeline/run.py <id> --from package
```

**Refuses unless:**
- validate, compare, voice, build, test and videocheck are done;
- `review.md` says both `Verdict: PASS` and `Video verdict: PASS`.

`--force` packages a draft for a demo; the README and manifest mark it as a draft.

**Writes one numbered folder per lesson:** `output/Video NN - Class <N> <Chapter> - <Title>/`. A lesson keeps its number when packaged again. If its title changes, the folder is renamed.

| File | What |
|---|---|
| `Video NN - <Title>.mp4` | the video, with voice levelled to -16 LUFS (the recording comes out near -24); title and chapter marks inside (one per part) |
| `poster.jpg` | the opening screen, for a thumbnail |
| `README.md` | the question, the answer, what happens when (a timeline), the checks it passed |
| `script.md` | what Sir says and writes, scene by scene |
| `interactive/index.html` | the same lesson, playable in a browser (tap to answer) |
| `data/lesson.json` | the source of truth |
| `data/manifest.json` | what, when, length, asks, timeline, checks, files |
| `data/review-log.md`, `data/reviews/` | every review round (content, screen, variety, video) |
| `data/checks/` | test reports, screen sheets, video check, speech check, video frame sheets, recording log |

**Updates** `output/catalog.json` and `output/CATALOG.md`: one row per video, with links to the MP4 and its README.

**Deletes drafts** from `lessons/<subject>/<id>/`:
- single screenshots;
- video frames;
- the lesson's own copy of the MP4. The packaged one is reused if the lesson is packaged again.

Contact sheets and reports stay. `--keep-drafts` keeps everything.
