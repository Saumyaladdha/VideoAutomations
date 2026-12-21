---
description: Show where every physics lesson is in the pipeline and what to do next.
---
For every folder in `lessons/`, read `status.json` and `review.md` (the last `Verdict:` and `Video verdict:` lines), and check `output/catalog.json` (video number and folder).

Print one table: id, class, chapter, the last step done, the next step, and a note (e.g. "review: FIX round 2", "voice: quota").

Then print the voice requests used today, from `~/.config/physics-pipeline/tts-count.json`. Print only the count, never the key.

End with the exact commands to continue.
