## 21 Dec 2026, 19:35 — fixes from final-check.md

1. s04 asks before the reason. New say lines from the fix: two payments by the government / salary counted, pension not / which payment is left out for the same reason. `govt`, `teacher`, `sal`, `old`, `pen` appear during say 0 (at 0.03, 0.38, 0.51, 0.65, 0.81). `cls` moved to `ok:1.1`, `none` to `ok:1.4`. New praise, Doctor's salary nudge and hint as written in the fix; Used car nudge, prompt and tiles unchanged.
2. s08 replaced: new say (factory output rose, waste pollutes a river / what is added, what is taken off), new prompt, three options in the given order (right answer is B), nudges, praise, hint as written in the fix. The written line "Pollution: a harmful externality, not deducted from GDP" stays (now at `ok:1.3`, while Sir says the harm is not taken off).
3. script.md exported again after the build.
Polish: hook is now "Four items of spending: which does the expenditure method count? Decide, then write why." (screen only).

Recorded again: s04, s04_w0, s04_ok, s04_hint, s08, s08_w0, s08_ok, s08_w2, s08_hint (speech check: 30 of 30 pass).
Validate: 0 errors, the same 3 warnings as before (s02 prompt long; s04 tiles 0 and 2 long). Tests at 390x844, 360x640-wrong and 1280x720: finished, all lists empty.

## 21 Dec 2026, 22:15 — fixes from the re-check

1. s04 tile 0 is now `{"v": "med", "t": "Govt’s free medicines"}` with the nudge from the fix ("Government medicines khareedti hai, yaani ek good ke badle payment; ye count hota hai, phir socho.", 16 words). Say lines, figure, prompt, tile order, Used car, Scholarship and hint unchanged. Clip `s04_w0` recorded again (6.9 s).
2. s08 praise line 1 is now "Pollution ka harm GDP se minus nahi hota." ("Kamaal!" stays; 9 words with it). Clip `s08_ok` recorded again: 4.7 s (was 7.9 s). `validate.py` after the recording: 0 errors, 3 warnings (as before). My earlier note said 0 errors from a validate run made before the clips were recorded; this time validate was run again after the voice.
3. Built, tested, script.md exported again. "Govt’s free medicines" fits its tile in two lines at 360x640 (360x640-wrong/14_ask-s04.png) and at 1280x720.
