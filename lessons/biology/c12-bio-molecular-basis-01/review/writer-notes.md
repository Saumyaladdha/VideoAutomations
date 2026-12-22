## 2026-12-21 19:29: fixes of final-check.md (Verdict: FIX) checked and closed

The previous writer (stopped by a usage limit) had already put every fix into make_lesson.py and lesson.json at 19:13; regenerating from make_lesson.py gives a byte-identical lesson.json. Nothing in the text changed in this pass; rebuilt and retested only.
1. Required, s03 rowA: text is "True: built in pieces". Seen whole at 360x640 and 1280x720 (opened Earlier boards after the right answer); scrollWidth = clientWidth for both rows (A 124/124, R 114/114). rowR "False: it is 5′→3′" fits too; no other row in the lesson.
2. Pipeline (row cut-off check): already in test.js (`row text cut off`); not this lesson's to change.
3. en subtitles: 3′→5′ / 5′→3′ written as on the board in s01, s02 nudge and praise, s04, end. hi and dev unchanged, so no clip recorded.
4. Title: first section and scene are "Read A and R".
No voice recorded. validate 0 errors / 0 warnings; compare 0 / 0; build 19:22:08; three tests PASS (figure=0, all lists empty); script.md exported.
Seen: the A and R rows are written while the answered card still covers them, and s04's board starts right after, so a student sees them only in Earlier boards (shared player, not changed here).

## 2026-12-21 19:50: fixes of "Re-check after the fixes" (Verdict: FIX)
1. Required: rowA and rowR deleted from the s03 board (make_lesson.py, so lesson.json). Every other s03 item kept. The 360x640 s04 screens show no A or R row.
2. Optional, done: the status line now reads "A true · R has the direction reversed". At 360x640 it is on one line and above the card (`360x640-wrong/14_after-s03.png`).
3. Optional, done: new s03 hint, hi "A ko fork par dekho, R ko polymerase ki direction se milao." / en "Check A on the fork; check R against the polymerase's direction." Clip s03_hint recorded again (4.7 s).
voice: 1 clip recorded. Clip check skipped because the daily cap of 60 transcriptions was reached. Speech check: 14 of 14 clips pass. validate 0/0, compare 0/0, build 19:41:45, three tests PASS with all lists empty. script.md exported.
Seen, not caused by this lesson: as s04 starts, the old board's status line fades out under the figure for about 0.4 s. This is the shared player's cross-fade.
