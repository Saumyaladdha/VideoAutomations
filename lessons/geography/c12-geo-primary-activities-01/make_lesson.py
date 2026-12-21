import json
P='/Users/saumyaladdha/newFlow/physics/lessons/geography/c12-geo-primary-activities-01/'
Q=json.load(open(P+'question.json'))
def S(hi,dev,en): return {"hi":hi,"dev":dev,"en":en}
rows=Q['answer_tables'][0]['rows']

# ---- visual rework: the picture of both cases (fig_cases.py), Rohan's copy to examine first, then quick taps around the mark-earning decisions
FIG=open(P+'fig_cases.svg').read()
# ---- map added: the world map of row 5 (fig_areas.sh -> pipeline/tools/map.py): orange pins = areas of nomadic herding, crimson countries = commercial livestock rearing
MAP=open(P+'fig_areas.svg').read().strip()

intro=[
S("Aaj tum examiner bhi ho, ek copy me galti pakadni hai.","आज तुम एग्ज़ामिनर भी हो, एक कॉपी में ग़लती पकड़नी है।","Today you are the examiner too: there is a mistake to catch in a copy."),
S("Pehle do families ki kahani dekho, Tenzin aur Peter.","पहले दो फ़ैमिलीज़ की कहानी देखो, तेनज़िन और पीटर।","First look at the story of two families, Tenzin and Peter."),
S("Phir unhi se paanch marks ki table banegi.","फिर उन्हीं से पाँच मार्क्स की टेबल बनेगी।","Then a five-mark table will be built from them."),
]

s01={"id":"s01","title":"Two families","say":[
S("Tenzin ki family sheep lekar summer me mountain pastures jaati hai, aur winter me wapas.","तेनज़िन की फ़ैमिली शीप लेकर समर में माउंटेन पास्चर्स जाती है, और विंटर में वापस।","Tenzin's family takes its sheep to the mountain pastures in summer, and back in winter."),
S("Peter ke farm par only cattle hain, aur unka meat doosre countries jaata hai.","पीटर के फ़ार्म पर ओनली कैटल हैं, और उनका मीट दूसरे कंट्रीज़ जाता है।","Peter's farm has only cattle, and their meat goes to other countries."),
],"board":[
{"type":"question","at":0},
{"type":"fig","fig":"cases","at":0},
{"type":"show","ids":["land"],"at":0.05},
{"type":"show","ids":["family"],"at":0.18},
{"type":"mark","target":"c1move","style":"highlight","at":0.3},
{"type":"show","ids":["sheep"],"at":0.35},
{"type":"show","ids":["path"],"at":0.6},
{"type":"show","ids":["fence"],"at":1.1},
{"type":"show","ids":["cattle"],"at":1.25},
{"type":"mark","target":"c2one","style":"highlight","at":1.3},
{"type":"show","ids":["export"],"at":1.6},
{"type":"mark","target":"c2export","style":"highlight","at":1.75},
]}

s02={"id":"s02","title":"Rohan's copy","say":[
S("Rohan ne in dono ki comparison ki teen lines aise likhi hain.","रोहन ने इन दोनों की कंपैरिज़न की तीन लाइन्स ऐसे लिखी हैं।","Rohan wrote three lines comparing the two like this."),
S("Tum examiner bano, har line sahi ya galat?","तुम एग्ज़ामिनर बनो, हर लाइन सही या ग़लत?","Be the examiner: is each line right or wrong?"),
],"board":[
{"type":"copy","who":"Rohan","lines":[
 "Purpose: Tenzin own use, Peter sale",
 "Animals: Tenzin sheep, Peter cattle",
 "Capital: Tenzin high, Peter low"],"at":0.15},
{"type":"mark","target":"typ","style":"underline","at":"ok:2.45"},
{"type":"mark","target":"five","style":"underline","at":"ok:2.8"},
],"ask":{"kind":"examine","device":"be-the-examiner","prompt":"Mark each line of Rohan's copy","xp":15,
"lines":[
 {"ok":True,"say":[S("Tenzin ke jaanwar family ke kaam aate hain, aur Peter ka meat bikta hai.","तेनज़िन के जानवर फ़ैमिली के काम आते हैं, और पीटर का मीट बिकता है।","Tenzin's animals serve the family, and Peter's meat is sold."),S("To is line me galti kahan hai, phir dekho.","तो इस लाइन में ग़लती कहाँ है, फिर देखो।","So where is the mistake in this line; look again.")]},
 {"ok":False,"say":[S("Ranch par sheep bhi paali jaati hain, aur herders cattle bhi rakhte hain.","रैंच पर शीप भी पाली जाती हैं, और हर्डर्स कैटल भी रखते हैं।","Sheep are reared on ranches too, and herders keep cattle too."),S("To sheep versus cattle sach me fark hai, phir socho.","तो शीप वर्सस कैटल सच में फ़र्क़ है, फिर सोचो।","So is sheep against cattle really a difference; think again.")]},
 {"ok":False,"say":[S("Fences, packing aur export me bahut paisa lagta hai.","फ़ेंसेज़, पैकिंग और एक्सपोर्ट में बहुत पैसा लगता है।","Fences, packing and export need a lot of money."),S("Capital kiska high hai, phir socho.","कैपिटल किसका हाई है, फिर सोचो।","Whose capital is high; think again.")]},
],
"hint":[S("Har line ko picture se milao, kaun kya karta hai.","हर लाइन को पिक्चर से मिलाओ, कौन क्या करता है।","Match each line with the picture: who does what.")],
"ok_say":[
 S("Shabaash, examiner!","शाबाश, एग्ज़ामिनर!","Well done, examiner!"),
 S("Sheep aur cattle dono taraf mil sakte hain, aur capital ki sides swap ho gayi thin, Peter ka high hai.","शीप और कैटल दोनों तरफ़ मिल सकते हैं, और कैपिटल की साइड्स स्वैप हो गई थीं, पीटर का हाई है।","Sheep and cattle can be found on both sides, and the capital sides were swapped: Peter's is high."),
 S("Ab sahi copy, question do kaam maangta hai, dono types ka naam, phir five points ki comparison.","अब सही कॉपी, क्वेश्चन दो काम माँगता है, दोनों टाइप्स का नाम, फिर फ़ाइव पॉइंट्स की कंपैरिज़न।","Now the right copy: the question asks for two things, the names of both types, then a comparison on five points."),
]}}

s03={"id":"s03","title":"Case 1","say":[
S("Tenzin ki family jaanwaron ke saath khud chalti hai, aur unhi par jeeti hai.","तेनज़िन की फ़ैमिली जानवरों के साथ ख़ुद चलती है, और उन्हीं पर जीती है।","Tenzin's family itself moves with its animals and lives on them."),
S("Picture me dekho, unka ghar ek tent hai, jo jaanwaron ke saath chalta hai.","पिक्चर में देखो, उनका घर एक टेंट है, जो जानवरों के साथ चलता है।","Look at the picture: their home is a tent that moves with the animals."),
S("To Case 1 me animal rearing ka kaunsa type hai?","तो केस वन में एनिमल रियरिंग का कौन सा टाइप है?","So which type of animal rearing is Case 1?"),
],"board":[
{"type":"pulse","ids":["path"],"at":0.45},
{"type":"mark","target":"c1needs","style":"underline","at":0.8},
{"type":"pulse","ids":["family"],"at":1.4},
{"type":"show","ids":["name1"],"at":"ok:1.3"},
{"type":"write","wrap":True,"color":"blue","text":"Case 1 shows **nomadic herding (pastoral nomadism)**","at":"ok:1.6"},
],"ask":{"kind":"mcq","device":"choose-formula","prompt":"Case 1 shows which type?","xp":10,"options":[
 {"v":"trans","t":"Transhumance","say":[
  S("Transhumance ek movement ka naam hai, summer me upar aur winter me neeche.","ट्रांसह्यूमेंस एक मूवमेंट का नाम है, समर में ऊपर, और विंटर में नीचे।","Transhumance is the name of a movement: up in summer and down in winter."),
  S("Question types of animal rearing poochta hai, phir socho.","क्वेश्चन, टाइप्स ऑफ़ एनिमल रियरिंग पूछता है, फिर सोचो।","The question asks for the types of animal rearing; think again.")]},
 {"v":"shift","t":"Shifting cultivation","say":[
  S("Shifting cultivation crops ki farming hai, forest clear karke.","शिफ़्टिंग कल्टिवेशन क्रॉप्स की फ़ार्मिंग है, फ़ॉरेस्ट क्लियर करके।","Shifting cultivation is the farming of crops on cleared forest land."),
  S("Picture me fields hain ya animals, phir dekho.","पिक्चर में फ़ील्ड्स हैं या एनिमल्स, फिर देखो।","Are there fields or animals in the picture; look again.")]},
 {"v":"nomad","t":"Nomadic herding","ok":True,"say":[
  S("Sahi socha!","सही सोचा!","Well reasoned!"),
  S("Ye nomadic herding hai, NCERT ka doosra naam pastoral nomadism.","ये नोमैडिक हर्डिंग है, एन सी ई आर टी का दूसरा नाम, पास्टोरल नोमैडिज़्म।","This is nomadic herding; NCERT's other name for it is pastoral nomadism."),
  S("Plains se pastures aur wapas jaana transhumance hai, par wo movement hai, type nahi.","प्लेन्स से पास्चर्स और वापस जाना ट्रांसह्यूमेंस है, पर वो मूवमेंट है, टाइप नहीं।","Going from the plains to the pastures and back is transhumance, but that is a movement, not a type.")]},
]}}

s04={"id":"s04","title":"Case 2","say":[
S("Ab Peter, uske paas only cattle hain, aur wo bhi ek permanent farm par.","अब पीटर, उसके पास ओनली कैटल हैं, और वो भी एक परमानेंट फ़ार्म पर।","Now Peter: he has only cattle, and that too on a permanent farm."),
S("Picture me Peter ka farm aur ship dekho.","पिक्चर में पीटर का फ़ार्म और शिप देखो।","Look at Peter's farm and the ship in the picture."),
S("Case 2 ka type kya hai, aur kitne sure ho?","केस टू का टाइप क्या है, और कितने श्योर हो?","What type is Case 2, and how sure are you?"),
],"board":[
{"type":"pulse","ids":["cattle"],"at":0.4},
{"type":"mark","target":"c2perm","style":"underline","at":0.8},
{"type":"pulse","ids":["fence"],"at":1.55},
{"type":"mark","target":"c2fence","style":"underline","at":1.6},
{"type":"pulse","ids":["export"],"at":1.85},
{"type":"show","ids":["name2"],"at":"ok:1.5"},
{"type":"write","wrap":True,"indent":1,"color":"blue","text":"and Case 2 shows **commercial livestock rearing (ranching)**.","at":"ok:1.8"},
],"ask":{"kind":"mcq","device":"confidence-bet","bet":True,"prompt":"Case 2 shows which type?","xp":10,
"sure_say":[S("Itne sure the, chalo ek baar picture dobara dekho.","इतने श्योर थे, चलो एक बार पिक्चर दोबारा देखो।","You were so sure; let us look at the picture once more.")],
"options":[
 {"v":"dairy","t":"Dairy farming","say":[
  S("Only cattle dekh kar dairy socha, par dairy farming milk ke liye hoti hai.","ओनली कैटल देख कर डेयरी सोचा, पर डेयरी फ़ार्मिंग मिल्क के लिए होती है।","You thought dairy because of only cattle, but dairy farming is for milk."),
  S("Ship par Peter kya bhejta hai, phir dekho.","शिप पर पीटर क्या भेजता है, फिर देखो।","What does Peter send on the ship; look again.")]},
 {"v":"ranch","t":"Commercial livestock rearing","ok":True,"say":[
  S("Kya baat hai!","क्या बात है!","Excellent!"),
  S("Fenced parcels wala permanent ranch, aur meat ka export, ye commercial livestock rearing hai, yaani ranching.","फ़ेंस्ड पार्सल्स वाला परमानेंट रैंच, और मीट का एक्सपोर्ट, ये कमर्शियल लाइवस्टॉक रियरिंग है, यानी रैंचिंग।","A permanent ranch of fenced parcels and meat for export: this is commercial livestock rearing, that is, ranching."),
  S("Ab copy par dono naam hain, aur poori table inhi do columns par khadi hogi.","अब कॉपी पर दोनों नाम हैं, और पूरी टेबल इन्हीं दो कॉलम्स पर खड़ी होगी।","Now both names are on the copy, and the whole table will stand on these two columns.")]},
 {"v":"mixed","t":"Mixed farming","say":[
  S("Mixed farming me crops aur animals dono hote hain.","मिक्स्ड फ़ार्मिंग में क्रॉप्स और एनिमल्स दोनों होते हैं।","Mixed farming has both crops and animals."),
  S("Peter ke farm par koi crop hai, phir socho.","पीटर के फ़ार्म पर कोई क्रॉप है, फिर सोचो।","Is there any crop on Peter's farm; think again.")]},
]}}

def nud(a,b): return [S(*a),S(*b)]
s05={"id":"s05","title":"Row 1","say":[
S("Ab compare, yaani table, har row me ek basis aur dono sides.","अब कंपेयर, यानी टेबल, हर रो में एक बेसिस और दोनों साइड्स।","Now compare, that is a table: each row has one basis and both sides."),
S("Tenzin aur Peter upar picture me hain, har row ka jawab wahin se niklega.","तेनज़िन और पीटर ऊपर पिक्चर में हैं, हर रो का जवाब वहीं से निकलेगा।","Tenzin and Peter are in the picture above; every row's answer will come from there."),
S("Tenzin ke jaanwar family ko food, clothing aur shelter dete hain, Peter ka meat bikta hai.","तेनज़िन के जानवर फ़ैमिली को फ़ूड, क्लोदिंग और शेल्टर देते हैं, पीटर का मीट बिकता है।","Tenzin's animals give the family food, clothing and shelter; Peter's meat is sold."),
S("Ye fark kis basis ka hai?","ये फ़र्क़ किस बेसिस का है?","Which basis is this difference about?"),
],"board":[
{"type":"fig","fig":"cases","size":"s","at":0},
{"type":"show","ids":["land","family","sheep","path","fence","cattle","export","name1","name2"],"at":0},
{"type":"pulse","ids":["name1","name2"],"at":1.4},
{"type":"pulse","ids":["family"],"at":2.35},
{"type":"pulse","ids":["export"],"at":2.8},
{"type":"table","kind":"compare","stack":True,"id":"t1","hold":True,"cols":["Basis","Nomadic herding","Commercial livestock rearing"],"rows":rows[:4],"at":1.0},
{"type":"reveal","ref":"t1","rows":[0],"mark":"1","at":"ok:1.2"},
],"ask":{"kind":"tiles","device":"next-step","prompt":"Food for the family, meat for sale: which basis?","xp":10,"options":[
 {"v":"move","t":"Movement","say":[
  S("Movement batata hai jaanwar kahan jaate hain.","मूवमेंट बताता है जानवर कहाँ जाते हैं।","Movement tells where the animals go."),
  S("Yahan baat ye hai ki jaanwar kiske liye hain, phir socho.","यहाँ बात ये है कि जानवर किसके लिए हैं, फिर सोचो।","Here the point is whom the animals are for; think again.")]},
 {"v":"purpose","t":"Purpose","ok":True,"say":[
  S("Bahut badhiya!","बहुत बढ़िया!","Very good!"),
  S("Purpose, nomadic herding ek primitive subsistence activity hai, herders food, clothing, shelter, tools aur transport ke liye animals par rely karte hain.","पर्पस, नोमैडिक हर्डिंग एक प्रिमिटिव सबसिस्टेंस एक्टिविटी है, हर्डर्स फ़ूड, क्लोदिंग, शेल्टर, टूल्स और ट्रांसपोर्ट के लिए एनिमल्स पर रिलाई करते हैं।","Purpose: nomadic herding is a primitive subsistence activity; herders rely on animals for food, clothing, shelter, tools and transport."),
  S("Commercial side par meat, wool, hides aur skin world markets me export hote hain, jaise Peter ka meat.","कमर्शियल साइड पर मीट, वूल, हाइड्स और स्किन वर्ल्ड मार्केट्स में एक्सपोर्ट होते हैं, जैसे पीटर का मीट।","On the commercial side, meat, wool, hides and skin are exported to world markets, like Peter's meat.")]},
 {"v":"animals","t":"Animals","say":[
  S("Animals ka basis batata hai kitni tarah ke jaanwar hain.","एनिमल्स का बेसिस बताता है कितनी तरह के जानवर हैं।","The animals basis tells how many kinds of animals there are."),
  S("Food aur sale kis sawaal ka jawab hai, phir socho.","फ़ूड और सेल किस सवाल का जवाब है, फिर सोचो।","Food and sale answer which question; think again.")]},
]}}

def nud(a,b): return [S(*a),S(*b)]
s06={"id":"s06","title":"Which side?","say":[
S("Agli do rows ke phrases Kabir ne likhe, par sides mix kar di.","अगली दो रोज़ के फ़्रेज़ेज़ कबीर ने लिखे, पर साइड्स मिक्स कर दीं।","Kabir wrote the phrases for the next two rows, but mixed up the sides."),
S("Side ka test simple hai, family ki zaroorat aur purana tareeka ek taraf, bechna, paisa aur planning doosri taraf.","साइड का टेस्ट सिंपल है, फ़ैमिली की ज़रूरत और पुराना तरीक़ा एक तरफ़, बेचना, पैसा और प्लानिंग दूसरी तरफ़।","The test for the side is simple: the family's needs and the old way on one side; selling, money and planning on the other."),
S("To batao, har phrase kis side ka hai?","तो बताओ, हर फ़्रेज़ किस साइड का है?","So tell me, which side does each phrase belong to?"),
],"board":[
{"type":"pulse","ids":["path"],"at":"ok:1.2"},
{"type":"reveal","ref":"t1","rows":[1],"mark":"1","at":"ok:1.3"},
{"type":"pulse","ids":["fence"],"at":"ok:1.6"},
{"type":"pulse","ids":["family"],"at":"ok:2.2"},
{"type":"reveal","ref":"t1","rows":[2],"mark":"1","at":"ok:2.3"},
],
"ask":{"kind":"sort","device":"given-or-asked","prompt":"Put each phrase on its side","xp":15,
"bins":["Nomadic herding","Ranching"],
"cards":[
 {"t":"in search of pastures","bin":0,"say":nud(("Ranch par ghaas fenced parcels ke andar hi hai.","रैंच पर घास फ़ेंस्ड पार्सल्स के अंदर ही है।","On a ranch, the grass is inside the fenced parcels themselves."),("Pastures dhoondhne kaun nikalta hai, phir socho.","पास्चर्स ढूँढने कौन निकलता है, फिर सोचो।","Who goes out looking for pastures; think again."))},
 {"t":"one fenced parcel","bin":1,"say":nud(("Moved dekh ke nomadic maan liya?","मूव्ड देख के नोमैडिक मान लिया?","Did you take it as nomadic because of moved?"),("Fence permanent place par lagti hai ya moving path par, phir socho.","फ़ेंस परमानेंट प्लेस पर लगती है, या मूविंग पाथ पर, फिर सोचो।","Is a fence put up at a permanent place or on a moving path; think again."))},
 {"t":"by tradition","bin":0,"say":nud(("Tradition matlab peedhiyon se chala aa raha tareeka.","ट्रेडिशन मतलब पीढ़ियों से चला आ रहा तरीक़ा।","Tradition means a way handed down over generations."),("Purana tareeka kiska hai, phir socho.","पुराना तरीक़ा किसका है, फिर सोचो।","Whose is the old way; think again."))},
 {"t":"scientific basis","bin":1,"say":nud(("Science lagane me paisa aur planning lagti hai.","साइंस लगाने में पैसा और प्लानिंग लगती है।","Applying science needs money and planning."),("Kis type me capital zyada hai, phir socho.","किस टाइप में कैपिटल ज़्यादा है, फिर सोचो।","Which type has more capital; think again."))},
],
"hint":[S("Har phrase ka deciding word dhoondho, pastures, fence, tradition, science.","हर फ़्रेज़ का डिसाइडिंग वर्ड ढूँढो, पास्चर्स, फ़ेंस, ट्रेडिशन, साइंस।","Find the deciding word of each phrase: pastures, fence, tradition, science.")],
"ok_say":[
 S("Kamaal kar diya!","कमाल कर दिया!","Brilliant work!"),
 S("Doosri row movement, herders pastures aur paani ki talaash me ghoomte hain, par ranch par animals bas ek fenced parcel se doosre me jaate hain.","दूसरी रो मूवमेंट, हर्डर्स पास्चर्स और पानी की तलाश में घूमते हैं, पर रैंच पर एनिमल्स बस एक फ़ेंस्ड पार्सल से दूसरे में जाते हैं।","Row two is movement: herders move in search of pastures and water, but on a ranch the animals only move from one fenced parcel to another."),
 S("Teesri row capital and method, ek taraf tradition aur natural pastures, doosri taraf organised, capital intensive aur scientific.","तीसरी रो कैपिटल एंड मेथड, एक तरफ़ ट्रेडिशन और नेचुरल पास्चर्स, दूसरी तरफ़ ऑर्गनाइज़्ड, कैपिटल इंटेंसिव और साइंटिफ़िक।","Row three is capital and method: tradition and natural pastures on one side; organised, capital intensive and scientific on the other."),
]}}

s07={"id":"s07","title":"Animals","say":[
S("Chauthi row animals, yahin Rohan ki galti thi.","चौथी रो एनिमल्स, यहीं रोहन की ग़लती थी।","Row four is animals, right where Rohan went wrong."),
S("Nomadic herders cattle, sheep, goats, camel, yak aur reindeer tak rakhte hain, alag alag regions me.","नोमैडिक हर्डर्स कैटल, शीप, गोट्स, कैमल, याक और रेनडियर तक रखते हैं, अलग अलग रीजन्स में।","Nomadic herders keep cattle, sheep, goats, camel, yak and even reindeer, in different regions."),
S("Only one type of animal kis cell me jaayega?","ओनली वन टाइप ऑफ़ एनिमल किस सेल में जाएगा?","Which cell does only one type of animal go into?"),
],"board":[
{"type":"pulse","ids":["sheep"],"at":1.3},
{"type":"pulse","ids":["cattle"],"at":"ok:1.3"},
{"type":"reveal","ref":"t1","rows":[3],"mark":"1","at":"ok:1.5"},
{"type":"write","wrap":True,"color":"red","text":"Sheep and cattle appear on both sides, so 'sheep against cattle' is not a difference.","at":"ok:2.45"},
],"ask":{"kind":"cell","device":"where-in-grid","prompt":"Where does 'only one type of animal' go?","xp":10,
"rows":3,"cols":2,"rowh":["Movement","Capital","Animals"],"colh":["Nomadic","Commercial"],
"fill":{"1,1":"moves","1,2":"fenced","2,1":"tradition","2,2":"scientific"},"ok":[3,2],"value":"only one type",
"wrong":[{"cell":[3,1],"say":[S("Nomadic herders ek nahi, kai tarah ke jaanwar rakhte hain.","नोमैडिक हर्डर्स एक नहीं, कई तरह के जानवर रखते हैं।","Nomadic herders keep not one but many kinds of animals."),S("Ek hi type par specialise kaun karta hai, phir socho.","एक ही टाइप पर स्पेशलाइज़ कौन करता है, फिर सोचो।","Who specialises in one type; think again.")]}],
"hint":[S("Basis animals hai, aur ek hi type rakhna specialisation hai.","बेसिस एनिमल्स है, और एक ही टाइप रखना स्पेशलाइज़ेशन है।","The basis is animals, and keeping only one type is specialisation.")],
"ok_say":[
 S("Bilkul theek!","बिल्कुल ठीक!","Exactly right!"),
 S("Ranch sirf ek hi type paalta hai, jabki nomadic herders ke paas wide variety hoti hai.","रैंच सिर्फ़ एक ही टाइप पालता है, जबकि नोमैडिक हर्डर्स के पास वाइड वैरायटी होती है।","A ranch rears only one type, and nomadic herders have a wide variety."),
 S("Sheep aur cattle dono sides par hain, isliye sheep versus cattle fark nahi hai.","शीप और कैटल दोनों साइड्स पर हैं, इसलिए शीप वर्सस कैटल फ़र्क़ नहीं है।","Sheep and cattle are on both sides, so sheep against cattle is not a difference."),
]}}

s08={"id":"s08","title":"Main areas","say":[
S("Last basis main areas, aur yahan sirf NCERT ki places chalti hain.","लास्ट बेसिस मेन एरियाज़, और यहाँ सिर्फ़ एन सी ई आर टी की प्लेसेज़ चलती हैं।","The last basis is main areas, and here only NCERT's places count."),
S("Nomadic herding ke areas map par dekho, pehle commercial side decide karo.","नोमैडिक हर्डिंग के एरियाज़ मैप पर देखो, पहले कमर्शियल साइड डिसाइड करो।","See the areas of nomadic herding on the map; first decide the commercial side."),
S("Isi chapter me grain aur dairy farming ki lists bhi hain, aur bachche unhe mila dete hain.","इसी चैप्टर में ग्रेन और डेयरी फ़ार्मिंग की लिस्ट्स भी हैं, और बच्चे उन्हें मिला देते हैं।","The same chapter has lists for grain and dairy farming too, and students mix them up."),
S("Commercial livestock rearing ke column me kaunsi list jaayegi?","कमर्शियल लाइवस्टॉक रियरिंग के कॉलम में कौन सी लिस्ट जाएगी?","Which list goes in the commercial livestock rearing column?"),
],"board":[
{"type":"fig","fig":"areas","at":0.05},
{"type":"table","kind":"compare","stack":True,"id":"t2","hold":True,"title":"Row 5 of the same table","cols":["Basis","Nomadic herding","Commercial livestock rearing"],"rows":rows[4:],"at":3.1},
{"type":"show","ids":["pin_north_africa","lab_north_africa"],"at":1.1},
{"type":"show","ids":["pin_mongolia","lab_mongolia"],"at":1.2},
{"type":"show","ids":["pin_central_china","lab_central_china"],"at":1.3},
{"type":"show","ids":["pin_tundra_of_eurasia","lab_tundra_of_eurasia"],"at":1.4},
{"type":"show","ids":["pin_south_west_africa","lab_south_west_africa"],"at":1.5},
{"type":"show","ids":["pin_madagascar","lab_madagascar"],"at":1.6},
{"type":"status","text":"Orange pins: areas of nomadic herding","tone":"amber","at":1.85},
],"ask":{"kind":"mcq","device":"next-step","prompt":"Which list completes the commercial side?","xp":10,"options":[
 {"v":"ranch","t":"New Zealand, Australia, Argentina, Uruguay and United States of America","ok":True,"say":[
  S("Ekdum perfect!","एकदम परफ़ेक्ट!","Absolutely perfect!")]},
 {"v":"grain","t":"Canadian and American Prairies, Pampas of Argentina, Velds of South Africa and Australian Downs","say":[
  S("Ye NCERT ki grain farming ki grasslands hain, wheat ki kheti ki.","ये एन सी ई आर टी की ग्रेन फ़ार्मिंग की ग्रासलैंड्स हैं, व्हीट की खेती की।","These are NCERT's grasslands of grain farming, where wheat is grown."),
  S("Ranching ke countries kaunse hain, phir socho.","रैंचिंग के कंट्रीज़ कौन से हैं, फिर सोचो।","Which are the countries of ranching; think again.")]},
 {"v":"dairy","t":"North Western Europe, Canada, South Eastern Australia, New Zealand and Tasmania","say":[
  S("Ye NCERT ke dairy regions hain, milch animals wale.","ये एन सी ई आर टी के डेयरी रीजन्स हैं, मिल्च एनिमल्स वाले।","These are NCERT's dairy regions, of milch animals."),
  S("Ranching ki list alag hai, phir socho.","रैंचिंग की लिस्ट अलग है, फिर सोचो।","The list for ranching is different; think again.")]},
]}}

# ---- map check, fix 2: at 360 x 640 the tall answer card of s08 covers the board, so the top of the map (the Tundra and Mongolia pins, the USA)
# was off screen while Sir named it in his reply. The two sentences that followed the praise word are now this scene, word for word and in the same
# order: the card has closed, the whole map and row 5 are in view, and every pulse and every shaded country happens on Sir's words.
s08b={"id":"s08b","title":"Both sides","say":[
S("Nomadic side par North Africa se Mongolia aur Central China, tundra region of Eurasia, aur South-west Africa aur Madagascar.","नोमैडिक साइड पर नॉर्थ अफ़्रीका से मंगोलिया और सेंट्रल चाइना, टुंड्रा रीजन ऑफ़ यूरेशिया, और साउथ वेस्ट अफ़्रीका और मैडागास्कर।","On the nomadic side: North Africa to Mongolia and Central China, the tundra region of Eurasia, and South-west Africa and Madagascar."),
S("Commercial side par NCERT ki yahi paanch countries hain, aur paanch rows me paanch marks poore.","कमर्शियल साइड पर एन सी ई आर टी की यही पाँच कंट्रीज़ हैं, और पाँच रोज़ में पाँच मार्क्स पूरे।","On the commercial side, NCERT gives exactly these five countries, and five rows give all five marks."),
],"board":[
{"type":"reveal","ref":"t2","rows":[0],"mark":"1","at":0.0},
{"type":"pulse","ids":["pin_north_africa"],"at":0.14},
{"type":"pulse","ids":["pin_mongolia"],"at":0.28},
{"type":"pulse","ids":["pin_central_china"],"at":0.42},
{"type":"pulse","ids":["pin_tundra_of_eurasia"],"at":0.55},
{"type":"pulse","ids":["pin_south_west_africa"],"at":0.78},
{"type":"pulse","ids":["pin_madagascar"],"at":0.92},
{"type":"show","ids":["c_new_zealand","lab_c_new_zealand"],"at":1.1},
{"type":"show","ids":["c_australia","lab_c_australia"],"at":1.18},
{"type":"show","ids":["c_argentina","lab_c_argentina"],"at":1.26},
{"type":"show","ids":["c_uruguay","lab_c_uruguay"],"at":1.34},
{"type":"show","ids":["c_usa","lab_c_usa"],"at":1.42},
{"type":"status","text":"Orange: nomadic herding · Red: ranching","tone":"blue","at":1.5},
]}

s09={"id":"s09","title":"Five different bases","say":[
S("Riya ne apne paanch bases aise chune.","रिया ने अपने पाँच बेसेज़ ऐसे चुने।","Riya chose her five bases like this."),
S("Maan lo har row ki dono sides bilkul sahi hain, phir bhi use kitne marks milenge?","मान लो हर रो की दोनों साइड्स बिल्कुल सही हैं, फिर भी उसे कितने मार्क्स मिलेंगे?","Suppose both sides of every row are exactly right: how many marks will she still get?"),
],"board":[
{"type":"note","title":"Riya's five bases","lines":["1. Purpose","2. Movement","3. Animals","4. Search for pastures","5. Main areas"],"at":0.4},
],"ask":{"kind":"tiles","device":"compute","prompt":"Riya's five rows earn how many marks?","xp":10,"options":[
 {"v":"5","t":"5","say":[
  S("Paanch rows to hain, par har row ka basis alag hai kya?","पाँच रोज़ तो हैं, पर हर रो का बेसिस अलग है क्या?","There are five rows, but is the basis of each row different?"),
  S("Search for pastures kis basis ki baat hai, phir socho.","सर्च फ़ॉर पास्चर्स किस बेसिस की बात है, फिर सोचो।","What basis is search for pastures about; think again.")]},
 {"v":"4","t":"4","ok":True,"say":[
  S("Sahi pakda!","सही पकड़ा!","Well caught!"),
  S("Search for pastures movement hi hai, ek basis do baar, to wo row kuch nahi laati.","सर्च फ़ॉर पास्चर्स मूवमेंट ही है, एक बेसिस दो बार, तो वो रो कुछ नहीं लाती।","Search for pastures is movement again: one basis twice, so that row brings nothing."),
  S("Isliye any five points me paanchon bases alag hone chahiye.","इसलिए एनी फ़ाइव पॉइंट्स में पाँचों बेसेज़ अलग होने चाहिए।","So in any five points, all five bases must be different.")]},
 {"v":"3","t":"3","say":[
  S("Teen bahut kam hain, sirf ek row repeat hui hai.","तीन बहुत कम हैं, सिर्फ़ एक रो रिपीट हुई है।","Three is too few; only one row is repeated."),
  S("Kitni rows alag bases par hain, gin kar phir socho.","कितनी रोज़ अलग बेसेज़ पर हैं, गिन कर फिर सोचो।","How many rows are on different bases; count and think again.")]},
]}}

L={
"id":"c12-geo-primary-activities-01","class":12,"subject":"Geography","chapter":"Primary Activities",
"topic":"Nomadic herding and commercial livestock rearing",
"title":"Tenzin's sheep, Peter's ranch","marks":5,
"pattern":"compare-or-differentiate","format":"table",
"source":{"label":Q['source_text']},
"style":{"hook":"common-mistake","opening":"wrong-answer-first","skeleton":"exam-copy","exam":"copy-on-board","ending":"recap-trap"},
"question":{
 "source":{"title":"Read the given cases and answer the question that follows:",
  "text":"Case 1: Tenzin's family [[c1move|moves with its sheep]] [[c1season|from the plains to the mountain pastures in summers and returns in winters]]. The animals give the family [[c1needs|food, clothing and shelter]].\nCase 2: Peter rears [[c2one|only cattle]] on a [[c2perm|permanent farm]]. The farm is divided into [[c2fence|fenced parcels]] and its meat is packed and [[c2export|sent to other countries]]."},
 "text":"[[typ|Identify the types of animal rearing]] shown in Case 1 and Case 2. [[five|Compare them on the basis of any five points]]."},
"hook":{"title":"Class 12 · Primary Activities · 5 marks","text":"Rohan compared Tenzin and Peter in three lines, and only one of them earns a mark. Can you catch the other two?"},
"intro":intro,
"figures":{"cases":FIG,"areas":MAP},
"sections":[
 {"id":"name","title":"Two cases, two types","scenes":[s01,s02,s03,s04]},
 {"id":"table","title":"Five bases, one row each","scenes":[s05,s06,s07]},
 {"id":"areas","title":"Main areas on the map","scenes":[s08,s08b]},
 {"id":"check","title":"Five different bases","scenes":[s09]},
],
"remember":["Name the type, not the movement","Five different bases, one row each","Sheep and cattle sit on both sides"],
"words":[
 ["herders","People who look after a herd of animals.","Row 1: herders rely on animals for food, clothing, shelter, tools and transport."],
 ["livestock","Animals kept for use or sale, such as cattle, sheep and goats.","Both columns are about rearing livestock."],
 ["pastures","Grassland where animals graze.","Row 2: herders move in search of pastures and water."],
 ["hides and skin","The outer covering of animals, used for leather.","Row 1: exported to world markets."],
 ["capital intensive","Needing a lot of money for land, fences, animals and their care.","Row 3, the commercial side."],
 ["scientific basis","With breeding, disease control and health care of the animals.","Row 3, the commercial side."],
 ["tundra","The very cold, treeless region of the far north.","Row 5: the tundra region of Eurasia."],
],
"end":{"title":"The traps, once more","card":"Transhumance is a movement, not a type","say":[
 S("Dekha, dono naam aur saari sides tumne khud decide kin, ek examiner ki tarah.","देखा, दोनों नाम और सारी साइड्स तुमने ख़ुद डिसाइड कीं, एक एग्ज़ामिनर की तरह।","See, you decided both names and every side yourself, like an examiner."),
 S("Copy par type ka naam likho, movement ka nahi.","कॉपी पर टाइप का नाम लिखो, मूवमेंट का नहीं।","On the copy, write the name of the type, not of the movement."),
 S("Har row me ek naya basis aur uski dono sides, ek row ek mark.","हर रो में एक नया बेसिस और उसकी दोनों साइड्स, एक रो एक मार्क।","Each row has a new basis and both its sides; one row, one mark."),
 S("Aur animals row me fark variety aur only one type ka hai.","और एनिमल्स रो में फ़र्क़ वैरायटी और ओनली वन टाइप का है।","And in the animals row, the difference is variety against only one type."),
],"remember_at":[1.6,2.5,3.35],"card_at":1.3},
}
json.dump(L,open(P+'lesson.json','w'),ensure_ascii=False,indent=1)
# checks
for r,q in zip(rows,Q['answer_tables'][0]['rows']): assert r==q
l1="Case 1 shows **nomadic herding (pastoral nomadism)**"; l2="and Case 2 shows **commercial livestock rearing (ranching)**."
assert l1+" "+l2==Q['model_answer'][0]['line']
for c in s06['ask']['cards']:   # each sorted phrase is the teachers' own words, on the side it is sorted to
  assert c['t'].lower() in rows[[1,2][0]][c['bin']+1].lower() or any(c['t'].lower() in r[c['bin']+1].lower() for r in rows), c['t']
print('ok')
