#!/usr/bin/env python3
"""Writes lesson.json for c12-bst-nature-of-mgmt-03 (sentences kept as (hi, dev, en) tuples so the three languages stay in step)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig_mgmt import FIGS

def S(*rows): return [{"hi": h, "dev": d, "en": e} for h, d, e in rows]

L = {
 "id": "c12-bst-nature-of-mgmt-03",
 "class": 12,
 "subject": "Business Studies",
 "chapter": "Nature and Significance of Management",
 "topic": "Characteristics of management",
 "title": "Explain three characteristics",
 "marks": 6,
 "pattern": "definition-or-statement",
 "format": "points",
 "source": {"label": "Competency-based question · teachers' bank"},
 "style": {"hook": "trap", "opening": "recall-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "real-life-link"},
 "question": {
  "text": "[[exp|Explain]] [[fol|the following]] characteristics of management :",
  "parts": ["(i) Management is a goal-oriented process", "(ii) Management is a continuous process", "(iii) Management is all pervasive"],
 },
 "hook": {"title": "Class 12 · Nature and Significance of Management · 6 marks",
          "text": "The three headings are already printed in the question. One word decides where the 6 marks are."},
 "intro": S(
  ("Exam hall me ye question aata hai, aur teeno headings isme pehle se print hain.",
   "एग्ज़ाम हॉल में ये क्वेश्चन आता है, और तीनों हेडिंग्स इसमें पहले से प्रिंट हैं।",
   "In the exam hall this question comes, and all three headings are already printed in it."),
  ("Bachche khush ho jaate hain, par ek word decide karta hai ki chhe me se kitne marks milenge.",
   "बच्चे ख़ुश हो जाते हैं, पर एक वर्ड डिसाइड करता है कि छह में से कितने मार्क्स मिलेंगे।",
   "Students feel happy, but one word decides how many of the six marks they get."),
 ),
 "parts": [
  {"key": "i", "label": "(i)", "title": "Goal-oriented process", "marks": 2},
  {"key": "ii", "label": "(ii)", "title": "Continuous process", "marks": 2},
  {"key": "iii", "label": "(iii)", "title": "All pervasive", "marks": 2},
 ],
 "figures": FIGS,
 "sections": [],
 "remember": ["Explain = heading, 2–3 sentences, an example", "Continuous = functions simultaneously", "All pervasive = every organisation"],
 "words": [
  ["characteristic", "A feature: something that is always true of management.", "The question prints three of them and asks you to explain each."],
  ["existence", "Being there.", "\"The reason for its existence\" is why the organisation was started."],
  ["staffing", "Finding and placing the right people in the jobs.", "One of the five functions of management named in point (ii)."],
  ["directing", "Guiding and leading people while they work.", "One of the five functions of management named in point (ii)."],
  ["controlling", "Checking the actual work against the plan and correcting it.", "One of the five functions of management named in point (ii)."],
  ["recruit", "To look for people and invite them to apply for a job.", "In the example, the manager recruits staff in the afternoon."],
  ["economic, social or political organisation", "A business firm; a school, a hospital or a club; a political party.", "The three kinds of organisation named in point (iii)."],
 ],
}

# ---------------- Section 1 · True or false, fast (the opening game), then where the marks sit
s01 = {"id": "s01", "title": "Meera's team",
 "say": S(
  ("Meera ek company me manager hai, company heaters bechti hai, aur uski team me char log hain.",
   "मीरा एक कंपनी में मैनेजर है, कंपनी हीटर्स बेचती है, और उसकी टीम में चार लोग हैं।",
   "Meera is a manager in a company that sells heaters, and her team has four people."),
  ("Ye question uske kaam ke baare me hai: teen characteristics, chhe marks.",
   "ये क्वेश्चन उसके काम के बारे में है, तीन कैरेक्टरिस्टिक्स, छह मार्क्स।",
   "This question is about her work: three characteristics, six marks."),
  ("Par pehle ek game: paanch second me ek claim, sach ya jhooth?",
   "पर पहले एक गेम, पाँच सेकंड में एक क्लेम, सच या झूठ?",
   "But first a game: one claim every five seconds, true or false?"),
 ),
 "board": [
  {"type": "question", "label": "Competency-based", "sub": "6 marks", "at": 0},
  {"type": "fig", "fig": "meera", "at": 0.05},
  {"type": "show", "ids": ["mee"], "at": 0.15},
  {"type": "show", "ids": ["heat"], "at": 0.45},
  {"type": "show", "ids": ["team"], "at": 0.8},
  {"type": "mark", "target": "exp", "style": "highlight", "at": 1.55},
  {"type": "pulse", "ids": ["mee", "team"], "at": 2.3},
 ]}

s02 = {"id": "s02", "title": "Four claims, fast",
 "say": S(
  ("Jaldi, bees seconds, sach ya jhooth?", "जल्दी, बीस सेकंड्स, सच या झूठ?", "Quick, twenty seconds: true or false?"),
 ),
 "board": [],
 "ask": {"kind": "lightning", "device": "quick-recall", "prompt": "True or false? Be quick!", "seconds": 20, "xp": 10,
  "cards": [
   {"t": "Only business firms need management.", "true": False},
   {"t": "Management works towards set goals.", "true": True},
   {"t": "A manager's work ends once a plan is made.", "true": False},
   {"t": "The printed heading alone earns the 2 marks.", "true": False},
  ],
  "ok_say": S(
   ("Heading akele se do marks nahi milte, dekho kyun.",
    "हेडिंग अकेले से दो मार्क्स नहीं मिलते, देखो क्यों।",
    "The heading alone does not earn the two marks; see why."),
  )}}

s03 = {"id": "s03", "title": "Where the 2 marks sit",
 "say": S(
  ("Explain ka matlab: har point me heading, do teen lines, aur ek example.",
   "एक्सप्लेन का मतलब, हर पॉइंट में हेडिंग, दो तीन लाइन्स, और एक एग्ज़ाम्पल।",
   "Explain means: each point has the heading, two or three lines, and an example."),
  ("Heading likhni hai, par do marks neeche ki lines aur example ke hain.",
   "हेडिंग लिखनी है, पर दो मार्क्स नीचे की लाइन्स और एग्ज़ाम्पल के हैं।",
   "The heading must be written, but the two marks are for the lines and the example below it."),
  ("Aur the following matlab sirf yehi teen, isi order me.",
   "और द फ़ॉलोइंग मतलब सिर्फ़ यही तीन, इसी ऑर्डर में।",
   "And the following means only these three, in this order."),
 ),
 "board": [
  {"type": "fig", "fig": "copy", "at": 0.05},
  {"type": "show", "ids": ["head"], "at": 0.45},
  {"type": "show", "ids": ["sent"], "at": 0.68},
  {"type": "show", "ids": ["ex"], "at": 0.9},
  {"type": "pulse", "ids": ["head"], "at": 1.1},
  {"type": "show", "ids": ["mk"], "at": 1.5},
  {"type": "pulse", "ids": ["sent", "ex"], "at": 1.7},
  {"type": "pulse", "ids": ["head"], "at": 2.3},
 ]}

# ---------------- Section 2 · (i) Goal-oriented
s04 = {"id": "s04", "title": "Many people, one target",
 "say": S(
  ("Pehla point, goal-oriented.",
   "पहला पॉइंट, गोल ओरिएंटेड।",
   "The first point: goal-oriented."),
  ("Meera ki team me char log, sab apni apni direction me.",
   "मीरा की टीम में चार लोग, सब अपनी अपनी डायरेक्शन में।",
   "Meera's team has four people, each going in their own direction."),
  ("Par company ke kuch basic goals hain, wo unhi ke liye bani hai.",
   "पर कंपनी के कुछ बेसिक गोल्स हैं, वो उन्हीं के लिए बनी है।",
   "But the company has some basic goals; it exists for them."),
  ("To batao, in goals ke liye management kya karta hai?",
   "तो बताओ, इन गोल्स के लिए मैनेजमेंट क्या करता है?",
   "So tell me, what does management do for these goals?"),
 ),
 "board": [
  {"type": "fig", "fig": "goal", "at": 0.3},
  {"type": "show", "ids": ["ppl"], "at": 1.3},
  {"type": "show", "ids": ["sc"], "at": 1.72},
  {"type": "show", "ids": ["tgt"], "at": 2.4},
  {"type": "swap", "hide": ["sc"], "show": ["un"], "at": "ans"},
  {"type": "point", "n": "(i)", "head": "Management is a goal-oriented process",
   "text": "An organisation has a set of basic goals, which are the reason for its existence. Management unites the efforts of different individuals to achieve these goals.",
   "at": "ans"},
 ],
 "ask": {"kind": "mcq", "device": "why", "prompt": "Why does an organisation need management for its goals?", "xp": 10,
  "options": [
   {"v": "own", "t": "To set a goal for each member", "say": S(
     ("Har member ka apna goal, ye to members ke personal purpose ki baat ho gayi.",
      "हर मेंबर का अपना गोल, ये तो मेंबर्स के पर्सनल पर्पस की बात हो गई।",
      "A goal for each member is about the members' personal purposes."),
     ("Yahan organisation ke basic goals ki baat hai, jo sabke liye same hain, phir socho.",
      "यहाँ ऑर्गनाइज़ेशन के बेसिक गोल्स की बात है, जो सबके लिए सेम हैं, फिर सोचो।",
      "Here we mean the organisation's basic goals, the same for everyone; think again."))},
   {"v": "unite", "t": "To unite all efforts towards them", "ok": True, "say": S(
     ("Bilkul!", "बिल्कुल!", "Exactly!"),
     ("Dekho, ab saare arrows ek hi target par, yahi management ka kaam hai.",
      "देखो, अब सारे एरोज़ एक ही टारगेट पर, यही मैनेजमेंट का काम है।",
      "Look, now all the arrows are on one target: that is what management does."),
     ("Copy par ye do lines jaati hain, aur keyword hai unites the efforts.",
      "कॉपी पर ये दो लाइन्स जाती हैं, और कीवर्ड है यूनाइट्स द एफ़र्ट्स।",
      "These two lines go on the copy, and the keyword is unites the efforts."))},
   {"v": "obj", "t": "To set its social objectives", "say": S(
     ("Social objectives ek doosri list me aate hain, objectives of management ki.",
      "सोशल ऑब्जेक्टिव्स एक दूसरी लिस्ट में आते हैं, ऑब्जेक्टिव्स ऑफ़ मैनेजमेंट की।",
      "Social objectives belong to another list, the objectives of management."),
     ("Yahan characteristic poochi hai, ki goals tak pahunchne me management kya karta hai, phir socho.",
      "यहाँ कैरेक्टरिस्टिक पूछी है, कि गोल्स तक पहुँचने में मैनेजमेंट क्या करता है, फिर सोचो।",
      "A characteristic is asked here: what management does to reach the goals; think again."))},
  ]}}

s05 = {"id": "s05", "title": "5,000 heaters",
 "say": S(
  ("Meera ka target: paanch hazaar heaters, is winter.",
   "मीरा का टारगेट, पाँच हज़ार हीटर्स, इस विंटर।",
   "Meera's target: 5,000 heaters this winter."),
  ("Season ke end me kaise pata chalega ki management successful thi?",
   "सीज़न के एंड में कैसे पता चलेगा कि मैनेजमेंट सक्सेसफ़ुल थी?",
   "At the end of the season, how will we know the management was successful?"),
  ("Kitne heaters bike, target ke against.",
   "कितने हीटर्स बिके, टारगेट के अगेंस्ट।",
   "How many heaters were sold, against the target."),
  ("Isliye company plan, organise aur direct karti hai, saare efforts isi target ki taraf.",
   "इसलिए कंपनी प्लान, ऑर्गनाइज़ और डायरेक्ट करती है, सारे एफ़र्ट्स इसी टारगेट की तरफ़।",
   "So the company plans, organises and directs all its efforts towards this target."),
 ),
 "board": [
  {"type": "show", "ids": ["hx"], "at": 0.4},
  {"type": "pulse", "ids": ["tgt"], "at": 0.7},
  {"type": "show", "ids": ["bar"], "at": 2.2},
  {"type": "write", "wrap": True, "color": "blue", "text": "Its success is judged by how far the goals are achieved.", "at": 2.6},
  {"type": "write", "wrap": True, "color": "blue", "text": "Example: a company aiming to sell 5,000 heaters in winter", "at": 3.1},
  {"type": "write", "wrap": True, "indent": 1, "color": "blue", "text": "plans, organises and directs all its efforts towards this target.", "mark": "2", "at": 3.6},
  {"type": "pulse", "ids": ["un"], "at": 3.9},
 ]}

# ---------------- Section 3 · (ii) Continuous
s06 = {"id": "s06", "title": "Five functions",
 "say": S(
  ("Doosra point, continuous: management ek series of functions hai.",
   "दूसरा पॉइंट, कंटीन्यूअस, मैनेजमेंट एक सीरीज़ ऑफ़ फ़ंक्शन्स है।",
   "The second point, continuous: management is a series of functions."),
  ("Paanch functions, book me kis order me aate hain?",
   "पाँच फ़ंक्शन्स, बुक में किस ऑर्डर में आते हैं?",
   "Five functions: in what order do they come in the book?"),
 ),
 "board": [
  {"type": "fig", "fig": "day", "at": 0.1},
  {"type": "slots", "n": 5, "title": "The book's order", "at": 1.2},
  {"type": "show", "ids": ["c1"], "at": "ok:0.2"},
  {"type": "show", "ids": ["c2"], "at": "ok:0.4"},
  {"type": "show", "ids": ["c3"], "at": "ok:0.6"},
  {"type": "show", "ids": ["c4"], "at": "ok:0.8"},
  {"type": "show", "ids": ["c5"], "at": "ok:0.95"},
  {"type": "point", "n": "(ii)", "head": "Management is a continuous process",
   "text": "Management is a series of functions (planning, organising, staffing, directing and controlling) performed by all managers, again and again, as long as the organisation exists.",
   "at": "ok:1.1"},
  {"type": "pulse", "ids": ["c1", "c2", "c3", "c4", "c5"], "at": "ok:2.3"},
 ],
 "ask": {"kind": "order", "device": "order-the-copy", "prompt": "Put the five functions in the book's order", "xp": 10,
  "lines": [
   {"t": "Planning"},
   {"t": "Organising", "say": S(
     ("Kaam baantne se pehle pata hona chahiye ki karna kya hai, phir socho.",
      "काम बाँटने से पहले पता होना चाहिए कि करना क्या है, फिर सोचो।",
      "Before the work is divided you must know what is to be done; think again."))},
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
  "hint": S(
   ("Pehle socho kya karna hai, phir kaam baanto, phir log, phir guide, phir check.",
    "पहले सोचो क्या करना है, फिर काम बाँटो, फिर लोग, फिर गाइड, फिर चेक।",
    "First decide what to do, then divide the work, then people, then guide, then check."),
  ),
  "ok_say": S(
   ("Bahut khoob!", "बहुत ख़ूब!", "Very nice!"),
   ("Ye paanch saare managers karte hain, again and again, jab tak organisation exist karti hai.",
    "ये पाँच सारे मैनेजर्स करते हैं, अगेन एंड अगेन, जब तक ऑर्गनाइज़ेशन एग्ज़िस्ट करती है।",
    "All managers perform these five, again and again, as long as the organisation exists."),
   ("Dhyan do, iska matlab ye nahi ki dukaan kabhi band nahi hoti, matlab ye hai ki functions kabhi khatam nahi hote.",
    "ध्यान दो, इसका मतलब ये नहीं कि दुकान कभी बंद नहीं होती, मतलब ये है कि फ़ंक्शन्स कभी ख़त्म नहीं होते।",
    "Careful: it does not mean the shop never closes; it means the functions never come to an end."),
  )}}

s07 = {"id": "s07", "title": "How they run",
 "say": S(
  ("Tumne ekdum neat line banayi, planning pehle, controlling last.",
   "तुमने एकदम नीट लाइन बनाई, प्लानिंग पहले, कंट्रोलिंग लास्ट।",
   "You made a very neat line, planning first and controlling last."),
  ("Ab Meera ko socho: kya wo pehle poora mahina sirf planning karti hai, phir sirf staffing?",
   "अब मीरा को सोचो, क्या वो पहले पूरा महीना सिर्फ़ प्लानिंग करती है, फिर सिर्फ़ स्टाफ़िंग?",
   "Now think of Meera: does she spend a whole month only planning, and then only staffing?"),
  ("Par kya manager sach me inhe ek ke baad ek karta hai?",
   "पर क्या मैनेजर सच में इन्हें एक के बाद एक करता है?",
   "But does a manager really do them one after another?"),
 ),
 "board": [
  {"type": "pulse", "ids": ["c1"], "at": 0.6},
  {"type": "pulse", "ids": ["c5"], "at": 0.85},
  {"type": "pulse", "ids": ["c1"], "at": 1.45},
  {"type": "pulse", "ids": ["c3"], "at": 1.8},
  {"type": "pulse", "ids": ["c1", "c2", "c3", "c4", "c5"], "at": 2.4},
  {"type": "show", "ids": ["loop"], "at": "ans"},
  {"type": "write", "wrap": True, "color": "blue", "text": "A manager performs these functions __simultaneously__, not one after another and then stops.", "at": "ans"},
 ],
 "ask": {"kind": "mcq", "device": "next-step", "prompt": "How does a manager perform these five functions?", "xp": 10,
  "options": [
   {"v": "seq", "t": "One by one, in a fixed order", "say": S(
     ("Ye to book ki list ka order hai.",
      "ये तो बुक की लिस्ट का ऑर्डर है।",
      "That is only the order of the list in the book."),
     ("Kya manager ek function poora finish karke hi agla shuru karta hai, phir socho.",
      "क्या मैनेजर एक फ़ंक्शन पूरा फ़िनिश करके ही अगला शुरू करता है, फिर सोचो।",
      "Ask yourself whether a manager finishes one function fully before starting the next, and think again."))},
   {"v": "dyn", "t": "Only if the environment changes", "say": S(
     ("Environment ke saath badalna ek alag characteristic hai, dynamic function.",
      "एनवायरनमेंट के साथ बदलना एक अलग कैरेक्टरिस्टिक है, डायनैमिक फ़ंक्शन।",
      "Changing with the environment is a different characteristic, dynamic function."),
     ("Yahan poocha hai ki paanch functions kis tarah chalte hain, phir socho.",
      "यहाँ पूछा है कि पाँच फ़ंक्शन्स किस तरह चलते हैं, फिर सोचो।",
      "The question here is how the five functions run; think again."))},
   {"v": "sim", "t": "Simultaneously, all the time", "ok": True, "say": S(
     ("Ekdum sahi!", "एकदम सही!", "Exactly right!"),
     ("Functions saath saath chalte hain, aur ek round ke baad rukte nahi.",
      "फ़ंक्शन्स साथ साथ चलते हैं, और एक राउंड के बाद रुकते नहीं।",
      "The functions run together, and they do not stop after one round."),
     ("Meera bhi aisa hi karti hai, ek hi din me sab.",
      "मीरा भी ऐसा ही करती है, एक ही दिन में सब।",
      "Meera does just this: all of them in one day."),
     ("Copy par ye line jaati hai, aur examiner yahi keyword dhoondhta hai, simultaneously.",
      "कॉपी पर ये लाइन जाती है, और एग्ज़ामिनर यही कीवर्ड ढूँढता है, साइमल्टेनियसली।",
      "This line goes on the copy, and the examiner looks for this very keyword, simultaneously."))},
  ]}}

s08 = {"id": "s08", "title": "A manager's day",
 "say": S(
  ("Example ke liye Meera ka ek din dekho.",
   "एग्ज़ाम्पल के लिए मीरा का एक दिन देखो।",
   "For the example, look at one day of Meera's."),
  ("Uski diary me teen entries hain, dhyan se dekho.",
   "उसकी डायरी में तीन एंट्रीज़ हैं, ध्यान से देखो।",
   "Her diary has three entries; look carefully."),
  ("Morning me next month ki production plan, afternoon me staff recruit, aur evening me aaj ka output check.",
   "मॉर्निंग में नेक्स्ट मंथ की प्रोडक्शन प्लान, आफ़्टरनून में स्टाफ़ रिक्रूट, और ईवनिंग में आज का आउटपुट चेक।",
   "In the morning she plans next month's production, in the afternoon she recruits staff, and in the evening she checks today's output."),
  ("Batao, controlling kab ho raha hai?",
   "बताओ, कंट्रोलिंग कब हो रहा है?",
   "Tell me, when is controlling happening?"),
 ),
 "board": [
  {"type": "show", "ids": ["tl"], "at": 0.4},
  {"type": "show", "ids": ["m"], "at": 1.2},
  {"type": "show", "ids": ["a"], "at": 1.45},
  {"type": "show", "ids": ["e"], "at": 1.7},
  {"type": "pulse", "ids": ["m"], "at": 2.1},
  {"type": "pulse", "ids": ["a"], "at": 2.45},
  {"type": "pulse", "ids": ["e"], "at": 2.8},
  {"type": "show", "ids": ["ke"], "at": "ans"},
  {"type": "show", "ids": ["km", "ka"], "at": "ok:1.4"},
  {"type": "pulse", "ids": ["c1", "c3", "c5"], "at": "ok:2.4"},
  {"type": "write", "wrap": True, "color": "blue", "text": "Example: a manager may plan next month's production in the morning,", "at": "ok:3.1"},
  {"type": "write", "wrap": True, "indent": 1, "color": "blue", "text": "recruit staff in the afternoon and check today's output in the evening.", "mark": "2", "at": "ok:3.6"},
 ],
 "ask": {"kind": "pick", "device": "where-on-figure", "prompt": "Tap the time she is controlling", "xp": 10,
  "options": [
   {"v": "m", "t": "Morning", "say": S(
     ("Morning me wo aage ke month ka kaam pehle se decide kar raha hai.",
      "मॉर्निंग में वो आगे के मंथ का काम पहले से डिसाइड कर रहा है।",
      "In the morning she is deciding next month's work in advance."),
     ("Controlling me kaam ko plan se milakar check karte hain, phir socho.",
      "कंट्रोलिंग में काम को प्लान से मिलाकर चेक करते हैं, फिर सोचो।",
      "Controlling checks the work against the plan; think again."))},
   {"v": "a", "t": "Afternoon", "say": S(
     ("Afternoon me wo log hire kar raha hai, wo staffing hai.",
      "आफ़्टरनून में वो लोग हायर कर रहा है, वो स्टाफ़िंग है।",
      "In the afternoon she is hiring people; that is staffing."),
     ("Kaam ko plan se milakar check kab kar raha hai, phir socho.",
      "काम को प्लान से मिलाकर चेक कब कर रहा है, फिर सोचो।",
      "Think again about when she checks the work against the plan."))},
   {"v": "e", "t": "Evening", "ok": True, "say": S(
     ("Shabaash!", "शाबाश!", "Well done!"),
     ("Evening me aaj ka output check, yahi controlling hai, aur morning planning, afternoon staffing.",
      "ईवनिंग में आज का आउटपुट चेक, यही कंट्रोलिंग है, और मॉर्निंग प्लानिंग, आफ़्टरनून स्टाफ़िंग।",
      "Checking today's output in the evening is controlling; the morning is planning and the afternoon staffing."),
     ("Ek hi din me teen functions, yahi simultaneously hai.",
      "एक ही दिन में तीन फ़ंक्शन्स, यही साइमल्टेनियसली है।",
      "Three functions in one day: that is simultaneously."),
     ("Copy par yahi example jaata hai: ek din, teen functions.",
      "कॉपी पर यही एग्ज़ाम्पल जाता है, एक दिन, तीन फ़ंक्शन्स।",
      "This very example goes on the copy: one day, three functions."))},
  ]}}

# ---------------- Section 4 · (iii) All pervasive
s09 = {"id": "s09", "title": "The line that does not belong",
 "say": S(
  ("Teesra point, all pervasive, aur yahin sabse zyada marks katte hain.",
   "तीसरा पॉइंट, ऑल परवेसिव, और यहीं सबसे ज़्यादा मार्क्स कटते हैं।",
   "The third point, all pervasive, and this is where the most marks are lost."),
  ("Bachche yahan aksar doosri characteristic ki line likh dete hain.",
   "बच्चे यहाँ अक्सर दूसरी कैरेक्टरिस्टिक की लाइन लिख देते हैं।",
   "Students often write a line of another characteristic here."),
  ("Ek bachche ne is heading ke neeche likha: management means management of work, people and operations.",
   "एक बच्चे ने इस हेडिंग के नीचे लिखा, मैनेजमेंट मीन्स मैनेजमेंट ऑफ़ वर्क, पीपल एंड ऑपरेशन्स।",
   "One student wrote under this heading: management means management of work, people and operations."),
  ("Batao, isme slip kya hai?",
   "बताओ, इसमें स्लिप क्या है?",
   "Tell me, what is the slip in it?"),
 ),
 "board": [
  {"type": "heading", "text": "A student's line", "at": 1.2},
  {"type": "write", "wrap": True, "color": "red", "id": "slip", "text": "Management means management of work, people and operations.", "at": 2.45},
  {"type": "strike", "ref": "slip", "at": "ans"},
  {"type": "point", "n": "(iii)", "head": "Management is all pervasive",
   "text": "The activities of management are common to all organisations, whether economic, social or political, big or small, in any country.",
   "at": "ans"},
 ],
 "ask": {"kind": "mcq", "device": "spot-the-slip", "prompt": "He wrote: 'management of work, people and operations'. The slip?", "xp": 10,
  "options": [
   {"v": "multi", "t": "It explains multi-dimensional", "ok": True, "say": S(
     ("Bahut badhiya!", "बहुत बढ़िया!", "Very good!"),
     ("Work, people aur operations to multi-dimensional ke teen dimensions hain.",
      "वर्क, पीपल और ऑपरेशन्स तो मल्टी डाइमेंशनल के तीन डाइमेंशन्स हैं।",
      "Work, people and operations are the three dimensions of multi-dimensional."),
     ("Sahi baat, galat heading ke neeche, zero marks.",
      "सही बात, ग़लत हेडिंग के नीचे, ज़ीरो मार्क्स।",
      "A right idea under the wrong heading: zero marks."),
     ("All pervasive ki sahi line board par hai, keyword hai common to all organisations.",
      "ऑल परवेसिव की सही लाइन बोर्ड पर है, कीवर्ड है कॉमन टू ऑल ऑर्गनाइज़ेशन्स।",
      "The right line for all pervasive is on the board; the keyword is common to all organisations."))},
   {"v": "group", "t": "It explains group activity", "say": S(
     ("Slip hai, ye tumne sahi dekha, par group activity me logon ke ek saath kaam karne ki baat hoti hai.",
      "स्लिप है, ये तुमने सही देखा, पर ग्रुप एक्टिविटी में लोगों के एक साथ काम करने की बात होती है।",
      "There is a slip, you saw that right, but group activity is about people working together."),
     ("Work, people aur operations kis characteristic ke hain, phir socho.",
      "वर्क, पीपल और ऑपरेशन्स किस कैरेक्टरिस्टिक के हैं, फिर सोचो।",
      "Think again about which characteristic work, people and operations belong to."))},
   {"v": "none", "t": "No slip: it is NCERT's own line", "say": S(
     ("Baat NCERT ki hi hai, par sahi baat galat heading ke neeche zero deti hai.",
      "बात एन सी ई आर टी की ही है, पर सही बात ग़लत हेडिंग के नीचे ज़ीरो देती है।",
      "The idea is indeed NCERT's, but a right idea under the wrong heading earns zero."),
     ("Dekho ki ye line kis heading ki hai, phir socho.",
      "देखो कि ये लाइन किस हेडिंग की है, फिर सोचो।",
      "See which heading this line belongs to, and think again."))},
  ]}}

s10 = {"id": "s10", "title": "Which box?",
 "say": S(
  ("Pervasive matlab har taraf: school, hospital, party aur firm, chaaron ko management chahiye.",
   "परवेसिव मतलब हर तरफ़, स्कूल, हॉस्पिटल, पार्टी और फ़र्म, चारों को मैनेजमेंट चाहिए।",
   "Pervasive means everywhere: a school, a hospital, a party and a firm all need management."),
  ("Meera ki company to business hai, par uske bete ka school, ya paas ka hospital?",
   "मीरा की कंपनी तो बिज़नेस है, पर उसके बेटे का स्कूल, या पास का हॉस्पिटल?",
   "Meera's company is a business, but what about her son's school, or the hospital nearby?"),
  ("Point me likha hai economic, social ya political.",
   "पॉइंट में लिखा है इकोनॉमिक, सोशल या पॉलिटिकल।",
   "The point says economic, social or political."),
  ("Batao, ye chaaron kis box me jayenge?",
   "बताओ, ये चारों किस बॉक्स में जाएँगे?",
   "Tell me, which box does each of these four go in?"),
 ),
 "board": [
  {"type": "fig", "fig": "orgs", "at": 0.05},
  {"type": "write", "wrap": True, "color": "blue", "text": "A school, a hospital, a political party and a business firm all need management.", "at": 0.3},
  {"type": "show", "ids": ["sch"], "at": 0.35},
  {"type": "show", "ids": ["hos"], "at": 0.47},
  {"type": "show", "ids": ["par"], "at": 0.62},
  {"type": "show", "ids": ["firm"], "at": 0.78},
  {"type": "pulse", "ids": ["sch", "hos", "par", "firm"], "at": 2.5},
  {"type": "pulse", "ids": ["firm"], "at": "ok:1.12"},
  {"type": "pulse", "ids": ["sch", "hos"], "at": "ok:1.3"},
  {"type": "pulse", "ids": ["par"], "at": "ok:1.6"},
  {"type": "pulse", "ids": ["sch"], "at": "ok:2.2"},
 ],
 "ask": {"kind": "sort", "device": "given-or-asked", "prompt": "Economic, social or political: where does each go?", "xp": 10,
  "bins": ["Economic", "Social", "Political"],
  "cards": [
   {"t": "School", "bin": 1, "say": S(
     ("School profit kamane ya election ke liye nahi, samaaj ki bhalai ke liye hai.",
      "स्कूल प्रॉफ़िट कमाने या इलेक्शन के लिए नहीं, समाज की भलाई के लिए है।",
      "A school is not for profit or elections but for the good of society."),
     ("Wo kis box ka hua, phir socho.",
      "वो किस बॉक्स का हुआ, फिर सोचो।",
      "Think again about which box that makes it."))},
   {"t": "Hospital", "bin": 1, "say": S(
     ("Hospital logon ki sehat ke liye hai, jaise school padhai ke liye.",
      "हॉस्पिटल लोगों की सेहत के लिए है, जैसे स्कूल पढ़ाई के लिए।",
      "A hospital is for people's health, as a school is for learning."),
     ("Dono ek hi box me jayenge, phir socho.",
      "दोनों एक ही बॉक्स में जाएँगे, फिर सोचो।",
      "Both go in the same box; think again."))},
   {"t": "Party", "bin": 2, "say": S(
     ("Party election ladti hai, wo business nahi hai.",
      "पार्टी इलेक्शन लड़ती है, वो बिज़नेस नहीं है।",
      "A party fights elections; it is not a business."),
     ("Election wala box kaunsa hai, phir socho.",
      "इलेक्शन वाला बॉक्स कौनसा है, फिर सोचो।",
      "Think again about which box is for elections."))},
   {"t": "Firm", "bin": 0, "say": S(
     ("Firm goods bechkar profit kamati hai.",
      "फ़र्म गुड्स बेचकर प्रॉफ़िट कमाती है।",
      "A firm earns profit by selling goods."),
     ("Paisa kamane wala box kaunsa hai, phir socho.",
      "पैसा कमाने वाला बॉक्स कौनसा है, फिर सोचो।",
      "Think again about which box is for earning money."))},
  ],
  "ok_say": S(
   ("Wah!", "वाह!", "Wow!"),
   ("Firm economic, school aur hospital social, party political, aur management chaaron ko chahiye.",
    "फ़र्म इकोनॉमिक, स्कूल और हॉस्पिटल सोशल, पार्टी पॉलिटिकल, और मैनेजमेंट चारों को चाहिए।",
    "The firm is economic, the school and the hospital social, the party political, and all four need management."),
   ("School business nahi hai, phir bhi use management chahiye, yahi all pervasive hai.",
    "स्कूल बिज़नेस नहीं है, फिर भी उसे मैनेजमेंट चाहिए, यही ऑल परवेसिव है।",
    "A school is not a business, yet it needs management: that is all pervasive."),
   ("Meera ki company ho ya bete ka school, management sabko chahiye.",
    "मीरा की कंपनी हो या बेटे का स्कूल, मैनेजमेंट सबको चाहिए।",
    "Meera's company or her son's school: all of them need management."),
  )}}

s11 = {"id": "s11", "title": "India and Japan",
 "say": S(
  ("Last line ke liye socho: Meera India me hai, aur uski company ka ek manager Japan me.",
   "लास्ट लाइन के लिए सोचो, मीरा इंडिया में है, और उसकी कंपनी का एक मैनेजर जापान में।",
   "For the last line, think: Meera is in India, and a manager of her company is in Japan."),
  ("Japan me log alag hain, culture alag hai, rules alag hain.",
   "जापान में लोग अलग हैं, कल्चर अलग है, रूल्स अलग हैं।",
   "In Japan the people are different, the culture is different, the rules are different."),
  ("Dono ki management me kya same rahega, aur kya differ karega?",
   "दोनों की मैनेजमेंट में क्या सेम रहेगा, और क्या डिफ़र करेगा?",
   "What will be the same in their management, and what will differ?"),
 ),
 "board": [
  {"type": "pulse", "ids": ["firm"], "at": 0.5},
  {"type": "pulse", "ids": ["sch", "hos", "par", "firm"], "at": 1.4},
  {"type": "draw", "fig": "world", "at": "ok:1.2"},
  {"type": "write", "wrap": True, "color": "blue", "text": "The basic functions are the same everywhere;", "at": "ok:2.2"},
  {"type": "write", "wrap": True, "indent": 1, "color": "blue", "text": "only the way they are carried out differs with culture and conditions.", "mark": "2", "at": "ok:2.55"},
 ],
 "ask": {"kind": "mcq", "device": "what-if", "prompt": "India and Japan: what is the same, what differs?", "xp": 10,
  "options": [
   {"v": "rev", "t": "Functions differ; the way same", "say": S(
     ("Pehle functions ko dekho.",
      "पहले फ़ंक्शन्स को देखो।",
      "Look at the functions first."),
     ("Kya Japan ka manager planning ya controlling chhod deta hai, phir socho.",
      "क्या जापान का मैनेजर प्लानिंग या कंट्रोलिंग छोड़ देता है, फिर सोचो।",
      "Ask yourself whether the manager in Japan skips planning or controlling, and think again."))},
   {"v": "ok", "t": "Functions same; the way differs", "ok": True, "say": S(
     ("Zabardast!", "ज़बरदस्त!", "Superb!"),
     ("Functions wahi paanch rehte hain, bas unhe karne ka way badalta hai.",
      "फ़ंक्शन्स वही पाँच रहते हैं, बस उन्हें करने का वे बदलता है।",
      "The functions stay the same five; only the way of doing them changes."),
     ("Dekho, wahi paanch dots, India me line me, Japan me circle me: way culture aur conditions ke saath badalta hai.",
      "देखो, वही पाँच डॉट्स, इंडिया में लाइन में, जापान में सर्कल में, वे कल्चर और कंडीशन्स के साथ बदलता है।",
      "Look, the same five dots, in a line in India and in a circle in Japan: the way changes with culture and conditions."),
     ("Teesre point ke bhi do marks, aur copy complete, chhe me se chhe.",
      "तीसरे पॉइंट के भी दो मार्क्स, और कॉपी कंप्लीट, छह में से छह।",
      "Two marks for the third point too, and the copy is complete: six out of six."))},
   {"v": "all", "t": "Nothing differs: all is the same", "say": S(
     ("All pervasive ka matlab ye nahi ki har country me sab kuch identical hai.",
      "ऑल परवेसिव का मतलब ये नहीं, कि हर कंट्री में सब कुछ आइडेंटिकल है।",
      "All pervasive does not mean that everything is identical in every country."),
     ("Culture aur conditions alag hon to kya badlega, phir socho.",
      "कल्चर और कंडीशन्स अलग हों तो क्या बदलेगा, फिर सोचो।",
      "Think again about what changes when culture and conditions are different."))},
  ]}}

L["sections"] = [
 {"id": "meet", "title": "Meera's team", "scenes": [s01, s02]},
 {"id": "read", "title": "Where the 2 marks sit", "scenes": [s03]},
 {"id": "goal", "title": "(i) Goal-oriented", "part": "i", "scenes": [s04, s05]},
 {"id": "cont", "title": "(ii) Continuous", "part": "ii", "scenes": [s06, s07, s08]},
 {"id": "perv", "title": "(iii) All pervasive", "part": "iii", "scenes": [s09, s10, s11]},
]

L["end"] = {"title": "Three characteristics, 6 marks", "card": "Spot all three in your own school.",
 "say": S(
  ("To copy par teen headings, aur har ek ke neeche do teen lines aur ek example.",
   "तो कॉपी पर तीन हेडिंग्स, और हर एक के नीचे दो तीन लाइन्स और एक एग्ज़ाम्पल।",
   "So the copy has three headings, and under each one two or three lines and an example."),
  ("Continuous me functions simultaneously chalte hain, aur all pervasive me har organisation aati hai, teen dimensions nahi.",
   "कंटीन्यूअस में फ़ंक्शन्स साइमल्टेनियसली चलते हैं, और ऑल परवेसिव में हर ऑर्गनाइज़ेशन आती है, तीन डाइमेंशन्स नहीं।",
   "In continuous the functions run simultaneously, and all pervasive covers every organisation, not three dimensions."),
  ("Kal apne school ko is nazar se dekhna: ek result jo paana hai, planning aur checking jo poore saal baar baar chalti hai, aur management, jabki wo business nahi hai.",
   "कल अपने स्कूल को इस नज़र से देखना, एक रिज़ल्ट जो पाना है, प्लानिंग और चेकिंग जो पूरे साल बार बार चलती है, और मैनेजमेंट, जबकि वो बिज़नेस नहीं है।",
   "Tomorrow, look at your own school this way: a result to reach, planning and checking that run again and again all year, and management though it is not a business."),
  ("Yaad rakhne ke liye Meera ko yaad karo: uska target, uska poora din, aur har organisation me management.",
   "याद रखने के लिए मीरा को याद करो, उसका टारगेट, उसका पूरा दिन, और हर ऑर्गनाइज़ेशन में मैनेजमेंट।",
   "To remember, think of Meera: her target, her whole day, and management in every organisation."),
  ("Teeno characteristics tumhe wahin mil jayengi.",
   "तीनों कैरेक्टरिस्टिक्स तुम्हें वहीं मिल जाएँगी।",
   "You will find all three characteristics right there."),
 ),
 "remember_at": [0.6, 1.3, 1.8], "card_at": 3.3}

out = sys.argv[1]
json.dump(L, open(out, "w", encoding="utf8"), ensure_ascii=False, indent=1)

# main-path words (what validate counts)
w = lambda say: sum(len(s["hi"].split()) for s in say)
main = w(L["intro"]) + w(L["end"]["say"])
for sec in L["sections"]:
    for sc in sec["scenes"]:
        n = w(sc["say"]); a = sc.get("ask") or {}
        ok = a.get("ok_say") or next((o["say"] for o in a.get("options", []) if o.get("ok")), [])
        main += n + w(ok); print(sc["id"], n, "+ok", w(ok))
print("main words", main, "=", round(main / 2.3), "s")
