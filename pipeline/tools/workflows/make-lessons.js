export const meta = {
  name: 'make-lessons',
  description: 'For each picked question: analyse, plan, draw figures, write the lesson, then three fresh reviewers, fixes and a final check',
  phases: [{ title: 'Analyse' }, { title: 'Plan' }, { title: 'Figures' }, { title: 'Write' }, { title: 'Review' }, { title: 'Fix' }, { title: 'Final check' }],
}
// args: { slug, name, lessons: [{ id, marks, variety }] }
const ROOT = (args && args.root) || '.'   // the repository root: pass {root: '/absolute/path/to/your/clone'} as the workflow's args, or run Claude Code from the clone
const S = args.slug, AG = n => `${ROOT}/.claude/agents/${n}.md`
const dir = id => `${ROOT}/lessons/${S}/${id}`
const base = (id, role) => `You are the **${role}** agent of a lesson-video pipeline, working on ONE lesson: \`${id}\` (${args.name}, CBSE Class 12). Project root: ${ROOT} (run every command from there; use Bash for file work). The lesson folder is ${dir(id)}. The question comes from the subject teachers' own bank of competency-based questions, with their model answer, in ${dir(id)}/question.json.

Your full instructions are in ${AG(role)}: read that file first and follow it exactly (where it says <subject> use "${S}", where it says <id> use "${id}"). The subject's nuances are in ${ROOT}/subjects/${S}/guide.md: every decision about how the answer is written follows that guide and the teachers' model answer.
`
const OK = { type: 'object', properties: { done: { type: 'boolean' }, summary: { type: 'string' } }, required: ['done', 'summary'] }
const PLAN = { type: 'object', properties: { done: { type: 'boolean' }, figures: { type: 'array', items: { type: 'string' } }, special: { type: 'string' }, summary: { type: 'string' } }, required: ['done', 'figures', 'summary'] }
const WRITE = { type: 'object', properties: { validate_pass: { type: 'boolean' }, compare_pass: { type: 'boolean' }, tests_pass: { type: 'boolean' }, clips: { type: 'number' }, needs: { type: 'string' }, summary: { type: 'string' } }, required: ['validate_pass', 'compare_pass', 'tests_pass', 'summary'] }
const REV = { type: 'object', properties: { verdict: { type: 'string', enum: ['PASS', 'FIX'] }, fixes: { type: 'number' }, top: { type: 'string' } }, required: ['verdict', 'fixes', 'top'] }

const out = await pipeline(args.lessons,
  // 1 · analyse
  L => agent(base(L.id, 'pyq-analyst') + `\nWrite ${dir(L.id)}/analysis.md. Return done and a two-line summary (the pattern, the format, any error found in the teachers' answer).`, { label: 'analyse:' + L.id, phase: 'Analyse', schema: OK, effort: 'high' }),
  // 2 · plan
  (prev, L) => agent(base(L.id, 'lesson-planner') + `\nVariety for this lesson (the subject's other lessons are being planned at the same moment, so these are assigned to keep the three different):\n${L.variety}\nKeep to them unless one truly does not fit this question; then choose another that the others were not given, and say why in plan.md.\nThis is a ${L.marks}-mark question: keep the lesson inside the length for its marks.\nWrite ${dir(L.id)}/plan.md. Return: done; "figures": one entry per figure the lesson needs, each a full brief for the figure artist (what it shows, exact values, which way to make it: computed SVG, SMILES, or which NCERT figure) or an empty list if no figure is needed; "special": the special interaction you chose; a two-line summary.`, { label: 'plan:' + L.id, phase: 'Plan', schema: PLAN, effort: 'high' }),
  // 3 · figures (only when the plan asks for one)
  async (plan, L) => {
    if (!plan || !plan.figures || !plan.figures.length) return { plan, figs: 'none' }
    const r = await agent(base(L.id, 'figure-artist') + `\nMake these figures for the lesson (briefs from the planner):\n${plan.figures.map((f, i) => `${i + 1}. ${f}`).join('\n')}\nSave each as ${dir(L.id)}/fig_<name>.svg (with the script or command that made it beside it), look at each rendered PNG, and return done plus a summary that lists, for every figure: the file, its data-p part names in order, and what must stay hidden until which ask.`, { label: 'figure:' + L.id, phase: 'Figures', schema: OK, effort: 'high' })
    return { plan, figs: r ? r.summary : 'the figure artist did not finish: make the figures yourself' }
  },
  // 4 · write
  (p, L) => agent(base(L.id, 'lesson-writer') + `\nFigures: ${p.figs === 'none' ? 'the plan needs none.' : 'made by the figure artist: ' + p.figs + ' Put each SVG into lesson.json "figures" and use its parts as the plan says.'}\nThe player gained blocks today that the subject guide may not know yet; schema.md is the authority: 'draw' (a drawing inside the copy, with marks, several per section), 'fig' with 'mark', a compare 'table' with stack set to true for full-sentence cells, 'point' paragraphs up to about 380 characters, 'question.subs' with the small per-part card, 'question.table.title', a 'strike' mark, the nuclide markup (schema.md), and for Accountancy the 'account' with 'partners'. Use them where they show the teachers' answer better than a workaround.\nIf ${dir(L.id)}/lesson.json already exists, an earlier run was interrupted: do not start over; read it, finish what is missing and fix what is wrong.\nWrite ${dir(L.id)}/lesson.json and make every check of your instructions pass (validate, compare, build, the three test runs, export_script). Many lessons are being tested on this machine at once: if a test fails only on timing, run it once more before changing the lesson. Return which checks pass, the number of voice clips (validate prints it), "needs" (anything the player could not show properly, or ""), and a two-line summary.`, { label: 'write:' + L.id, phase: 'Write', schema: WRITE, effort: 'high' }),
  // 5 · three fresh reviewers
  async (w, L) => {
    const rs = await parallel([
      () => agent(base(L.id, 'examiner') + `\nThis is review round 1. Write ${dir(L.id)}/review/round-1-examiner.md. Return the verdict, the number of fixes, and the most important fix in one line.`, { label: 'examiner:' + L.id, phase: 'Review', schema: REV, effort: 'high' }),
      () => agent(base(L.id, 'content-reviewer') + `\nThis is review round 1. Write ${dir(L.id)}/review/round-1-content.md. Return the verdict, the number of fixes, and the most important fix in one line.`, { label: 'content:' + L.id, phase: 'Review', schema: REV, effort: 'high' }),
      () => agent(base(L.id, 'screen-reviewer') + `\nThis is review round 1. The test runs are in ${dir(L.id)}/test/. Look especially at tables, accounts, points, matrices, structures and long question cards on the 360x640 run. Write ${dir(L.id)}/review/round-1-screen.md. Return the verdict, the number of fixes, and the most important fix in one line.`, { label: 'screen:' + L.id, phase: 'Review', schema: REV, effort: 'high' }),
    ])
    return { w, rs: rs.filter(Boolean) }
  },
  // 6 · fixes
  async (r, L) => {
    const fix = r.rs.filter(x => x.verdict === 'FIX')
    if (!fix.length) return { r, fixed: 'nothing to fix' }
    const f = await agent(base(L.id, 'lesson-writer') + `\nThe lesson is written. Three reviewers who did not write it have reviewed it: read ${dir(L.id)}/review/round-1-examiner.md, round-1-content.md and round-1-screen.md and apply EVERY numbered fix (if two fixes disagree, the examiner and the teachers' model answer win; if a fix is wrong, say why instead of applying it). Then rerun every check of your instructions until all pass, and append "## Changes made (round 1)" to ${dir(L.id)}/review.md listing each fix and what you did. Return which checks pass, the number of voice clips, "needs", and a two-line summary.`, { label: 'fix:' + L.id, phase: 'Fix', schema: WRITE, effort: 'high' })
    return { r, fixed: f ? f.summary : 'the fixer did not finish' }
  },
  // 7 · one fresh final check
  async (x, L) => {
    const v = await agent(`You are the final reviewer of ONE lesson of a lesson-video pipeline: \`${L.id}\` (${args.name}). Project root: ${ROOT}; lesson folder ${dir(L.id)}. You did not write or fix this lesson.
Read ${ROOT}/pipeline/steps/step09_review/README.md, ${AG('examiner')}, ${AG('content-reviewer')} and ${AG('screen-reviewer')}, the subject guide ${ROOT}/subjects/${S}/guide.md (sections 2, 3, 7), then ${dir(L.id)}/question.json, lesson.json, script.md, review/round-1-*.md and review.md.
This is round 2. Do three things:
1. Check that every round-1 fix landed (or was refused with a good reason).
2. Run the checks yourself: python3 pipeline/steps/step05_validate/validate.py ${L.id} ; python3 pipeline/steps/step05_validate/compare.py ${L.id} ; and look at every contact sheet in ${dir(L.id)}/test/*/sheet*.png (they must be newer than index.html; if not, rebuild and rerun the three tests as the writer's instructions say).
3. Mark the board copy against the teachers' model answer once more, and recompute every number.
Write ${dir(L.id)}/review/round-2-final.md with what you checked and any remaining problem (scene id + exact fix). Then append to ${dir(L.id)}/review.md a block in exactly the format of the step guide ("## Round 1" summarising the three round-1 reviews with their verdicts, then "## Round 2" with your result), ending with a last line "Verdict: PASS" or "Verdict: FIX" (FIX only for a wrong fact or number, a missing mark-earning line, a broken or cut-off screen, or an answer given away; list the fixes). Do not edit lesson.json.
Return the verdict, the number of remaining fixes, and the most important one in a line ("" if none).`, { label: 'final:' + L.id, phase: 'Final check', schema: REV, effort: 'high' })
    return { id: L.id, verdict: v ? v.verdict : 'UNKNOWN', remaining: v ? v.top : '', fixes: v ? v.fixes : -1, writer: x.r.w, fixed: x.fixed }
  })
return out
