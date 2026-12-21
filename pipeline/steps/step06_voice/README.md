# Step 6 · Voice

**Who:** script.

```
python3 pipeline/steps/step06_voice/voice.py <id> [--only clip1,clip2] [--force]
```

- Records every clip with Gemini TTS: model `gemini-3.1-flash-tts-preview`, voice "Achird", the "Rohit Sir" persona prompt.
- Records only new or changed clips; a hash per clip is kept in `voice-meta.json`.
- Writes `audio/<clip>.mp4` and `dur.json`, and prints a speed table.
- **Key:** `GEMINI_API_KEY` or `~/.config/physics-pipeline/gemini.key`. Never put it in the project.
- **Quota:** about 100 requests a day per model, so a lesson costs 20 to 35 requests. 10 lessons take about 3 days on one key/model unless more quota is available. The script keeps a daily counter and stops at the cap. Rerun it the next day and it continues.
- **Check the table:** a clip much faster or slower than the others usually means a skipped or repeated phrase. Re-record it with `--only <clip>`.
- After changing any sentence, rerun `voice.py`. Only the changed clips are recorded again.

## Several clips in one take

`voice.py` records up to 5 clips in one request (`--batch N`; 1 = one clip per request) and cuts the take at the long pauses between the clips. A take whose pauses do not match the clips' lengths is not used: those clips are recorded again in smaller groups. With this, the daily quota of about 90 requests covers roughly 25 lessons instead of 3.

After recording, run `python3 pipeline/steps/step06_voice/check_speech.py <id>`: it transcribes every clip and compares it with the script, so a wrong cut cannot slip through. Record any clip it names again with `--only <clip> --force --batch 1`.

## Who Sir is

The voice prompt takes the teacher from the subject's `profile.json` → `teacher` (role, terms, scene). Physics keeps the exact words its recorded lessons were made with, so their clips stay valid.
