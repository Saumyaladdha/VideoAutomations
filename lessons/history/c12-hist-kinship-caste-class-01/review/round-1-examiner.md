# Examiner review, round 1: c12-hist-kinship-caste-class-01

History (027), Class 12, Chapter 3 Kinship, Caste and Class. Teachers' bank Q6 (pages 13-14), long answer, 8 marks, pattern opinion-or-evaluation, format `points`.
Read: question.json, lesson.json, script.md, subjects/history/guide.md (sections 2, 3, 7), pipeline/rules/exam-first.md, the bank text (data/sme-cbq/pages/history/text.txt, lines 413-449).

## 1. The copy as the board shows it at the end

| Scene | Block | Line on the board | Mark |
|---|---|---|---|
| s01 | question | Two students are discussing the Dharmasutras and Dharmashastras. One says, “These texts tell us exactly how people lived.” The other says, “They had no connection with real life.” Evaluate both views with suitable evidence and state your own conclusion. (underline: exactly, no connection; highlight: Evaluate both views, state your own conclusion) | |
| s02 | write wrap blue | The Dharmasutras and Dharmashastras were Sanskrit texts in which Brahmanas laid down norms for society. | |
| s02 | write wrap blue | They claimed that everybody had to obey these norms, but historians compare them with other evidence. | 1 |
| s02 | write sm navy | sample split: 1 + 12 × ½ + 1 = 8 marks | |
| | heading (section) | Second view: (I) to (IV) | |
| s04 | point (I) | **The second view is not fully correct,** because studies of other traditions show that these norms were on the whole recognised as authoritative. | ½ |
| s04 | point (II) | **Most ruling dynasties claimed to follow patriliny,** though there were variations in practice. | ½ |
| s04b | point (III) | **Other textual traditions** generally show kings and priests as rich, which partly matches the Brahmanical rules about access to wealth. | ½ |
| s04b | point (IV) | **The Manusmriti** said that chandalas had to live outside the village, and Xuan Zang also observed executioners and scavengers living outside the city. | ½ |
| | heading (section) | First view: (V) to (VIII) | |
| s05 | point (V) (at ans) | **The first view is also not correct,** as the influence of Brahmanas was not all-pervasive in a subcontinent with great regional diversity and difficult communication. | ½ |
| s06 | point (VI) | **Women were expected to adopt the husband's gotra,** but many Satavahana queens evidently retained names derived from their father's gotra. | ½ |
| s06 | point (VII) (at ans) | **Some of these queens belonged to the same gotra,** which went against the ideal of exogamy. | ½ |
| s07 | point (VIII) | **Only Kshatriyas were supposed to be kings,** yet the Shungas and Kanvas were Brahmanas, and the Shakas were regarded as mlechchhas. | ½ |
| | heading (section) | Rule against practice: (IX) to (XII) | |
| s08 | point (IX) | **Trade was meant for Vaishyas,** but Charudatta in the Mrichchhakatika is both a Brahmana and a merchant. | ½ |
| s08 | point (X) | **Some members of the silk weavers' guild at Mandasor** took up other occupations instead of following only their craft. | ½ |
| s09 | point (XI) (at ans) | **Draupadi's marriage with the Pandavas** suggests that polyandry may have been prevalent amongst ruling elites, though it may have seemed undesirable to Brahmanas. | ½ |
| s10 | point (XII) | **The Matanga Jataka,** in which a chandala questions pride of birth, shows that such norms were also challenged. | ½ |
| | heading (section) | Your own stand | |
| s11 | write wrap green (at ans) | Thus, both views are one-sided. | |
| s11 | write wrap blue (ok:1.4) | These texts tell us what their authors wanted society to be, and they did influence people. | |
| s11 | write wrap blue (ok:2.4) | However, real life was more varied, so they must be read with other sources. | 1 |

Marks on the copy (Python, fractions): 1 + 12 × ½ + 1 = 8 = question marks. The split is labelled "sample split" once (the bank prints no split), as guide §2 and §7.13 require.

## 2. Model answer line → on the copy?

Checked in Python: `n + " " + head + " " + text` (points) and `text` (writes) compared with each `model_answer.line`, string equality. The model_answer in question.json was also checked against the bank page text: identical. Question text on the board (with the `[[key|…]]` marks removed) equals the bank question.

| # | Model answer line (bank) | On the copy? | Note |
|---|---|---|---|
| 1 | The Dharmasutras and Dharmashastras were Sanskrit texts … norms for society. | Yes, s02, word for word | opening sentence 1 |
| 2 | They claimed that everybody had to obey these norms, but historians compare them with other evidence. | Yes, s02, word for word | opening sentence 2; carries the opening's 1 mark |
| 3 | (I) The second view is not fully correct, because … recognised as authoritative. | Yes, s04 | stand on the second view in point (I) |
| 4 | (II) Most ruling dynasties claimed to follow patriliny, though there were variations in practice. | Yes, s04 | "though … variations" kept |
| 5 | (III) Other textual traditions generally show kings and priests as rich, which partly matches … | Yes, s04b | "generally", "partly" kept |
| 6 | (IV) The Manusmriti said that chandalas … Xuan Zang also observed … outside the city. | Yes, s04b | names in NCERT spelling |
| 7 | (V) The first view is also not correct, as the influence of Brahmanas was not all-pervasive … | Yes, s05 (student's ask) | the turn, in words |
| 8 | (VI) Women were expected to adopt the husband's gotra, but many Satavahana queens evidently retained … | Yes, s06 | "evidently" kept |
| 9 | (VII) Some of these queens belonged to the same gotra, which went against the ideal of exogamy. | Yes, s06 (student's ask) | |
| 10 | (VIII) Only Kshatriyas were supposed to be kings, yet the Shungas and Kanvas were Brahmanas, and the Shakas were regarded as mlechchhas. | Yes, s07 | |
| 11 | (IX) Trade was meant for Vaishyas, but Charudatta in the Mrichchhakatika is both a Brahmana and a merchant. | Yes, s08 | |
| 12 | (X) Some members of the silk weavers' guild at Mandasor took up other occupations … | Yes, s08 | head 51 characters (limit 56) |
| 13 | (XI) Draupadi's marriage with the Pandavas suggests that polyandry may have been prevalent … may have seemed undesirable to Brahmanas. | Yes, s09 (student's ask) | "suggests", both "may" kept |
| 14 | (XII) The Matanga Jataka, in which a chandala questions pride of birth, shows that such norms were also challenged. | Yes, s10 | |
| 15 | Thus, both views are one-sided. | Yes, s11 (student's ask) | conclusion starts "Thus," |
| 16 | These texts tell us what their authors wanted society to be, and they did influence people. | Yes, s11 | |
| 17 | However, real life was more varied, so they must be read with other sources. | Yes, s11 | carries the conclusion's 1 mark |

All 17 lines are on the copy, word for word, in the bank's order, with the bank's numbers. Nothing on the copy goes beyond the model answer (the "sample split" line is the guide's required label, not an answer line). No line of the copy was asked for before it appeared.

## 3. Format against the History guide

- Long-answer shape (§2): two opening sentences as `write wrap`, points (I) to (XII), a closing that starts "Thus,". Present.
- Point heads: split at the first natural break; head + text = bank sentence; heads 14 to 51 characters (none over 56); no invented headings. Present.
- At most four points under each heading: (I)-(IV), (V)-(VIII), (IX)-(XII) each sit under their own section heading; the headings are signposts, not "Introduction" or "Conclusion" (§3, §7.14). Present.
- Names (§3, §7.2): Xuan Zang, Manusmriti, Satavahana, Shungas, Kanvas, Shakas, mlechchhas, Charudatta, Mrichchhakatika, Mandasor, Matanga Jataka: NCERT spellings. Varnas capitalised (Brahmana, Kshatriyas, Vaishyas). Texts plain, no italics or quote marks.
- No BC/AD, no dates, no "%", no figures for centuries (§7.1). Careful words all kept (§7.4): generally, partly, evidently, suggests, may have been, may have seemed.
- Quotes: the question's claims in curly quotes; no straight double quotes on the board.
- Question marks: underline for the two strong words (clues), highlight for what is asked; no circle.

## 4. Numbers and facts

- Marks recomputed in Python: 1 + 12 × 0.5 + 1 = 8. Correct.
- Spoken counts: "satrah sentences" = 17 lines (Python: 17); "baarah points" = 12; "chaar … match" = (I)-(IV) = 4; "aath" = (V)-(XII) = 8. Correct.
- Glossary facts checked against NCERT Chapter 3: Shungas and Kanvas as immediate successors of the Mauryas; Shakas from Central Asia regarded as mlechchhas; Satavahanas in parts of western India and the Deccan; gotra named after a Vedic seer; Mandasor in Madhya Pradesh with the silk weavers' guild inscription; Charudatta hero of the Mrichchhakatika; chandalas at the bottom of the hierarchy; Matanga Jataka, the Bodhisatta born a chandala's son named Matanga. All agree.
- Sir's speech: Xuan Zang as a Chinese pilgrim; Manusmriti on chandalas outside the village; Draupadi's marriage in the Mahabharata. All agree with NCERT and with the bank.

## 5. The asks

| Scene | Ask | Right answer | Wrong options are real mistakes? | Already on the board? |
|---|---|---|---|---|
| s03 | sort, matched / broke the rule: Brahmana kings, Patriliny claimed, Brahmana trader, Kings shown rich | broke, matched, broke, matched: agrees with (VIII), (II), (IX), (III) | each misplacement is the sorting slip the lesson targets; nudges correct | No: asked before any point is written; the worked example (IV) is not a card |
| s05 | How must point (V) begin? | "The first view is also not correct," = bank (V) | "therefore correct" (counting matches as proof of "exactly"); "second view is therefore fully wrong" (hardening "not fully correct", wrong student): real mistakes, and both wrong | No: (V) is written at `ans` |
| s06 | Queens of one gotra: which ideal did this break? | exogamy = bank (VII) | endogamy (what actually happened, per NCERT), patriliny (a descent rule): real and wrong | No: (VII) is written at `ans`; (VI) does not contain the word |
| s09 | One epic, one marriage: what may a historian write? | "It suggests polyandry may have been prevalent." = bank (XI) wording | "proves … common in early India" (hardening and over-generalising, guide §7.4); "only a story, shows nothing" (the second student's error): real and wrong | No: (XI) is written at `ans` |
| s11 | Which conclusion is yours? | "Thus, both views are one-sided." = bank closing | "second view more convincing" (counting piles); "both views are correct" (no stand): real and wrong | No: closing written at `ans`, its two follow-up sentences at `ok:` |

Asks sit on the evidence sort, the turn, two careful-word or rule points, and the conclusion, as guide §4 asks for an 8-mark two-view answer. The checks validate.json reports: 0 errors, 0 warnings; speech 8.6 min, inside 600 s.

## 6. Problems

The copy is complete and correct: every mark-earning line is present, word for word, in order, and the marks add up. Two problems are in the voice text (`dev`, which is what `voice.py` speaks). Voice is not recorded yet, so both are cheap to fix now. Each one makes Sir say a wrong word at a point that teaches the copy.

1. **end, say[2]: "Thus" is written as दस (das, "ten").** Sir's last instruction on the exam format would come out as "das ke saath apna stand do" ("give your stand with ten"). The word that opens the conclusion, which earns the last mark, would never be heard. Fix: in `end.say[2].dev` replace `और दस के साथ अपना स्टैंड दो।` with `और थस के साथ अपना स्टैंड दो।`. Keep `hi` and `en`.
2. **s04, say[2]: "though" is written as दो (do, "two").** The clip begins `दो,` ("two", which numbers point (II)) and then repeats `दो प्रैक्टिस में वेरिएशन्स थे`. A listener hears "two practice me variations the", so the qualifier of point (II) is lost. Fix: change `hi` to `Do, most ruling dynasties ne patriliny follow karne ka claim kiya, par practice me variations the.` and `dev` to `दो, मोस्ट रूलिंग डायनेस्टीज़ ने पैट्रिलिनी फ़ॉलो करने का क्लेम किया, पर प्रैक्टिस में वेरिएशन्स थे।`. Keep `en`.

Optional, does not block: in s11 say[1] and in the s11 "sec" nudge, Sir calls (V) to (XII) "aath points rule ko toot-te ya challenge hote" / "aath against chaar". Point (V) is the general turn (the influence was not all-pervasive), not a broken rule. "aath points dikhate hain ki texts ka asar har jagah nahi tha" would be more exact. The count of 8 is right.

Examiner verdict: FIX
1. end.say[2].dev: `दस के साथ` → `थस के साथ`, so the voice says "Thus", the word that opens the 1-mark conclusion.
2. s04.say[2]: `though` / `दो प्रैक्टिस` → `par` / `पर प्रैक्टिस`, so the qualifier of point (II) is not heard as "two".
