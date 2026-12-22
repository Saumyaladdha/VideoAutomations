# Writer notes: c12-math-integrals-01

## 21 Dec 2026, 19:35 (fixes after final-check.md)

- Final check fix 1 (s04 "= 6" → "⇒ 2I = 6", blue): already in `make_lesson.py` and `lesson.json` from the previous writer; kept.
- Final check fix 2 ("answer": true on the s05 "Hence, both (A) and (R) …" line): already in; the end Model answer now reads that sentence, then "Answer : (A)" (checked on `test/360x640-wrong/19_end.png`).
- Owner's request: the confidence step is gone. s04 ask: `"bet": true`, `sure_say` (clip s04_sure) and device `confidence-bet` removed; device is now `why`. No clip recorded: only a clip was dropped. `compare.py` now warns "no signature interaction" (the lesson's only signature was the bet); left as a warning.
- s04 prompt: "The board says 2I = 6. Tap the correct option (one of 4)". Why: after the player change of 19:10 to 19:22 the card for the paper's four long options is about 77% of the board at 360x640 and covers every line of working, so "⇒ 2I = 6" could not be seen above the card (it is visible at 390x844 and 1280x720). The prompt now carries the line the D nudge points at. It names neither the answer nor the halving.
- Open (not done): the B nudge ("Look at the bracket under equation (2)") points at a line that is behind the card at every size; changing it needs one clip (s04_w1). Shared player: the xl answer card has about 80 to 100 px of empty space under option D at all three sizes (R12: no taller than its content).

## 21 Dec 2026, 19:55 (final check round 2 fixes)

- Fix 1: s04 opens before the value is on the board. Say: sentence 2 deleted, sentence 3 replaced ("Ab 2 se 8 tak 1 ka integral nikalo, I nikalo, phir option chuno."). "(∵ ∫ 1 dx = [x])", "= 8−2", "⇒ 2I = 6" moved to "ans", ahead of "(2I = 6, so I = 6/2)" and "⇒ I = 3". Prompt "2I = ∫_{2}^{8} 1 dx. Find I, then tap the correct option (one of 4)". New A praise line, new B and D nudges, all as the reviewer wrote them. Only change: the D nudge's hi uses "2I" (as the reviewer wrote) so it stays at 16 words; "2 I" made 17 and failed C11. The previous "The board says 2I = 6" prompt is gone.
- Fix 2: "answer": true on the 15 listed items (s01 ×2, s03 ×3, s04 ×7, s05 ×3).
- Clips recorded again: s04, s04_ok, s04_w1, s04_w3 (one.sh, --verify --cap 900). validate warns "the last spoken sentence before an ask should be the question itself" (the reviewer's sentence 3 is an instruction); left as a warning.
- 22 Dec 2026, 01:10, tests: voice and speech check passed and the lesson is built, but the screen tests cannot finish on this machine at the moment. The Mac is on battery and sleeps for about 15 minutes at a time (tool calls and test timestamps jump by 15 minutes). Every run stops wherever it was when the machine slept ("did not reach the end"). Other subjects' tests fail the same way. Rerun the three test.js runs when the Mac is awake on power.
