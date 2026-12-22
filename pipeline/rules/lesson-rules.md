# Lesson rules

These are the rules every lesson must follow. They come from many rounds of feedback from the product team and their manager, and from studying the company's physics coach lessons (see `physics-coach-model.md`). The validator (`steps/step05_validate/validate.py`) checks the rules it can; the reviewer agents check the rest with `review-checklist.md`.

**When a rule and your instinct disagree, the rule wins.** Each rule exists because a draft broke it and the reviewer complained.

## 1. Language

| What | Language | Why |
|---|---|---|
| Sir's voice | Hinglish (Hindi grammar, English physics words) | Students learn in Hinglish. |
| `hi` (Roman Hinglish) | The exact words Sir says, in Roman script | It times the board and is the default subtitle. Subtitles must match the voice: English subtitles over Hinglish speech were rejected as mismatched. |
| `dev` | The same words in Devanagari, for the voice engine | Write English words the way they are spoken (रेज़िस्टेंस), spell numbers out (सिक्स वोल्ट), add commas where Sir should pause. **A year is always said in English**, as a Hinglish teacher says it: 1991 → नाइनटीन नाइनटी वन, 1873 → एटीन सेवेंटी थ्री, 2001 → टू थाउज़ंड वन, 2026 → ट्वेंटी ट्वेंटी सिक्स; never उन्नीस सौ इक्यानवे (owner, 22 Dec 2026: "1991 you called in hindi is weird"; `validate.py` fails it). |
| `en` | The English meaning, one sentence per sentence | It is an optional subtitle (one tap on CC). |
| Everything written on screen | English only | Board, buttons, options, cards, word cards, question. Never Devanagari on screen. |

**Use the everyday English word where a Hinglish teacher would.** The reviewer flagged these one at a time and was annoyed by repeats. Say:

| Not | Say |
|---|---|
| chhota bulb | small bulb |
| seedha lagta hai | easy lagta hai |
| do guna badi | double size |
| ulti / seedhi image | inverted / upright image |
| gehra | deep |
| khiskao | slide |
| paas lao | close lao |
| aakhri | last |
| jagah | position |
| raasta | path |
| barabar | equal |
| badhao / ghatao | increase karo / decrease karo |
| mazedaar | interesting |

Grammar words (hai, ko, me, par, to, aur) stay Hindi. Never textbook Hindi (satah, parat, sabit).

**Teacher tone.** Warm, one-to-one, teaching first.
- Open by reassuring: "Theek hai, to chalo ise saath me dekhte hain. Ghabrao mat…". Never open with "Aaj hum padhenge".
- Sir asks like a teacher. He never commands "tap karo" or "tick karo".
- Say "yahin par marks kat-te hain", not "marks bachati hai".
- Never use a term (e.g. TIR, critical angle) before teaching it.
- Never invent an exam year, board or paper. If the source is unknown, the lesson is "Practice question".
- Each question is independent: never refer to another question.

## 2. The board: one continuous whiteboard (physics coach model)

- **It only grows downward.** Nothing is ever wiped or collapsed. Lines that vanished were called "random and abrupt".
- **One section = one part of the lesson**, with a small numbered heading (automatic). A new section starts under the last; the view glides down to it.
- **One figure per section, pinned at the top** while lines are written under it.
- **Show one part at a time.** Inside a long section, start a new part with a `heading` item. The board moves on so that part starts right under the figure, and the older lines stay above if the student scrolls up. A screen with everything piled under the figure was called "too much".
- **Write what Sir says.** Every key point Sir explains must also appear on the board as he says it ("many things of the lecture are not covered on the board" was a complaint). The validator warns when Sir says several sentences and nothing is written.
- **Write it on the word.** Give `at` mid-sentence values (e.g. 1.6 = 60% into sentence 1) so the line appears as Sir says it. At least 40% of timed items should be mid-sentence (physics coach: 66%).
- **One board line ≤ 44 characters.** It must fit a small phone in handwriting.
- **Maths is typeset.** Use `{a/b}` for stacked fractions (never "2/3" inline), `x_1` / `x^2` for sub/superscripts, θ, Ω, μ, λ as characters.
- **Pen colours:**
  - navy: the question and figure
  - blue: Sir's working
  - red: traps, mistakes, "not this"
  - green: right answers and conclusions
- **Nothing jumps.** Rays, objects and labels change by swapping one figure state for the next (`swap`) or by slider states, never by redrawing a whole new figure. A ray "suddenly changing angle" was flagged.
- **Sizes never change.** The figure and handwriting stay the same size when the answer card opens and closes (the player handles this; do not set sizes from the board's height). This was flagged twice; do not regress it.
- **Never show the answer before asking.**
  - Do not draw the convex lens and then ask "which one is convex?".
  - Do not write "sin i_c = 1/1.33" and then ask for sin i_c.
  - The validator blocks the plain case; the reviewer checks figures and labels.

## 3. Asks (the student's turns)

- **Asks follow the marks** (`rules/teacher-review.md`, R6): 1 or 2 asks for 1 mark, up to 5 for 8 marks. Only where marks are won or lost. "So much tap tap" and "too many questions in between" were complaints.
- **The student does the working.**
  - When a formula or calculation appears, give the student that step: pick the formula, a tile for the value, choose the result.
  - Sir explains the concepts, the why. "It directly solves; students don't get an opportunity" was a complaint.
- **Explain before you ask.**
  - Every ask is set up by Sir: what is happening, a demonstration ("object ko yahan rakhte hain, to image aisi banti hai"), then the question.
  - Firing one question straight after another was called "abrupt".
- **Shape of an ask scene:** one or two set-up sentences, then the question as the last sentence. The card prompt is one short English line.
- **Right answer:** one praise word + one or two sentences with the reason ("Sahi pakda! … isliye …").
- **Wrong answer:** a nudge that names the mistake and ends "phir socho." / "phir dekho." It never gives the answer. Every option has its own line.
- **Distractors are real mistakes** students make: forgot π, used sin for tan, mirror formula for lens, +2 for an inverted image, stopped at the radius. No option may give itself away by its wording or units.
- **Vary the correct position** (not always first or last) and **vary the kinds.**
  - Kinds: mcq, tiles, pick (tap on the figure), catch (tap the missed words in the question), slider (move through figure states).
  - Signature interactions (`schema.md`, "More ask kinds"):
    - examine: mark a student's copy;
    - order: write the exam lines in order;
    - sort: put cards into boxes;
    - estimate: guess first on a number line;
    - circuit: build it live;
    - aim: drag the ray through a prism;
    - two: judge two students;
    - lightning: a true/false round at the end;
    - bet: on any mcq, say how sure you are.
  - Every lesson has at least one, chosen because it teaches this question.
  - Never use the same kind twice in a row, except mcq.
- **Pointless questions are banned.**
  - No ask whose answer is written just above it.
  - No ask that only checks reading.
  - A "what if" (e.g. "with n = 1.5 the circle is bigger / smaller / same?") is better than re-asking a value on the board.
- **Loved, reuse it: "catch what Sir missed".** Sir stops at a partial answer the way students do (e.g. writes the radius), and the student finds in the question the word he missed ("the area").
- **The trap is told in context**, in one short red line ("ise dhyan se dekho… 'not at all' likha hai… bachche ye padhte nahi"). It is not a lecture on "types of traps".
- **A slider needs a goal** ("kab light jaana band hoti hai?") and Sir reacts while it moves. Slider states are discrete figure states with a status line each.

## 4. Bridging (what makes it feel natural)

After every answer, the next scene starts with "Ab…" or "To…" and does one of five things:
- **recall:** "Concept yaad hai? …"
- **bank and point ahead:** "Ise equation (1) maan lo, par poocha tha P."
- **next step:** "To pehle v₁ milega, phir u₂…"
- **pre-empt a doubt:** "Tum soch rahe hoge, bracket 10 kaise aaya?"
- **caution:** "Yaad rakho: sin C = 1/n tabhi chalta hai jab…"

Sir talks about 15 to 30 seconds (3 to 5 sentences) between asks. Never more than about 45 s without the student doing something or a new thing appearing on the board.

## 5. Shape of a lesson

1. **Question screen:** hook card ("2026 board exam · full 3 marks" / "Practice · 3 marks") and the intro line. The student can "Solve with Sir".
2. **Read:** Sir reads, marking givens on the question (circle values, underline key words, highlight what is asked); the figure builds part by part; a Given | Asked block.
3. **Middle:** concept explanation and demonstration, then the asks, with the working written as it happens. A multi-part question covers every part visibly: name the parts, mark each as done, include each in the exam sheet.
4. **Write in exam:** the exam-sheet board, row by row, with a sample marks split (labelled as a sample).
5. **End:** what to remember (2 to 3 points), XP, and an optional real-life connection (optical fibre, projector, Snell's window). Sir's end line says the points in the same order as `remember`, and `end.remember_at` writes each point as he says it, so the end screen never stands still while he talks.

Length: 3 to 8 minutes of voice. A 2-mark question should be near 3 to 4 minutes.

## 6. Variety across lessons (especially in the same chapter)

The full guide is `pipeline/rules/variety.md`: what stays the same in every lesson, the menus of what must change (hook, opening, skeleton, exam form, ending, ask devices), when each ask kind fits, and the budgets (for example, a slider in at most 1 of 3 lessons). `lessons/VARIETY.md` shows what is least used.

Lessons generated in bulk must not feel templated. Within a chapter:
- Never ask at the same scene positions or in the same sequence of kinds as another lesson (`compare.py` blocks exact matches).
- Use a different hook, opening line, closing line and real-life connection.
- Do not reuse sentences: write each question's script for that question.
- Pick the explanation that fits this question. A demonstration (moving the object), a what-if, an examiner role-play ("Riya vs Aman: who gets full marks?"), a catch, or a slider are all available; do not default to the same one.
- The planner reads the other lessons of the chapter (their `plan.md` and `compare.json`) before planning.

## 7. Physics correctness

- Solve the question fully and **check every number with a calculation** (run Python), including the distractors' numbers.
- State sign conventions (lenses: u negative for a real object, f positive for convex; m = v/u for lenses, m = −v/u for mirrors) and units at every step.
- The board working must be exactly what a CBSE examiner wants. The exam sheet shows the marking steps in order.
- If the official answer is given in the input, the lesson's answer must match it, or the analyst must explain the difference in `analysis.md`.

## 8. Safety and data

- The voice-engine key is never written into any lesson file, page, log or commit. It lives in `~/.config/physics-pipeline/gemini.key` or `GEMINI_API_KEY`.
- Do not send a student's or user's personal details anywhere. Only the lesson's own script text goes to the voice engine.
- Never invent an exam year or source.

## No timers, nothing answered for the student (2026-12-18, the user's decision)
- No ask runs against a clock, and no line says "in twenty seconds" or "beat the timer". The student thinks at their own pace.
- The player never answers for the student: after about 15 s without a tap Sir nudges once (the ask's `hint`, else the shared line), then waits.

## From the user's run-through (2026-12-18)
- The opening stands without the start-screen intro: the first scene says what the question is about, and every person is introduced at first mention ("Do classmates, Riya aur Aman, ne…").
- Asks sit on steps where Class-12 students really lose marks. Never ask what is already visible (e.g. "r² = ?" right after the right triangle is drawn), plain arithmetic, or a word Sir just said.
- One figure per part where possible, built and changed inside (physics-coach model); a new picture never replaces the old one in place.
- Sir's Hinglish uses the English word students use (storm, rain, air, land), not toofan, baarish, hawa, zameen.

## Sir talks like a real teacher in class (2026-12-18, the user's ask)
- Spoken, not written: short sentences, one idea each. He talks TO the student ("Dekho…", "Ruko, yahan ek baat…", "Tum soch rahe hoge ki…", "Bilkul, aur isi liye…").
- He links every line to the last one ("To ab…", "Isi se…", "Yaad hai abhi humne…") and checks in ("Samjhe? Chalo aage.").
- He sounds like himself: warm, a little playful, sure of the subject; exam tips in his words ("Exam me ye line chhodi to ek mark gaya, samjho").
- Never a textbook sentence read aloud, never translation-English ("what exactly is the fight about?"), never stiff announcements ("Now we will see the next step").
- The `en` subtitle says the same thing in natural English; facts and numbers do not change.
