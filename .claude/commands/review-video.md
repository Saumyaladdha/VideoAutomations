---
description: Check and review the recorded video of one or more lessons (step 10b-c), and write the Video verdict.
argument-hint: <lesson ids…>
---
Review the video of: $ARGUMENTS

For each id:
1. If `lessons/<subject>/<id>/video/<id>.mp4` is missing or older than `index.html`, record it first: `python3 pipeline/run.py <id> --from video --to video`. Do this one lesson at a time.
2. `python3 pipeline/steps/step10_video/videocheck.py <id>`
3. Launch a fresh `video-reviewer` (several lessons can be reviewed in parallel). It writes `review/video-round-<N>.md`.
4. Append the `## Video review (round <N>)` summary to `lessons/<subject>/<id>/review.md`, ending with `Video verdict: PASS` or `Video verdict: FIX` (see pipeline/steps/step10_video/README.md).

Do not fix anything in this command. Report the verdicts and the top fixes, and say whether the lesson is ready for `run.py <id> --from package`.
