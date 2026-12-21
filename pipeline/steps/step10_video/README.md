# Step 10 · Video

**Who:** scripts (`record.js`, `videocheck.py`), then the agent `video-reviewer`.

```
python3 pipeline/run.py <id> --from video --to videocheck      # record + check
node pipeline/steps/step10_video/record.js <id> --max-seconds 40                  # quick look: writes video/<id>.check.mp4, status untouched
```

## 10a · Record (`record.js`)

- Records the lesson in real time in headless Chrome and mixes the voice in.
- **Opening:** the video starts on the question screen, with the question, the hook card and Sir's intro. The student then taps "Solve with Sir", and the guided lesson follows.
- Answers every ask correctly at a human pace; a grey dot shows taps and drags.
- Writes `video/<id>.mp4` (H.264 + AAC, 780×1688) and `video/<id>.record.json` (where every voice line sits, every answer).
- **Real time:** one lesson takes its own length plus about a minute. Run recordings one at a time.
- **Keep the Mac awake and the lid open.** The script runs under `caffeinate`, but a closed lid still sleeps the machine, and the lesson pauses when the page is hidden.

## 10b · Check (`videocheck.py`)

```
python3 pipeline/steps/step10_video/videocheck.py <id> [--no-speech] [--redo-speech]
```

**Measures:**
- sound track, picture size, length;
- black screens;
- a frozen picture while Sir talks (12 s or more);
- dead air between lines (5 s or more is a warning, 8 s or more an error);
- pauses inside a line;
- clips much louder, quieter, faster or slower than the rest;
- voice lines cut off;
- asks not answered.

**Speech check:** Gemini transcribes every voice clip, and each transcript is compared with the script by sound, so Hinglish spelling, "1/R" for "1 by R" and digits for number words do not count. A similarity under 0.6 is an error and under 0.85 a warning; real clips score 0.92–1.00. Only new or changed clips are sent, 10 per request, at most 60 requests a day.

**Frames:** one frame at every moment that matters:
- the question screen;
- the end of every voice line, the middle of every line longer than 12 s, and three frames inside the closing line (where the remember points are written);
- every ask, before and after the answer;
- the end card.

They are put 8 to a sheet (`video/check/sheet-N.png`), each captioned with the time, what is happening, and what Sir just said.

**Writes:** `video/videocheck.md` and `.json` (measures, timeline, errors, warnings, speech check), and `videocheck` in `status.json`.

## 10c · Video review (agent `video-reviewer`)

Launch a fresh `video-reviewer` for the lesson (`.claude/agents/video-reviewer.md`). It looks at every sheet as a student would see the video:
- the opening;
- sync (does the board show what Sir just said?);
- the asks;
- flow;
- picture;
- sound (it judges every speech-check difference);
- the ending;
- length.

It writes `review/video-round-<N>.md`, ending `Video verdict: PASS` or `FIX` with numbered fixes, each tagged:
- `[lesson]`: lesson-writer, then step 9 again;
- `[voice]`: `voice.py <id> --only <clip> --force`;
- `[player]`: fix the shared player, or add it to `KNOWN-ISSUES.md`;
- `[record]`: record again.

You append to `review.md`:

```
## Video review (round <N>)
- Video check: PASS/FIX · <E> errors · <W> warnings (video/videocheck.md)
- Video review: PASS/FIX: one-line summary (review/video-round-<N>.md)
Video verdict: PASS | FIX
```

The **last** `Video verdict:` line counts; `run.py` and `package.py` read it. After fixes, record, check and review again, with at most 2 video rounds. Then step 11.
