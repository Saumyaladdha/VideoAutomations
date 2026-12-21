# Output

Only finished lessons are here. Each one is reviewed (`Verdict: PASS`), tested at three screen sizes, recorded, checked (`Video verdict: PASS`) and numbered. Drafts are packaged only with `--force`, and are marked as drafts.

```
output/
  CATALOG.md                    every video: number, title, class, chapter, length, asks, checks (start here)
  catalog.json                  the same, for code
  Video 01 - Class 10 Electricity - Three resistors in parallel/
    Video 01 - Three resistors in parallel.mp4    the video with voice (780×1688, phone portrait, chapter marks)
    poster.jpg                  the opening screen
    README.md                   the question, the answer, what happens when, the checks it passed
    script.md                   what Sir says and writes, scene by scene
    interactive/index.html      the same lesson, playable in a browser (audio in interactive/audio/)
    data/
      lesson.json               source of truth: script (hi / dev / en), board, figures, asks
      manifest.json             class, chapter, source, length, asks, timeline, checks, file list
      question.json  analysis.md  plan.md
      review-log.md             every review round and what was fixed
      reviews/                  round-N-content.md, round-N-screen.md, video-round-N.md, …
      checks/                   validate, compare, test reports and screen sheets, videocheck, speech check,
                                video frame sheets, recording log
  Video 02 - Class 12 Ray Optics - Equilateral prism, i = e/
    …
```

Numbers are given in packaging order and never change for a lesson. The lesson id (for example `c10-electricity-parallel-01`) is in each README and manifest.

To change a lesson, edit `lessons/<subject>/<id>/lesson.json`, then run `python3 pipeline/run.py <id>`. Only changed voice lines are recorded again, and the lesson keeps its video number.
