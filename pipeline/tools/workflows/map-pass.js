export const meta = {
  name: 'map-pass',
  description: 'Add one accurate map (map.py) to History, Geography and Political Science lessons where the answer names places, then a fresh check',
  phases: [{ title: 'Map' }, { title: 'Check' }],
}
// args: { lessons: [{ id, subject, idea }] }
const ROOT = (args && args.root) || '.'   // the repository root: pass {root: '/absolute/path/to/your/clone'} as the workflow's args, or run Claude Code from the clone
const dir = L => `${ROOT}/lessons/${L.subject}/${L.id}`
const R = { type: 'object', properties: { done: { type: 'boolean' }, map_added: { type: 'boolean' }, checks_pass: { type: 'boolean' }, clips_changed: { type: 'number' }, summary: { type: 'string' } }, required: ['done', 'map_added', 'checks_pass', 'summary'] }
const V = { type: 'object', properties: { verdict: { type: 'string', enum: ['PASS', 'FIX'] }, fixes: { type: 'number' }, top: { type: 'string' } }, required: ['verdict', 'fixes', 'top'] }
const common = L => `Project root ${ROOT} (run commands from there; Bash for file work). Lesson ${L.id} (${L.subject}), folder ${dir(L)}. It is a finished lesson that has just passed a visual rework and its review (review.md). The user asked for one more thing in these subjects: "if we draw some correct map it feels good". A map tool now exists.
Read: ${ROOT}/pipeline/rules/figure-guide.md section "Maps" (how to call pipeline/tools/map.py, its parts, pick asks, size), ${ROOT}/pipeline/tests/map-demo/ (make.sh, make_lesson.py, lesson.json: a working example with pins that appear one by one and a tap-the-pin ask), ${ROOT}/pipeline/rules/visual-first.md, ${ROOT}/pipeline/rules/schema.md (fig, draw, show, pulse, pick), ${ROOT}/subjects/${L.subject}/guide.md, and the lesson's lesson.json, question.json, review.md and its generator script if it has one.`
const out = await pipeline(args.lessons,
  L => agent(`You add ONE accurate map to ONE lesson, where it truly helps the student see the answer. ${common(L)}
Idea for this lesson (use your judgement; a better one is welcome): ${L.idea}
An earlier attempt at this job was cut off and may have left a half-made map (a fig file, a changed generator script or lesson.json): look at the current state first and continue from it.
Do:
1. Decide where the map earns its place: the moment Sir first names a place, region, country or bloc that the answer depends on. If, after reading the lesson, no map would help (the answer names no place), change nothing, say so and return map_added false.
2. Make the map with python3 pipeline/tools/map.py (never draw a coastline or border by hand; India only from this tool, which enforces the official boundary). Latitude and longitude of every pin from a reliable source you can name; read the tool's printout of which country each pin fell in. Prefer a cropped region (--bbox or a named region) so names are large on a phone. Use colour: shaded countries or coloured pins by group (the figure palette), so it looks alive, not a grey outline.
3. Put it in the lesson as a figure whose parts appear exactly as Sir names them (show / pulse), in place of a plainer picture or a text-only stretch. If it fits, turn ONE existing explaining moment or weak ask into a tap-on-the-map ask (pick, 2 to 4 options) or keep the existing asks. Do not add length: the main path stays within the limit for the marks (shorten talk if needed). Change as few of Sir's sentences as you can (each changed sentence must be voiced again); the teachers' copy and marks stay word for word.
4. Edit the generator script if the lesson has one, else lesson.json. Render the map (node pipeline/tools/render_svg.js fig.svg fig.png --width 366; it sometimes times out on fonts: try up to three times) and LOOK at the PNG: every name readable, nothing overlapping, pins where they should be.
5. Run until all pass, one command per line: python3 pipeline/steps/step05_validate/validate.py ${L.id} ; python3 pipeline/steps/step05_validate/compare.py ${L.id} ; python3 pipeline/steps/step07_build/build.py ${L.id} ; node pipeline/steps/step08_test/test.js ${L.id} ; node pipeline/steps/step08_test/test.js ${L.id} --wrong --size 360x640 ; node pipeline/steps/step08_test/test.js ${L.id} --size 1280x720. The machine is busy: run the tests one after another, never two at once, and on "Target closed", "detached frame" or a timing-only failure wait a minute and run that one again. Open the 390x844 contact sheet and look at the map on screen. Then python3 pipeline/steps/step09_review/export_script.py ${L.id}.
6. Append "## Map added" to review.md: the map, its source of coordinates, where it appears, what it replaced, how many voice clips changed.
Do not edit pipeline/ or subjects/. Do not run voice.py. Return done, map_added, checks_pass, clips_changed, a two-line summary.`, { label: 'map:' + L.id, phase: 'Map', schema: R, effort: 'high' }),
  async (w, L) => {
    if (!w || !w.map_added) return { id: L.id, map: false, verdict: 'SKIP', note: w ? w.summary : 'agent failed' }
    const c = await agent(`You are a fresh checker of ONE lesson that just got a map; you did not write it. ${common(L)}
Check strictly:
- Every pin and shaded country is in the right place (work out each latitude and longitude yourself and compare; rerun the map.py command from the generator or review.md and read which country each pin falls in). Names spelled as NCERT spells them. India's outline comes from map.py unchanged (no hand-drawn border, no edited path).
- The map appears when Sir first names the place and each part appears as he names it; nothing gives an answer away before its ask; a tap-on-map ask has 2 to 4 options and the right one is right.
- Screens: open test/390x844, test/360x640-wrong and test/1280x720 contact sheets (rerun the three test.js commands, one after another, if they are older than index.html; on "Target closed" or "detached frame" wait a minute and run again): the map is readable on the small phone, nothing cut off or overlapping.
- The teachers' copy and marks unchanged (question.json model_answer); the main path still within the limit for the marks (validate.py prints the minutes).
Append to ${dir(L)}/review.md a block "## Map check" with what you checked and numbered fixes if any, ending with a last line "Map verdict: PASS" or "Map verdict: FIX". Do not edit lesson.json. Return verdict, number of fixes, the most important one ("" if none).`, { label: 'check:' + L.id, phase: 'Check', schema: V, effort: 'medium' })
    return { id: L.id, map: true, clips_changed: w.clips_changed, verdict: c ? c.verdict : 'UNKNOWN', note: c ? c.top : '' }
  })
return out