#!/usr/bin/env python3
"""Writes lesson.json for c12-bst-nature-of-mgmt-03 (sentences kept as (hi, dev, en) tuples so the three languages stay in step).

Reshaped for rules version 2 on 21 December 2026 (pipeline/rules/teacher-review.md): 5 asks for 6 marks, the first within 20 s,
short feedback. Outsider test: the diary pick became a keyword ask (one by one or simultaneously). The copy is the teachers' model answer, word for word.
usage: python3 make_lesson.py lesson.json"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig_mgmt import FIGS

def S(*rows): return [{"hi": h, "dev": d, "en": e} for h, d, e in rows]

# The copy: each point is the teachers' model answer, word for word (question.json: text + then), as ONE block that carries the bank's 2 marks,
# so the end board's "Model answer" (it shows the marked blocks) is the complete answer. Sir's keyword is underlined.
POINT = {
 "i": "An organisation has a set of basic goals, which are the reason for its existence. Management __unites the efforts__ of different individuals to achieve these goals. Its success is judged by how far the goals are achieved. Example: a company aiming to sell 5,000 heaters in winter plans, organises and directs all its efforts towards this target.",
 "ii": "Management is a series of functions (planning, organising, staffing, directing and controlling) performed by all managers, again and again, as long as the organisation exists. A manager performs these functions __simultaneously__, not one after another and then stops. Example: a manager may plan next month's production in the morning, recruit staff in the afternoon and check today's output in the evening.",
 "iii": "The activities of management are __common to all organisations__, whether economic, social or political, big or small, in any country. A school, a hospital, a political party and a business firm all need management. The basic functions are the same everywhere; only the way they are carried out differs with culture and conditions.",
}

THINK_CHECK = ("Kaam check kab hota hai, phir socho.",
               "काम चेक कब होता है, फिर सोचो।",
               "See when the work is checked, and think again.")

L = {
 "id": "c12-bst-nature-of-mgmt-03",
 "rules": 2,
 "class": 12,
 "subject": "Business Studies",
 "chapter": "Nature and Significance of Management",
 "topic": "Characteristics of management",
 "title": "Explain three characteristics",
 "marks": 6,
 "pattern": "definition-or-statement",
 "format": "points",
 "source": {"label": "Competency-based question · teachers' bank"},
 "style": {"hook": "trap", "opening": "read-and-mark", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "real-life-link"},
 "question": {
  "text": "[[exp|Explain]] [[fol|the following]] characteristics of management :",
  "parts": ["(i) Management is a goal-oriented process", "(ii) Management is a continuous process", "(iii) Management is all pervasive"],
 },
 "hook": {"title": "Class 12 · Nature and Significance of Management · 6 marks",
          "text": "The three headings are already printed in the question. One word decides where the 6 marks are."},
 "parts": [{"key": "i", "label": "(i)", "title": "Goal-oriented process", "marks": 2},
           {"key": "ii", "label": "(ii)", "title": "Continuous process", "marks": 2},
           {"key": "iii", "label": "(iii)", "title": "All pervasive", "marks": 2}],
 "intro": S(
  ("Headings print hain; marks neeche ki lines ke hain.",
   "हेडिंग्स प्रिंट हैं, मार्क्स नीचे की लाइन्स के हैं।",
   "The headings are printed; the marks are for the lines under them."),
 ),
 "figures": {k: FIGS[k] for k in ("copy", "goal", "day", "orgs", "world")},
 "sections": [
  # ------------------------------------------------------------ the word "Explain"
  {"id": "read", "title": "Where the 2 marks sit", "scenes": [
   {"id": "s01", "title": "Where the 2 marks sit",
    "say": S(
     ("Explain matlab heading ke neeche do teen lines, ek example.",
      "एक्सप्लेन मतलब हेडिंग के नीचे दो तीन लाइन्स, एक एग्ज़ाम्पल।",
      "'Explain' means two or three lines and an example under each heading."),
    ),
    "board": [
     {"type": "question", "label": "Competency-based", "sub": "6 marks", "at": 0},
     {"type": "mark", "target": "exp", "style": "highlight", "at": 0.08},
     {"type": "fig", "fig": "copy", "at": 0.15},
     {"type": "show", "ids": ["head"], "at": 0.35},
     {"type": "show", "ids": ["sent"], "at": 0.6},
     {"type": "show", "ids": ["ex"], "at": 0.82},
     {"type": "show", "ids": ["mk"], "at": 0.95},
    ]},
  ]},
  # ------------------------------------------------------------ (i) goal-oriented
  {"id": "goal", "title": "(i) Goal-oriented", "part": "i", "scenes": [
   {"id": "s02", "title": "What management does",
    "say": S(
     ("Pehla point, goal-oriented: company basic goals ke liye hi bani hai.",
      "पहला पॉइंट, गोल ओरिएंटेड, कंपनी बेसिक गोल्स के लिए ही बनी है।",
      "The first point, goal-oriented: the company exists for its basic goals."),
     ("In goals ke liye management kya karta hai?",
      "इन गोल्स के लिए मैनेजमेंट क्या करता है?",
      "What does management do for these goals?"),
    ),
    "board": [
     {"type": "fig", "fig": "goal", "at": 0.1},
     {"type": "show", "ids": ["tgt"], "at": 0.5},
     {"type": "pulse", "ids": ["tgt"], "at": 1.3},
     {"type": "show", "ids": ["ppl", "sc"], "at": "ans"},
     {"type": "swap", "hide": ["sc"], "show": ["un"], "at": "ok:1.5"},
    ],
    "ask": {"kind": "mcq", "device": "why", "prompt": "What does management do for the organisation's goals?", "xp": 10,
     "options": [
      {"v": "set", "t": "Sets the organisation's goals", "say": S(
       ("Goals to organisation ke pehle se hain.",
        "गोल्स तो ऑर्गनाइज़ेशन के पहले से हैं।",
        "The organisation already has its goals."),
       ("Management in goals ke liye kya karta hai, phir socho.",
        "मैनेजमेंट इन गोल्स के लिए क्या करता है, फिर सोचो।",
        "Ask what management does for these goals, and think again."))},
      {"v": "unite", "t": "Unites the efforts of different individuals towards them", "ok": True, "say": S(
       ("Bilkul!", "बिल्कुल!", "Exactly!"),
       ("Sabki direction alag thi; management efforts ko unite karta hai.",
        "सबकी डायरेक्शन अलग थी, मैनेजमेंट एफ़र्ट्स को यूनाइट करता है।",
        "Everyone was pulling a different way; management unites the efforts."))},
     ],
     "hint": S(
      ("Organisation me bahut log hain, par goals wahi hain.",
       "ऑर्गनाइज़ेशन में बहुत लोग हैं, पर गोल्स वही हैं।",
       "An organisation has many people, but the goals are the same ones.")),
    }},
   {"id": "s03", "title": "Write point (i)",
    "say": S(
     ("Ab poora point copy par likho; keyword hai unites the efforts.",
      "अब पूरा पॉइंट कॉपी पर लिखो, कीवर्ड है यूनाइट्स दि एफ़र्ट्स।",
      "Now write the whole point in your copy; the keyword is 'unites the efforts'."),
     ("Success isi se judge hogi ki goals kitne achieve hue.",
      "सक्सेस इसी से जज होगी कि गोल्स कितने अचीव हुए।",
      "Success is judged by how far the goals are achieved."),
     ("Example me manager Meera ki company: paanch hazaar heaters, is winter.",
      "एग्ज़ाम्पल में मैनेजर मीरा की कंपनी, पाँच हज़ार हीटर्स, इस विंटर।",
      "The example is manager Meera's company: 5,000 heaters this winter."),
     ("Wo plan, organise aur direct karti hai, saare efforts isi target ki taraf.",
      "वो प्लान, ऑर्गनाइज़ और डायरेक्ट करती है, सारे एफ़र्ट्स इसी टारगेट की तरफ़।",
      "It plans, organises and directs all its efforts towards this target."),
    ),
    "board": [
     {"type": "heading", "text": "The exam answer", "at": 0.1},
     {"type": "point", "n": "(i)", "head": "Management is a goal-oriented process", "mark": "2", "text": POINT["i"], "at": 0.25},
     {"type": "pulse", "ids": ["un"], "at": 0.75},
     {"type": "show", "ids": ["bar"], "at": 1.3},
     {"type": "show", "ids": ["hx"], "at": 2.45},
     {"type": "pulse", "ids": ["tgt"], "at": 2.75},
     {"type": "pulse", "ids": ["un"], "at": 3.6},
    ]},
  ]},
  # ------------------------------------------------------------ (ii) continuous
  {"id": "cont", "title": "(ii) Continuous", "part": "ii", "scenes": [
   {"id": "s04", "title": "Five functions",
    "say": S(
     ("Doosra point, continuous: management ek series of functions hai.",
      "दूसरा पॉइंट, कंटीन्यूअस, मैनेजमेंट एक सीरीज़ ऑफ़ फ़ंक्शन्स है।",
      "The second point, continuous: management is a series of functions."),
     ("Book me paanch functions ek order me hain; pehla Planning hai.",
      "बुक में पाँच फ़ंक्शन्स एक ऑर्डर में हैं, पहला प्लानिंग है।",
      "The book gives five functions in an order, and the first is Planning."),
     ("Batao, baaki chaar ka order kya hai?",
      "बताओ, बाक़ी चार का ऑर्डर क्या है?",
      "Tell me, what is the order of the other four?"),
    ),
    "board": [
     {"type": "slots", "n": 4, "title": "Planning, then …", "at": 1.4},
    ],
    "ask": {"kind": "order", "device": "order-the-copy", "prompt": "Planning is first. Put the other four in the book's order", "xp": 10,
     "lines": [
      {"t": "Organising"},
      {"t": "Staffing", "say": S(
       ("Log tab rakhte hain jab kaam aur posts bant chuke hon, phir socho.",
        "लोग तब रखते हैं जब काम और पोस्ट्स बँट चुके हों, फिर सोचो।",
        "People are hired once the work and the posts are divided; think again."))},
      {"t": "Directing", "say": S(
       ("Guide karne ke liye pehle log chahiye, phir socho.",
        "गाइड करने के लिए पहले लोग चाहिए, फिर सोचो।",
        "To guide people you need the people first; think again."))},
      {"t": "Controlling", "say": S(
       ("Check karne ke liye pehle plan aur kaam chahiye, phir socho.",
        "चेक करने के लिए पहले प्लान और काम चाहिए, फिर सोचो।",
        "To check, you first need a plan and the work; think again."))},
     ],
     "ok_say": S(
      ("Bahut khoob!", "बहुत ख़ूब!", "Very nice!"),
      ("Saare managers ye paanch karte hain, again and again.",
       "सारे मैनेजर्स ये पाँच करते हैं, अगेन एंड अगेन।",
       "All managers perform these five, again and again.")),
     "hint": S(
      ("Posts ban-ne ke baad hi log rakhe jaate hain.",
       "पोस्ट्स बनने के बाद ही लोग रखे जाते हैं।",
       "People are hired only after the posts have been made.")),
    }},
   {"id": "s05", "title": "How are they performed?",
    "say": S(
     ("Continuous yaani ye functions kabhi khatam nahi hote.",
      "कंटीन्यूअस यानी ये फ़ंक्शन्स कभी ख़त्म नहीं होते।",
      "Continuous means these functions never come to an end."),
     ("Ab socho, ek manager ye paanch functions kaise perform karta hai?",
      "अब सोचो, एक मैनेजर ये पाँच फ़ंक्शन्स कैसे परफ़ॉर्म करता है?",
      "Now think, how does a manager perform these five functions?"),
    ),
    "board": [
     {"type": "fig", "fig": "day", "at": 0.05},
     {"type": "show", "ids": ["c1"], "at": 0.15},
     {"type": "show", "ids": ["c2"], "at": 0.3},
     {"type": "show", "ids": ["c3"], "at": 0.45},
     {"type": "show", "ids": ["c4"], "at": 0.6},
     {"type": "show", "ids": ["c5"], "at": 0.75},
     {"type": "pulse", "ids": ["c1", "c2", "c3", "c4", "c5"], "at": 1.4},
     {"type": "show", "ids": ["tl", "m", "a", "e"], "at": "ans"},
     {"type": "show", "ids": ["km", "ka", "ke"], "at": "ok:1.3"},
     {"type": "show", "ids": ["loop"], "at": "ok:1.75"},
    ],
    "ask": {"kind": "tiles", "device": "next-step", "prompt": "How does a manager perform the five functions?", "xp": 10,
     "options": [
      {"v": "seq", "t": "One after another", "say": S(
       ("Order sirf book ki list ka hai.",
        "ऑर्डर सिर्फ़ बुक की लिस्ट का है।",
        "The order belongs only to the book's list."),
       ("Kya planning ke time baaki kaam rukta hai, phir socho.",
        "क्या प्लानिंग के टाइम बाक़ी काम रुकता है, फिर सोचो।",
        "Ask whether the other work stops while planning goes on, and think again."))},
      {"v": "sim", "t": "Simultaneously", "ok": True, "say": S(
       ("Shabaash!", "शाबाश!", "Well done!"),
       ("Meera ek hi din me plan, recruit aur check karti hai: simultaneously.",
        "मीरा एक ही दिन में प्लान, रिक्रूट और चेक करती है, साइमल्टेनियसली।",
        "Meera plans, recruits and checks in a single day, that is, simultaneously."))},
     ],
     "hint": S(
      ("Kya manager planning khatam karke hi staffing shuru karta hai?",
       "क्या मैनेजर प्लानिंग ख़त्म करके ही स्टाफ़िंग शुरू करता है?",
       "Does a manager begin staffing only after planning is finished?")),
    }},
   {"id": "s06", "title": "Write point (ii)",
    "say": S(
     ("Ab poora point likho: series of functions, saare managers, again and again.",
      "अब पूरा पॉइंट लिखो, सीरीज़ ऑफ़ फ़ंक्शन्स, सारे मैनेजर्स, अगेन एंड अगेन।",
      "Now write the whole point: a series of functions, all managers, again and again."),
     ("Keyword hai simultaneously: functions ek ke baad ek nahi, saath saath.",
      "कीवर्ड है साइमल्टेनियसली, फ़ंक्शन्स एक के बाद एक नहीं, साथ साथ।",
      "The keyword is 'simultaneously': the functions are not done one after another, but together."),
     ("Example me yahi din: morning me plan, afternoon me recruit, evening me check.",
      "एग्ज़ाम्पल में यही दिन, मॉर्निंग में प्लान, आफ़्टरनून में रिक्रूट, ईवनिंग में चेक।",
      "The example is this very day: plan in the morning, recruit in the afternoon, check in the evening."),
    ),
    "board": [
     {"type": "heading", "text": "The exam answer", "at": 0.1},
     {"type": "point", "n": "(ii)", "head": "Management is a continuous process", "mark": "2", "text": POINT["ii"], "at": 0.2},
     {"type": "pulse", "ids": ["c1", "c2", "c3", "c4", "c5"], "at": 0.65},
     {"type": "pulse", "ids": ["loop"], "at": 1.4},
     {"type": "pulse", "ids": ["c1", "c3", "c5"], "at": 2.6},
    ]},
  ]},
  # ------------------------------------------------------------ (iii) all pervasive
  {"id": "perv", "title": "(iii) All pervasive", "part": "iii", "scenes": [
   {"id": "s07", "title": "A student's line",
    "say": S(
     ("Teesra point, all pervasive: management ki activities sabhi organisations me common hain.",
      "तीसरा पॉइंट, ऑल परवेसिव, मैनेजमेंट की एक्टिविटीज़ सभी ऑर्गनाइज़ेशन्स में कॉमन हैं।",
      "The third point, all pervasive: the activities of management are common to all organisations."),
     ("Par yahin marks katte hain: ek student ne ye line likhi.",
      "पर यहीं मार्क्स कटते हैं, एक स्टूडेंट ने ये लाइन लिखी।",
      "But this is where marks are lost: a student wrote this line."),
     ("Batao, isme slip kya hai?",
      "बताओ, इसमें स्लिप क्या है?",
      "Tell me, what is the slip in it?"),
    ),
    "board": [
     {"type": "fig", "fig": "orgs", "at": 0.05},
     {"type": "show", "ids": ["firm"], "at": 0.5},
     {"type": "show", "ids": ["sch"], "at": 0.62},
     {"type": "show", "ids": ["hos"], "at": 0.74},
     {"type": "show", "ids": ["par"], "at": 0.86},
     {"type": "heading", "text": "A student wrote under (iii) All pervasive", "at": 1.5},
     {"type": "write", "wrap": True, "color": "red", "id": "slip", "text": "Management means management of work, people and operations.", "at": 1.65},
     {"type": "strike", "ref": "slip", "at": "ans"},
    ],
    "ask": {"kind": "mcq", "device": "spot-the-slip", "prompt": "This line is under '(iii) All pervasive'. What is the slip?", "xp": 10,
     "options": [
      {"v": "multi", "t": "It belongs to multi-dimensional", "ok": True, "say": S(
       ("Bahut badhiya!", "बहुत बढ़िया!", "Very good!"),
       ("Work, people, operations multi-dimensional ke hain; galat heading ke neeche zero.",
        "वर्क, पीपल, ऑपरेशन्स मल्टी डाइमेंशनल के हैं, ग़लत हेडिंग के नीचे ज़ीरो।",
        "Work, people and operations belong to multi-dimensional; under the wrong heading they earn zero."))},
      {"v": "group", "t": "It belongs to group activity", "say": S(
       ("Slip hai, ye sahi dekha.",
        "स्लिप है, ये सही देखा।",
        "There is a slip, you saw that right."),
       ("Par work, people, operations kis characteristic ke hain, phir socho.",
        "पर वर्क, पीपल, ऑपरेशन्स किस कैरेक्टरिस्टिक के हैं, फिर सोचो।",
        "But see which characteristic work, people and operations belong to, and think again."))},
      {"v": "none", "t": "No slip: NCERT's line for (iii)", "say": S(
       ("Line NCERT ki hi hai.",
        "लाइन एन सी ई आर टी की ही है।",
        "The line is indeed NCERT's."),
       ("Par isme organisations kahan hain, phir socho.",
        "पर इसमें ऑर्गनाइज़ेशन्स कहाँ हैं, फिर सोचो।",
        "But find the organisations in this line, and think again."))},
     ],
     "hint": S(
      ("Ye teen cheezein kis characteristic ki list hain?",
       "ये तीन चीज़ें किस कैरेक्टरिस्टिक की लिस्ट हैं?",
       "Which characteristic lists these three things?")),
    }},
   {"id": "s08", "title": "Every organisation, every country",
    "say": S(
     ("Firm economic hai, school aur hospital social, party political: management chaaron ko chahiye.",
      "फ़र्म इकोनॉमिक है, स्कूल और हॉस्पिटल सोशल, पार्टी पॉलिटिकल, मैनेजमेंट चारों को चाहिए।",
      "A firm is economic, a school and a hospital are social, a party is political: all four need management."),
     ("India ho ya Japan, functions wahi paanch; sirf way differ karta hai.",
      "इंडिया हो या जापान, फ़ंक्शन्स वही पाँच, सिर्फ़ वे डिफ़र करता है।",
      "In India or in Japan the functions are the same five, and only the way differs."),
    ),
    "board": [
     {"type": "show", "ids": ["ce"], "at": 0.1},
     {"type": "pulse", "ids": ["firm"], "at": 0.12},
     {"type": "show", "ids": ["cs"], "at": 0.4},
     {"type": "pulse", "ids": ["sch", "hos"], "at": 0.42},
     {"type": "show", "ids": ["cp"], "at": 0.65},
     {"type": "pulse", "ids": ["par"], "at": 0.67},
     {"type": "pulse", "ids": ["sch", "hos", "par", "firm"], "at": 0.9},
     {"type": "draw", "fig": "world", "at": 1.15},
    ]},
   {"id": "s09", "title": "Write point (iii)",
    "say": S(
     ("Ab poora point likho: activities sabhi organisations me common, big ya small.",
      "अब पूरा पॉइंट लिखो, एक्टिविटीज़ सभी ऑर्गनाइज़ेशन्स में कॉमन, बिग या स्मॉल।",
      "Now write the whole point: the activities are common to all organisations, big or small."),
     ("Example me school, hospital, political party aur business firm likho.",
      "एग्ज़ाम्पल में स्कूल, हॉस्पिटल, पॉलिटिकल पार्टी और बिज़नेस फ़र्म लिखो।",
      "As examples write a school, a hospital, a political party and a business firm."),
     ("Last line: basic functions same everywhere, sirf way differ karta hai.",
      "लास्ट लाइन, बेसिक फ़ंक्शन्स सेम एवरीवेयर, सिर्फ़ वे डिफ़र करता है।",
      "The last line: the basic functions are the same everywhere, only the way differs."),
    ),
    "board": [
     {"type": "heading", "text": "The exam answer", "at": 0.1},
     {"type": "point", "n": "(iii)", "head": "Management is all pervasive", "mark": "2", "text": POINT["iii"], "at": 0.2},
     {"type": "pulse", "ids": ["sch", "hos", "par", "firm"], "at": 1.45},
    ]},
  ]},
 ],
 "remember": ["Explain = heading, 2–3 lines, an example", "Continuous = again and again, simultaneously", "All pervasive = every organisation"],
 "words": [
  ["characteristic", "A feature: something that is always true of management.", "The question prints three of them and asks you to explain each."],
  ["existence", "Being there.", "\"The reason for its existence\" is why the organisation was started."],
  ["staffing", "Finding and placing the right people in the jobs.", "It is named in the bracket of point (ii)."],
  ["directing", "Guiding and leading people while they work.", "It is named in the bracket of point (ii)."],
  ["recruit", "To look for people and invite them to apply for a job.", "In the example, the manager recruits staff in the afternoon."],
  ["economic, social or political organisation", "A business firm; a school, a hospital or a club; a political party.", "The three kinds of organisation named in point (iii)."],
 ],
 "end": {"title": "Three characteristics, 6 marks", "card": "Spot all three in your own school.", "answer": True,
  "say": S(
   ("Yaad rakho: all pervasive me har organisation aati hai, work, people, operations nahi.",
    "याद रखो, ऑल परवेसिव में हर ऑर्गनाइज़ेशन आती है, वर्क, पीपल, ऑपरेशन्स नहीं।",
    "Remember: all pervasive is about every organisation, not work, people and operations."),
   ("Apne school me bhi teeno characteristics dhundhna.",
    "अपने स्कूल में भी तीनों कैरेक्टरिस्टिक्स ढूँढना।",
    "Look for all three characteristics in your own school too."),
  ),
  "remember_at": [0.2, 0.45, 0.7], "card_at": 1.4},
}

if len(sys.argv) != 2: sys.exit(__doc__.split('\n\n')[-1])
json.dump(L, open(sys.argv[1], "w", encoding="utf8"), ensure_ascii=False, indent=1)

# main-path words (rules v2 counts 2.6 words a second)
w = lambda say: sum(len(s["hi"].split()) for s in say)
main = w(L["intro"]) + w(L["end"]["say"])
for sec in L["sections"]:
    for sc in sec["scenes"]:
        n = w(sc["say"]); a = sc.get("ask") or {}
        ok = a.get("ok_say") or next((o["say"] for o in a.get("options", []) if o.get("ok")), [])
        main += n + w(ok); print(sc["id"], n, "+ok", w(ok))
print("main words", main, "=", round(main / 2.6), "s")
