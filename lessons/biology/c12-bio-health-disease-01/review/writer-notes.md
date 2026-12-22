## 2026-12-21 19:29: polish of final-check.md (Verdict: PASS) checked and closed

The previous writer had applied fixes 1 and 2 in make_lesson.py and lesson.json at 19:13; regenerating gives a byte-identical lesson.json. Rebuilt and retested only.
1. Marks in (b): no ¼ left. R line ½, the H₂L₂ line carries no mark (answer: true), B-lymphocytes line ½; validate C8 adds to 2; end card shows ½, ½ and "Marks: 2 of 2" at 360x640 and 1280x720.
2. en subtitles: s04 ok_say "The symbol is H₂L₂, and the cells are B-lymphocytes."; s05 "…so H₂L₂." (hi stays "H two L two", nothing recorded). The praise card now shows H₂L₂.
3. Optional (drop "size":"s" in s04): not done. At 360x640 the third copy line already sits about 20 px above the card with the small figure; a larger figure would push it under the card.
4. Optional (s02 hint wording): not done; it changes a spoken clip and no voice was to be recorded.
validate 0 errors / 0 warnings; compare 0 errors, 1 warning (same opening as molecular-basis, known); build 19:22:15; three tests PASS (figure=0, all lists empty); script.md exported.

## 2026-12-21 19:50: fixes of "Re-check after the fixes" (Verdict: FIX)
1. Required: new s02 hint, en "Recall NCERT's antibody figure: where does the antigen attach?". hi as given, except "kis jagah" became "kis position par": validate warned that "jagah" should be the everyday English word. dev changed to match. Clip s02_hint recorded again (5.1 s).
2. Required: new s04 hint as given, hi "Har line ko NCERT ke words se milao: sahi hai ya galat?" / en "Compare each line with NCERT's words: right or wrong?". Clip s04_hint recorded again (4.3 s).
voice: 2 clips recorded. Clip check skipped because of the transcription cap. Speech check: 17 of 17 clips pass. validate 0/0, compare 0 errors + 1 known warning, build 19:41:49, three tests PASS with all lists empty. script.md exported.
