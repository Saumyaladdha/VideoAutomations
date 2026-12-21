#!/usr/bin/env python3
"""Visual rework of c12-pol-bipolarity-03 (India and Russia after 1991): writes intro, sections and end into lesson.json,
then the figures from fig_india_russia.py (visual review v1: Riya and Aman on the board from s01, the copy skeleton in s04,
`two` in s07, India blue / Russia orange as the sort bins). The teachers' copy (11 board items, 2 + 2 + 2 marks) is unchanged, word for word.

Opening: a one-tap challenge (Riya or Aman, with a bet) before any explaining; then the student finds the deciding phrase
(catch) and the time line shows why. Every reason has its picture: the three world orders (pick), the multipolar world built
part by part (examiner's round), the agreements and India's gains, the two-way street of point 3 (sort), and a last tile.
usage: python3 make_lesson.py      (run from anywhere; rewrites lesson.json in this folder)"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, 'lesson.json')


def S(hi, dev, en): return {'hi': hi, 'dev': dev, 'en': en}


L = json.load(open(P))

L['style'] = {'hook': 'two-students', 'opening': 'predict-first', 'skeleton': 'exam-copy', 'exam': 'copy-on-board', 'ending': 'next-topic-link'}
L['question'] = {'text': '[[cmd|Examine]] [[n|any three]] reasons for the [[rel|friendly and cooperative relations]] between India and Russia [[when|after the disintegration]] of the Soviet Union.'}
L['hook'] = {'title': 'Class 12 · The End of Bipolarity · 6 marks',
             'text': 'One tap before any explaining: Riya writes the Bhilai steel plant, Aman more than 80 agreements. Both are true. Whose point scores?'}
L['intro'] = [
    S('Ye long answer ek dosti ki story hai, India aur Russia ki.',
      'ये लॉन्ग आंसर एक दोस्ती की स्टोरी है, इंडिया और रशिया की।',
      'This long answer is the story of a friendship, between India and Russia.'),
    S('Aur shuru me hi ek quick challenge hai, bas ek tap, dekhte hain tum pakad paate ho ya nahi.',
      'और शुरू में ही एक क्विक चैलेंज है, बस एक टैप, देखते हैं तुम पकड़ पाते हो या नहीं।',
      'And there is a quick challenge right at the start, just one tap; let us see if you can catch it.'),
]

# ---------------------------------------------------------------- section 1: the challenge and the phrase that decides it
s01 = {'id': 's01', 'title': 'The story', 'say': [
    S('India aur Russia pakke dost hain, aur examiner poochhta hai, kyon.',
      'इंडिया और रशिया पक्के दोस्त हैं, और एग्ज़ामिनर पूछता है, क्यों।',
      'India and Russia are firm friends, and the examiner asks why.'),
    S('Any three reasons chahiye, aur Examine yaani har reason khol kar likho.',
      'एनी थ्री रीज़न्स चाहिए, और एग्ज़ामिन यानी हर रीज़न खोल कर लिखो।',
      'He wants any three reasons, and Examine means each reason is opened up.'),
    S('Riya ne pehla reason likha Bhilai steel plant, aur Aman ne more than 80 agreements.',
      'रिया ने पहला रीज़न लिखा भिलाई स्टील प्लांट, और अमन ने मोर दैन एटी एग्रीमेंट्स।',
      'Riya wrote the Bhilai steel plant as her first reason, and Aman wrote more than 80 agreements.'),
], 'board': [
    {'type': 'question', 'at': 0, 'label': "CBQ · Teachers' bank"},
    {'type': 'fig', 'fig': 'split', 'at': 0.3},
    {'type': 'mark', 'target': 'rel', 'style': 'highlight', 'at': 0.3},
    {'type': 'show', 'ids': ['riya'], 'at': 0.4},
    {'type': 'show', 'ids': ['aman'], 'at': 0.7},
    {'type': 'mark', 'target': 'n', 'style': 'underline', 'at': 1.15},
    {'type': 'mark', 'target': 'cmd', 'style': 'underline', 'at': 1.55},
    {'type': 'pulse', 'ids': ['riya'], 'at': 2.25},
    {'type': 'pulse', 'ids': ['aman'], 'at': 2.65},
]}

s02 = {'id': 's02', 'title': 'Quick challenge', 'say': [
    S('Ab ek tap me batao, Riya aur Aman me se marks kiske point ko milenge?',
      'अब एक टैप में बताओ, रिया और अमन में से मार्क्स किसके पॉइंट को मिलेंगे?',
      'Now in one tap: between Riya and Aman, whose point gets the marks?'),
], 'board': [
    {'type': 'pulse', 'ids': ['riya'], 'at': 0.45},
    {'type': 'pulse', 'ids': ['aman'], 'at': 0.6},
    {'type': 'show', 'ids': ['yes'], 'at': 'ans'},
], 'ask': {'kind': 'mcq', 'bet': True, 'device': 'confidence-bet', 'prompt': 'Quick! Whose first fact earns marks?', 'xp': 10,
           'sure_say': [S('Itne pakke the, to ek baar aur dekho.', 'इतने पक्के थे, तो एक बार और देखो।', 'You were so sure; take one more look.')],
           'options': [
    {'v': 'riya', 't': 'Riya’s point', 'say': [
        S('Riya ka fact sahi hai, par ye kis desh ke saath tha, aur kab?', 'रिया का फ़ैक्ट सही है, पर ये किस देश के साथ था, और कब?', "Riya's fact is correct, but which country was it with, and when?"),
        S('Question ko ek baar aur padho, phir socho.', 'क्वेश्चन को एक बार और पढ़ो, फिर सोचो।', 'Read the question once more, and think again.')]},
    {'v': 'aman', 't': 'Aman’s point', 'ok': True, 'say': [
        S('Kya baat hai!', 'क्या बात है!', 'Brilliant!'),
        S('Marks Aman ke point ko milte hain, jabki Riya ka fact bhi sach hai.', 'मार्क्स अमन के पॉइंट को मिलते हैं, जबकि रिया का फ़ैक्ट भी सच है।', "The marks go to Aman's point, although Riya's fact is true as well.")]},
    {'v': 'both', 't': 'Both points', 'say': [
        S('Sach hona kaafi nahi hai, question ne ek time limit di hai.', 'सच होना काफ़ी नहीं है, क्वेश्चन ने एक टाइम लिमिट दी है।', 'Being true is not enough; the question has set a time limit.'),
        S('Use question me dhundho, phir socho.', 'उसे क्वेश्चन में ढूँढो, फिर सोचो।', 'Find it in the question, and think again.')]},
]}}

s03 = {'id': 's03', 'title': 'The phrase that decides', 'say': [
    S('Dono facts NCERT me hain, dono sach hain.', 'दोनों फ़ैक्ट्स एन सी ई आर टी में हैं, दोनों सच हैं।', 'Both facts are in NCERT, and both are true.'),
    S('To question ke kaun se words Riya ke fact ko bahar kar dete hain?', 'तो क्वेश्चन के कौन से वर्ड्स रिया के फ़ैक्ट को बाहर कर देते हैं?', "So which words of the question rule Riya's fact out?"),
], 'board': [
    {'type': 'mark', 'target': 'when', 'style': 'highlight', 'at': 'ans'},
    {'type': 'show', 'ids': ['axis', 'cut'], 'at': 'ok:1.3'},
    {'type': 'show', 'ids': ['after', 'adot'], 'at': 'ok:1.75'},
    {'type': 'show', 'ids': ['before', 'rdot'], 'at': 'ok:2.3'},
    {'type': 'show', 'ids': ['no'], 'at': 'ok:2.8'},
    {'type': 'pulse', 'ids': ['yes'], 'at': 'ok:3.5'},
], 'ask': {'kind': 'catch', 'device': 'trap-word', 'prompt': 'Tap the words that rule Riya’s fact out', 'xp': 10, 'options': [
    {'v': 'when', 't': 'after the disintegration', 'ok': True, 'say': [
        S('Bilkul sahi pakda!', 'बिल्कुल सही पकड़ा!', 'Spot on!'),
        S('After the disintegration yaani December 1991 ke baad, jab Soviet Union toota aur Russia uska successor state bana.',
          'आफ़्टर द डिसइंटीग्रेशन यानी दिसंबर उन्नीस सौ इक्यानवे के बाद, जब सोवियत यूनियन टूटा और रशिया उसका सक्सेसर स्टेट बना।',
          'After the disintegration means after December 1991, when the Soviet Union broke up and Russia became its successor state.'),
        S('Riya ka Bhilai wala fact USSR ke time ka hai, sach hai, par is question me uske koi marks nahi.',
          'रिया का भिलाई वाला फ़ैक्ट यू एस एस आर के टाइम का है, सच है, पर इस क्वेश्चन में उसके कोई मार्क्स नहीं।',
          "Riya's Bhilai fact is from the time of the USSR; it is true, but it earns no marks in this question."),
        S('Isliye har fact December 1991 ke baad ka hoga, desh ka naam Russia, aur ab copy shuru karte hain.', 'इसलिए हर फ़ैक्ट दिसंबर उन्नीस सौ इक्यानवे के बाद का होगा, देश का नाम रशिया, और अब कॉपी शुरू करते हैं।', 'So every fact will be from after December 1991, the country is Russia, and now we begin the copy.')]},
    {'v': 'n', 't': 'any three', 'say': [
        S('Any three sirf ginti batata hai, kitne points likhne hain.', 'एनी थ्री सिर्फ़ गिनती बताता है, कितने पॉइंट्स लिखने हैं।', 'Any three only gives the count of points.'),
        S('Riya ka fact kis time ka hai, wo batane wale words dhundho, phir socho.', 'रिया का फ़ैक्ट किस टाइम का है, वो बताने वाले वर्ड्स ढूँढो, फिर सोचो।', "Find the words about the time of Riya's fact, and think again.")]},
    {'v': 'cmd', 't': 'Examine', 'say': [
        S('Examine batata hai kaise likhna hai, ye koi fact bahar nahi karta.', 'एग्ज़ामिन बताता है कैसे लिखना है, ये कोई फ़ैक्ट बाहर नहीं करता।', 'Examine tells you how to write; it rules no fact out.'),
        S('Time batane wale words dhundho, phir socho.', 'टाइम बताने वाले वर्ड्स ढूँढो, फिर सोचो।', 'Find the words that give the time, and think again.')]},
    {'v': 'rel', 't': 'friendly and cooperative relations', 'say': [
        S('Riya ka fact bhi dosti ka hi hai, to ye words use bahar nahi karte.', 'रिया का फ़ैक्ट भी दोस्ती का ही है, तो ये वर्ड्स उसे बाहर नहीं करते।', "Riya's fact is about the friendship too, so these words do not rule it out."),
        S('Time batane wale words dhundho, phir socho.', 'टाइम बताने वाले वर्ड्स ढूँढो, फिर सोचो।', 'Find the words that give the time, and think again.')]},
]}}

# ---------------------------------------------------------------- section 2: reason 1, the world both want
s04 = {'id': 's04', 'title': 'The opening line', 'say': [
    S('Copy ka structure dekho: opening line, teen headed points do do marks ke, aur closing line.', 'कॉपी का स्ट्रक्चर देखो, ओपनिंग लाइन, तीन हेडेड पॉइंट्स दो दो मार्क्स के, और क्लोज़िंग लाइन।', 'Look at the shape of the copy: an opening line, three headed points of 2 marks each, and a closing line.'),
    S('Opening line likho: India has maintained good relations with all the post-communist countries, but its strongest relations are with Russia.',
      'ओपनिंग लाइन लिखो, इंडिया हैज़ मेंटेन्ड गुड रिलेशन्स विद ऑल द पोस्ट-कम्युनिस्ट कंट्रीज़, बट इट्स स्ट्रॉन्गेस्ट रिलेशन्स आर विद रशिया।',
      'Write the opening line: India has maintained good relations with all the post-communist countries, but its strongest relations are with Russia.'),
    S('Phir likho, the main reasons are, aur ab pehla reason.', 'फिर लिखो, द मेन रीज़न्स आर, और अब पहला रीज़न।', 'Then write: the main reasons are; and now the first reason.'),
], 'board': [
    {'type': 'fig', 'fig': 'worlds', 'at': 0.05},
    {'type': 'show', 'ids': ['sk1'], 'at': 0.25},
    {'type': 'show', 'ids': ['sk2'], 'at': 0.45},
    {'type': 'show', 'ids': ['sk3'], 'at': 0.8},
    {'type': 'show', 'ids': ['skg'], 'at': 1.05},
    {'type': 'write', 'wrap': True, 'color': 'blue', 'text': 'India has maintained good relations with all the post-communist countries,', 'at': 1.35},
    {'type': 'write', 'wrap': True, 'indent': 1, 'color': 'blue', 'text': 'but its strongest relations are with Russia. The main reasons are:', 'at': 1.8},
]}

s05 = {'id': 's05', 'title': 'Which world?', 'say': [
    S('Board par teen tarah ki duniya hain: ek superpower wali, do blocs wali, aur kai powers wali.',
      'बोर्ड पर तीन तरह की दुनिया हैं, एक सुपरपावर वाली, दो ब्लॉक्स वाली, और कई पावर्स वाली।',
      'The board shows three kinds of world: one with a single superpower, one with two blocs, and one with several powers.'),
    S('Cold War me do blocs the, aur 1991 ke baad sirf ek superpower bacha, US.',
      'कोल्ड वॉर में दो ब्लॉक्स थे, और उन्नीस सौ इक्यानवे के बाद सिर्फ़ एक सुपरपावर बचा, यू एस।',
      'In the Cold War there were two blocs, and after 1991 only one superpower was left, the US.'),
    S('India aur Russia dono kaisi duniya chahte hain?', 'इंडिया और रशिया दोनों कैसी दुनिया चाहते हैं?', 'What kind of world do India and Russia both want?'),
], 'board': [
    {'type': 'swap', 'hide': ['sk1', 'sk2', 'sk3', 'skg'], 'show': ['frame', 'w1'], 'at': 0.35},
    {'type': 'show', 'ids': ['w2'], 'at': 0.6},
    {'type': 'show', 'ids': ['w3'], 'at': 0.85},
    {'type': 'pulse', 'ids': ['w2'], 'at': 1.2},
    {'type': 'pulse', 'ids': ['w1'], 'at': 1.75},
    {'type': 'show', 'ids': ['g3'], 'at': 'ans'},
    {'type': 'pulse', 'ids': ['w3'], 'at': 'ok:2.4'},
], 'ask': {'kind': 'pick', 'device': 'predict-then-see', 'prompt': 'Reason 1: which world do both want?', 'xp': 10, 'options': [
    {'v': 'one', 't': 'One superpower', 'say': [
        S('Ye to wahi duniya hai jo 1991 ke baad bani.', 'ये तो वही दुनिया है, जो उन्नीस सौ इक्यानवे के बाद बनी।', 'That is the very world that came after 1991.'),
        S('Vision us duniya ka hai jo dono banana chahte hain, phir socho.', 'विज़न उस दुनिया का है, जो दोनों बनाना चाहते हैं, फिर सोचो।', 'A vision is about the world both want to build; think again.')]},
    {'v': 'two', 't': 'Two blocs', 'say': [
        S('Do blocs wali duniya to Cold War thi, jo 1991 me khatam hui.', 'दो ब्लॉक्स वाली दुनिया तो कोल्ड वॉर थी, जो उन्नीस सौ इक्यानवे में ख़त्म हुई।', 'The world of two blocs was the Cold War, which ended in 1991.'),
        S('Dono har desh ki independent foreign policy maante hain, phir socho.', 'दोनों हर देश की इंडिपेंडेंट फ़ॉरेन पॉलिसी मानते हैं, फिर सोचो।', 'Both believe in an independent foreign policy for every country; think again.')]},
    {'v': 'multi', 't': 'Several powers that co-exist', 'ok': True, 'say': [
        S('Wah!', 'वाह!', 'Wow!'),
        S('Kai powers saath saath co-exist karein, NCERT iske liye word deti hai, multipolar world.', 'कई पावर्स साथ साथ को-एग्ज़िस्ट करें, एन सी ई आर टी इसके लिए वर्ड देती है, मल्टीपोलर वर्ल्ड।', "Several powers co-existing side by side: NCERT's word for it is a multipolar world."),
        S('Ye vision dono ka shared hai, isliye heading hai: Shared vision of a multipolar world.', 'ये विज़न दोनों का शेयर्ड है, इसलिए हेडिंग है, शेयर्ड विज़न ऑफ़ अ मल्टीपोलर वर्ल्ड।', 'Both share this vision, so the heading is: Shared vision of a multipolar world.')]},
]}}

s06 = {'id': 's06', 'title': 'Inside the vision', 'say': [
    S('Ab is multipolar duniya ko bada karke dekho.', 'अब इस मल्टीपोलर दुनिया को बड़ा करके देखो।', 'Now look at this multipolar world up close.'),
    S('Zoya ne is vision par chaar lines likhi hain, aur aaj examiner tum ho.', 'ज़ोया ने इस विज़न पर चार लाइन्स लिखी हैं, और आज एग्ज़ामिनर तुम हो।', 'Zoya has written four lines on this vision, and today you are the examiner.'),
    S('Har line par tick ya cross, kaunsi lines galat hain?', 'हर लाइन पर टिक या क्रॉस, कौनसी लाइन्स ग़लत हैं?', 'A tick or a cross on each line: which lines are wrong?'),
], 'board': [
    {'type': 'swap', 'hide': ['frame', 'w1', 'w2', 'w3', 'g3'], 'show': ['big', 'mlab'], 'at': 0.4},
    {'type': 'show', 'ids': ['ring'], 'at': 0.8},
    {'type': 'copy', 'who': 'Zoya', 'lines': ['Several powers co-exist', 'Security is collective', 'Conflicts are settled by force', 'Big powers decide for small ones'], 'at': 1.0},
    {'type': 'pulse', 'ids': ['big'], 'at': 2.2},
    {'type': 'point', 'n': '1.', 'head': 'Shared vision of a multipolar world:', 'text': 'Both countries want a world order in which several powers co-exist, security is collective, conflicts are settled through negotiation,', 'at': 'ok:1.1'},
    {'type': 'show', 'ids': ['talk'], 'at': 'ok:1.6'},
    {'type': 'write', 'wrap': True, 'color': 'blue', 'text': 'every country has an independent foreign policy, and bodies like the UN are strengthened and democratised.', 'mark': '2', 'at': 'ok:3.3'},
    {'type': 'show', 'ids': ['un'], 'at': 'ok:3.6'},
], 'ask': {'kind': 'examine', 'device': 'be-the-examiner', 'prompt': 'Mark each line of Zoya’s vision', 'xp': 15, 'lines': [
    {'ok': True}, {'ok': True},
    {'ok': False, 'say': [S('Is line ko vision ke hisaab se dobara padho.', 'इस लाइन को विज़न के हिसाब से दोबारा पढ़ो।', 'Read this line again against the vision.'),
                          S('Jhagde suljhane ka tareeka kya hona chahiye, phir socho.', 'झगड़े सुलझाने का तरीक़ा क्या होना चाहिए, फिर सोचो।', 'How should conflicts be settled; think again.')]},
    {'ok': False, 'say': [S('Har desh ki foreign policy kaun tay kare?', 'हर देश की फ़ॉरेन पॉलिसी कौन तय करे?', "Who should decide each country's foreign policy?"),
                          S('Is line ko dobara padho, phir socho.', 'इस लाइन को दोबारा पढ़ो, फिर सोचो।', 'Read this line again, and think again.')]},
], 'hint': [S('Multipolar duniya me sab powers saath saath hain, koi kisi ka boss nahi.', 'मल्टीपोलर दुनिया में सब पावर्स साथ साथ हैं, कोई किसी का बॉस नहीं।', 'In a multipolar world all powers stand side by side; no one is anyone’s boss.')],
   'ok_say': [
    S('Kya examiner ho!', 'क्या एग्ज़ामिनर हो!', 'What an examiner!'),
    S('Teesri line galat thi, conflicts are settled through negotiation, force se nahi.', 'तीसरी लाइन ग़लत थी, कॉन्फ़्लिक्ट्स आर सेटल्ड थ्रू नेगोशिएशन, फ़ोर्स से नहीं।', 'The third line was wrong: conflicts are settled through negotiation, not by force.'),
    S('Aur chauthi bhi, vision me har desh apni foreign policy khud tay karta hai.', 'और चौथी भी, विज़न में हर देश अपनी फ़ॉरेन पॉलिसी ख़ुद तय करता है।', 'And the fourth too: in the vision every country decides its own foreign policy.'),
    S('Ab copy par likho: every country has an independent foreign policy, and bodies like the UN are strengthened and democratised.',
      'अब कॉपी पर लिखो, एवरी कंट्री हैज़ ऐन इंडिपेंडेंट फ़ॉरेन पॉलिसी, एंड बॉडीज़ लाइक द यू एन आर स्ट्रेंथन्ड एंड डेमोक्रटाइज़्ड।',
      'Now write on the copy: every country has an independent foreign policy, and bodies like the UN are strengthened and democratised.'),
    S('Democratised yaani UN ke decisions me zyada deshon ki awaaz, aur pehle point ke poore do marks.', 'डेमोक्रटाइज़्ड यानी यू एन के डिसीज़न्स में ज़्यादा देशों की आवाज़, और पहले पॉइंट के पूरे दो मार्क्स।', 'Democratised means more countries have a say in UN decisions; and point 1 gets its full 2 marks.'),
]}}

# ---------------------------------------------------------------- section 3: reason 2, the agreements
s07 = {'id': 's07', 'title': 'Point 2: the heading', 'say': [
    S('Ab doosra reason, aur yahan Aman ka fact kaam aata hai.', 'अब दूसरा रीज़न, और यहाँ अमन का फ़ैक्ट काम आता है।', "Now the second reason, and here Aman's fact comes in."),
    S('India aur Russia ke beech more than 80 bilateral agreements, Indo-Russian Strategic Agreement of 2001 ke part ke roop me.',
      'इंडिया और रशिया के बीच मोर दैन एटी बाइलैटरल एग्रीमेंट्स, इंडो-रशियन स्ट्रैटेजिक एग्रीमेंट ऑफ़ टू थाउज़ंड वन के पार्ट के रूप में।',
      'Between India and Russia, more than 80 bilateral agreements, as part of the Indo-Russian Strategic Agreement of 2001.'),
    S('Is fact par Aman aur Zoya ne alag headings likhi hain, kaun sahi hai?', 'इस फ़ैक्ट पर अमन और ज़ोया ने अलग हेडिंग्स लिखी हैं, कौन सही है?', 'Aman and Zoya have put different headings on this fact; who is right?'),
], 'board': [
    {'type': 'fig', 'fig': 'gains', 'at': 0.1},
    {'type': 'show', 'ids': ['ind', 'rus'], 'at': 0.55},
    {'type': 'show', 'ids': ['deal'], 'at': 1.35},
    {'type': 'show', 'ids': ['hA'], 'at': 2.1},
    {'type': 'show', 'ids': ['hZ'], 'at': 2.35},
    {'type': 'show', 'ids': ['xz', 'ta'], 'at': 'ans'},
    {'type': 'point', 'n': '2.', 'head': 'Strategic and political cooperation:', 'text': 'More than 80 bilateral agreements have been signed between India and Russia as part of the Indo-Russian Strategic Agreement of 2001.', 'at': 'ok:2.3'},
], 'ask': {'kind': 'tiles', 'device': 'next-step', 'prompt': 'Whose heading fits the fact?', 'xp': 10, 'options': [
    {'v': 'aman', 't': 'Aman', 'ok': True, 'say': [
        S('Ekdum sahi!', 'एकदम सही!', 'Exactly right!'),
        S('Agreements ek strategic aur political rishta banate hain, bilateral yaani do deshon ke beech.', 'एग्रीमेंट्स एक स्ट्रैटेजिक और पॉलिटिकल रिश्ता बनाते हैं, बाइलैटरल यानी दो देशों के बीच।', 'Agreements build a strategic and political relationship; bilateral means between two countries.'),
        S('Heading likho, Strategic and political cooperation, phir Aman ka fact.', 'हेडिंग लिखो, स्ट्रैटेजिक एंड पॉलिटिकल कोऑपरेशन, फिर अमन का फ़ैक्ट।', "Write the heading, Strategic and political cooperation, then Aman's fact.")]},
    {'v': 'zoya', 't': 'Zoya', 'say': [
        S('Zoya ki heading teesre reason ki hai, jahan arms aur oil ki baat hogi.', 'ज़ोया की हेडिंग तीसरे रीज़न की है, जहाँ आर्म्स और ऑयल की बात होगी।', "Zoya's heading belongs to the third reason, about arms and oil."),
        S('Agreements kis tarah ka rishta banate hain, phir socho.', 'एग्रीमेंट्स किस तरह का रिश्ता बनाते हैं, फिर सोचो।', 'What kind of relationship do agreements build; think again.')]},
    {'v': 'both', 't': 'Both', 'say': [
        S('Ek fact ke upar ek hi heading aati hai, aur ye do alag reasons ki headings hain.', 'एक फ़ैक्ट के ऊपर एक ही हेडिंग आती है, और ये दो अलग रीज़न्स की हेडिंग्स हैं।', 'One fact takes one heading, and these are the headings of two different reasons.'),
        S('Agreements kis tarah ka rishta banate hain, phir socho.', 'एग्रीमेंट्स किस तरह का रिश्ता बनाते हैं, फिर सोचो।', 'What kind of relationship do agreements build; think again.')]},
]}}

s08 = {'id': 's08', 'title': 'What Examine wants', 'say': [
    S('Bahut bachche yahin ruk jaate hain: heading, ek fact, aur agla point.', 'बहुत बच्चे यहीं रुक जाते हैं, हेडिंग, एक फ़ैक्ट, और अगला पॉइंट।', 'Many students stop right here: a heading, one fact, and on to the next point.'),
    S('Point 1 me humne heading ke baad poora vision khol kar likha tha.', 'पॉइंट वन में हमने हेडिंग के बाद पूरा विज़न खोल कर लिखा था।', 'In point 1 we wrote out the whole vision after the heading.'),
    S('To command word Examine hai, point 2 me abhi kya missing hai?', 'तो कमांड वर्ड एग्ज़ामिन है, पॉइंट टू में अभी क्या मिसिंग है?', 'The command word is Examine; what is point 2 still missing?'),
], 'board': [
    {'type': 'swap', 'hide': ['hA', 'hZ', 'xz', 'ta'], 'show': ['glab'], 'at': 'ok:1.5'},
    {'type': 'write', 'wrap': True, 'color': 'blue', 'text': 'India benefits on issues like Kashmir, energy supplies, sharing information on international terrorism,', 'at': 'ok:2.25'},
    {'type': 'show', 'ids': ['c1'], 'at': 'ok:2.45'},
    {'type': 'show', 'ids': ['c2'], 'at': 'ok:2.6'},
    {'type': 'show', 'ids': ['c3'], 'at': 'ok:2.85'},
    {'type': 'show', 'ids': ['c4'], 'at': 'ok:3.3'},
    {'type': 'write', 'wrap': True, 'indent': 1, 'color': 'blue', 'text': 'access to Central Asia and balancing its relations with China.', 'mark': '2', 'at': 'ok:3.35'},
    {'type': 'show', 'ids': ['c5'], 'at': 'ok:3.7'},
], 'ask': {'kind': 'mcq', 'device': 'next-step', 'prompt': '‘Examine’: what must point 2 still say?', 'xp': 10, 'options': [
    {'v': 'none', 't': 'Nothing: the fact is enough', 'say': [
        S('Heading aur ek fact se Examine poora nahi hota.', 'हेडिंग और एक फ़ैक्ट से एग्ज़ामिन पूरा नहीं होता।', 'A heading and one fact do not complete Examine.'),
        S('Point 1 ko dekho, wahan heading ke baad kitna likha tha, phir socho.', 'पॉइंट वन को देखो, वहाँ हेडिंग के बाद कितना लिखा था, फिर सोचो।', 'Look at point 1 and how much was written after the heading; think again.')]},
    {'v': 'who', 't': 'Who gains, on which issues', 'ok': True, 'say': [
        S('Ye hui na baat!', 'ये हुई न बात!', "That's the way!"),
        S('Examine ka matlab hai reason ko kholna, yahan, kisko kya mila, aur kis issue par.', 'एग्ज़ामिन का मतलब है रीज़न को खोलना, यहाँ, किसको क्या मिला, और किस इशू पर।', 'Examine means opening up the reason; here, who gained what, and on which issue.'),
        S('Copy par likho: India benefits on issues like Kashmir, energy supplies, sharing information on international terrorism.', 'कॉपी पर लिखो, इंडिया बेनिफ़िट्स ऑन इशूज़ लाइक कश्मीर, एनर्जी सप्लाइज़, शेयरिंग इन्फ़ॉर्मेशन ऑन इंटरनैशनल टेररिज़्म।', 'Write on the copy: India benefits on issues like Kashmir, energy supplies, sharing information on international terrorism.'),
        S('Phir: access to Central Asia and balancing its relations with China.', 'फिर, ऐक्सेस टू सेंट्रल एशिया, एंड बैलेंसिंग इट्स रिलेशन्स विद चाइना।', 'Then: access to Central Asia and balancing its relations with China.')]},
    {'v': 'hist', 't': 'The history of the friendship', 'say': [
        S('Purani kahani is question ne maangi hi nahi.', 'पुरानी कहानी इस क्वेश्चन ने माँगी ही नहीं।', 'This question never asked for the old story.'),
        S('Wo to 1991 se pehle ki baat ho jaati hai, phir socho.', 'वो तो उन्नीस सौ इक्यानवे से पहले की बात हो जाती है, फिर सोचो।', 'That slides back to before 1991; think again.')]},
]}}

# ---------------------------------------------------------------- section 4: reason 3, the two-way street
s09 = {'id': 's09', 'title': 'Sort the facts', 'say': [
    S('Dosti tabhi chalti hai jab dono taraf kuch mile, ek path Russia se India, ek India se Russia.',
      'दोस्ती तभी चलती है जब दोनों तरफ़ कुछ मिले, एक पाथ रशिया से इंडिया, एक इंडिया से रशिया।',
      'A friendship lasts only when both sides gain: one road from Russia to India, one from India to Russia.'),
    S('Teesra reason hai cooperation in defence, energy and science, aur yahin bachche direction galat likh dete hain.',
      'तीसरा रीज़न है कोऑपरेशन इन डिफ़ेंस, एनर्जी एंड साइंस, और यहीं बच्चे डायरेक्शन ग़लत लिख देते हैं।',
      'The third reason is cooperation in defence, energy and science, and this is where students get the direction wrong.'),
    S('Har fact par poochho, zaroorat kiski thi, to batao, har card kis box me jayega?',
      'हर फ़ैक्ट पर पूछो, ज़रूरत किसकी थी, तो बताओ, हर कार्ड किस बॉक्स में जाएगा?',
      'For each fact ask whose need it was; so, which box does each card go into?'),
], 'board': [
    {'type': 'fig', 'fig': 'twoway', 'at': 0.1},
    {'type': 'show', 'ids': ['ind', 'rus'], 'at': 0.3},
    {'type': 'show', 'ids': ['to_in', 'q'], 'at': 0.72},
    {'type': 'show', 'ids': ['to_ru'], 'at': 0.9},
    {'type': 'pulse', 'ids': ['to_in', 'to_ru'], 'at': 1.8},
    {'type': 'swap', 'hide': ['q'], 'show': ['l_ru'], 'at': 'ok:1.45'},
    {'type': 'show', 'ids': ['l_in'], 'at': 'ok:1.85'},
    {'type': 'show', 'ids': ['both'], 'at': 'ok:1.95'},
    {'type': 'point', 'n': '3.', 'head': 'Cooperation in defence, energy and science:', 'text': 'Russia benefits because India is one of the largest markets for its arms, and the Indian military gets most of its hardware from Russia.', 'at': 'ok:2.2'},
], 'ask': {'kind': 'sort', 'device': 'predict-then-see', 'prompt': 'Where does each fact go?', 'xp': 15, 'bins': ['India benefits', 'Russia benefits'], 'cards': [
    {'t': 'Oil needs', 'bin': 0, 'say': [S('Oil ki zaroorat kisko hai, phir socho.', 'ऑयल की ज़रूरत किसको है, फिर सोचो।', 'Who needs the oil; think again.')]},
    {'t': 'Arms market', 'bin': 1, 'say': [S('Arms bechta kaun hai, phir socho.', 'आर्म्स बेचता कौन है, फिर सोचो।', 'Who sells the arms; think again.')]},
    {'t': 'Cryogenic rocket', 'bin': 0, 'say': [S('Rocket ki zaroorat kisko thi, phir socho.', 'रॉकेट की ज़रूरत किसको थी, फिर सोचो।', 'Who needed the rocket; think again.')]},
    {'t': 'Nuclear energy', 'bin': 0, 'say': [S('Nuclear plans kiske hain, phir socho.', 'न्यूक्लियर प्लान्स किसके हैं, फिर सोचो।', 'Whose nuclear plans are these; think again.')]},
], 'hint': [S('Har card par do sawaal: diya kisne, aur zaroorat kiski thi.', 'हर कार्ड पर दो सवाल, दिया किसने, और ज़रूरत किसकी थी।', 'Two questions for every card: who gave it, and who needed it?')],
   'ok_say': [
    S('Shabaash!', 'शाबाश!', 'Well done!'),
    S('Is answer me Russia ka ek benefit hai, uske arms ka market, baaki teeno India ke hain.', 'इस आंसर में रशिया का एक बेनिफ़िट है, उसके आर्म्स का मार्केट, बाक़ी तीनों इंडिया के हैं।', "In this answer Russia has one benefit, the market for its arms; the other three are India's."),
    S('Isliye point 3 shuru hota hai: Russia benefits because India is one of the largest markets for its arms, and the Indian military gets most of its hardware from Russia.',
      'इसलिए पॉइंट थ्री शुरू होता है, रशिया बेनिफ़िट्स बिकॉज़ इंडिया इज़ वन ऑफ़ द लार्जेस्ट मार्केट्स फ़ॉर इट्स आर्म्स, एंड द इंडियन मिलिट्री गेट्स मोस्ट ऑफ़ इट्स हार्डवेयर फ़्रॉम रशिया।',
      'So point 3 begins: Russia benefits because India is one of the largest markets for its arms, and the Indian military gets most of its hardware from Russia.'),
]}}

s10 = {'id': 's10', 'title': 'Finish the copy', 'say': [
    S('To pehli line me Russia ka benefit aa gaya, ab India ka.', 'तो पहली लाइन में रशिया का बेनिफ़िट आ गया, अब इंडिया का।', "So the first line has Russia's benefit; now India's."),
    S('Likho: Russia is important for India’s oil needs and nuclear energy plans.', 'लिखो, रशिया इज़ इम्पॉर्टेंट फ़ॉर इंडियाज़ ऑयल नीड्स एंड न्यूक्लियर एनर्जी प्लान्स।', 'Write: Russia is important for India’s oil needs and nuclear energy plans.'),
    S('Phir: and it helped India’s space industry by giving the cryogenic rocket when India needed it.', 'फिर, एंड इट हेल्प्ड इंडियाज़ स्पेस इंडस्ट्री बाय गिविंग द क्रायोजेनिक रॉकेट व्हेन इंडिया नीडेड इट।', 'Then: and it helped India’s space industry by giving the cryogenic rocket when India needed it.'),
    S('Ab socho, koi chautha sach reason bhi likh do, to kitne extra marks milenge?', 'अब सोचो, कोई चौथा सच रीज़न भी लिख दो, तो कितने एक्स्ट्रा मार्क्स मिलेंगे?', 'Now think: if you also write a fourth true reason, how many extra marks do you get?'),
], 'board': [
    {'type': 'pulse', 'ids': ['l_in'], 'at': 1.2},
    {'type': 'write', 'wrap': True, 'color': 'blue', 'text': 'Russia is important for India’s oil needs and nuclear energy plans,', 'at': 1.4},
    {'type': 'write', 'wrap': True, 'indent': 1, 'color': 'blue', 'text': 'and it helped India’s space industry by giving the cryogenic rocket when India needed it.', 'mark': '2', 'at': 2.45},
    {'type': 'write', 'wrap': True, 'color': 'blue', 'text': 'Thus, mutual benefit, trust and a history of friendship have kept Indo-Russian relations cooperative.', 'at': 'ok:2.3'},
], 'ask': {'kind': 'tiles', 'device': 'what-if', 'prompt': 'A fourth true reason: extra marks?', 'xp': 10, 'options': [
    {'v': '0', 't': '0', 'ok': True, 'say': [
        S('Sahi jawab!', 'सही जवाब!', 'Right answer!'),
        S('Any three yaani teen points, har ek ke do marks, chautha kitna bhi sach ho, uske koi marks nahi.', 'एनी थ्री यानी तीन पॉइंट्स, हर एक के दो मार्क्स, चौथा कितना भी सच हो, उसके कोई मार्क्स नहीं।', 'Any three means three points of 2 marks each; a fourth, however true, earns nothing.'),
        S('Last me closing line: Thus, mutual benefit, trust and a history of friendship have kept Indo-Russian relations cooperative.', 'लास्ट में क्लोज़िंग लाइन, दस, म्यूचुअल बेनिफ़िट, ट्रस्ट एंड अ हिस्ट्री ऑफ़ फ़्रेंडशिप हैव केप्ट इंडो-रशियन रिलेशन्स कोऑपरेटिव।', 'Last, the closing line: Thus, mutual benefit, trust and a history of friendship have kept Indo-Russian relations cooperative.'),
        S('Copy poori, teen headed points, har ek ke do marks.', 'कॉपी पूरी, तीन हेडेड पॉइंट्स, हर एक के दो मार्क्स।', 'The copy is complete: three headed points of 2 marks each.')]},
    {'v': '1', 't': '1', 'say': [
        S('Question ne kitne reasons maange the, wahi count hote hain.', 'क्वेश्चन ने कितने रीज़न्स माँगे थे, वही काउंट होते हैं।', 'Only as many reasons as the question asked for are counted.'),
        S('Any three ka matlab yaad karo, phir socho.', 'एनी थ्री का मतलब याद करो, फिर सोचो।', 'Remember what any three means, and think again.')]},
    {'v': '2', 't': '2', 'say': [
        S('Har point ke do marks hain, par sirf teen points ke.', 'हर पॉइंट के दो मार्क्स हैं, पर सिर्फ़ तीन पॉइंट्स के।', 'Each point carries 2 marks, but only three points do.'),
        S('Question ne kitne reasons maange the, phir socho.', 'क्वेश्चन ने कितने रीज़न्स माँगे थे, फिर सोचो।', 'How many reasons did the question ask for; think again.')]},
]}}

L['sections'] = [
    {'id': 'read', 'title': 'Which facts count?', 'scenes': [s01, s02, s03]},
    {'id': 'r1', 'title': 'Reason 1: what both want', 'scenes': [s04, s05, s06]},
    {'id': 'r2', 'title': 'Reason 2: the agreements', 'scenes': [s07, s08]},
    {'id': 'r3', 'title': 'Reason 3: who gains what?', 'scenes': [s09, s10]},
]

json.dump(L, open(P, 'w'), ensure_ascii=False, indent=1)
print('wrote', P)
subprocess.run([sys.executable, os.path.join(HERE, 'fig_india_russia.py'), '--write'], check=True)
