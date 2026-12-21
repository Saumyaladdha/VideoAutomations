# Lines every lesson shares

`lesson.json` here is not a lesson: it lists the few spoken lines that are the same in every lesson
(the "check your copy" screen, the fallback nudges when an ask has no hint of its own, the part check).
They are recorded once: `python3 pipeline/steps/step06_voice/voice.py pipeline/voice-common`.
`build.py` adds their words, lengths and audio to every lesson it builds. A lesson's own clip with the same id wins.
