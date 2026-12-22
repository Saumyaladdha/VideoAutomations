export const meta = {
  name: 'visual-rework',
  description: 'Rework finished lessons to visual-first and hands-busy (same length), then a fresh review, fixes and a final check',
  phases: [{ title: 'Rework' }, { title: 'Review' }, { title: 'Fix' }, { title: 'Final' }],
}
// args: { lessons: [{ id, subject, hint }] }
const ROOT = (args && args.root) || '.'   // the repository root: pass {root: '/absolute/path/to/your/clone'} as the workflow's args, or run Claude Code from the clone
const dir = L => `${ROOT}/lessons/${L.subject}/${L.id}`
const R = { type: 'object', properties: { done: { type: 'boolean' }, figures_added: { type: 'number' }, asks: { type: 'number' }, main_path_seconds: { type: 'number' }, checks_pass: { type: 'boolean' }, summary: { type: 'string' } }, required: ['done', 'checks_pass', 'summary'] }
const V = { type: 'object', properties: { verdict: { type: 'string', enum: ['PASS', 'FIX'] }, fixes: { type: 'number' }, top: { type: 'string' } }, required: ['verdict', 'fixes', 'top'] }
const common = L => `Project root ${ROOT} (run commands from there; Bash for file work). Lesson ${L.id} (${L.subject}), folder ${dir(L)}. It is a finished, reviewed lesson built from the subject teachers' competency-based question and model answer (question.json). The user found these lessons correct but boring: Sir reads the question aloud, the board is mostly text, the student does too little.
Read: ${ROOT}/pipeline/rules/visual-first.md (THE rule for this job), ${ROOT}/pipeline/rules/figure-guide.md (Colour, Effects, the three ways to make a figure, "size": "l" for a diagram that is the answer), ${ROOT}/pipeline/rules/schema.md (blocks and ask kinds: pick, catch, lightning, cell, tiles, order, sort, two, examine, estimate, bet; fig, draw), ${ROOT}/subjects/${L.subject}/guide.md, and the lesson's lesson.json, question.json, plan.md, review.md, and its generator script if it has one (make_lesson.py, fig_*.py). A good example of a figure built part by part: ${ROOT}/pipeline/tests/heart-demo/fig_heart.py.`
const out = await pipeline(args.lessons,
  L => agent(`You rework ONE lesson so it is visual first and keeps the student's hands busy. ${common(L)}
${L.hint ? 'For this lesson: ' + L.hint + '\n' : ''}
An earlier attempt at this job was cut off by a usage limit and may have left the lesson half changed (lesson.json, the generator script, new fig files). Look at the current state first and continue from it; whatever you end with must be consistent and pass every check.
Do:
1. Opening (visual-first.md section 1): within 10 seconds after the intro, the opening named for this lesson above (a colourful picture of the situation drawn part by part, or a playable moment). Sir no longer reads the question aloud: he tells the situation as a story in two or three short sentences and highlights the deciding phrases on the question card as he says them. The lesson must feel like its own little game, fun and different from its subject's other lessons.
2. Every main idea gets a visual anchor (a small diagram, a flow, a before/after, a timeline, a comparison, a highlighted part of the picture).
3. Turn Sir's explaining into quick interactions (5 to 10 s each), so the student acts every 20 to 30 seconds: tap the part of the picture, tap the phrase, true/false, tap the cell, a tile, a short order or sort, choose between two students, guess first. Keep the mark-earning decisions. Asks for the marks as visual-first.md sets them.
4. KEEP: the teachers' copy word for word and its marks, the correctness, the part structure, and the main-path length within the limit for the marks (it must not grow beyond the limit; shorten talk to make room). No slider unless something truly moves; don't repeat the same special interaction twice in a row.
5. Edit the generator script if the lesson has one (so it can be made again), else lesson.json directly. Figures: script + render check (node pipeline/tools/render_svg.js fig.svg fig.png, open the PNG; labels readable at phone width).
6. Run until all pass: python3 pipeline/steps/step05_validate/validate.py ${L.id} ; python3 pipeline/steps/step05_validate/compare.py ${L.id} ; python3 pipeline/steps/step07_build/build.py ${L.id} ; node pipeline/steps/step08_test/test.js ${L.id} ; node pipeline/steps/step08_test/test.js ${L.id} --wrong --size 360x640 ; node pipeline/steps/step08_test/test.js ${L.id} --size 1280x720 (run each test command on its own line; a timing-only or "detached frame" failure: run it once more). Open the 390x844 contact sheets and look. Then python3 pipeline/steps/step09_review/export_script.py ${L.id}.
7. Append "## Visual rework" to review.md: what you added (pictures, interactions), main-path seconds before and after.
Do not edit pipeline/ or subjects/. Return done, figures added, number of asks, main-path seconds, whether all checks pass, two-line summary.`, { label: 'rework:' + L.id, phase: 'Rework', schema: R, effort: 'high' }),
  (w, L) => agent(`You are a fresh reviewer of ONE reworked lesson; you did not write it. ${common(L)}
Check, and be strict:
- visual-first.md: does the lesson open, within 10 s after the intro, with a picture of the situation or a playable moment (not reading)? Is it fun and different from its subject's other two lessons? Does Sir avoid reading the question aloud? Does every main idea have something to see? Is the student acting every 20 to 30 s (count the asks and the main-path seconds: python3 pipeline/steps/step05_validate/validate.py ${L.id} prints the speech minutes)?
- Correctness: the copy still word for word the teachers' model answer (question.json model_answer) with the same marks; every figure scientifically/factually right (anatomy, physics, chemistry, accounts, dates); no answer given away by a picture or colour before its ask.
- Screens: open test/390x844, test/360x640-wrong, test/1280x720 sheets (they must be newer than index.html; if not, run the three test.js commands first, one per line): nothing cut off, crowded or overlapping; pictures readable.
- Length within the limit for the marks; Hinglish natural; no repeated prop in a row.
Write ${dir(L)}/review/round-v1-visual.md: what you checked, then numbered fixes (scene id + exact fix). End it with "Visual verdict: PASS" or "Visual verdict: FIX". Do not edit lesson.json. Return verdict, number of fixes, the most important fix in one line.`, { label: 'review:' + L.id, phase: 'Review', schema: V, effort: 'high' }),
  async (v, L) => {
    if (!v || v.verdict === 'PASS') return { v, fixed: null }
    const f = await agent(`Apply the fixes of the visual review to ONE lesson. ${common(L)}
Read ${dir(L)}/review/round-v1-visual.md and apply every numbered fix (if a fix is wrong, say why instead). Keep the teachers' copy and marks and the length limit. Then rerun, one command per line, until all pass: validate.py, compare.py, build.py, the three test.js runs (390x844; --wrong --size 360x640; --size 1280x720), export_script.py. Append "## Changes made (visual review)" to review.md. Return done, checks_pass, summary.`, { label: 'fix:' + L.id, phase: 'Fix', schema: R, effort: 'high' })
    return { v, fixed: f }
  },
  async (x, L) => {
    const fin = await agent(`You are the final checker of ONE reworked lesson; you did not write or fix it. ${common(L)}
Read review/round-v1-visual.md and the "Changes made (visual review)" in review.md (if any). Check every fix landed; rerun validate.py ${L.id} and look at the newest 390x844 and 360x640-wrong contact sheets (rerun the tests first if they are older than index.html, one command per line). Confirm: a picture or playable moment first, no reading aloud, student busy, copy and marks unchanged, nothing broken on screen.
Append to ${dir(L)}/review.md a block "## Visual rework check" with what you checked, ending with a last line "Verdict: PASS" or "Verdict: FIX" (FIX only for a wrong fact or figure, a changed copy or mark, a broken screen, or an answer given away; list the fixes). Do not edit lesson.json. Return verdict, number of remaining fixes, the most important one ("" if none).`, { label: 'final:' + L.id, phase: 'Final', schema: V, effort: 'medium' })
    return { id: L.id, verdict: fin ? fin.verdict : 'UNKNOWN', remaining: fin ? fin.top : '', review: x.v ? x.v.verdict : '?' }
  })
return out
