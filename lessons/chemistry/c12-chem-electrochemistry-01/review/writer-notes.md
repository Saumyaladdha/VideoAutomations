# Writer notes · c12-chem-electrochemistry-01

## 21 December 2026, 19:35 · fix of the independent re-check (final-check.md, last section)

- Fix 1 (s07: show the two E° values before the formula is written) was already on disk when I took over: `make_lesson.py` lines 302 to 304 hold the mark of `val` at 2.2, `show e0` at 2.2, then the formula `LINE_F` at 2.4; the underlines at 3.2 and 3.4 are unchanged. The previous writer stopped after it had run make_lesson, validate, build and the three tests (19:14 to 19:17).
- Checked: `make_lesson.py` run in a scratch copy writes a `lesson.json` byte-identical to the one in the folder, so the two are the same.
- The shared player's `runtime.js` changed at 19:22, after that build, so I rebuilt and ran the three screen tests again (19:24 to 19:27). No word of Sir changed; no voice recorded.
- Looked at: `360x640-wrong/28_ask-s07.png`, `31_ask-s07.png`, `390x844/19_ask-s07.png`, `1280x720/19_ask-s07.png`: the pot with both E° values, the red OR note and the formula are all above the card while the four options are open. `360x640-wrong/33_3-1-s08.png`, `34_3-1-s08.png`: the values are swapped for "Zn dissolves" / "Cu deposits". End: `360x640-wrong/35_end.png`, `390x844/23_end.png`, `1280x720/23_end.png`.
- Seen, shared player, not changed here: at 1280x720 the wavy underlines of the question's data line show faintly through the bottom edge of the pinned pot figure at the s07 ask. While Sir speaks the end lines, at 360x640 and 1280x720 the end card covers the last remember line and the "ZnSO₄ in a Cu pot" working; once he finishes, the card itself shows that working (`390x844/23_end.png`).
