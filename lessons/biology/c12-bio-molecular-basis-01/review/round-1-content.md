# Content review, round 1: c12-bio-molecular-basis-01

Biology · Class 12 · Ch 5 Molecular Basis of Inheritance · teachers' bank Q2 · Assertion–Reason · 1 mark
Reviewer: content-reviewer (fresh agent, did not write this lesson). Earlier rounds: none (no `review.md`, no earlier `review/` files).

Read: `review-checklist.md`, `lesson-rules.md`, `exam-first.md`, `subjects/biology/guide.md` (§1, §2 A–R copy, §7), `question.json`, `analysis.md`, `plan.md`, `lesson.json`, `script.md`, `validate.json` (0 errors, 0 warnings), `compare.json` (0 errors, 1 warning), `lessons/VARIETY.md`, the three `test/*/report.json` and all six contact sheets.

## My own solution (re-solved, checked in Python)

NCERT Ch 5: "The DNA-dependent DNA polymerases catalyse polymerisation only in one direction, that is 5′→3′ … on one strand (the template with polarity 3′→5′), the replication is continuous, while on the other (the template with polarity 5′→3′), it is discontinuous … later joined by the enzyme DNA ligase."
A true, R false (direction reversed) → **(C) Assertion (A) is true, but Reason (R) is false.** Matches the teachers' answer of record.

Python checks (all passed):
- Option logic: only (C) survives A = true, R = false. The answer line on the board equals the teachers' line word for word; `mark: "1"` = the question's 1 mark.
- The three point texts are the teachers' sentences, unchanged.
- Figure geometry against NCERT 5.8: `ahL` tip sits at the fork end of `nsL` (left strand grows towards the fork); each `ahR` tip sits at the end of its piece away from the fork; `eL` 5′ at the lower end and 3′ at the tip; `tL` 5′ above the junction and 3′ at the lower end, `tR` the reverse. Left template read towards the fork is 3′→5′ → continuous; right is 5′→3′ → discontinuous. Figure and copy agree.
- No "5′→3′" anywhere a student can see before ask 1 (hook, question card, word cards, s01/s02 board). No apostrophe primes. None of Okazaki / leading / lagging / primer / helicase / etc. on screen or in voice.
- Main path: 228 words of `hi` ≈ 99 s (1-mark window 40–100 s, fail above 112 s). 2 asks (profile allows 1–2). 6 blocks on the copy (3–6).

## Checklist

### Blocking: correctness (subject)
- ✓ Final answer correct and equal to the teachers' answer: (C), full option text on the copy.
- ✓ Every direction on the board, figure and voice is right; true prime marks (′) and → throughout.
- ✓ Wrong options are real mistakes (A: R accepted by habit; B: R accepted, link doubted; D: wrong statement called false; tile 3′→5′: template's ends read as the new strand's; Both: "only" dropped). No nudge gives the answer.
- ✓ Figure is right (NCERT 5.8, printed labels and red strands masked, our parts on NCERT's lines; verified above).
- n/a Multi-part.

### Blocking: the student's experience
- ✓ No ask has its answer visible before it is asked (eL hidden before ask 1; "R · False" written only at `ans` of ask 2). The `ahL` arrowhead before ask 1 is a justified departure (plan §3): it gives the growth direction, not the strand's own ends.
- ✓ Sir sets up each ask; ask 2 follows ask 1 after the praise and the "Ab Reason … kehta hai" bridge.
- ✓ The student makes both decisions behind the mark (direction, then the option).
- ✓ No Devanagari on screen.
- ✗ **The mark-carrying line is never readable.** s05 writes "Correct option: (C) Assertion (A) is true, but Reason (R) is false." at `at: 2.7`, i.e. about 0.8 s before the scene ends (sentence 2 "Ab poora option likho, option C." is 6 words). The end sheet then covers the board: `test/1280x720/16_2-0-end.png` and `test/360x640-wrong/22_2-0-end.png` do not show the line at all; `test/390x844/16_2-0-end.png` shows only "Correct option: (C) Assertion (A) is true," with the rest under the end sheet. The one line that carries the mark (exam-first: "the board is the exam copy") is never seen in full. → Fix 1.
- ✓ Nothing jumps; figure re-pinned in section 3 keeps its state; sizes stable (`sizeChanges: []` in all runs).
- ✓ All three test runs finished, no errors, no overflow.
- ✓ No invented year: source "Competency-based question · teachers' bank".

### Important: quality
- ✗ What Sir says is written as he says it: one key reasoning fact is spoken but never written. s03 sentence 0 "naya strand template se anti-parallel hota hai" is the fact the whole ask 1 deduction rests on; the board only pulses `tL` and shows `ahL`. → Fix 4.
- ✗ Hinglish like a teacher, mostly yes, with three slips → Fix 5:
  - s05 sentence 1 "DNA ligase inhe baad me **jodta** hai": a Hinglish teacher says "join karta hai" (and the board says "joined").
  - s01 sentence 1 "Reason, DNA polymerases polymerisation sirf … direction me karte hain": two nouns stacked, reads like a word-for-word rendering of R.
  - ask 1 tile "Both" (plan: "Both ways"): on its own, "Both" is unclear on a card.
- ✓ Each ask is the last sentence of a short scene; prompts are one short line; options are short.
- ✓ Praise = word + reason ("Sahi pakda!", "Perfect!"); all six wrong nudges end "phir socho".
- ✓ Kinds differ (tiles, mcq); correct positions 2nd and 3rd. (2 asks: inside the 1-mark profile, so the 3–7 rule of lesson-rules is overridden by exam-first.)
- ✓ Bridges: s02 "Ye replicating fork hai" (next step), s03 "Ab R" (recall), s04 "Ab Reason … kehta hai" (bank), s05 "Isi wajah se" (next step), end "Yaad rakho".
- ✓ Trap in context, in red, once: status "R has the direction reversed" at `ans` of ask 2.
- ✓ The copy follows the guide's A–R order (A row · R row · corrected fact · reason points · "Correct option: (C) …" with the mark).
- ✓ Length fits the marks (≈ 99 s).
- ✗ **Ask 2: Sir does the comparison the student should do.** Before ask 2 the amber status reads "New strand: 5′→3′ · R says: 3′→5′" and the prompt opens "A is true." With both directions laid side by side by Sir, the student only maps "A true, R different" to a letter; the trap (marking (A) because R sounds like NCERT) has been defused for him. The hint then says the same thing again ("Status line par dono directions saath likhi hain"). → Fix 2.

### Important: variety
- ✗ `compare.json` warning "no signature interaction" is explained in `plan.md` §7, but the reason given ("bet belongs to the other Biology lessons") is not a rule: bet is 7 of 27 in the ledger (budget 1 in 3), the other Biology lessons are in different chapters and topics, and lesson-rules §3 says every lesson has at least one signature interaction that teaches the question. A `bet` on ask 2 teaches exactly this trap: the student who is *sure* of (A) is the one the swapped arrow catches. → Fix 3.
- ✓ `style` honest; `tiles` device `units-or-sign` fits (a direction is this chapter's sign); `mcq` `next-step` fits (becomes `confidence-bet` with Fix 3).
- ✓ No slider/pick/catch used out of habit; part titles named for this question.
- ✗ (minor) Opening line is a near copy of another A–R lesson: ours "Theek hai, ek mark ka Assertion Reason hai, ghabrao mat." vs `c12-hist-peasants-zamindars-01` "Theek hai, ghabrao mat, ek mark ka Assertion–Reason hai." Same words reordered. → Fix 6.
- ✓ Hook (`trap`), ending (`next-topic-link`, NCERT-backed: RNA polymerase also 5′→3′) and real-life link differ from the Biology lessons; no other Ch 5 lesson exists.

### Guide §7 (Biology reviewer's list)
1 ✓ (no scientific names) · 2 ✓ NCERT terms, British spelling (polymerisation) · 3 ✓ primes true, direction right · 4 n/a · 5 n/a · 6 ✓ template polarities not swapped · 7 n/a · 8 ✓ R false, so "does R explain A" does not arise; Sir still links corrected R to A ("Isi wajah se"); full option text on the answer line · 9 ✓ no "etc." · 10 ✓ no label before its ask, NCERT labels masked · 11 n/a (no bank figure) · 12 ✓ marks add to 1 · 13 n/a · 14 ✓ every copy sentence is the teachers'; spoken "Har piece fork se door banta hai" is NCERT Figure 5.8's arrows, acceptable as voice only.

## Content verdict: FIX

1. **[Blocking] s05: give the mark line time on screen.** Move the `write` "Correct option: (C) …" to `at: 2.15` and lengthen sentence 2 so Sir reads it while it is written, e.g. `hi`: "Ab poora option likho: option C, Assertion true hai, par Reason false." (dev: "अब पूरा ऑप्शन लिखो: ऑप्शन सी, असर्शन ट्रू है, पर रीज़न फ़ॉल्स।"; en: "Now write the full option: option C, the Assertion is true but the Reason is false."). This gives about 3 s with the line in view before the end sheet. Main path becomes about 234 words ≈ 102 s (limit 112 s), or trim a word elsewhere to stay at 100 s. Rerun the tests and confirm the whole wrapped line is visible in a screenshot at all three sizes before `end`; if the end sheet still covers it, report it to the screen reviewer as a player issue.
2. **s04: let the student make the comparison.** Change the amber status from "New strand: 5′→3′ · R says: 3′→5′" to "R says: only 3′→5′" (the green 5′ and 3′ of `eL` are already on the figure to compare with). Change the prompt to "Which option do you mark?" ("A · True" is already on the board). Change the hint to: "Figure par naye strand ke green ends dekho, aur unhe Reason ki direction se milao." (keep dev/en in step).
3. **s04: add the bet (the lesson's signature interaction).** Set `"bet": true` on the ask 2 mcq, device `confidence-bet`, with one `sure_say` that names no mistake, e.g. "Itne sure the, par ek baar ruk kar dekho." Update `plan.md` §7 (variety) and rerun `compare.py`: the "no signature interaction" warning must clear.
4. **s03: write the anti-parallel fact as Sir says it.** Add a `status` (neutral/blue tone) "New strand is anti-parallel to its template" at about `0.4` of sentence 0, before `ahL` at 0.7. The existing green status at `ok:1.65` replaces it. It does not contain "5′→3′", so nothing is given away.
5. **Language.** s05 sentence 1: "aur DNA ligase inhe baad me join karta hai" (for "jodta hai"). s01 sentence 1: "Reason kehta hai, DNA polymerases sirf three prime to five prime direction me polymerisation karte hain." and retime the `only` / `dir` highlights to the new word positions (about 1.4 and 1.55). Ask 1 tile: "Both ways" (9 characters, as planned) instead of "Both".
6. **Intro sentence 1:** rewrite so it is not a reordering of `c12-hist-peasants-zamindars-01`'s opening, e.g. "Ghabrao mat, do statements hain aur ek replicating fork, saath me check karte hain." Keep it two sentences.
