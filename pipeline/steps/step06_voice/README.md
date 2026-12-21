# Step 6 · Voice

**Who:** script.

```
python3 pipeline/steps/step06_voice/voice.py <id> [--only clip1,clip2] [--force] [--verify] [--new-voice] [--batch N]
```

- Records every clip with Gemini TTS: model `gemini-3.1-flash-tts-preview`, voice "Achird", the "Rohit Sir" persona prompt (two versions: see "Two voices").
- Records only new or changed clips; a hash per clip is kept in `voice-meta.json`.
- Writes `audio/<clip>.mp4` and `dur.json`, and prints a speed table.
- **Key:** `GEMINI_API_KEY` or `~/.config/physics-pipeline/gemini.key`. Never put it in the project.
- **Quota:** about 100 requests a day per model. With 5 clips per request a lesson costs about 8 to 12 requests. The script keeps a daily counter and stops at the cap (`--cap`, default 90). Rerun it the next day and it continues.
- **Check the clips:** add `--verify`, or run `check_speech.py` afterwards (below). A clip much faster or slower than the others usually means a skipped or repeated phrase.
- After changing any sentence, rerun `voice.py`. Only the changed clips are recorded again.

## Several clips in one take

`voice.py` records up to 5 clips in one request (`--batch N`; 1 = one clip per request) and cuts the take at the long pauses between the clips. A take whose pauses do not match the clips' lengths is not used: those clips are recorded again in smaller groups. With this, the daily quota of about 90 requests covers roughly 25 lessons instead of 3.

## Two voices

| | Voice 1 | Voice 2 |
|---|---|---|
| Who Sir is | the prompt the first lessons were recorded with | a Class 12 teacher speaking to a student a few weeks before the board exam: warm, brisk, clear, never childish, never an advertisement, about 150 words a minute |
| Direction | one for the whole lesson | one for each kind of line (below) |
| Used for | a lesson without `"rules": 2` | a lesson with `"rules": 2`, always; any other lesson with `--new-voice` |

The kind of a line comes from its clip id:

| Clip | Kind | How it is spoken |
|---|---|---|
| `intro` | hook | curious, a little quick |
| a scene without an ask | teaching | steady, each step as it is written |
| a scene with an ask | teaching, then the question | slows for the last sentence and asks it as a real question |
| `…_ok` | praise | bright and short, then the reason |
| `…_w0`, `…_w1`, `…_far`, `…_sure` | nudge | calm and kind, back to the board |
| `…_hint` | hint | quiet and helpful |
| `end` | exam tip | firm and unhurried |
| `p_…` | part check | brisk |

In voice 2 a request holds clips of one kind only, so every clip is spoken with its own direction.

**An older lesson is not recorded again by itself.** Its recordings stay valid in voice 1, and `build.py` keeps playing them. To move it to voice 2: `voice.py <id> --new-voice --force` (the whole lesson, about 8 to 12 requests), or `--new-voice --only a,b --force` for a few clips. Once `"rules": 2` is set in a lesson, its voice-1 recordings no longer count and `voice.py <id>` records the lesson in voice 2.

The teacher of each subject (role, terms, scene) still comes from the subject's `profile.json` → `teacher`.

## Check every clip: `--verify` and `check_speech.py`

```
python3 pipeline/steps/step06_voice/voice.py <id> --verify          # record, check the new clips, record the wrong ones again
python3 pipeline/steps/step06_voice/check_speech.py <id>            # check every recorded clip of a lesson
```

`--verify` checks each newly recorded clip and records a failing clip again, alone in its request, at most 2 more times, within `--cap`. A clip that is still wrong is printed and the step fails. It needs transcription requests (10 clips per request; at most 60 requests a day, env `STT_CAP`).

`check_speech.py` transcribes the clips not transcribed yet and checks all of them. It needs no video. Every failure is an `ERROR` line, the exit code is 1, and it prints the command that fixes the clips:

```
python3 pipeline/steps/step06_voice/voice.py <id> --only s04,s04_w0 --force --batch 1 --verify
```

| Failure | What it means | How to fix |
|---|---|---|
| `words: similarity 0.62` | the clip does not say its script (a skipped or repeated phrase). `--min 0.8` is the limit | record the clip again with the printed command |
| `cut at the wrong place: its last words are missing; they are spoken in clip s04_w0` | several clips were recorded in one take and the take was cut one sentence late, so Sir's question plays inside the next clip. The message names that clip | the printed command records both clips again, one per request |
| `cut at the wrong place: it starts with words that are not its own; they belong to clip s04` | the other half of the same fault | the same |
| `a silence of 2.1 s inside the clip` | a gap of 1.5 s or more; the lesson looks stuck | record again |
| `1.62 words a second: too slow` / `3.9 … too fast` | outside 1.8 to 3.6 words a second (clips of 5 words or more) | record again; if it stays slow, the sentence has a formula read letter by letter: shorten the sentence |
| `no voice for the words as they are now` | the script changed after the recording, or the clip was never recorded. Not an error of this check | `voice.py <id> --verify` |

What does not count as a difference: digits and number words ("3" and "teen"), "and" and "&", a capital or small letter read aloud ("capital R"), and symbols read as words (plus, minus, into, upon, equal to, power).

Results are kept in `video/check/speech.json` (the words heard) and `video/check/clipcheck.json` (cut, silence, pace). A clip already transcribed costs no request.
