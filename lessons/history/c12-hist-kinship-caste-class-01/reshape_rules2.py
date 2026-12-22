#!/usr/bin/env python3
"""Reshapes this lesson to rules version 2 (pipeline/rules/teacher-review.md): 8 marks, 5 asks, short feedback, the end shows the model answer.
Second pass, 21 December 2026 (the outsider test of R7, the figure rule and the tap rule): every ask now needs the chapter
(which evidence matched or broke a rule, the turn after four matches, whose gotra the queens kept, who were regarded as mlechchhas,
the term polyandry and the careful word "suggests"); the catch on "exactly" and the mcq on the conclusion were read off the screen and are gone.
It rewrites the spoken parts and the board of lesson.json in place and keeps the id, the question, the teachers' model answer
(question.json, word for word in the points) and the figures (fig_board.py --write puts those in).
usage: python3 reshape_rules2.py && python3 fig_board.py --write
Standard library only."""
import os, json

HERE = os.path.dirname(os.path.abspath(__file__))


def S(hi, dev, en):
    return {'hi': hi, 'dev': dev, 'en': en}


def P(n, head, text, at, mark='½'):
    d = {'type': 'point', 'head': head, 'text': text, 'mark': mark, 'at': at}
    if n:
        d = {'type': 'point', 'n': n, 'head': head, 'text': text, 'mark': mark, 'at': at}
    return d


def show(at, *ids):
    return {'type': 'show', 'ids': list(ids), 'at': at}


def pulse(at, *ids):
    return {'type': 'pulse', 'ids': list(ids), 'at': at}


# ---------------------------------------------------------------- the copy: the teachers' model answer, word for word
OP1 = 'The Dharmasutras and Dharmashastras were Sanskrit texts in which Brahmanas laid down norms for society.'
OP2 = 'They claimed that everybody had to obey these norms, but historians compare them with other evidence.'
PTS = {
    'I': ('The second view is not fully correct,', 'because studies of other traditions show that these norms were on the whole recognised as authoritative.'),
    'II': ('Most ruling dynasties claimed to follow patriliny,', 'though there were variations in practice.'),
    'III': ('Other textual traditions', 'generally show kings and priests as rich, which partly matches the Brahmanical rules about access to wealth.'),
    'IV': ('The Manusmriti', 'said that chandalas had to live outside the village, and Xuan Zang also observed executioners and scavengers living outside the city.'),
    'V': ('The first view is also not correct,', 'as the influence of Brahmanas was not all-pervasive in a subcontinent with great regional diversity and difficult communication.'),
    'VI': ("Women were expected to adopt the husband's gotra,", "but many Satavahana queens evidently retained names derived from their father's gotra."),
    'VII': ('Some of these queens belonged to the same gotra,', 'which went against the ideal of exogamy.'),
    'VIII': ('Only Kshatriyas were supposed to be kings,', 'yet the Shungas and Kanvas were Brahmanas, and the Shakas were regarded as mlechchhas.'),
    'IX': ('Trade was meant for Vaishyas,', 'but Charudatta in the Mrichchhakatika is both a Brahmana and a merchant.'),
    'X': ("Some members of the silk weavers' guild at Mandasor", 'took up other occupations instead of following only their craft.'),
    'XI': ("Draupadi's marriage with the Pandavas", 'suggests that polyandry may have been prevalent amongst ruling elites, though it may have seemed undesirable to Brahmanas.'),
    'XII': ('The Matanga Jataka,', 'in which a chandala questions pride of birth, shows that such norms were also challenged.'),
}
THUS = 'Thus, both views are one-sided.'
THUS_TEXT = ('These texts tell us what their authors wanted society to be, and they did influence people. '
             'However, real life was more varied, so they must be read with other sources.')


def pt(n, at):
    return P(f'({n})', PTS[n][0], PTS[n][1], at)


# ---------------------------------------------------------------- the lesson
INTRO = [S('Aath marks, do views: decision evidence se hoga.',
           'आठ मार्क्स, दो व्यूज़, डिसीज़न एविडेंस से होगा।',
           'Eight marks, two views: the evidence will decide.')]

PHIR = 'phir socho.'
SECTIONS = [
    # 1. the two views, and the first ask: the student sorts four cases of the chapter before Sir has said anything about them
    {'id': 'claims', 'title': 'Two claims', 'scenes': [
        {'id': 's01', 'title': 'Two views',
         'say': [S('Dharmasutras aur Dharmashastras par do views hain.',
                   'धर्मसूत्र और धर्मशास्त्र पर दो व्यूज़ हैं।',
                   'There are two views about the Dharmasutras and Dharmashastras.'),
                 S('Pehla view: texts batate hain log exactly kaise jeete the.',
                   'पहला व्यू, टेक्स्ट्स बताते हैं लोग एग्ज़ैक्टली कैसे जीते थे।',
                   'The first view: the texts tell us exactly how people lived.'),
                 S('Doosra view: real life se inka koi connection nahi.',
                   'दूसरा व्यू, रियल लाइफ़ से इनका कोई कनेक्शन नहीं।',
                   'The second view: they had no connection with real life.')],
         'board': [{'type': 'question', 'label': 'Competency-based question', 'sub': '8 marks', 'at': 0},
                   {'type': 'fig', 'fig': 'meet', 'at': 0.5}, show(1.3, 'v1'), show(2.3, 'v2')]},
        {'id': 's01b', 'title': 'Four cases from the chapter',
         'say': [S('Chapter yaad karo: in cases me practice ne rule match kiya, ya toda?',
                   'चैप्टर याद करो, इन केसेज़ में प्रैक्टिस ने रूल मैच किया, या तोड़ा?',
                   'Recall the chapter: in these cases, did practice match the rule, or break it?')],
         'board': [pulse(0.3, 'v1', 'v2')],
         'ask': {'kind': 'sort', 'device': 'predict-then-see', 'prompt': 'Did practice match the texts’ rule, or break it?', 'xp': 10,
                 'bins': ['Matched the rule', 'Broke the rule'],
                 'cards': [
                     {'t': 'Xuan Zang’s report', 'bin': 0, 'say': [S(
                         'Manusmriti ne chandalas ko village ke bahar rakha; Xuan Zang ne kya dekha, ' + PHIR,
                         'मनुस्मृति ने चांडालों को विलेज के बाहर रखा, श्वैन त्सांग ने क्या देखा, फिर सोचो।',
                         'The Manusmriti placed chandalas outside the village; recall what Xuan Zang observed, and think again.')]},
                     {'t': 'Shunga, Kanva kings', 'bin': 1, 'say': [S(
                         'Rule me kings sirf Kshatriyas the; in kings ka varna yaad karo, ' + PHIR,
                         'रूल में किंग्स सिर्फ़ क्षत्रिय थे, इन किंग्स का वर्ण याद करो, फिर सोचो।',
                         'By the rule only Kshatriyas were kings; recall the varna of these kings, and think again.')]},
                     {'t': 'Dynasties’ descent', 'bin': 0, 'say': [S(
                         'Zyaadatar ruling dynasties patriliny follow karne ka claim karti thi; ' + PHIR,
                         'ज़्यादातर रूलिंग डाइनेस्टीज़ पैट्रिलिनी फ़ॉलो करने का क्लेम करती थीं, फिर सोचो।',
                         'Most ruling dynasties claimed to follow patriliny; think again.')]},
                     {'t': 'Charudatta’s trade', 'bin': 1, 'say': [S(
                         'Trade Vaishyas ka kaam tha; Charudatta ka varna yaad karo, ' + PHIR,
                         'ट्रेड वैश्यों का काम था, चारुदत्त का वर्ण याद करो, फिर सोचो।',
                         'Trade was the work of Vaishyas; recall Charudatta’s varna, and think again.')]}],
                 'ok_say': [S('Sahi, do me rule match hua, do me toota: evidence dono taraf hai.',
                              'सही, दो में रूल मैच हुआ, दो में टूटा, एविडेंस दोनों तरफ़ है।',
                              'Right: in two the rule was matched, in two it was broken: there is evidence on both sides.')],
                 'hint': [S('Har card par poocho: rule kya tha, aur hua kya?',
                            'हर कार्ड पर पूछो, रूल क्या था, और हुआ क्या?',
                            'Ask of each card: what was the rule, and what happened?')]}},
        {'id': 's01c', 'title': 'Two strong words',
         'say': [S('Jo match hua wo no connection ko todta hai; jo toota wo exactly ko.',
                   'जो मैच हुआ वो नो कनेक्शन को तोड़ता है, जो टूटा वो एग्ज़ैक्टली को।',
                   'What matched breaks “no connection”; what broke breaks “exactly”.')],
         'board': [{'type': 'mark', 'target': 'noc', 'style': 'underline', 'at': 0.3}, show(0.35, 'x2'),
                   {'type': 'mark', 'target': 'exa', 'style': 'underline', 'at': 0.75}, show(0.8, 'x1')]},
    ]},
    # 2. the opening of the copy
    {'id': 'open', 'title': 'The opening', 'scenes': [
        {'id': 's02', 'title': 'The opening',
         'say': [S('Copy ki opening: ye Sanskrit texts the, jinme Brahmanas ne norms lay down kiye.',
                   'कॉपी की ओपनिंग, ये संस्कृत टेक्स्ट्स थे, जिनमें ब्राह्मणों ने नॉर्म्स ले डाउन किए।',
                   'The opening of the copy: these were Sanskrit texts in which Brahmanas laid down norms.'),
                 S('Claim tha sab maanein; par historians inhe doosre evidence se compare karte hain.',
                   'क्लेम था सब मानें, पर हिस्टोरियन्स इन्हें दूसरे एविडेंस से कंपेयर करते हैं।',
                   'They claimed everybody had to obey; but historians compare them with other evidence.')],
         'board': [{'type': 'write', 'wrap': True, 'color': 'blue', 'text': OP1, 'mark': '½', 'at': 0.35},
                   {'type': 'write', 'wrap': True, 'color': 'blue', 'text': OP2, 'mark': '½', 'at': 1.2},
                   {'type': 'write', 'size': 'sm', 'color': 'navy', 'text': 'Sample split: 1 + 12 × ½ + 1 = 8 marks', 'at': 1.8}]},
    ]},
    # 3. the second view: four matches, then the turn
    {'id': 'second', 'title': 'Second view: (I)–(IV), then the turn', 'scenes': [
        {'id': 's04', 'title': 'Matches: (I) and (II)',
         'say': [S('Point one: doosri traditions in norms ko on the whole authoritative maanti thi.',
                   'पॉइंट वन, दूसरी ट्रेडिशन्स इन नॉर्म्स को ऑन द होल ऑथोरिटेटिव मानती थीं।',
                   'Point one: other traditions on the whole recognised these norms as authoritative.'),
                 S('Point two: zyaadatar dynasties ne patriliny claim ki.',
                   'पॉइंट टू, ज़्यादातर डाइनेस्टीज़ ने पैट्रिलिनी क्लेम की।',
                   'Point two: most ruling dynasties claimed to follow patriliny.')],
         'board': [{'type': 'fig', 'fig': 'matches', 'at': 0}, pt('I', 0.25), show(0.6, 'm1'), pt('II', 1.25), show(1.6, 'm2')]},
        {'id': 's04b', 'title': 'Matches: (III) and (IV)',
         'say': [S('Point three: doosre texts kings aur priests ko rich dikhate hain: partly match.',
                   'पॉइंट थ्री, दूसरे टेक्स्ट्स किंग्स और प्रीस्ट्स को रिच दिखाते हैं, पार्टली मैच।',
                   'Point three: other texts show kings and priests as rich: a partial match.'),
                 S('Point four: Manusmriti ka rule, aur Xuan Zang ne wahi dekha.',
                   'पॉइंट फ़ोर, मनुस्मृति का रूल, और श्वैन त्सांग ने वही देखा।',
                   'Point four: the rule of the Manusmriti, and Xuan Zang observed the same.')],
         'board': [pt('III', 0.25), show(0.55, 'm3'), pt('IV', 1.3), show(1.6, 'm4'), show(1.85, 'v2x')]},
        {'id': 's05', 'title': 'The turn',
         'say': [S('Par pehla view bhi correct nahi: ye texts sabki life shape kyun nahi kar paaye?',
                   'पर पहला व्यू भी करेक्ट नहीं, ये टेक्स्ट्स सबकी लाइफ़ शेप क्यों नहीं कर पाए?',
                   'But the first view is also not correct: why could these texts not shape everyone’s life?')],
         'board': [show(0.3, 'v1q'), pt('V', 'ans')],
         'ask': {'kind': 'mcq', 'device': 'why', 'prompt': 'Why could these texts not shape everyone’s life?', 'xp': 10,
                 'options': [
                     {'v': 'late', 't': 'They were written long after these dynasties ended', 'say': [S(
                         'Manusmriti 200 BCE se 200 CE ke beech compile hui, inhi dynasties ke time; ' + PHIR,
                         'मनुस्मृति टू हंड्रेड बी सी ई से टू हंड्रेड सी ई के बीच कंपाइल हुई, इन्हीं डाइनेस्टीज़ के टाइम, फिर सोचो।',
                         'The Manusmriti was compiled between about 200 BCE and 200 CE, in the time of these dynasties; think again.')]},
                     {'v': 'ok', 't': 'Brahmanas’ influence was not all-pervasive: regional diversity, difficult communication', 'ok': True, 'say': [S(
                         'Haan, great regional diversity aur difficult communication: influence all-pervasive nahi tha.',
                         'हाँ, ग्रेट रीजनल डाइवर्सिटी और डिफ़िकल्ट कम्युनिकेशन, इन्फ़्लुएंस ऑल परवेसिव नहीं था।',
                         'Yes: great regional diversity and difficult communication: the influence was not all-pervasive.')]},
                     {'v': 'bud', 't': 'Buddhism had replaced Brahmanical ideas everywhere', 'say': [S(
                         'Buddhists ne varna order ki critique ki; replace hona chapter nahi kehta, ' + PHIR,
                         'बुद्धिस्ट्स ने वर्ण ऑर्डर की क्रिटीक की, रिप्लेस होना चैप्टर नहीं कहता, फिर सोचो।',
                         'The Buddhists developed a critique of the varna order; the chapter does not say it was replaced; think again.')]}],
                 'hint': [S('Socho: ek rule poore subcontinent tak kaise pahunchta?',
                            'सोचो, एक रूल पूरे सबकॉन्टिनेंट तक कैसे पहुँचता?',
                            'Think: how would one rule reach the whole subcontinent?')]}},
    ]},
    # 4. the first view: gotra
    {'id': 'gotra', 'title': 'First view: (VI), (VII)', 'scenes': [
        {'id': 's06', 'title': 'Whose gotra?',
         'say': [S('Gotra rule: marriage ke baad woman husband ka gotra adopt kare.',
                   'गोत्र रूल, मैरिज के बाद वुमन हस्बैंड का गोत्र अडॉप्ट करे।',
                   "The gotra rule: after marriage a woman was to adopt her husband's gotra."),
                 S('Par Satavahana queens ke names kis gotra se derived the?',
                   'पर सातवाहन क्वीन्स के नेम्स किस गोत्र से डिराइव्ड थे?',
                   'But from whose gotra were the names of the Satavahana queens derived?')],
         'board': [{'type': 'fig', 'fig': 'gotra', 'at': 0}, show(0.45, 'hu'), show(0.6, 'qn'), show(0.8, 'rule'),
                   show(1.2, 'fa', 'mo'), show('ans', 'prac'), pt('VI', 'ok:0.3')],
         'ask': {'kind': 'pick', 'device': 'compare-answers', 'prompt': 'The names of many Satavahana queens were derived from whose gotra? Tap the box.', 'xp': 10,
                 'options': [
                     {'v': 'hu', 't': 'Husband’s gotra', 'say': [S(
                         'Ye to rule tha; queens ne practice me kya kiya, ' + PHIR,
                         'ये तो रूल था, क्वीन्स ने प्रैक्टिस में क्या किया, फिर सोचो।',
                         'That was the rule; what did the queens do in practice; think again.')]},
                     {'v': 'mo', 't': 'Mother’s gotra', 'say': [S(
                         'Mother ke naam se kings pehchane jaate the, jaise Gotami-puta; queens alag hain, ' + PHIR,
                         'मदर के नाम से किंग्स पहचाने जाते थे, जैसे गौतमी-पुत, क्वीन्स अलग हैं, फिर सोचो।',
                         'It was the kings who were known by the mother’s name, like Gotami-puta; the queens are a different case; think again.')]},
                     {'v': 'fa', 't': 'Father’s gotra', 'ok': True, 'say': [S(
                         'Bilkul, father ke gotra se: queens ne husband ka gotra adopt nahi kiya.',
                         'बिल्कुल, फ़ादर के गोत्र से, क्वीन्स ने हस्बैंड का गोत्र अडॉप्ट नहीं किया।',
                         'Exactly, from the father’s gotra: the queens did not adopt the husband’s gotra.')]}],
                 'hint': [S('Kings mother ke naam se jaane gaye; queens ka case alag hai.',
                            'किंग्स मदर के नाम से जाने गए, क्वीन्स का केस अलग है।',
                            'Kings were known by the mother’s name; the queens are a different case.')]}},
        {'id': 's06b', 'title': 'The same gotra',
         'say': [S('Kuch queens same gotra ki thi: ye exogamy ke ideal ke against tha.',
                   'कुछ क्वीन्स सेम गोत्र की थीं, ये एक्सोगैमी के आइडियल के अगेंस्ट था।',
                   'Some queens belonged to the same gotra: this went against the ideal of exogamy.'),
                 S('Exogamy yaani gotra ke bahar marriage.',
                   'एक्सोगैमी यानी गोत्र के बाहर मैरिज।',
                   'Exogamy means marriage outside the gotra.')],
         'board': [show(0.3, 'same'), pt('VII', 0.5),
                   {'type': 'write', 'size': 'sm', 'color': 'blue', 'text': 'exogamy: marriage outside the gotra', 'at': 1.3}]},
    ]},
    # 5. who could be king: a pick on the map
    {'id': 'kings', 'title': 'First view: (VIII)', 'scenes': [
        {'id': 's07', 'title': 'Who could be king',
         'say': [S('Rule: sirf Kshatriyas kings ho sakte the.',
                   'रूल, सिर्फ़ क्षत्रिय किंग्स हो सकते थे।',
                   'The rule: only Kshatriyas could be kings.'),
                 S('Map par teen ruling groups hain: Shungas aur Kanvas, Shakas, Satavahanas.',
                   'मैप पर तीन रूलिंग ग्रुप्स हैं, शुंग और कण्व, शक, सातवाहन।',
                   'On the map are three ruling groups: the Shungas and Kanvas, the Shakas, the Satavahanas.'),
                 S('Inme se kinhe mlechchha maana gaya?',
                   'इनमें से किन्हें म्लेच्छ माना गया?',
                   'Which of them were regarded as mlechchhas?')],
         'board': [{'type': 'fig', 'fig': 'map', 'at': 0},
                   {'type': 'status', 'text': 'Rule: only Kshatriyas could be kings', 'tone': 'blue', 'at': 0.4},
                   show(1.3, 'pin_shungas_kanvas'), show(1.36, 'lab_shungas_kanvas'),
                   show(1.55, 'pin_shakas'), show(1.6, 'lab_shakas'),
                   show(1.75, 'pin_satavahanas'), show(1.8, 'lab_satavahanas')],
         'ask': {'kind': 'pick', 'device': 'where-on-figure', 'prompt': 'Who were regarded as mlechchhas? Tap their pin.', 'xp': 10,
                 'options': [
                     {'v': 'shungas_kanvas', 't': 'Shungas, Kanvas', 'say': [S(
                         'Shungas aur Kanvas Brahmanas the; mlechchha outsiders ko kaha jaata tha, ' + PHIR,
                         'शुंग और कण्व ब्राह्मण थे, म्लेच्छ आउटसाइडर्स को कहा जाता था, फिर सोचो।',
                         'The Shungas and Kanvas were Brahmanas; mlechchha was the word for outsiders; think again.')]},
                     {'v': 'shakas', 't': 'Shakas', 'ok': True, 'say': [S(
                         'Ekdum sahi, Shakas Central Asia se aaye the, isliye mlechchha maane gaye.',
                         'एकदम सही, शक सेंट्रल एशिया से आए थे, इसलिए म्लेच्छ माने गए।',
                         'Quite right: the Shakas came from Central Asia, so they were regarded as mlechchhas.')]},
                     {'v': 'satavahanas', 't': 'Satavahanas', 'say': [S(
                         'Satavahanas Deccan ke apne rulers the; mlechchha outsiders ko kaha jaata tha, ' + PHIR,
                         'सातवाहन डेक्कन के अपने रूलर्स थे, म्लेच्छ आउटसाइडर्स को कहा जाता था, फिर सोचो।',
                         'The Satavahanas were rulers of the Deccan itself; mlechchha was the word for outsiders; think again.')]}],
                 'hint': [S('Mlechchha yaani outsider: kaun bahar se aaya tha?',
                            'म्लेच्छ यानी आउटसाइडर, कौन बाहर से आया था?',
                            'Mlechchha means outsider: who had come from outside?')]}},
        {'id': 's07b', 'title': 'Brahmana kings',
         'say': [S('Aur Shungas, Kanvas khud Brahmanas the: Kshatriyas wala rule dono taraf toota.',
                   'और शुंग, कण्व ख़ुद ब्राह्मण थे, क्षत्रिय वाला रूल दोनों तरफ़ टूटा।',
                   'And the Shungas and Kanvas were themselves Brahmanas: the Kshatriya rule was broken on both sides.')],
         'board': [pulse(0.2, 'pin_shungas_kanvas'), pt('VIII', 0.4)]},
    ]},
    # 6. occupations
    {'id': 'rule', 'title': 'Rule vs practice: (IX), (X)', 'scenes': [
        {'id': 's08', 'title': 'Occupation',
         'say': [S('Trade Vaishyas ka tha; par Mrichchhakatika ka Charudatta Brahmana bhi hai, merchant bhi.',
                   'ट्रेड वैश्यों का था, पर मृच्छकटिक का चारुदत्त ब्राह्मण भी है, मर्चेंट भी।',
                   'Trade was meant for Vaishyas; but Charudatta in the Mrichchhakatika is both a Brahmana and a merchant.'),
                 S('Mandasor ke silk weavers guild ke kuch members ne doosre occupations liye.',
                   'मंदसौर के सिल्क वीवर्स गिल्ड के कुछ मेंबर्स ने दूसरे ऑक्यूपेशन्स लिए।',
                   "Some members of the silk weavers' guild at Mandasor took up other occupations.")],
         'board': [{'type': 'fig', 'fig': 'breaks', 'at': 0}, show(0.5, 'b1'), pt('IX', 0.55), show(1.3, 'b2'), pt('X', 1.45)]},
    ]},
    # 7. the last two points and the stand (no figure: the student marks a copy here)
    {'id': 'last', 'title': '(XI), (XII) and your own stand', 'scenes': [
        {'id': 's09', 'title': 'One epic',
         'say': [S('Last evidence: Draupadi aur Pandavas ki marriage.',
                   'लास्ट एविडेंस, द्रौपदी और पांडवों की मैरिज।',
                   'The last evidence: the marriage of Draupadi and the Pandavas.'),
                 S('Ek student ka point eleven: kaunsi lines sahi hain, kaunsi galat?',
                   'एक स्टूडेंट का पॉइंट इलेवन, कौन सी लाइन्स सही हैं, कौन सी ग़लत?',
                   'A student’s point eleven: which lines are right, and which are wrong?')],
         'board': [{'type': 'copy', 'lines': ['Draupadi’s marriage: polygyny.', 'It proves this was common in India.', 'Brahmanas may have disapproved.'], 'at': 1.2},
                   {'type': 'heading', 'text': 'Points (XI) and (XII)', 'at': 'ok:0.15'},
                   {'type': 'write', 'size': 'sm', 'color': 'blue', 'text': 'polyandry: one woman, several husbands', 'at': 'ok:0.3'},
                   pt('XI', 'ok:0.5')],
         'ask': {'kind': 'examine', 'device': 'be-the-examiner', 'prompt': 'Mark each line of the student’s point (XI)', 'xp': 10,
                 'lines': [
                     {'ok': False, 'say': [S(
                         'Draupadi ke kai husbands the; polygyny me ek man ki kai wives hoti hain, ' + PHIR,
                         'द्रौपदी के कई हस्बैंड्स थे, पॉलिजिनी में एक मैन की कई वाइव्स होती हैं, फिर सोचो।',
                         'Draupadi had several husbands; in polygyny one man has several wives; think again.')]},
                     {'ok': False, 'say': [S(
                         'Ek epic, ek ruling family: kya ye poore India ka proof hai, ' + PHIR,
                         'एक एपिक, एक रूलिंग फ़ैमिली, क्या ये पूरे इंडिया का प्रूफ़ है, फिर सोचो।',
                         'One epic, one ruling family: ask whether that is proof for all of India, and think again.')]},
                     {'ok': True, 'say': [S(
                         'Brahmanical texts me aisi marriage ideal nahi thi; ye line dobara dekho, ' + PHIR,
                         'ब्राह्मणिकल टेक्स्ट्स में ऐसी मैरिज आइडियल नहीं थी, ये लाइन दोबारा देखो, फिर सोचो।',
                         'Such a marriage was not the ideal in Brahmanical texts; look at this line again, and think again.')]}],
                 'ok_say': [S('Shabaash, term polyandry hai, aur ek epic sirf suggest karta hai, prove nahi.',
                              'शाबाश, टर्म पॉलिएंड्री है, और एक एपिक सिर्फ़ सजेस्ट करता है, प्रूव नहीं।',
                              'Well done: the term is polyandry, and one epic only suggests, it does not prove.')],
                 'hint': [S('Pehle term check karo, phir dekho claim kitna bada hai.',
                            'पहले टर्म चेक करो, फिर देखो क्लेम कितना बड़ा है।',
                            'Check the term first, then see how large the claim is.')]}},
        {'id': 's10', 'title': 'Challenged',
         'say': [S('Last point: Matanga Jataka me ek chandala pride of birth ko question karta hai.',
                   'लास्ट पॉइंट, मातंग जातक में एक चांडाल प्राइड ऑफ़ बर्थ को क्वेश्चन करता है।',
                   'The last point: in the Matanga Jataka a chandala questions pride of birth.'),
                 S('Yaani norms challenge bhi hue.',
                   'यानी नॉर्म्स चैलेंज भी हुए।',
                   'So the norms were also challenged.')],
         'board': [pt('XII', 0.5)]},
        {'id': 's11', 'title': 'The last mark',
         'say': [S('Ab Thus ke saath apna stand: dono views one-sided hain.',
                   'अब थस के साथ अपना स्टैंड, दोनों व्यूज़ वन साइडेड हैं।',
                   'Now your own stand, with “Thus”: both views are one-sided.'),
                 S('Texts batate hain authors society ko kaisa chahte the, aur unka influence tha.',
                   'टेक्स्ट्स बताते हैं ऑथर्स सोसाइटी को कैसा चाहते थे, और उनका इन्फ़्लुएंस था।',
                   'The texts tell us what their authors wanted society to be, and they did have influence.'),
                 S('Par real life zyada varied thi, isliye inhe doosre sources ke saath padho.',
                   'पर रियल लाइफ़ ज़्यादा वेरीड थी, इसलिए इन्हें दूसरे सोर्सेज़ के साथ पढ़ो।',
                   'But real life was more varied, so read them with other sources.')],
         'board': [{'type': 'heading', 'text': 'Your own stand', 'at': 0.1},
                   {'type': 'point', 'head': THUS, 'text': THUS_TEXT, 'mark': '1', 'at': 0.5},
                   {'type': 'status', 'text': 'Read the texts with other sources', 'tone': 'blue', 'at': 2.4}]},
    ]},
]

END = {'title': 'Both views tested: 8 marks', 'card': 'Strong words fall to evidence.', 'answer': True, 'remember_at': [0.5, 1.4],
       'say': [S('Yaad rakho: exactly ya no connection jaise strong words ko evidence se test karo.',
                 'याद रखो, एग्ज़ैक्टली या नो कनेक्शन जैसे स्ट्रॉन्ग वर्ड्स को एविडेंस से टेस्ट करो।',
                 'Remember: test strong words like “exactly” or “no connection” against the evidence.'),
               S('Aur Thus ke saath apna stand zaroor likho.',
                 'और थस के साथ अपना स्टैंड ज़रूर लिखो।',
                 'And always write your own stand after “Thus”.')]}

if __name__ == '__main__':
    path = os.path.join(HERE, 'lesson.json'); L = json.load(open(path, encoding='utf8'))
    # the copy must be the teachers' model answer, word for word and in its order
    bank = [m['line'] for m in json.load(open(os.path.join(HERE, 'question.json'), encoding='utf8'))['model_answer']]
    mine = [OP1, OP2] + [f'({n}) {h} {t}' for n, (h, t) in PTS.items()] + [THUS] + THUS_TEXT.replace('people. However', 'people.|However').split('|')
    assert mine == bank, [(a, b) for a, b in zip(mine, bank) if a != b]
    out = {}
    for k, v in L.items():                       # keep the order of the file; "rules" goes right after "marks"
        if k == 'rules': continue
        out[k] = v
        if k == 'marks': out['rules'] = 2
    out['style'] = {'hook': 'trap', 'opening': 'predict-first', 'skeleton': 'exam-copy', 'exam': 'copy-on-board', 'ending': 'recap-trap'}
    out['hook'] = {'title': 'Class 12 · Kinship, Caste and Class · 8 marks',
                   'text': 'Two views, and one word in each is too strong. Test both with evidence, then state your own conclusion.'}
    out['intro'] = INTRO; out['sections'] = SECTIONS; out['end'] = END
    out['remember'] = ['Test the strong word in each claim', 'Write the turn, then “Thus,” + your stand']
    out['hook'] = {'title': 'Class 12 · Kinship, Caste and Class · 8 marks',
                   'text': 'Two views about the same texts. Test both with evidence from the chapter, then state your own conclusion.'}
    words = [w for w in out['words'] if w[0] != 'exogamy']
    for w in words:
        if w[0] == 'Dharmasutras and Dharmashastras': w[2] = 'The two views in the question are about these texts.'
    i = next(k for k, w in enumerate(words) if w[0] == 'gotra') + 1
    words.insert(i, ['exogamy', 'Marriage outside the unit; here, outside the gotra.', 'Point (VII): queens of the same gotra went against this ideal.'])
    for w in words:      # a word card can be opened before an ask: it must not hold that ask's answer (the pick on point (VIII), the copy of point (XI))
        if w[0] == 'mlechchhas': w[2] = 'A word of point (VIII), on who could be king.'
        if w[0] == 'Shakas': w[1] = 'A ruling lineage of north-western and western India.'
        if w[0] == 'polyandry': w[2] = 'A term of this chapter, defined in NCERT.'
    out['words'] = words
    open(path, 'w', encoding='utf8').write(json.dumps(out, ensure_ascii=False, indent=1) + '\n')
    print('lesson.json reshaped:', sum(len(s['scenes']) for s in SECTIONS), 'scenes,', sum(1 for s in SECTIONS for sc in s['scenes'] if sc.get('ask')), 'asks')
