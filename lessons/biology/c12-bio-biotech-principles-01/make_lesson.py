#!/usr/bin/env python3
"""Writes lesson.json for c12-bio-biotech-principles-01 (rules version 2) from the plan, with the two computed figures.

usage: python3 make_lesson.py        writes lesson.json beside this file and prints the word budget
Standard library only."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fig_ecori

def S(hi, dev, en): return {"hi": hi, "dev": dev, "en": en}

INTRO = [S("Board 2026, 2 marks: part (a) in do strands ka naam poochta hai.",
           "बोर्ड ट्वेंटी ट्वेंटी सिक्स, टू मार्क्स: पार्ट ए, इन दो स्ट्रैंड्स का नाम पूछता है।",
           "Board 2026, 2 marks: part (a) asks the name of these two strands.")]

# The three sequences of ask 1, checked here. Each tile is an upper strand, 5′→3′; its partner strand is the complement,
# and the partner read from its own 5′ end is the complement read backwards.
COMP = {"A": "T", "T": "A", "G": "C", "C": "G"}
def partner(seq): return "".join(COMP[b] for b in seq)[::-1]          # the partner strand, read 5′→3′
OPT_OK, OPT_MIRROR, OPT_REPEAT = "AAGCTT", "GATTAG", "GAAGAA"
assert partner(fig_ecori.TOP) == fig_ecori.TOP                        # the question's own site
assert partner(OPT_OK) == OPT_OK                                      # another such sequence
assert OPT_MIRROR[::-1] == OPT_MIRROR and partner(OPT_MIRROR) == "CTAATC" != OPT_MIRROR   # one strand read backwards: the trap
assert OPT_REPEAT[:3] == OPT_REPEAT[3:] and partner(OPT_REPEAT) == "TTCTTC" != OPT_REPEAT  # a repeat

# ------------------------------------------------------------------ part (a)
s01 = {
 "id": "s01", "title": "Where the name comes from",
 "say": [
  S("Naam dono strands padhkar hi milta hai.",
    "नाम, दोनों स्ट्रैंड्स पढ़कर ही मिलता है।",
    "The name comes only from reading both strands."),
 ],
 "board": [
  {"at": 0, "type": "question", "label": "Board 2026 · 57/1/1 · Q19", "sub": "2 marks"},
  {"at": 0, "type": "fig", "fig": "strands"},
  {"at": 0.2, "type": "mark", "target": "name", "style": "highlight"},
  {"at": 0.5, "type": "mark", "target": "up", "style": "underline"},
  {"at": 0.7, "type": "mark", "target": "low", "style": "underline"},
 ],
}

# Ask 1 needs the chapter: what "such sequences" are (the same on both strands, each read 5′→3′), base pairing to build the
# partner strand, and that the partner is read from its own 5′ end. Nothing about the test is written before the ask.
# The wrong tiles are the real mistakes: one strand that reads the same backwards (the MALAYALAM idea), and a repeat.
s02 = {
 "id": "s02", "title": "Another such sequence",
 "say": [
  S("Ab teen naye sequences; har ek ka sirf upper strand diya hai.",
    "अब तीन नए सीक्वेंसेज़; हर एक का सिर्फ़ अपर स्ट्रैंड दिया है।",
    "Now three new sequences; only the upper strand of each is given."),
  S("Kaunsa aisa hi sequence hai?", "कौनसा ऐसा ही सीक्वेंस है?", "Which one is another such sequence?"),
 ],
 "board": [
  {"at": "ok:1.2", "type": "row", "label": "AAGCTT: partner strand, 5′→3′", "text": "AAGCTT", "tone": "alt"},
 ],
 "ask": {
  "kind": "tiles", "device": "compute", "xp": 10,
  "prompt": "Which is another such sequence? Tap one of 3 (upper strand, 5′→3′).",
  "options": [
   {"v": "mirror", "t": OPT_MIRROR, "say": [
     S("Ye ek hi strand par backwards same hai; test dono strands par hota hai, phir socho.",
       "ये एक ही स्ट्रैंड पर बैकवर्ड्स सेम है; टेस्ट दोनों स्ट्रैंड्स पर होता है, फिर सोचो।",
       "This reads the same backwards on one strand; the test is on both strands; think again.")]},
   {"v": "ok", "t": OPT_OK, "ok": True, "say": [
     S("Sahi!", "सही!", "Right!"),
     S("Iska partner strand bhi five prime se bilkul yahi padhta hai.",
       "इसका पार्टनर स्ट्रैंड भी, फ़ाइव प्राइम से बिल्कुल यही पढ़ता है।",
       "Its partner strand, read from its 5′ end, gives exactly the same.")]},
   {"v": "repeat", "t": OPT_REPEAT, "say": [
     S("Ye sirf repeat hai; partner strand banao, use five prime se padho, phir socho.",
       "ये सिर्फ़ रिपीट है; पार्टनर स्ट्रैंड बनाओ, उसे फ़ाइव प्राइम से पढ़ो, फिर सोचो।",
       "This is only a repeat; build the partner strand and read it from its 5′ end; think again.")]},
  ],
  "hint": [S("Partner strand banao, phir use uske five prime end se padho.",
             "पार्टनर स्ट्रैंड बनाओ, फिर उसे उसके फ़ाइव प्राइम एंड से पढ़ो।",
             "Build the partner strand, then read it from its own 5′ end.")],
 },
}

s03 = {
 "id": "s03", "title": "Name it, name the enzyme",
 "say": [
  S("Ab question ki site: lower strand bhi apne five prime se yahi padhta hai.",
    "अब क्वेश्चन की साइट: लोअर स्ट्रैंड भी, अपने फ़ाइव प्राइम से यही पढ़ता है।",
    "Now the question's site: the lower strand, from its own 5′ end, reads the same."),
  S("Isliye ye palindromic sequence hai: dono strands par same orientation me same.",
    "इसलिए ये पैलिंड्रोमिक सीक्वेंस है: दोनों स्ट्रैंड्स पर, सेम ओरिएंटेशन में, सेम।",
    "So this is a palindromic sequence: the same on both strands in the same orientation."),
  S("Ek hi strand ko backwards padhna, MALAYALAM ki tarah, test nahi hai.",
    "एक ही स्ट्रैंड को बैकवर्ड्स पढ़ना, मलयालम की तरह, टेस्ट नहीं है।",
    "Reading one strand backwards, like the word MALAYALAM, is not the test."),
  S("Ise restriction endonuclease recognise karta hai; is site ka enzyme EcoRI hai.",
    "इसे रेस्ट्रिक्शन एंडोन्यूक्लिएज़ रेकग्नाइज़ करता है; इस साइट का एंज़ाइम ईको आर वन है।",
    "A restriction endonuclease recognises it; the enzyme for this site is EcoRI."),
 ],
 "board": [
  {"at": 0.2, "type": "show", "ids": ["arrU", "labU"]},
  {"at": 0.45, "type": "show", "ids": ["arrL", "end5"]},
  {"at": 0.5, "type": "row", "label": "Upper strand, 5′→3′", "text": "GAATTC"},
  {"at": 0.75, "type": "row", "label": "Lower strand, 5′→3′", "text": "GAATTC", "tone": "alt"},
  {"at": 1.2, "type": "point", "n": "(a)", "head": "Palindromic sequences", "mark": "½",
   "text": "The sequence of base pairs reads the same on the two strands when the orientation of reading is kept the same."},
  {"at": 2.3, "type": "write", "text": "Trap: not one strand read backwards", "color": "red"},
  {"at": 3.2, "type": "mark", "target": "enz", "style": "highlight"},
  {"at": 3.35, "type": "point", "head": "Restriction endonuclease (EcoRI)", "mark": "½",
   "text": "It recognises this specific palindromic nucleotide sequence in the DNA."},
 ],
}

# ------------------------------------------------------------------ part (b)
# Ask 2 needs the chapter: where EcoRI cuts (between G and A) and that the two cuts lie between the same two bases on the
# opposite strands, a little away from the centre. Neither the real cut nor the rule is on the screen before the ask.
s04 = {
 "id": "s04", "title": "Riya or Aman?",
 "say": [
  S("Part (b): EcoRI DNA ki length inspect karta hai, phir recognition sequence par bind hota hai.",
    "पार्ट बी: ईको आर वन, डी एन ए की लेंथ इंस्पेक्ट करता है, फिर रेकग्निशन सीक्वेंस पर बाइंड होता है।",
    "Part (b): EcoRI inspects the length of the DNA, then binds to its recognition sequence."),
  S("Phir ye dono strands ko cut karta hai.",
    "फिर ये दोनों स्ट्रैंड्स को कट करता है।",
    "Then it cuts both strands."),
  S("Do students, Riya aur Aman, ne cuts aise likhe: kiske cuts sahi hain?",
    "दो स्टूडेंट्स, रिया और अमन, ने कट्स ऐसे लिखे: किसके कट्स सही हैं?",
    "Two students, Riya and Aman, wrote the cuts like this: whose cuts are right?"),
 ],
 "board": [
  {"at": 0, "type": "fig", "fig": "cut"},
  {"at": 0.22, "type": "show", "ids": ["scan"]},
  {"at": 0.25, "type": "status", "text": "Inspecting the length of the DNA", "tone": "blue"},
  {"at": 0.62, "type": "swap", "hide": ["scan"], "show": ["enz"]},
  {"at": 0.66, "type": "status", "text": "EcoRI binds to its recognition sequence", "tone": "blue"},
  {"at": 2.05, "type": "show", "ids": ["cutR"]},
  {"at": 2.1, "type": "show", "ids": ["cutA"]},
  {"at": 2.15, "type": "students", "students": [                     # written last, so the board brings it into view for the ask
     {"name": "Riya", "lines": ["5′– G | AATTC –3′", "3′– C | TTAAG –5′"]},
     {"name": "Aman", "lines": ["5′– GAA | TTC –3′", "3′– CTT | AAG –5′"]}]},
  {"at": "ok:1.1", "type": "swap", "hide": ["cutR", "cutA"], "show": ["cutU", "cutL"]},
  {"at": "ok:1.3", "type": "status", "text": "Each strand is cut between G and A", "tone": "green"},
  {"at": "ok:1.45", "type": "write", "text": "5′– G | AATTC –3′", "color": "green"},
  {"at": "ok:1.75", "type": "write", "text": "3′– CTTAA | G –5′", "color": "green"},
 ],
 "ask": {
  "kind": "two", "device": "compare-answers", "prompt": "Whose cuts are EcoRI’s cuts? Tap Riya, Aman or Neither.", "xp": 15,
  "options": [
   {"v": "riya", "t": "Riya", "say": [
     S("Riya ka upper cut theek hai; lower cut ke dono taraf kaunse bases hain, phir socho.",
       "रिया का अपर कट ठीक है; लोअर कट के दोनों तरफ़ कौनसे बेसेज़ हैं, फिर सोचो।",
       "Riya's upper cut is fine; which bases lie on the two sides of her lower cut; think again.")]},
   {"v": "aman", "t": "Aman", "say": [
     S("Aman ke cuts centre par hain; EcoRI centre se thoda door cut karta hai, phir socho.",
       "अमन के कट्स सेंटर पर हैं; ईको आर वन, सेंटर से थोड़ा दूर कट करता है, फिर सोचो।",
       "Aman's cuts are at the centre; EcoRI cuts a little away from the centre; think again.")]},
   {"v": "ok", "t": "Neither", "ok": True, "say": [
     S("Sahi pakda!", "सही पकड़ा!", "Well caught!"),
     S("EcoRI dono strands ko G aur A ke beech hi cut karta hai.",
       "ईको आर वन, दोनों स्ट्रैंड्स को, जी और ए के बीच ही कट करता है।",
       "EcoRI cuts both strands only between G and A.")]},
  ],
  "hint": [S("Har cut ke dono taraf wale bases dekho, dono strands par.",
             "हर कट के दोनों तरफ़ वाले बेसेज़ देखो, दोनों स्ट्रैंड्स पर।",
             "Look at the bases on the two sides of each cut, on both strands.")],
 },
}

s05 = {
 "id": "s05", "title": "Sticky ends, then the answer",
 "say": [
  S("Rule: cut centre se thoda door, par dono strands par same two bases ke beech.",
    "रूल: कट सेंटर से थोड़ा दूर, पर दोनों स्ट्रैंड्स पर, सेम टू बेसेज़ के बीच।",
    "The rule: the cut is a little away from the centre, but between the same two bases on both strands."),
  S("Isiliye pieces separate hote hain to overhanging stretches bachte hain: yahi sticky ends hain.",
    "इसीलिए पीसेज़ सेपरेट होते हैं, तो ओवरहैंगिंग स्ट्रेचेज़ बचते हैं: यही स्टिकी एंड्स हैं।",
    "That is why overhanging stretches are left when the pieces separate: these are the sticky ends."),
  S("Part (b) ka first point: enzyme length inspect karke recognition sequence par bind karta hai.",
    "पार्ट बी का फ़र्स्ट पॉइंट: एंज़ाइम लेंथ इंस्पेक्ट करके, रेकग्निशन सीक्वेंस पर बाइंड करता है।",
    "The first point of part (b): the enzyme inspects the length and binds to its recognition sequence."),
  S("Second point: ye dono strands ke sugar-phosphate backbones cut karta hai, aur sticky ends chhodta hai.",
    "सेकंड पॉइंट: ये दोनों स्ट्रैंड्स के शुगर फ़ॉस्फ़ेट बैकबोन्स कट करता है, और स्टिकी एंड्स छोड़ता है।",
    "The second point: it cuts the sugar-phosphate backbones of both strands and leaves sticky ends."),
 ],
 "board": [
  {"at": 0, "type": "heading", "text": "Why sticky ends form"},
  {"at": 0.3, "type": "write", "color": "blue", "wrap": True,
   "text": "Rule: cut a little away from the centre, between the same two bases on the opposite strands"},
  {"at": 1.15, "type": "swap", "hide": ["joined", "enz", "cutU", "cutL"], "show": ["apart"]},
  {"at": 1.45, "type": "show", "ids": ["st1"]},
  {"at": 1.55, "type": "show", "ids": ["st2"]},
  {"at": 1.7, "type": "status", "text": "Overhanging stretches: sticky ends", "tone": "green"},
  {"at": 2.3, "type": "point", "n": "(b)", "head": "Recognition sequence", "mark": "½",
   "text": "The enzyme inspects the length of a DNA sequence and binds to its recognition sequence."},
  {"at": 3.2, "type": "point", "head": "Sticky ends", "mark": "½",
   "text": "It cuts each of the two strands at specific points in their sugar-phosphate backbones and leaves sticky ends."},
 ],
}

LESSON = {
 "id": "c12-bio-biotech-principles-01",
 "class": 12, "subject": "Biology", "chapter": "Biotechnology: Principles and Processes",
 "topic": "Restriction enzymes and palindromic sequences",
 "title": "Two strands: name them, find the cuts",
 "marks": 2,
 "pattern": "identify-from-case", "format": "case",
 "source": {"board": "CBSE", "year": 2026, "paper": "57/1/1", "qno": 19},      # the bank: "Board 2026, 57/1/1 Q19"
 "rules": 2,
 "style": {"hook": "predict", "opening": "predict-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "next-topic-link"},
 "question": {
  "text": "Study the sequence of bases in a DNA molecule that is shown below and answer the questions.\n[[up|5′ – GAATTC – 3′]]\n[[low|3′ – CTTAAG – 5′]]",
  "parts": [
   "(a) [[name|What are such sequences called?]] [[enz|Name the enzyme]] used that recognises such nucleotide sequences.",
   "(b) [[how|How do these enzymes function?]]",
  ],
 },
 "parts": [
  {"key": "a", "label": "(a)", "title": "Name the sequence and the enzyme", "marks": 1},
  {"key": "b", "label": "(b)", "title": "How the enzyme works", "marks": 1,
   "carry": ["From (a): palindromic sequence; enzyme EcoRI"],
   "say": [S("Part (a) se: ye palindromic sequence hai, aur ise EcoRI recognise karta hai.",
             "पार्ट ए से, ये पैलिंड्रोमिक सीक्वेंस है, और इसे ईको आर वन रेकग्नाइज़ करता है।",
             "From part (a): this is a palindromic sequence, and EcoRI recognises it.")]},
 ],
 "hook": {"title": "Class 12 · Biotechnology: Principles and Processes · 2 marks",
          "text": "Two strands, one name. Predict first: which other sequence earns the same name?"},
 "intro": INTRO,
 "figures": fig_ecori.FIGS,
 "sections": [
  {"id": "read", "title": "(a) Read both strands", "part": "a", "scenes": [s01, s02, s03]},
  {"id": "cut", "title": "(b) Where EcoRI cuts", "part": "b", "scenes": [s04, s05]},
 ],
 "remember": ["Palindrome: same on both strands, 5′→3′", "Cut between the same two bases: sticky ends"],
 "words": [
  ["palindromic sequence", "A sequence of base pairs that reads the same on the two strands when the orientation of reading is kept the same.", "The six base pairs printed in the question."],
  ["restriction endonuclease", "An enzyme that recognises a specific sequence and makes cuts at specific positions within the DNA.", "EcoRI is the one for this site."],
  ["recognition sequence", "The specific base sequence that a restriction enzyme recognises and binds to.", "Part (b): the enzyme binds here before it cuts."],
  ["sticky ends", "Overhanging single-stranded stretches left on each strand after the cut.", "Part (b) ends with them."],
  ["sugar-phosphate backbone", "The chain of sugars and phosphates that holds the bases of one strand together.", "The enzyme cuts each strand here."],
 ],
 "end": {
  "title": "Palindrome, EcoRI and sticky ends",
  "card": "Next: DNA ligase joins the sticky ends.", "card_at": 1.6,
  "answer": True,
  "say": [
   S("Palindrome dono strands par five prime se three prime check karo.",
     "पैलिंड्रोम दोनों स्ट्रैंड्स पर, फ़ाइव प्राइम से थ्री प्राइम चेक करो।",
     "Check a palindrome on both strands, each read from its 5′ end to its 3′ end."),
   S("Same two bases ke beech cut se sticky ends bante hain.",
     "सेम टू बेसेज़ के बीच कट से स्टिकी एंड्स बनते हैं।",
     "A cut between the same two bases gives sticky ends."),
  ],
  "remember_at": [0.4, 1.25],
 },
}

def words(say): return sum(len(s["hi"].split()) for s in say)

if __name__ == "__main__":
    json.dump(LESSON, open(os.path.join(HERE, "lesson.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
    def okw(sc): a = sc["ask"]; return words(a.get("ok_say") or next(o["say"] for o in a["options"] if o.get("ok")))
    W = {"intro": words(INTRO), "s01": words(s01["say"]), "s02": words(s02["say"]), "s02_ok": okw(s02), "s03": words(s03["say"]),
         "s04": words(s04["say"]), "s04_ok": okw(s04), "s05": words(s05["say"]), "end": words(LESSON["end"]["say"])}
    total = sum(W.values()); sec = lambda *k: sum(W[x] for x in k) / 2.6
    print(" · ".join(f"{k} {n}" for k, n in W.items()))
    print(f"main path {total} words = {total / 2.6:.0f} s of 120 s · first ask at {sec('intro', 's01', 's02'):.1f} s of 20 s · "
          f"ask 1 to ask 2 {sec('s02_ok', 's03', 's04'):.1f} s of 45 s · after ask 2 {sec('s04_ok', 's05', 'end'):.1f} s of 45 s · end {sec('end'):.1f} s of 10 s")
    for sc in (s01, s02, s03, s04, s05):
        for s in sc["say"]: assert len(s["hi"].split()) <= 16, s["hi"]
    print("wrote lesson.json")
