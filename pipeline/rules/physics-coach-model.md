# The reference: how the company's physics coach lessons work

All 282 physics coach concept lessons were read in December 2026 (their JSON, not the app). Our lessons match their board behaviour and bridging, and keep our own interactions. Use this page when planning; quote patterns, not sentences.

## Their structure (every lesson, one template)

1. **Open** (about 4 sentences): reassure or hook, name the 1 or 2 concepts, "To chalo, ise saath me dekhte hain."
2. **Concept** on one figure, for about 100 s: start from something known ("Tum jaante ho…"), a rhetorical question, the answer shown on the figure, a mini example ("Jaise…"), then "Yahi chaabi hai ki…", then a what-if check ("Chalo, ek question ka answer do: …").
3. **"Yahi question"** divider. The concept figure goes away; the question is read line by line. The student taps the values and matches Given / Asked.
4. **"Kya … ka koi seedha formula hai?"**, then the working, with tell / number / true-false / mcq asks, ending "yaani option X!".
5. **"Ek bachche ka answer … aaya, galti kis line me hai?"**, then "sahi line kya hogi?".
6. **Wrong options one by one** ("Kaunsi galti, kaunsa option").
7. **Close:**
   - "Dekha? Ye question tumne khud solve kiya."
   - "Ek baar mila ke dekho: …" (an independent check)
   - "Agar … aaya tha, to …"
   - "Tarika:" in 2 or 3 steps
   - "Chalo, ab same type ka ek question khud try karo!"

## Numbers

| Measure | Value |
|---|---|
| Scenes | median 17 |
| Speech | 385 s |
| Asks | 7 (43% of scenes); the first at about 2 minutes |
| Between asks | about 23 s, 4 sentences |
| Board items | 40 per lesson, 2 to 3 per scene, about 6 s apart |
| Items landing mid-sentence | 66% (on the word) |
| Items ever removed | 4%: the concept figure when the question starts, or a substituted line swapped for its cancelled form. Text is never erased. |

## What we copy

- One board that only grows, with sections.
- Items revealed on the word Sir says.
- A figure changed by swapping parts, a part pulsing when mentioned again.
- The bridging moves (recall, bank-and-point-ahead, next step, pre-empt a doubt, caution).
- Two-beat praise (word + reason).
- Wrong-answer nudges that never give the answer.
- An independent check at the end.
- "Ise equation (1) maan lo".

## What we do differently (on purpose)

| Physics coach | Ours |
|---|---|
| Dark board | White board with coloured pens |
| Separate concept part with its own figure | We teach the concept inside the question |
| Ends with each wrong option explained and "Tarika" | We end with the exam-writing sheet and a 2-to-3-point recap. You may add a short "wrong options" part for MCQ-type PYQs |
| Asks are mostly mcq / number / true-false / tap values | We also use slider, drag-style figure picks, catch-what-Sir-missed and examiner role-play. Vary them; never all the same |
| Many lessons open with the same line | We vary openings and hooks per lesson (`compare.py` checks this) |

## Where they are

S3 bucket `mldatabasestage`, prefix `physics-coach/questions/<uuid>/concept/<version>/lesson.json`. It is read-only, with `AWS_DEFAULT_REGION=ap-south-1`. If `aws` says the session expired, the user runs `aws login --region ap-south-1`.

17 are ray optics, for example:
- `pyq-0211` biconvex lens power
- `pyq-0219` critical angle from speeds
- `pyq-0029` two lenses

None teaches a single convex lens by ray diagram, and none is about curved mirrors.
