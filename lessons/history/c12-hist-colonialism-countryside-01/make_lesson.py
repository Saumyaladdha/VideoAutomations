#!/usr/bin/env python3
"""Visual rework of c12-hist-colonialism-countryside-01: opening one-tap challenge on the deal picture, a picture for every
idea, quick asks around the four mark-earning decisions. Rewrites hook, style, intro, figures, sections and end of lesson.json;
the question, parts, words and remember are kept. Run it again any time: every value it writes is given here in full.
The map of the Bombay Deccan (figure `map`, scene s05b) is fig_map.svg, made by make_map.sh with pipeline/tools/map.py.
usage: python3 make_lesson.py"""
import json, os
from fig_deal import FIGS
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(HERE, 'lesson.json')
L = json.load(open(P))


def S(hi, dev, en): return {'hi': hi, 'dev': dev, 'en': en}


L['hook'] = {'title': 'Class 12 · History · 4 marks', 'text': 'One deal, two men, one receipt. Before any reading: who holds the proof?'}
L['style'] = {'hook': 'predict', 'opening': 'draw-first', 'skeleton': 'exam-copy', 'exam': 'copy-on-board', 'ending': 'real-life-link'}
L['intro'] = [
    S('Attharah sau tihattar ki ek deed hai, teen parts, 1, 1 aur 2 marks.', 'अट्ठारह सौ तिहत्तर की एक डीड है, तीन पार्ट्स, वन, वन और टू मार्क्स।', 'A deed of 1873, three parts, for 1, 1 and 2 marks.'),
    S('Padhne se pehle ek small game: is deal me jeet kiski hai?', 'पढ़ने से पहले एक स्मॉल गेम, इस डील में जीत किसकी है?', 'Before any reading, a small game: who wins in this deal?'),
]
L['figures'] = dict(FIGS)
L['figures']['map'] = open(os.path.join(HERE, 'fig_map.svg'), encoding='utf-8').read().strip()   # make_map.sh

rcpt_line = S('Har payment ka proof ek receipt, in your own handwriting.', 'हर पेमेंट का प्रूफ़ एक रिसीट, इन योर ओन हैंडराइटिंग।', 'The proof of each payment is a receipt, in your own handwriting.')

sec_read = {'id': 'read', 'title': 'The deal', 'scenes': [
    {'id': 's01', 'title': 'Sold, then hired',
     'say': [S('Karz me doobe peasant ne carriages aur bullocks moneylender ko bech diye, aur phir wahi hire par liye, chaar rupaye mahina.', 'क़र्ज़ में डूबे पीज़ेंट ने कैरिजेज़ और बुलक्स मनीलेंडर को बेच दिए, और फिर वही हायर पर लिए, चार रुपये महीना।', 'The peasant, sunk in debt, sold his carriages and bullocks to the moneylender, and then took the very same on hire, at four rupees a month.'),
             S('Proof ke liye ek receipt, in your own handwriting.', 'प्रूफ़ के लिए एक रिसीट, इन योर ओन हैंडराइटिंग।', 'For proof, a receipt, in your own handwriting.')],
     'board': [{'type': 'fig', 'fig': 'deal', 'at': 0},
               {'type': 'show', 'ids': ['pz', 'ml'], 'at': 0.1},
               {'type': 'show', 'ids': ['cart'], 'at': 0.25},
               {'type': 'show', 'ids': ['sold'], 'at': 0.45},
               {'type': 'show', 'ids': ['hire'], 'at': 0.65},
               {'type': 'show', 'ids': ['pay'], 'at': 0.85},
               {'type': 'show', 'ids': ['rc', 'rcq'], 'at': 1.2},
               {'type': 'question', 'label': 'The deed', 'at': 1.35},
               {'type': 'mark', 'target': 'same', 'style': 'highlight', 'at': 1.5},
               {'type': 'mark', 'target': 'rate', 'style': 'highlight', 'at': 1.6},
               {'type': 'mark', 'target': 'own', 'style': 'highlight', 'at': 1.75}]},
    {'id': 's01b', 'title': 'Who writes the receipt?',
     'say': [S('Ek tap me batao: receipt kiski handwriting me hogi?', 'एक टैप में बताओ, रिसीट किसकी हैंडराइटिंग में होगी?', 'In one tap: whose handwriting will the receipt be in?')],
     'board': [{'type': 'mark', 'target': 'own', 'style': 'underline', 'at': 'ok:1.2'},
               {'type': 'swap', 'hide': ['rcq'], 'show': ['pen'], 'at': 'ok:1.2'}],
     'ask': {'kind': 'pick', 'device': 'predict-then-see', 'prompt': 'Tap the man whose handwriting is on the receipt', 'xp': 10,
             'options': [
                 {'v': 'peasant', 't': 'The peasant’s', 'say': [
                     S('Deed peasant ki zubaani hai: I have sold to you.', 'डीड पीज़ेंट की ज़ुबानी है, आई हैव सोल्ड टू यू।', 'The deed is in the peasant\'s own voice: I have sold to you.'),
                     S('To your own handwriting kiski hui, phir socho.', 'तो योर ओन हैंडराइटिंग किसकी हुई, फिर सोचो।', 'So whose own handwriting is it; think again.')]},
                 {'v': 'ml', 't': 'The moneylender’s', 'ok': True, 'say': [
                     S('Wah, pakad liya!', 'वाह, पकड़ लिया!', 'Wow, you caught it!'),
                     S('Deed me you moneylender hai, to receipt uski handwriting me, aur proof bhi uske haath me.', 'डीड में यू मनीलेंडर है, तो रिसीट उसकी हैंडराइटिंग में, और प्रूफ़ भी उसके हाथ में।', 'In the deed, you is the moneylender, so the receipt is in his handwriting, and the proof is in his hands too.')]}],
             'hint': [S('Deed me I peasant hai; to your own handwriting kiski hai?', 'डीड में आई पीज़ेंट है, तो योर ओन हैंडराइटिंग किसकी है?', 'In the deed, I is the peasant; so whose is your own handwriting?')]}},
]}

sec_51 = {'id': 'p51', 'part': '5.1', 'title': '(5.1) The very same', 'scenes': [
    {'id': 's02', 'title': 'What the phrase reveals',
     'say': [S('(5.1): pehle carriages aur bullocks uske apne, phir deed kehti hai, I have sold to you.', 'फ़ाइव पॉइंट वन, पहले कैरिजेज़ और बुलक्स उसके अपने, फिर डीड कहती है, आई हैव सोल्ड टू यू।', '(5.1): first the carriages and bullocks are his own, then the deed says, I have sold to you.'),
             S('Aur ab on hire, the very same, chaar rupaye mahina.', 'और अब ऑन हायर, द वेरी सेम, चार रुपये महीना।', 'And now, on hire, the very same, at four rupees a month.'),
             S('Ye peasant ki condition ke baare me kya batata hai?', 'ये पीज़ेंट की कंडीशन के बारे में क्या बताता है?', 'What does this tell us about the peasant\'s condition?')],
     'board': [{'type': 'fig', 'fig': 'same', 'at': 0}, {'type': 'show', 'ids': ['bef'], 'at': 0.2},
               {'type': 'show', 'ids': ['aft'], 'at': 1.0}, {'type': 'show', 'ids': ['vs'], 'at': 1.35}, {'type': 'show', 'ids': ['rent'], 'at': 1.7},
               {'type': 'show', 'ids': ['hl'], 'at': 'ok:1.3'},
               {'type': 'point', 'n': '(5.1)', 'head': 'They reveal how helpless debt had made the peasant,', 'text': 'who now had to pay hire for the same carts and bullocks that the peasant had once owned.', 'mark': '1', 'at': 'ok:1.5'}],
     'ask': {'kind': 'mcq', 'device': 'next-step', 'prompt': 'What does “the very same” reveal about him?', 'xp': 10, 'options': [
         {'v': 'rich', 't': 'He owned carts and bullocks, so he was well off', 'say': [
             S('Tumne carts aur bullocks ki list ko uski wealth samajh liya.', 'तुमने कार्ट्स और बुलक्स की लिस्ट को उसकी वेल्थ समझ लिया।', 'You took the list of carts and bullocks as his wealth.'),
             S('Deed ki pehli line padho, I have sold to you, ye cheezein ab kiski hain, phir socho.', 'डीड की पहली लाइन पढ़ो, आई हैव सोल्ड टू यू, ये चीज़ें अब किसकी हैं, फिर सोचो।', 'Read the deed\'s first line, I have sold to you, and ask whose these things are now; think again.')]},
         {'v': 'help', 't': 'Debt made him helpless: he now hires what he once owned', 'ok': True, 'say': [
             S('Bahut khoob!', 'बहुत ख़ूब!', 'Very good!'),
             S('Jo carts aur bullocks kabhi uske apne the, unhi ka ab wo hire deta hai, yaani debt ne use helpless bana diya.', 'जो कार्ट्स और बुलक्स कभी उसके अपने थे, उन्हीं का अब वो हायर देता है, यानी डेट ने उसे हेल्पलेस बना दिया।', 'The carts and bullocks that were once his own, he now pays hire for: debt had made him helpless.')]},
         {'v': 'kind', 't': 'The moneylender kindly lent them back to him', 'say': [
             S('Tumne hire ko favour samajh liya.', 'तुमने हायर को फ़ेवर समझ लिया।', 'You took the hire as a favour.'),
             S('Deed kehti hai on hire, aur hire ke paise lagte hain, phir socho.', 'डीड कहती है ऑन हायर, और हायर के पैसे लगते हैं, फिर सोचो।', 'The deed says on hire, and hire costs money; think again.')]},
         {'v': 'new', 't': 'The moneylender gave him new carts to start again', 'say': [
             S('Tumne inhe new carts maan liya.', 'तुमने इन्हें न्यू कार्ट्स मान लिया।', 'You took them to be new carts.'),
             S('Phrase me the very same likha hai, new nahi, phir socho.', 'फ़्रेज़ में द वेरी सेम लिखा है, न्यू नहीं, फिर सोचो।', 'The phrase says the very same, not new; think again.')]}],
         'hint': [S('Jo cheez tumne bech di, use hire par lena pade, to tumhara haal kaisa hoga?', 'जो चीज़ तुमने बेच दी, उसे हायर पर लेना पड़े, तो तुम्हारा हाल कैसा होगा?', 'If you had to hire the very thing you sold, what would your condition be?')]}},
]}

sec_52 = {'id': 'p52', 'part': '5.2', 'title': '(5.2) Two questions, one mark', 'scenes': [
    {'id': 's03', 'title': 'The reason, from the box',
     'say': [S('(5.2) me do sawaal, mark ek; pehle reason, jo bachche aksar chhod dete hain.', 'फ़ाइव पॉइंट टू में दो सवाल, मार्क एक, पहले रीज़न, जो बच्चे अक्सर छोड़ देते हैं।', '(5.2) has two questions and one mark; first the reason, which students often leave out.'),
             S('Box kehta hai usne saari possessions de di thi; phir bhi hire se mana kyun nahi kar sakta tha?', 'बॉक्स कहता है उसने सारी पज़ेशन्स दे दी थीं, फिर भी हायर से मना क्यों नहीं कर सकता था?', 'The box says he had given over all his possessions; so why could he still not refuse the hire?'),
             S('Box ki kaunsi line ye batati hai?', 'बॉक्स की कौनसी लाइन ये बताती है?', 'Which line of the box tells us this?')],
     'board': [{'type': 'fig', 'fig': 'year', 'size': 's', 'at': 0}, {'type': 'question', 'label': 'The deed, for (5.2)', 'at': 0.05}, {'type': 'mark', 'target': 'rfs', 'style': 'highlight', 'at': 0.25},
               {'type': 'status', 'text': '1-mark source part: answer from the box', 'tone': 'blue', 'at': 0.4},
               {'type': 'mark', 'target': 'poss', 'style': 'underline', 'at': 1.2},
               {'type': 'mark', 'target': 'need', 'style': 'underline', 'at': 'ans'}],
     'ask': {'kind': 'catch', 'device': 'given-or-asked', 'prompt': 'Which words show why he could not refuse?', 'xp': 10, 'options': [
         {'v': 'sign', 't': 'He had to sign a deed of hire', 'say': [
             S('Deed sign karna to tareeka tha, ki animals kaise mile.', 'डीड साइन करना तो तरीक़ा था, कि ऐनिमल्स कैसे मिले।', 'Signing the deed was the way he got the animals.'),
             S('Sawaal poochhta hai ki wo mana kyun nahi kar sakta tha, phir socho.', 'सवाल पूछता है कि वो मना क्यों नहीं कर सकता था, फिर सोचो।', 'The question asks why he could not refuse; think again.')]},
         {'v': 'rent', 't': 'So he took land on rent and animals on hire', 'say': [
             S('Ye line batati hai ki usne kya kiya.', 'ये लाइन बताती है कि उसने क्या किया।', 'This line tells us what he did.'),
             S('Par kyun kiya, wo reason dhundho, phir socho.', 'पर क्यों किया, वो रीज़न ढूँढो, फिर सोचो।', 'But find the reason why he did it; think again.')]},
         {'v': 'need', 't': 'without animals he could not continue to cultivate', 'ok': True, 'say': [
             S('Haan, yahi!', 'हाँ, यही!', 'Yes, this one!'),
             S('Animals ke bina kheti hi continue nahi ho sakti thi, isliye mana karna possible nahi tha.', 'ऐनिमल्स के बिना खेती ही कंटिन्यू नहीं हो सकती थी, इसलिए मना करना पॉसिबल नहीं था।', 'Without animals he could not continue to cultivate, so refusing was not possible.')]},
         {'v': 'notown', 't': 'these animals and carts did not belong to him', 'say': [
             S('Ye deed ki ek condition hai, ki animals aur carts uske nahi hain.', 'ये डीड की एक कंडीशन है, कि ऐनिमल्स और कार्ट्स उसके नहीं हैं।', 'This is a condition of the deed: the animals and carts are not his.'),
             S('Ye reason nahi hai ki wo mana kyun nahi kar sakta tha, phir socho.', 'ये रीज़न नहीं है कि वो मना क्यों नहीं कर सकता था, फिर सोचो।', 'It is not the reason why he could not refuse; think again.')]}],
         'hint': [S('Peasant ko animals kis kaam ke liye chahiye the?', 'पीज़ेंट को ऐनिमल्स किस काम के लिए चाहिए थे?', 'What did the peasant need the animals for?'),
                  S('Wo kaam jis line me hai, wahi dhundho.', 'वो काम जिस लाइन में है, वही ढूँढो।', 'Find the line that names that work.')]}},
    {'id': 's04', 'title': 'The year\'s hire',
     'say': [S('Ab pehla half, hisaab: rate deed me words me hai, Rupees four a month, poore set ka.', 'अब पहला हाफ़, हिसाब, रेट डीड में वर्ड्स में है, रुपीज़ फ़ोर अ मंथ, पूरे सेट का।', 'Now the first half, the sum: the rate is in words in the deed, Rupees four a month, for the whole set.'),
             S('Question in one year poochhta hai; saal ka hire kitna?', 'क्वेश्चन इन वन ईयर पूछता है, साल का हायर कितना?', 'The question asks in one year; how much is the hire for the year?')],
     'board': [{'type': 'mark', 'target': 'rate', 'style': 'underline', 'at': 0.5},
               {'type': 'write', 'text': 'Rate: “Rupees four a month”', 'size': 'sm', 'color': 'blue', 'at': 0.55},
               {'type': 'mark', 'target': 'yr', 'style': 'highlight', 'at': 1.2},
               {'type': 'show', 'ids': ['fill'], 'at': 'ok:1.1'}, {'type': 'show', 'ids': ['tot'], 'at': 'ok:1.5'},
               {'type': 'write', 'text': '4 × 12 = 48', 'size': 'sm', 'color': 'blue', 'at': 'ok:1.6'},
               {'type': 'point', 'n': '(5.2)', 'head': 'The peasant would pay Rs 48 in a year.', 'text': 'Refusing was not possible, because the peasant could not continue to cultivate the land without animals.', 'mark': '1', 'at': 'ok:2.3'}],
     'ask': {'kind': 'mcq', 'device': 'compute', 'prompt': 'How much hire in one year?', 'xp': 10, 'options': [
         {'v': '4', 't': 'Rs 4', 'say': [
             S('Ye to ek mahine ka rate hai, jo deed me likha hai.', 'ये तो एक महीने का रेट है, जो डीड में लिखा है।', 'That is the rate for one month, as the deed writes it.'),
             S('Question one year poochh raha hai, phir socho.', 'क्वेश्चन वन ईयर पूछ रहा है, फिर सोचो।', 'The question asks for one year; think again.')]},
         {'v': '48', 't': 'Rs 48', 'ok': True, 'say': [
             S('Zabardast!', 'ज़बरदस्त!', 'Superb!'),
             S('Chaar rupaye mahina, barah mahine: adtalis rupaye saal ke.', 'चार रुपये महीना, बारह महीने, अड़तालीस रुपये साल के।', 'Four rupees a month, twelve months: forty-eight rupees a year.'),
             S('Aur box wala reason is sentence ka doosra half banta hai.', 'और बॉक्स वाला रीज़न इस सेंटेंस का दूसरा हाफ़ बनता है।', 'And the reason from the box becomes the second half of this sentence.')]},
         {'v': '192', 't': 'Rs 192', 'say': [
             S('Tumne har bullock ka alag hire maan liya.', 'तुमने हर बुलक का अलग हायर मान लिया।', 'You took a separate hire for each bullock.'),
             S('Deed kehti hai the hire thereof, yaani poore set ka ek hire, phir socho.', 'डीड कहती है द हायर देयरऑफ़, यानी पूरे सेट का एक हायर, फिर सोचो।', 'The deed says the hire thereof, one hire for the whole set; think again.')]}],
         'hint': [S('Ek mahine ka hire kitna hai, aur saal me kitne mahine?', 'एक महीने का हायर कितना है, और साल में कितने महीने?', 'How much is one month\'s hire, and how many months are in a year?')]}},
]}

sec_53 = {'id': 'p53', 'part': '5.3', 'title': '(5.3) Source, then chapter', 'scenes': [
    {'id': 's05', 'title': 'Point (I): the receipt clause',
     'say': [S('Last line: contend yaani claim karna.', 'लास्ट लाइन, कंटेंड यानी क्लेम करना।', 'The last line: contend means to claim.'),
             S('Neha ne is point ke liye teen lines likhi; tum examiner ho, kaunsi line galat hai?', 'नेहा ने इस पॉइंट के लिए तीन लाइन्स लिखीं, तुम एग्ज़ामिनर हो, कौनसी लाइन ग़लत है?', 'Neha wrote three lines for this point; you are the examiner: which line is wrong?')],
     'board': [{'type': 'fig', 'fig': 'rcpt', 'at': 0},
               {'type': 'write', 'text': 'Sample split: (I) 1 + (II) 1', 'size': 'sm', 'color': 'blue', 'at': 0},
               {'type': 'show', 'ids': ['pay'], 'at': 0.15},
               {'type': 'question', 'label': 'The deed, for (5.3)', 'at': 0.3},
               {'type': 'mark', 'target': 'rcpt', 'style': 'underline', 'at': 0.6}, {'type': 'show', 'ids': ['rq'], 'at': 0.8},
               {'type': 'copy', 'who': 'Neha', 'lines': ['The moneylender wrote the receipt.', 'No receipt: he could not claim payment.', 'So this condition protected him.'], 'at': 1.4},
               {'type': 'show', 'ids': ['den'], 'at': 'ok:1.2'},
               {'type': 'heading', 'text': '(5.3) From the source', 'at': 'ok:1.4'},
               {'type': 'point', 'n': '(5.3) (I)', 'head': 'The peasant had agreed not to claim', 'text': 'that the hire was paid if there was no receipt, so even a real payment could be denied.', 'mark': '1', 'at': 'ok:1.6'}],
     'ask': {'kind': 'examine', 'device': 'be-the-examiner', 'prompt': 'Mark each line of Neha’s point', 'xp': 10, 'lines': [
         {'ok': True, 'say': [S('Deed kehti hai your own handwriting, aur deed me you moneylender hai, phir socho.', 'डीड कहती है योर ओन हैंडराइटिंग, और डीड में यू मनीलेंडर है, फिर सोचो।', 'The deed says your own handwriting, and in the deed you is the moneylender; think again.')]},
         {'ok': True, 'say': [S('Last line padho, I shall not contend that the hire had been paid, phir socho.', 'लास्ट लाइन पढ़ो, आई शैल नॉट कंटेंड दैट द हायर हैड बीन पेड, फिर सोचो।', 'Read the last line, I shall not contend that the hire had been paid; think again.')]},
         {'ok': False, 'say': [S('Jo proof moneylender likhe aur wahi rakhe, wo peasant ko kaise bachayega, phir socho.', 'जो प्रूफ़ मनीलेंडर लिखे और वही रखे, वो पीज़ेंट को कैसे बचाएगा, फिर सोचो।', 'A proof the moneylender writes and keeps cannot protect the peasant so easily; think again.')]}],
         'ok_say': [S('Ekdum sahi!', 'एकदम सही!', 'Exactly right!'),
                    S('Teesri line galat thi: receipt nahi, to peasant claim hi nahi kar sakta, yaani sach me diya paisa bhi deny ho sakta tha.', 'तीसरी लाइन ग़लत थी, रिसीट नहीं, तो पीज़ेंट क्लेम ही नहीं कर सकता, यानी सच में दिया पैसा भी डिनाई हो सकता था।', 'The third line was wrong: with no receipt the peasant cannot even claim, so money really paid could still be denied.')],
         'hint': [S('Har line ko deed ki last do lines se milao.', 'हर लाइन को डीड की लास्ट दो लाइन्स से मिलाओ।', 'Match each line with the last two lines of the deed.')]}},
]}

# The map: where the deed comes from. NCERT, "A Revolt in the Countryside: The Bombay Deccan": the movement began at Supa, a large village in
# Poona district (12 May 1875); account books burnt and debt bonds destroyed; from Poona the revolt spread to Ahmednagar; then the commission of enquiry.
# Each pin appears as Sir names the place. A section holds one pinned figure, so s06 gets its own section and pins `rcpt` again.
sec_map = {'id': 'p53m', 'part': '5.3', 'title': '(5.3) The Bombay Deccan', 'scenes': [
    {'id': 's05b', 'title': 'Where the ryots rose, 1875',
     'say': [S('Ye deed Bombay Deccan ki hai: Bombay se andar, Poona ki taraf.', 'ये डीड बॉम्बे डेक्कन की है, बॉम्बे से अंदर, पूना की तरफ़।', 'This deed is from the Bombay Deccan: inland from Bombay, towards Poona.'),
             S('Attharah sau pachhattar me Poona ke Supa gaon se revolt utha: ryots ne moneylenders ke account books jalaye aur debt bonds destroy kiye.', 'अट्ठारह सौ पचहत्तर में पूना के सूपा गाँव से रिवोल्ट उठा, रैयतों ने मनीलेंडर्स के अकाउंट बुक्स जलाए और डेट बॉन्ड्स डिस्ट्रॉय किए।', 'In 1875 a revolt began at Supa, a village in Poona district: ryots burnt the moneylenders\' account books and destroyed debt bonds.'),
             S('Revolt Ahmednagar tak phaila, aur iski jaanch ke liye Deccan Riots Commission bani.', 'रिवोल्ट अहमदनगर तक फैला, और इसकी जाँच के लिए डेक्कन रायट्स कमीशन बनी।', 'The revolt spread to Ahmednagar, and the Deccan Riots Commission was set up to enquire into it.')],
     'board': [{'type': 'fig', 'fig': 'map', 'at': 0},
               {'type': 'status', 'text': 'The Bombay Deccan', 'tone': 'blue', 'at': 0.3},
               {'type': 'show', 'ids': ['pin_bombay'], 'at': 0.55}, {'type': 'show', 'ids': ['lab_bombay'], 'at': 0.62},
               {'type': 'show', 'ids': ['pin_poona'], 'at': 0.82}, {'type': 'show', 'ids': ['lab_poona'], 'at': 0.9},
               {'type': 'pulse', 'ids': ['pin_poona'], 'at': 1.2},
               {'type': 'show', 'ids': ['pin_supa'], 'at': 1.28}, {'type': 'show', 'ids': ['lab_supa'], 'at': 1.36},
               {'type': 'status', 'text': '1875: account books burnt, bonds destroyed', 'tone': 'amber', 'at': 1.65},
               {'type': 'show', 'ids': ['pin_ahmednagar'], 'at': 2.12}, {'type': 'show', 'ids': ['lab_ahmednagar'], 'at': 2.2},
               {'type': 'status', 'text': 'Enquiry: the Deccan Riots Commission', 'tone': 'blue', 'at': 2.7}]},
]}

sec_53b = {'id': 'p53b', 'part': '5.3', 'title': '(5.3) The ryots’ complaint', 'scenes': [
    {'id': 's06', 'title': 'Point (II): from the chapter',
     'say': [S('Doosra point box me nahi: box ryots ki ek bhi complaint nahi chhapta.', 'दूसरा पॉइंट बॉक्स में नहीं, बॉक्स रैयतों की एक भी कंप्लेंट नहीं छापता।', 'The second point is not in the box: the box does not print a single complaint of the ryots.'),
             S('Deccan Riots Commission ke paas ryots ki petitions thi; kaunsi complaint is condition ko hathiyaar banati hai?', 'डेक्कन रायट्स कमीशन के पास रैयतों की पिटिशन्स थीं, कौनसी कंप्लेंट इस कंडीशन को हथियार बनाती है?', 'The Deccan Riots Commission had the ryots\' petitions; which complaint turns this condition into a weapon?')],
     'board': [{'type': 'fig', 'fig': 'rcpt', 'at': 0}, {'type': 'show', 'ids': ['pay', 'rq', 'den'], 'at': 0},
               {'type': 'pulse', 'ids': ['rq'], 'at': 0.5},
               {'type': 'heading', 'text': '(5.3) From the chapter', 'at': 1.0},
               {'type': 'swap', 'hide': ['rq'], 'show': ['ref'], 'at': 'ans'},
               {'type': 'show', 'ids': ['again'], 'at': 'ok:1.4'},
               {'type': 'point', 'n': '(II)', 'head': 'Ryots complained that moneylenders', 'text': 'refused to give receipts. The peasant could thus be asked to pay again, and such deeds could be enforced through the court.', 'mark': '1', 'at': 'ok:1.6'},
               {'type': 'show', 'ids': ['court'], 'at': 'ok:2.4'}],
     'ask': {'kind': 'mcq', 'device': 'next-step', 'prompt': 'Which complaint fits the receipt condition?', 'xp': 10, 'options': [
         {'v': 'rcpt', 't': 'Moneylenders refused to give receipts', 'ok': True, 'say': [
             S('Kamaal!', 'कमाल!', 'Excellent!'),
             S('Receipt di hi nahi, to payment hua hi nahi maana jaata, aur peasant se dobara maanga ja sakta tha.', 'रिसीट दी ही नहीं, तो पेमेंट हुआ ही नहीं माना जाता, और पीज़ेंट से दोबारा माँगा जा सकता था।', 'If no receipt was given, the payment counted as never made, and the peasant could be asked to pay again.'),
             S('Aur chapter batata hai, box nahi: aisi deeds court ke through enforce ho sakti thi.', 'और चैप्टर बताता है, बॉक्स नहीं, ऐसी डीड्स कोर्ट के थ्रू एनफ़ोर्स हो सकती थीं।', 'And the chapter, not the box, tells us: such deeds could be enforced through the court.')]},
         {'v': 'bond', 't': 'They forced a new bond every three years', 'say': [
             S('Ye complaint sach hai, chapter me hai.', 'ये कंप्लेंट सच है, चैप्टर में है।', 'This complaint is true; it is in the chapter.'),
             S('Par isme receipt ki baat kahan hai, phir socho.', 'पर इसमें रिसीट की बात कहाँ है, फिर सोचो।', 'But there is nothing about a receipt in it; think again.')]},
         {'v': 'int', 't': 'Over Rs 2,000 interest on a loan of Rs 100', 'say': [
             S('Ye bhi chapter ki sachchi complaint hai, interest ke baare me.', 'ये भी चैप्टर की सच्ची कंप्लेंट है, इंटरेस्ट के बारे में।', 'This too is a true complaint from the chapter, about interest.'),
             S('Par hamari condition receipt ki hai, phir socho.', 'पर हमारी कंडीशन रिसीट की है, फिर सोचो।', 'But our condition is about the receipt; think again.')]},
         {'v': 'again', 't': 'He agreed not to claim payment without a receipt', 'say': [
             S('Ye to deed ki apni line hai, yaani point (I) dobara.', 'ये तो डीड की अपनी लाइन है, यानी पॉइंट वन दोबारा।', 'That is the deed\'s own line, so point (I) again.'),
             S('Question ryots ki complaint maangta hai, jo chapter me hai, phir socho.', 'क्वेश्चन रैयतों की कंप्लेंट माँगता है, जो चैप्टर में है, फिर सोचो।', 'The question asks for the ryots\' complaint, which is in the chapter; think again.')]}],
         'hint': [S('Point (I) box se aa chuka; ab chapter ki wo complaint dhundho jo isi condition ko peasant ke khilaaf kar de.', 'पॉइंट वन बॉक्स से आ चुका, अब चैप्टर की वो कंप्लेंट ढूँढो जो इसी कंडीशन को पीज़ेंट के ख़िलाफ़ कर दे।', 'Point (I) has come from the box; now find the chapter\'s complaint that turns this very condition against the peasant.')]}},
]}

L['sections'] = [sec_read, sec_51, sec_52, sec_53, sec_map, sec_53b]
L['end'] = {'title': 'Sold, then hired back', 'card': 'No receipt, no proof of payment.', 'card_at': 1.5, 'say': [
    S('Aaj bhi fees dete ho to receipt maangte ho: likha hua proof hi payment ko payment banata hai.', 'आज भी फ़ीस देते हो तो रिसीट माँगते हो, लिखा हुआ प्रूफ़ ही पेमेंट को पेमेंट बनाता है।', 'Even today you ask for a receipt when you pay fees: written proof is what makes a payment count.'),
    S('Is peasant ke liye wo proof moneylender ke haath me tha.', 'इस पीज़ेंट के लिए वो प्रूफ़ मनीलेंडर के हाथ में था।', 'For this peasant, that proof was in the moneylender\'s hands.'),
    S('Yaad rakho: ek mark ke parts source ke apne words se likho.', 'याद रखो, एक मार्क के पार्ट्स सोर्स के अपने वर्ड्स से लिखो।', 'Remember: write the one-mark parts in the source\'s own words.'),
    S('Aur do mark ke part me ek point source se, ek chapter se.', 'और दो मार्क के पार्ट में एक पॉइंट सोर्स से, एक चैप्टर से।', 'And in the two-mark part, one point from the source and one from the chapter.')],
    'remember_at': [2.4, 3.4]}

json.dump(L, open(P, 'w'), ensure_ascii=False, indent=1)
print('wrote', P)
