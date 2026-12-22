#!/usr/bin/env python3
"""Writes lesson.json for c12-pol-bipolarity-01 (rules version 2, reshaped after the teachers' review of 21 December 2026).
Run from anywhere: python3 make_lesson.py. The map is fig_map.svg, unchanged (drawn by fig_map.py)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
S = lambda hi, dev, en: {"hi": hi, "dev": dev, "en": en}
Q = json.load(open(os.path.join(D, 'question.json')))['question']
question = {"text": "Arrange the following in [[ord|chronological order]] and [[opt|choose the correct option]]:",
            "parts": Q["parts"], "options": Q["options"]}
assert question["text"].replace('[[ord|', '').replace('[[opt|', '').replace(']]', '') == Q["text"]

L = {
 "id": "c12-pol-bipolarity-01", "rules": 2, "class": 12, "subject": "Political Science", "chapter": "The End of Bipolarity",
 "topic": "Chronology: 1917 to 1991", "title": "Four events, oldest first", "marks": 1, "pattern": "direct-fact", "format": "mcq",
 "source": {"label": "Competency-based question · teachers' bank"},
 "style": {"hook": "predict", "opening": "given-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "recap-trap"},
 "question": question,
 "hook": {"title": "Class 12 · The End of Bipolarity · 1 mark",
          "text": "Four options that look alike. Put the events in order yourself, then match the option."},
 "intro": [S("Pehle chaaron events chronological order me lagao, phir option match karenge.",
             "पहले चारों इवेंट्स क्रोनोलॉजिकल ऑर्डर में लगाओ, फिर ऑप्शन मैच करेंगे।",
             "First put the four events in chronological order; then we match the option.")],
 "figures": {"map": open(os.path.join(D, 'fig_map.svg'), encoding='utf8').read().strip()},
 "sections": [
  {"id": "map", "title": "On the map", "scenes": [
   {"id": "s01", "title": "Moscow and Berlin",
    "say": [
     S("Map dekho: Moscow Soviet Union ka centre, aur East Berlin Soviet bloc me.",
       "मैप देखो, मॉस्को सोवियत यूनियन का सेंटर, और ईस्ट बर्लिन सोवियत ब्लॉक में।",
       "Look at the map: Moscow was the centre of the Soviet Union, and East Berlin was in the Soviet bloc.")],
    "board": [
     {"type": "fig", "fig": "map", "at": 0},
     {"type": "show", "ids": ["c_ussr", "lab_c_ussr"], "at": 0.15},
     {"type": "show", "ids": ["pin_moscow", "lab_moscow"], "at": 0.3},
     {"type": "show", "ids": ["c_east_europe", "lab_c_east_europe"], "at": 0.7},
     {"type": "show", "ids": ["pin_berlin", "lab_berlin"], "at": 0.8}]}]},
  {"id": "arrange", "title": "Arrange the four events", "scenes": [
   {"id": "s02", "title": "Oldest first",
    "say": [
     S("Chaaron events ko chronological order me lagana hai, oldest first.",
       "चारों इवेंट्स को क्रोनोलॉजिकल ऑर्डर में लगाना है, ओल्डेस्ट फ़र्स्ट।",
       "The four events go in chronological order, the oldest first."),
     S("Year yaad na aaye to socho: kaunsa event kiske bina ho nahi sakta?",
       "ईयर याद न आए तो सोचो, कौन सा इवेंट किसके बिना हो नहीं सकता?",
       "If a year does not come to mind, ask yourself: which event could not happen without which?")],
    "board": [
     {"type": "slots", "n": 4, "title": "Oldest first", "at": 0.35},
     {"type": "write", "wrap": True, "size": "sm", "color": "blue",
      "text": "Why (i) before (iii): under Gorbachev the Soviet Union did not intervene in East Europe.", "at": "ok:1.3"}],
    "ask": {"kind": "order", "device": "order-the-copy", "prompt": "Arrange the four events, oldest first", "xp": 15, "shuffle": [2, 0, 3, 1],
     "lines": [
      {"t": "(ii) Socialist Revolution in Russia"},
      {"t": "(i) Gorbachev became General Secretary", "say": [
        S("Event one padho: Communist Party ke General Secretary.",
          "इवेंट वन पढ़ो, कम्युनिस्ट पार्टी के जनरल सेक्रेटरी।",
          "Read event (i): General Secretary of the Communist Party."),
        S("Wo party power me kis event se aayi, phir socho.",
          "वो पार्टी पावर में किस इवेंट से आई, फिर सोचो।",
          "See which event brought that party to power; think again.")]},
      {"t": "(iii) fall of the Berlin Wall", "say": [
        S("Map yaad karo: Berlin Soviet bloc me tha.",
          "मैप याद करो, बर्लिन सोवियत ब्लॉक में था।",
          "Recall the map: Berlin was in the Soviet bloc."),
        S("Soviet control kiske time me weak hua, phir socho.",
          "सोवियत कंट्रोल किसके टाइम में वीक हुआ, फिर सोचो।",
          "See in whose time Soviet control weakened; think again.")]},
      {"t": "(iv) disintegration of the USSR", "say": [
        S("Disintegration is story ka end hai.",
          "डिसइंटीग्रेशन इस स्टोरी का एंड है।",
          "The disintegration is the end of this story."),
        S("Slots me isse pehle ke events abhi baaki hain, phir socho.",
          "स्लॉट्स में इससे पहले के इवेंट्स अभी बाकी हैं, फिर सोचो।",
          "The slots still need the events that come before it; think again.")]}],
     "ok_say": [
      S("Sahi!", "सही!", "Right!"),
      S("Gorbachev ke time Soviet Union ne intervene nahi kiya, tabhi Wall tooti.",
        "गोर्बाचोव के टाइम सोवियत यूनियन ने इंटरवीन नहीं किया, तभी वॉल टूटी।",
        "Under Gorbachev the Soviet Union did not intervene; only then was the Wall broken.")],
     "hint": [S("Wo event dhoondho jiske bina baaki teen ho nahi sakte the.",
                "वो इवेंट ढूँढो, जिसके बिना बाकी तीन हो नहीं सकते थे।",
                "Find the event without which the other three could not have happened.")]}}]},
  {"id": "option", "title": "Years, then the option", "scenes": [
   {"id": "s03", "title": "Match the option",
    "say": [
     S("Ab har event ke saath uska year likho: 1917, 1985.",
       "अब हर इवेंट के साथ उसका ईयर लिखो, उन्नीस सौ सत्रह, उन्नीस सौ पचासी।",
       "Now write each event with its year: 1917, 1985."),
     S("Phir November 1989, aur December 1991.",
       "फिर नवंबर उन्नीस सौ नवासी, और दिसंबर उन्नीस सौ इक्यानवे।",
       "Then November 1989, and December 1991."),
     S("Do options ke first aur last number same hain, to beech ka pair match karo.",
       "दो ऑप्शन्स के फ़र्स्ट और लास्ट नंबर सेम हैं, तो बीच का पेयर मैच करो।",
       "Two options have the same first and last number, so match the middle pair."),
     S("Hamara order option B hai: two, one, three, four.",
       "हमारा ऑर्डर ऑप्शन बी है, टू, वन, थ्री, फ़ोर।",
       "Our order is option (B): (ii), (i), (iii), (iv).")],
    "board": [
     {"type": "write", "size": "sm", "text": "(ii) Socialist Revolution in Russia (1917)", "at": 0.5},
     {"type": "write", "size": "sm", "wrap": True, "text": "(i) Gorbachev became General Secretary (1985)", "at": 0.85},
     {"type": "write", "size": "sm", "wrap": True, "text": "(iii) fall of the Berlin Wall (November 1989)", "at": 1.3},
     {"type": "write", "size": "sm", "wrap": True, "text": "(iv) disintegration of the USSR (December 1991)", "at": 1.8},
     {"type": "write", "size": "sm", "color": "red", "text": "Trap: two options share both ends", "at": 2.4},
     {"type": "write", "text": "Answer: (B) (ii), (i), (iii), (iv)", "color": "green", "mark": "1", "at": 3.3}]}]}],
 "remember": ["Gorbachev 1985 → the Wall November 1989", "Match the full string, not only its ends"],
 "words": [
  ["Chronological order", "The order in which events happened in time, the oldest first.", "The order the question asks for the four events."],
  ["USSR", "The Union of Soviet Socialist Republics, also called the Soviet Union.", "Event (iv) is its disintegration."],
  ["Communist Party", "The one party that ruled the Soviet Union.", "Event (i) is about the post at the head of this party."],
  ["General Secretary", "The head of the Communist Party of the Soviet Union.", "The post Mikhail Gorbachev took in event (i)."],
  ["Berlin Wall", "The wall that separated East Berlin from West Berlin.", "Event (iii) is the day the people broke it."],
  ["Disintegration", "Breaking up into parts: the Soviet Union was disbanded and its republics became separate countries.", "Event (iv)."]],
 "end": {"title": "Gorbachev first, then the Wall", "answer": True, "remember_at": [0.4, 1.3],
  "say": [
   S("Yaad rakho: Gorbachev pehle, Wall uske baad.", "याद रखो, गोर्बाचोव पहले, वॉल उसके बाद।", "Remember: Gorbachev first, the Wall after him."),
   S("Aur option ki poori string match karo, sirf ends nahi.", "और ऑप्शन की पूरी स्ट्रिंग मैच करो, सिर्फ़ एंड्स नहीं।", "And match the full string of the option, not only its ends.")]}
}
json.dump(L, open(os.path.join(D, 'lesson.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('written', L['id'])
