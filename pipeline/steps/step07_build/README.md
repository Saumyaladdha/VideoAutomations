# Step 7 · Build

**Who:** script.

```
python3 pipeline/steps/step07_build/build.py <id>
```

- Joins the shared player (`pipeline/player/`) with the lesson's data into one self-contained `lessons/<subject>/<id>/index.html`. It plays from the folder, with `audio/` beside it.
- Open it in Chrome to watch: `open lessons/<subject>/<id>/index.html`.
  - `#<id>` shows the question screen.
  - `#<id>@0` starts the lesson.
  - `#<id>@2` starts at section 3 (index 2).
- Rebuild after any change to `lesson.json`, the audio or the player.
- **The player is shared by every lesson.** Change it only to fix a bug or add a capability for all lessons. Then rebuild and retest every lesson (`run.py <all ids> --from build`).
