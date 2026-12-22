#!/usr/bin/env python3
"""Writes lesson.json for c12-bio-molecular-basis-01, reshaped for rules version 2 (teachers' review, 21 December 2026).
1 mark: at most 75 s of voice, 2 asks, the first within 20 s. The fork figure comes from fig_fork.svg (fig_fork.py).
usage: python3 lessons/biology/c12-bio-molecular-basis-01/make_lesson.py"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
def S(hi, dev, en): return {"hi": hi, "dev": dev, "en": en}
FORK = open(os.path.join(HERE, 'fig_fork.svg')).read().strip()
# two tap spots for the pick ask: one on each template strand, at the same height (the player rings each spot while the ask is open)
SPOTS = '<circle data-pick="L" cx="140" cy="480" r="9" fill="transparent"/><circle data-pick="R" cx="428" cy="480" r="9" fill="transparent"/>'
assert FORK.endswith('</svg>') and 'data-pick' not in FORK
FORK = FORK[:-len('</svg>')] + SPOTS + '</svg>'

OPTIONS = [
    "(A) Both Assertion (A) and Reason (R) are true and Reason (R) is the correct explanation of Assertion (A).",
    "(B) Both Assertion (A) and Reason (R) are true, but Reason (R) is not the correct explanation of Assertion (A).",
    "(C) Assertion (A) is true, but Reason (R) is false.",
    "(D) Assertion (A) is false, but Reason (R) is true.",
]

# ---------------- section 1: the question, and the one piece of R that decides the mark
s01 = {"id": "s01", "title": "Read A and R", "say": [
    S("Reason ki direction, three prime to five prime, fork par check karte hain.",
      "रीज़न की डायरेक्शन, थ्री प्राइम टू फ़ाइव प्राइम, फ़ोर्क पर चेक करते हैं।",
      "Let us check the Reason's direction, 3′→5′, on the fork."),
], "board": [
    {"at": 0, "type": "question", "label": "Competency-based question", "sub": "1 mark"},
    {"at": 0.3, "type": "mark", "target": "dir", "style": "highlight"},
]}

# ---------------- section 2: the fork. Ask 1 (within 20 s): only the two templates and their ends are on the figure.
# The student decides on which template synthesis is continuous: that needs the chapter (polymerisation only 5′→3′, strands anti-parallel).
# Nothing on the screen shows a direction of synthesis before the paper's MCQ is answered (the outsider test, rules v2 R7).
s02 = {"id": "s02", "title": "Which template: continuous?", "say": [
    S("Fork par do template strands hain, dono ke ends marked hain.",
      "फ़ोर्क पर दो टेम्पलेट स्ट्रैंड्स हैं, दोनों के एंड्स मार्क्ड हैं।",
      "The fork has two template strands, and the ends of both are marked."),
    S("Kis template par new strand continuous banega?",
      "किस टेम्पलेट पर न्यू स्ट्रैंड कंटिन्युअस बनेगा?",
      "On which template will the new strand be built continuously?"),
], "board": [
    {"at": 0, "type": "fig", "fig": "fork"},
    {"at": 0.3, "type": "show", "ids": ["tL", "tR"]},
    {"at": "ans", "type": "show", "ids": ["nsL", "nsR"]},
    {"at": "ok:1.0", "type": "show", "ids": ["tagC"]},
], "ask": {"kind": "pick", "device": "where-on-figure", "prompt": "Tap the template strand on which the new strand is built continuously", "xp": 10,
    "options": [
        {"v": "R", "t": "the right template strand", "say": [
            S("Is template ka lower end five prime hai; polymerase ki direction yaad karo, phir socho.",
              "इस टेम्पलेट का लोअर एंड फ़ाइव प्राइम है, पॉलिमरेज़ की डायरेक्शन याद करो, फिर सोचो।",
              "The lower end of this template is 5′; recall the direction of the polymerase, think again."),
        ]},
        {"v": "L", "t": "the left template strand", "ok": True, "say": [
            S("Sahi!", "सही!", "Right!"),
            S("Is template ki polarity three prime to five prime hai, isliye synthesis continuous.",
              "इस टेम्पलेट की पोलैरिटी थ्री प्राइम टू फ़ाइव प्राइम है, इसलिए सिंथेसिस कंटिन्युअस।",
              "This template has the polarity 3′→5′, so synthesis on it is continuous."),
        ]},
    ],
    "hint": [
        S("Polymerase new strand kis direction me banata hai?",
          "पॉलिमरेज़ न्यू स्ट्रैंड किस डायरेक्शन में बनाता है?",
          "In which direction does the polymerase build a new strand?"),
    ]}}

# ---------------- ask 2: the paper's own four options, with the paper's letters (rules v2, R3). Sir does not judge A or R first,
# and does not read A off the figure for the student (ask review 1, fix 2):
# the student does. The direction of synthesis appears on the figure only after the answer.
s03 = {"id": "s03", "title": "Mark the option", "say": [
    S("Fork par dono new strands dekho.",
      "फ़ोर्क पर दोनों न्यू स्ट्रैंड्स देखो।",
      "Look at the two new strands on the fork."),
    S("Ab A aur R dono ko khud judge karo.",
      "अब ए और आर, दोनों को ख़ुद जज करो।",
      "Now judge both A and R yourself."),
    S("To kaunsa option mark karoge?",
      "तो कौनसा ऑप्शन मार्क करोगे?",
      "So which option will you mark?"),
], "board": [
    # no A/R rows here (re-check fix 1): written under the answered card, they were never seen; the status line and the figure carry the verdict
    {"at": "ans", "type": "show", "ids": ["tagD", "ahL", "eL", "ahR", "eR"]},
    {"at": "ans", "type": "show", "ids": ["rOK", "rR"]},
    {"at": "ok:0.8", "type": "show", "ids": ["rX"]},
    {"at": "ok:1.3", "type": "status", "text": "A true · R has the direction reversed", "tone": "red"},
], "ask": {"kind": "mcq", "paper": True, "device": "next-step", "prompt": "Judge A and R: tap one of the 4", "xp": 10,
    "options": [
        {"v": "A", "t": OPTIONS[0], "say": [
            S("R ki direction check karo: polymerase nucleotide kis end par jodta hai, phir socho.",
              "आर की डायरेक्शन चेक करो, पॉलिमरेज़ न्यूक्लियोटाइड किस एंड पर जोड़ता है, फिर सोचो।",
              "Check R's direction: at which end does the polymerase add a nucleotide, think again."),
        ]},
        {"v": "B", "t": OPTIONS[1], "say": [
            S("Pehle dekho, R ki direction khud sahi hai ya nahi, phir socho.",
              "पहले देखो, आर की डायरेक्शन ख़ुद सही है या नहीं, फिर सोचो।",
              "First see whether R's direction is itself right, then think again."),
        ]},
        {"v": "C", "t": OPTIONS[2], "ok": True, "say": [
            S("Perfect!", "परफ़ेक्ट!", "Perfect!"),
            S("A true hai, par R me direction reversed hai.",
              "ए ट्रू है, पर आर में डायरेक्शन रिवर्स्ड है।",
              "A is true, but R has the direction reversed."),
        ]},
        {"v": "D", "t": OPTIONS[3], "say": [
            S("Fork ke right side par pieces bane hain, to A false nahi; phir socho.",
              "फ़ोर्क के राइट साइड पर पीसेज़ बने हैं, तो ए फ़ॉल्स नहीं, फिर सोचो।",
              "Pieces are made on the right side of the fork, so A is not false; think again."),
        ]},
    ],
    "hint": [
        S("A ko fork par dekho, R ko polymerase ki direction se milao.",
          "ए को फ़ोर्क पर देखो, आर को पॉलिमरेज़ की डायरेक्शन से मिलाओ।",
          "Check A on the fork; check R against the polymerase's direction."),
    ]}}

# ---------------- section 3: the exam answer, in points, the marked line last
s04 = {"id": "s04", "title": "Write this in the exam", "say": [
    S("Reason likho: DNA polymerase sirf five prime to three prime polymerise karta hai.",
      "रीज़न लिखो, डीएनए पॉलिमरेज़ सिर्फ़ फ़ाइव प्राइम टू थ्री प्राइम पॉलिमराइज़ करता है।",
      "Write the reason: DNA polymerase polymerises only 5′→3′."),
    S("Isi liye three prime to five prime template par synthesis continuous, doosre par discontinuous.",
      "इसी लिए, थ्री प्राइम टू फ़ाइव प्राइम टेम्पलेट पर सिंथेसिस कंटिन्युअस, दूसरे पर डिस्कंटिन्युअस।",
      "That is why synthesis is continuous on the 3′→5′ template and discontinuous on the other."),
    S("Discontinuous fragments ko DNA ligase join karta hai.",
      "डिस्कंटिन्युअस फ़्रैगमेंट्स को डीएनए लाइगेज़ जॉइन करता है।",
      "DNA ligase joins the discontinuous fragments."),
    S("Last line: option C, A true hai par R false; mark isi par hai.",
      "लास्ट लाइन, ऑप्शन सी, ए ट्रू है पर आर फ़ॉल्स, मार्क इसी पर है।",
      "The last line: option C, Assertion is true but Reason is false; the mark is on this line."),
], "board": [
    {"at": 0, "type": "fig", "fig": "fork"},
    {"at": 0.02, "type": "show", "ids": ["tL", "tR", "nsL", "nsR", "tagC", "tagD", "ahL", "eL", "ahR", "eR", "rOK", "rR", "rX"]},
    {"at": 0.45, "type": "point", "id": "p1", "head": "R is false: polymerisation is only 5′→3′",
     "text": "DNA polymerases catalyse polymerisation only in the 5′→3′ direction."},
    {"at": 1.5, "type": "point", "id": "p2", "head": "Continuous and discontinuous synthesis",
     "text": "Because of this, replication is continuous on the template with 3′→5′ polarity and discontinuous on the template with 5′→3′ polarity."},
    {"at": 2.4, "type": "show", "ids": ["lig"]},
    {"at": 2.6, "type": "point", "id": "p3", "head": "DNA ligase", "text": "The discontinuous fragments are later joined by DNA ligase."},
    {"at": 3.3, "type": "write", "wrap": True, "color": "green", "mark": "1",
     "text": "Correct option: (C) Assertion (A) is true, but Reason (R) is false."},
]}

L = {
    "id": "c12-bio-molecular-basis-01", "rules": 2, "class": 12, "subject": "Biology", "chapter": "Molecular Basis of Inheritance",
    "topic": "DNA replication: the replicating fork", "title": "Replicating fork: A and R", "marks": 1,
    "pattern": "misconception-check", "format": "assertion-reason",
    "source": {"label": "Competency-based question · teachers' bank"},
    "style": {"hook": "trap", "opening": "read-and-mark", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "exam-tip"},
    "question": {
        "text": "Assertion (A): Replication on one of the template strands of DNA is [[dis|discontinuous]].\nReason (R): DNA-dependent DNA polymerases catalyse polymerisation [[only|only]] in the [[dir|3′→5′ direction]].\nSelect the correct answer from the options given below:",
        "options": OPTIONS},
    "hook": {"title": "Class 12 · Molecular Basis of Inheritance · 1 mark",
             "text": "A is about a strand, R is about a direction. Judge both on the replicating fork."},
    "intro": [
        S("Is Assertion-Reason me A aur R dono ko fork par judge karenge.",
          "इस असर्शन-रीज़न में ए और आर, दोनों को फ़ोर्क पर जज करेंगे।",
          "In this Assertion-Reason we will judge both A and R on the fork."),
    ],
    "figures": {"fork": FORK},
    "sections": [
        {"id": "read", "title": "Read A and R", "scenes": [s01]},
        {"id": "fork", "title": "Check A and R on the fork", "scenes": [s02, s03]},
        {"id": "copy", "title": "Write this in the exam", "scenes": [s04]},
    ],
    "remember": ["Polymerisation: only 5′→3′", "In A–R, check every arrow and every “only”"],
    "words": [
        ["Template strand", "The parental strand of DNA on which a new strand is built.", "The fork has two: one on the left, one on the right."],
        ["Polarity", "The direction of a chain: one end is the 5′ end, the other the 3′ end.", "The ends of each template are marked on the fork."],
        ["Anti-parallel", "The two chains of DNA run in opposite directions.", "A new strand is anti-parallel to its template."],
        ["Polymerisation", "Joining nucleotides one after another into a chain.", "R is about the direction of polymerisation."],
        ["Replication fork", "The small opening of the DNA helix within which replication occurs.", "The figure in this lesson (NCERT Figure 5.8)."],
        ["DNA ligase", "The enzyme that joins the discontinuously synthesised fragments.", "It joins the pieces on the right template."],
    ],
    "end": {"title": "(C): A is true, R is false", "answer": True,
            "say": [
                S("Yaad rakho: polymerisation sirf five prime to three prime hota hai.",
                  "याद रखो, पॉलिमराइज़ेशन सिर्फ़ फ़ाइव प्राइम टू थ्री प्राइम होता है।",
                  "Remember: polymerisation happens only 5′→3′."),
                S("Assertion-Reason me har arrow aur har only check karo.",
                  "असर्शन-रीज़न में हर ऐरो, और हर ओनली चेक करो।",
                  "In Assertion-Reason, check every arrow and every 'only'."),
            ],
            "remember_at": [0.3, 1.3]},
}

if __name__ == '__main__':
    out = os.path.join(HERE, 'lesson.json')
    json.dump(L, open(out, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote', os.path.relpath(out))
