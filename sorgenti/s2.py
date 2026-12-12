U = {}
U[13] = dict(
warm=["Where were you born?","What was your favourite toy when you were a child?","Were you a good student at school?"],
vocab="child (children)=bambino (bambini) | childhood=infanzia | born=nato | primary school=scuola elementare | secondary school=scuola media e superiore | subject=materia | teacher=insegnante | classmate=compagno di classe | best friend=migliore amico | toy=giocattolo | naughty=birichino | shy=timido | strict=severo | friendly=simpatico, cordiale | when I was ten=quando avevo dieci anni | ago=fa (two years ago)",
dlg=["Emma: Look at this old photo! Is that you?","Davide: Yes! I was seven. That was my first day at primary school.","Emma: You look so shy!","Davide: I was very shy. But my teacher was really friendly.","Emma: Were you a good student?","Davide: Not really! I was good at art, but maths was terrible.","Emma: Who was your best friend?","Davide: Paolo. We were always together. He's still my best friend!"],
tf=[("Davide was seven in the photo.",1),("Davide wasn't shy as a child.",0),("His teacher was strict.",0),("Paolo is still his best friend.",1)],
gt="Was / were: il passato di be",
gr=["I / he / she / it → was · you / we / they → were.","Negativo: wasn't, weren't. Domanda: Were you shy? — Yes, I was / No, I wasn't.","Nascere si dice be born: I was born in 1990 (non “I am born” o “I born”).","could / couldn't = il passato di can: When I was five, I could swim, but I couldn't read.","ago va dopo il periodo: ten years ago = dieci anni fa."],
gx=["I was born in Naples.","When I was six, I could swim but I couldn't ride a bike.","Were you good at sport? — No, I wasn't.","We were at the beach two days ago."],
mcq=["I ___ born in 1995. :: *was / am / were","My parents ___ at home yesterday. :: *were / was / are","___ you a shy child? :: *Were / Was / Did","She ___ good at maths. She hated it! :: *wasn't / weren't / didn't","When I was three, I ___ read. :: *couldn't / can't / wasn't","I was in London three years ___. :: *ago / before / last"],
order=["I was born in Rome.","Were you a shy child?","My teacher wasn't strict.","We were best friends."],
ra="Porta (o immagina) una foto di quando eri piccolo. Racconta al compagno: età, dove eri, con chi, com'eri (shy, naughty, happy…).",
rb="Fai domande sulla foto: How old were you? Where were you? Who was your best friend? Was school fun? Poi racconta tu la tua infanzia.",
speak=["What could you do when you were six? What couldn't you do?","What was your primary school like?","Who was your favourite teacher? Why?","What were you good at when you were a child?","Were you a naughty or a good child? Give an example!"])

U[14] = dict(
warm=["How was your weekend?","What did you do last night?","Did you watch anything good this week?"],
vocab="weekend=fine settimana | last night=ieri sera | yesterday=ieri | last Saturday=sabato scorso | stay at home=restare a casa | visit=visitare, andare a trovare | walk=camminare, passeggiare | play=giocare | watch a film=guardare un film | clean the house=pulire la casa | relax=rilassarsi | invite=invitare | cook=cucinare | chat=chiacchierare | boring=noioso | relaxing=rilassante",
dlg=["Mia: Hi, Andrea! How was your weekend?","Andrea: It was great, thanks. On Saturday I visited my grandparents in the country.","Mia: Nice! What did you do there?","Andrea: We walked in the hills and my grandma cooked lasagne. What about you?","Mia: I stayed at home. I cleaned the flat and watched a film.","Andrea: Did you like the film?","Mia: No, I didn't. It was really boring! I stopped it after twenty minutes."],
tf=[("Andrea visited his cousins.",0),("Andrea's grandma cooked lasagne.",1),("Mia went to the cinema.",0),("Mia didn't like the film.",1)],
gt="Past Simple dei verbi regolari",
gr=["Verbi regolari: aggiungi -ed → work → worked, play → played, visit → visited. È uguale per tutte le persone.","Ortografia: live → lived, stop → stopped, study → studied.","Negativo: didn't + verbo base → I didn't watch TV (non “didn't watched”).","Domanda: Did + soggetto + verbo base → Did you enjoy it? — Yes, I did / No, I didn't.","Pronuncia di -ed: /t/ worked, /d/ played, /ɪd/ solo dopo t e d: visited, needed."],
gx=["I watched a great film last night.","We didn't play tennis on Sunday.","Did you visit your parents? — Yes, I did.","She studied English yesterday."],
mcq=["Yesterday I ___ my grandparents. :: *visited / visit / visiting","We ___ TV last night. :: *didn't watch / didn't watched / don't watched","___ you enjoy the party? :: *Did / Do / Were","She ___ for her exam all weekend. :: *studied / studyed / studies","The bus ___ at the station. :: *stopped / stoped / stop","Did they play football? — No, they ___. :: *didn't / don't / weren't"],
order=["How was your weekend?","I stayed at home.","Did you watch the match?","We didn't cook last night."],
ra="Hai passato un weekend fantastico (inventa 4 attività). Racconta al compagno cosa hai fatto e rispondi alle sue domande.",
rb="Hai passato un weekend noioso. Fai domande al compagno (Did you…? What did you…?) e poi racconta il tuo: I stayed…, I cleaned…",
speak=["How was your last weekend?","What did you do last night?","Did you cook anything nice this week?","What did you watch or listen to recently?","Tell your partner about a relaxing Sunday: three verbs in -ed!"])

U[15] = dict(
warm=["Where did you go on your last holiday?","What's a funny story from your life?","Do you like reading stories?"],
vocab="go → went=andare → sono andato | have → had=avere → ho avuto | see → saw=vedere → ho visto | eat → ate=mangiare → ho mangiato | take → took=prendere → ho preso | buy → bought=comprare → ho comprato | meet → met=incontrare → ho incontrato | lose → lost=perdere → ho perso | find → found=trovare → ho trovato | get → got=arrivare → sono arrivato | first=prima di tutto | then=poi | after that=dopo | suddenly=all'improvviso | in the end=alla fine",
dlg=["Ella: How was your trip to Rome?","Nick: Amazing, but something crazy happened. On the first day I lost my wallet!","Ella: Oh no! What did you do?","Nick: First, I went to the police station. Then I called my bank.","Ella: Did you find it?","Nick: Yes! The next day a woman found it in a café and took it to the hotel.","Ella: Wow, lucky you!","Nick: I know! In the end I bought her a big box of chocolates."],
tf=[("Nick lost his phone on the first day.",0),("He went to the hospital.",0),("A woman found the wallet in a café.",1),("Nick bought the woman some chocolates.",1)],
gt="Past Simple irregolare e connettivi per raccontare",
gr=["Molti verbi comuni sono irregolari: go → went, have → had, see → saw, buy → bought. Vanno imparati a memoria, un po' alla volta.","Negativo e domande sono come per i regolari, con il verbo BASE: I didn't go (non “didn't went”). Did you see it?","Per raccontare in ordine usa: first, then, after that, suddenly, in the end.","In the end = alla fine (di una storia). At the end of = alla fine di qualcosa: at the end of the film."],
gx=["We went to Paris last year.","I saw a great film on Friday.","Did you buy anything? — No, I didn't buy anything.","First we had dinner, then we went dancing."],
mcq=["Last summer we ___ to Greece. :: *went / goed / go","I ___ a fantastic film yesterday. :: *saw / seed / see","Did you ___ a good time? :: *have / had / has","She didn't ___ anything at the market. :: *buy / bought / buyed","___ we had dinner, then we went to a bar. :: *First / In the end / Suddenly","He ___ his keys, but he found them later. :: *lost / losed / lose"],
order=["Where did you go on holiday?","I lost my phone yesterday.","Then we went to a café.","In the end we found it."],
ra="Racconta una piccola disavventura vera o inventata (un viaggio, un oggetto perso, un incontro). Usa first, then, after that, in the end.",
rb="Ascolta e reagisci: Oh no! Really? What did you do? What happened next? Alla fine racconta una storia tu."
,speak=["Where did you go on your last holiday? What did you do?","What did you have for dinner yesterday?","When did you last lose something? Did you find it?","Who did you meet last week?","Tell a story about a lucky or unlucky day."])

U[16] = dict(
warm=["What were you doing at 8 o'clock last night?","Do you remember a strange thing that happened to you?","Where were you on New Year's Eve?"],
vocab="happen=succedere | while=mentre | when=quando | ring (rang)=suonare (telefono) | fall (fell)=cadere | break (broke)=rompere | arrive=arrivare | start (to rain)=iniziare (a piovere) | power cut=blackout | accident=incidente | noise=rumore | sleep=dormire | wait for=aspettare | walk home=tornare a casa a piedi | see (saw)=vedere | hear (heard)=sentire",
dlg=["Police officer: Where were you at nine o'clock last night?","Mr Brown: I was at home. I was watching a film with my wife.","Police officer: And what was your wife doing at nine?","Mr Brown: She was cooking dinner, I think. Then there was a power cut.","Police officer: What did you do?","Mr Brown: We were looking for candles when we heard a noise in the garden.","Police officer: Did you see anyone?","Mr Brown: No, we didn't. It was very dark and it was raining."],
tf=[("Mr Brown was at home at nine.",1),("His wife was watching TV.",0),("The lights were on all evening.",0),("They heard a noise in the garden.",1)],
gt="Past Continuous e Past Simple",
gr=["Past Continuous = azione in corso in un momento del passato: was / were + -ing → At 9 I was watching TV.","Negativo: wasn't / weren't + -ing. Domanda: What were you doing?","Azione lunga al Past Continuous, azione breve che la interrompe al Past Simple: I was cooking when the phone rang.","while + azione lunga: While I was walking home, it started to rain."],
gx=["What were you doing at 10 last night? — I was sleeping.","She was driving when she saw the accident.","While we were having dinner, the lights went out.","They weren't listening when I called."],
mcq=["I ___ dinner when you called. :: *was having / have / am having","What ___ you doing yesterday at 5? :: *were / did / was","I was having a shower when the phone ___. :: *rang / was ringing / rings","While she ___, it started to rain. :: *was walking / walked / walks","They ___ TV when we arrived. :: *weren't watching / didn't watching / wasn't watching","He fell ___ he was running. :: *while / during / for"],
order=["What were you doing at nine?","I was watching a film.","The phone rang while I was cooking.","It was raining when we arrived."],
ra="Sei un detective: c'è stato un furto ieri sera alle 21. Fai domande al sospettato: Where were you? What were you doing? Who were you with?",
rb="Sei il sospettato: prepara un alibi con il compagno di gruppo (stesse risposte!). Il detective vi interroga separati: trovate le differenze?",
speak=["What were you doing at 7 o'clock this morning?","What were you doing when you heard some big news?","Tell a story that starts: I was walking home when…","Were you doing anything special last New Year's Eve at midnight?","What was happening around you the last time you laughed a lot?"])

U[17] = dict(
warm=["What's your favourite place in your town?","Is there a good café near your home?","Do you use maps on your phone?"],
vocab="bank=banca | post office=ufficio postale | station=stazione | chemist's=farmacia | supermarket=supermercato | square=piazza | museum=museo | bridge=ponte | traffic lights=semaforo | corner=angolo | turn left=gira a sinistra | turn right=gira a destra | go straight on=vai dritto | go past=passa davanti a | opposite=di fronte a | between=tra",
dlg=["Tourist: Excuse me, is there a chemist's near here?","Local: Yes, there's one in Market Street.","Tourist: How do I get there?","Local: Go straight on and turn left at the traffic lights. Then take the second street on the right.","Tourist: Second on the right… OK.","Local: Go past the bank. The chemist's is on the left, opposite the post office.","Tourist: Is it far?","Local: No, it's about five minutes on foot.","Tourist: Thank you very much!"],
tf=[("The chemist's is in Market Street.",1),("You turn right at the traffic lights.",0),("The chemist's is next to the bank.",0),("It's about fifteen minutes on foot.",0)],
gt="Chiedere e dare indicazioni",
gr=["Per chiedere: Excuse me, where's the station? / Is there a bank near here? / How do I get to the museum?","Per dare indicazioni si usa l'imperativo (il verbo base): Go straight on. Turn left. Take the first street on the right.","Preposizioni di luogo: next to, opposite, between, on the corner of, at the end of the street.","Per chiudere: It's on your left / right. You can't miss it!"],
gx=["Excuse me, how do I get to the station?","Turn right at the traffic lights.","The bank is between the café and the cinema.","It's on the corner, opposite the park."],
mcq=["Excuse me, ___ the station? :: *where's / where / where are","___ left at the traffic lights. :: *Turn / Turning / You turn to","The bank is ___ the post office. (di fronte) :: *opposite / in front / front of","Is there a supermarket ___ here? :: *near / next / close","Take the second street ___ the right. :: *on / at / in","The café is ___ the bank and the cinema. :: *between / among / next"],
order=["Excuse me, where's the station?","Turn left at the traffic lights.","Go past the bank.","It's opposite the museum."],
ra="Sei un turista con una mappa (disegnatela insieme). Chiedi la strada per 3 posti diversi e segui le indicazioni con il dito.",
rb="Sei del posto. Dai le indicazioni sulla mappa usando turn, go straight on, go past, opposite, next to.",
speak=["What's near your home?","How do you get from your home to this school?","What's the best place to visit in your town? How do I get there?","Is your town good for tourists? Why?","Give directions from here to a place in town; your partner guesses the place!"])

U[18] = dict(
warm=["How do you usually travel: car, train, bus or plane?","What was your last trip?","Do you prefer the train or the plane?"],
vocab="ticket=biglietto | single=sola andata | return=andata e ritorno | platform=binario | timetable=orario | delay=ritardo | late=in ritardo | on time=in orario | leave=partire | arrive=arrivare | change=cambiare (treno) | luggage=bagaglio | passport=passaporto | flight=volo | book=prenotare | trip=viaggio, gita",
dlg=["Clerk: Good morning. Where to?","Passenger: A return ticket to Oxford, please.","Clerk: Coming back today?","Passenger: No, on Friday. How much is it?","Clerk: That's thirty-two pounds forty.","Passenger: What time is the next train?","Clerk: It leaves at 10:15 from platform 4. You don't need to change.","Passenger: Great. And is it on time?","Clerk: Yes, it is, today!"],
tf=[("The passenger wants a single ticket.",0),("He's coming back on Friday.",1),("The train leaves from platform 4.",1),("He needs to change trains.",0)],
gt="Viaggi: domande utili e mezzi di trasporto",
gr=["Mezzi di trasporto: by car, by train, by bus, by plane, ma on foot (a piedi). Con un mezzo preciso: on the 8:15 train, in my car.","Domande utili: What time does the train leave? Which platform is it? How long does it take? Do I need to change?","Per orari e programmi fissi si usa il Present Simple: The train leaves at 10:15.","get on / get off = salire / scendere (treno, bus); get in / get out = salire / scendere (auto, taxi)."],
gx=["A single to Brighton, please.","What time does the next bus leave?","How long does it take? — About two hours.","We went to Paris by train."],
mcq=["I usually go to work ___ bus. :: *by / with / on the","I walk to school. I go ___ foot. :: *on / by / with","What time ___ the train leave? :: *does / is / do","A ___ ticket, please. I'm coming back tomorrow. :: *return / single / back","Which ___ does the train leave from? :: *platform / gate / binary","How long does it ___ to get to Oxford? — About an hour. :: *take / need / want"],
order=["A return ticket to London, please.","What time does the train leave?","Do I need to change?","The train is twenty minutes late."],
ra="Sei un viaggiatore alla biglietteria. Compra un biglietto (destinazione, andata o andata e ritorno, orario, binario). Il treno ha un problema!",
rb="Sei l'impiegato. Scrivi prima un orario con 3 treni e i prezzi. Uno dei treni è in ritardo: spiega e proponi un'alternativa.",
speak=["How do you usually travel to work or school?","Tell me about your best trip.","Do you prefer travelling by train or by plane? Why?","What do you always take in your luggage?","Was your train or flight ever very late? What happened?"])

U[19] = dict(
warm=["Which is better: the city or the countryside?","What's the most beautiful place you know?","Who is the tallest person in your family?"],
vocab="big=grande | small=piccolo | cheap=economico | expensive=caro | old=vecchio | modern=moderno | busy=trafficato, animato | quiet=tranquillo | safe=sicuro | dangerous=pericoloso | beautiful=bello | crowded=affollato | good → better → the best=buono → migliore → il migliore | bad → worse → the worst=cattivo → peggiore → il peggiore | far → further=lontano → più lontano | than=di, che (nei paragoni)",
dlg=["Lucy: I'm moving next year. London or a small town?","Marco: Well, London is more exciting than a small town.","Lucy: True, but it's more expensive, too.","Marco: Yes, and it's busier and noisier.","Lucy: My home town is quieter and safer. And the people are friendlier!","Marco: So, which is better for you?","Lucy: Hmm. London has the best jobs, but my town has the best quality of life.","Marco: Then why not a city near London? It's the best of both worlds!"],
tf=[("Marco thinks London is more exciting.",1),("Lucy says London is more expensive.",1),("Lucy's home town is noisier.",0),("Marco's idea is to live in the centre of London.",0)],
gt="Comparativi e superlativi",
gr=["Aggettivi corti (1 sillaba): + -er / the + -est → cheap, cheaper, the cheapest. big → bigger, the biggest.","Aggettivi in -y: easy → easier, the easiest · busy → busier, the busiest.","Aggettivi lunghi: more / the most → more expensive, the most expensive.","Irregolari: good → better → the best · bad → worse → the worst · far → further → the furthest.","Il secondo termine si introduce con than: Rome is bigger than Florence (non “bigger of”)."],
gx=["My flat is smaller than your flat.","Trains are more comfortable than buses.","This is the best pizza in town!","August is the hottest month of the year."],
mcq=["Milan is ___ than Turin. :: *bigger / more big / biggest","This is the ___ restaurant in town. :: *most expensive / expensivest / more expensive","Today is ___ than yesterday. :: *worse / badder / more bad","She's taller ___ her brother. :: *than / of / that","It's the ___ day of my life! :: *best / better / goodest","The city is ___ than the countryside. :: *busier / busyer / more busy"],
order=["London is bigger than Rome.","This is the best café in town.","Trains are more comfortable than buses.","It's the cheapest hotel."],
ra="Devi convincere il compagno a venire in vacanza nella TUA destinazione (mare). Confrontala con la sua: cheaper, more relaxing, the best…",
rb="Tu preferisci la montagna! Rispondi con comparativi: It's quieter, the air is cleaner, the food is better… Alla fine decidete insieme.",
speak=["Compare your town with a big city.","What's the best restaurant you know? Why?","Which is more difficult: English or Italian?","Who is the funniest person you know?","Compare two phones, cars or films you know."])

U[20] = dict(
warm=["What's your favourite restaurant?","What food from other countries do you like?","Do you usually leave a tip?"],
vocab="menu=menù | starter=antipasto | main course=secondo, piatto principale | dessert=dolce | side dish=contorno | the special=il piatto del giorno | vegetarian=vegetariano | spicy=piccante | grilled=alla griglia | fried=fritto | rare / well done=al sangue / ben cotto | allergic to=allergico a | tip=mancia | book a table=prenotare un tavolo | waiter / waitress=cameriere / cameriera | delicious=delizioso",
dlg=["Waitress: Good evening. Are you ready to order?","Customer: Yes, I think so. What's the special today?","Waitress: It's grilled salmon with potatoes.","Customer: Sounds good. Is it spicy?","Waitress: No, not at all.","Customer: Then I'd like the salmon, please. And could I have a green salad as a side dish?","Waitress: Of course. Would you like anything to drink?","Customer: Just some sparkling water, please.","Waitress: Perfect. Would you like to see the dessert menu later?","Customer: Yes, please!"],
tf=[("The special is grilled chicken.",0),("The special isn't spicy.",1),("The customer orders a salad as a side dish.",1),("The customer orders wine.",0)],
gt="Ordinare con gentilezza: would like, could I…?",
gr=["Would you like…? = Vuoi / desidera…? → Would you like a drink? — Yes, please / No, thanks.","Per ordinare: I'd like the soup, please. / Could I have the bill, please? / I'll have the chicken.","would like + sostantivo o + to + verbo: I'd like a table for two. I'd like to book a table.","Non si risponde a Would you like…? con “Yes, I would like”: basta Yes, please."],
gx=["Would you like a starter? — No, thanks.","I'd like the vegetarian lasagne, please.","Could I have some more water, please?","We'd like to book a table for four at eight."],
mcq=["___ you like a dessert? :: *Would / Do / Are","I'd ___ the fish, please. :: *like / liking / to like","Could I ___ the bill, please? :: *have / having / had","Would you like a drink? — Yes, ___. :: *please / I like / I'd","I'd like ___ book a table for two. :: *to / for / –","I can't eat nuts. I'm ___ to them. :: *allergic / allergy / sensible"],
order=["Are you ready to order?","I'd like the chicken, please.","Would you like anything to drink?","Could I have the bill, please?"],
ra="Sei il cliente. Hai un'allergia (scegli tu) e poco tempo. Ordina antipasto, piatto principale e da bere, poi chiedi il conto.",
rb="Sei il cameriere. Scrivi un menu con piatti di 3 paesi e il piatto del giorno. Consiglia, rispondi alle domande e porta il conto.",
speak=["What's your favourite restaurant? What do you order there?","What food from other countries do you like?","What do you order when you can't decide?","Have you ever had a bad experience in a restaurant?","Describe a typical dish from your region."])

U[21] = dict(
warm=["What are you doing this weekend?","What are your plans for the summer?","Are you a planner or do you decide at the last minute?"],
vocab="plan=piano, programma | next week=la settimana prossima | next year=l'anno prossimo | tonight=stasera | tomorrow=domani | the day after tomorrow=dopodomani | soon=presto | have plans=avere programmi | appointment=appuntamento (medico, lavoro) | meet up=vedersi | move house=traslocare | save money=risparmiare | learn to drive=imparare a guidare | get fit=rimettersi in forma | take up=iniziare (un hobby) | busy=impegnato",
dlg=["Rosa: Are you doing anything this weekend?","Jack: Yes, I'm meeting my cousins on Saturday. We're having lunch in town.","Rosa: Nice! And what are your plans for next year?","Jack: I'm going to learn to drive. And I'm going to save money for a car.","Rosa: Good idea! I'm going to take up yoga. I want to get fit.","Jack: When are you starting?","Rosa: I'm starting next Monday. I booked the first class yesterday!"],
tf=[("Jack is meeting his cousins on Saturday.",1),("Jack is going to buy a motorbike.",0),("Rosa is going to take up yoga.",1),("Rosa is starting yoga next month.",0)],
gt="Be going to e Present Continuous per il futuro",
gr=["be going to + verbo = intenzione, decisione già presa: I'm going to learn Spanish next year.","Present Continuous = appuntamento organizzato, con giorno e ora: I'm meeting Sara at 8 tonight.","Negativo e domande: I'm not going to buy it. Are you going to move? What are you doing on Saturday?","Con going to go spesso si dice solo going: I'm going to the beach (invece di going to go to the beach)."],
gx=["I'm going to study more this year.","We're having dinner with friends tonight.","Are you going to buy a new phone?","She isn't coming to the party on Friday."],
mcq=["Next year I ___ learn to drive. :: *'m going to / going to / go to","I ___ my dentist tomorrow at 10. :: *'m seeing / see / will seeing","What ___ you doing tonight? :: *are / do / will","They ___ to buy a new car. They've got no money! :: *aren't going / don't going / not going","___ you going to study tonight? :: *Are / Do / Will","We're ___ a party on Saturday. :: *having / have / going have"],
order=["What are you doing this weekend?","I'm going to learn to drive.","We're meeting at eight.","Are you going to move house?"],
ra="Hai un'agenda piena per il weekend (scrivila con orari). Il compagno vuole vederti: spiega cosa fai e trova un momento libero.",
rb="Anche tu hai un'agenda (scrivila). Proponi: Are you doing anything on…? Poi parlate dei vostri progetti per l'anno prossimo con going to.",
speak=["What are you doing after this lesson?","What are you going to do this summer?","Are you going to learn something new this year?","What are your plans for your next birthday?","What isn't going to change in your life next year?"])

U[22] = dict(
warm=["When was the last party you went to?","Do you prefer big parties or small dinners?","How do you say no politely in Italian?"],
vocab="invite=invitare | invitation=invito | party=festa | fancy (+ -ing)=ti va di… | Would you like to…?=Ti andrebbe di…? | How about…?=Che ne dici di…? | Why don't we…?=Perché non…? | I'd love to=mi piacerebbe molto | Sounds great!=Ottima idea! | I'm afraid I can't=purtroppo non posso | maybe another time=magari un'altra volta | bring=portare | gift / present=regalo | celebrate=festeggiare | free=libero | busy=impegnato",
dlg=["Tom: Hi, Giulia! It's my birthday on Saturday. Would you like to come to my party?","Giulia: Oh, I'd love to! What time?","Tom: At eight, at my place. Fancy bringing your guitar?","Giulia: Sure! Can I bring a friend too?","Tom: Of course. Who?","Giulia: Marco. Oh wait, I'm afraid he can't. He's working on Saturday.","Tom: Never mind. Maybe another time. How about meeting for a coffee on Sunday, all together?","Giulia: Sounds great!"],
tf=[("Tom's party is on Saturday.",1),("The party starts at nine.",0),("Marco is coming to the party.",0),("Giulia doesn't want to bring her guitar.",0)],
gt="Inviti e proposte: Would you like to…? How about…? Fancy…?",
gr=["Would you like to + verbo base: Would you like to come to dinner?","How about / Fancy + verbo in -ing: How about going to the cinema? Fancy coming for a drink?","Why don't we / Let's + verbo base: Why don't we go out? Let's have a pizza!","Accettare: I'd love to! / Sounds great! · Rifiutare con gentilezza: I'm afraid I can't, I'm busy. Maybe another time?"],
gx=["Would you like to come to my party?","How about meeting at seven?","Fancy watching a film tonight?","I'd love to, but I'm afraid I'm busy."],
mcq=["Would you like ___ to the cinema? :: *to come / coming / come","How about ___ a pizza tonight? :: *having / to have / have","Fancy ___ for a walk? :: *going / to go / go","Why don't we ___ a taxi? :: *take / taking / to take","I'd love ___, but I'm working. :: *to / it / that","I'm ___ I can't come. I'm busy. :: *afraid / sorry to / scared"],
order=["Would you like to come to my party?","How about meeting on Sunday?","I'm afraid I can't.","Maybe another time."],
ra="Organizzi una festa (scegli tu il motivo, il giorno e l'ora). Invita 3 compagni e cerca di convincerli a venire.",
rb="Ricevi inviti: accettane uno con entusiasmo e rifiutane uno con gentilezza, con una scusa credibile. Poi proponi tu un'altra cosa.",
speak=["When was the last time you invited friends to your home?","What's the best party you remember?","How do you usually celebrate your birthday?","Invite your partner to do something this weekend!","What is a good excuse to say no to an invitation?"])

U[23] = dict(
warm=["Who do you look like in your family?","Describe your best friend in three words.","Is it more important to be good-looking or kind?"],
vocab="tall=alto | short=basso | slim=magro, snello | curly hair=capelli ricci | straight hair=capelli lisci | long / short hair=capelli lunghi / corti | fair / dark hair=capelli biondi / scuri | beard=barba | glasses=occhiali | friendly=simpatico, cordiale | funny=divertente | kind=gentile | shy=timido | lazy=pigro | hard-working=lavoratore | generous=generoso",
dlg=["Ana: I'm meeting my new flatmate at the station, but I don't know him!","Ben: I do! His name's Sam.","Ana: What does he look like?","Ben: He's tall and slim, with short dark hair and a beard. He usually wears glasses.","Ana: OK, and what's he like?","Ben: He's really friendly and funny. A bit lazy in the kitchen, though!","Ana: Ha! Then he's going to do the washing-up every day!"],
tf=[("Sam is short.",0),("Sam has got a beard.",1),("Ben says Sam is friendly and funny.",1),("Sam is very hard-working in the kitchen.",0)],
gt="What does he look like? / What's he like?",
gr=["What does he look like? = Com'è fisicamente? → He's tall. He's got curly hair.","What's he like? = Che tipo è (carattere)? → He's kind and funny.","Per i capelli e la barba: have got → She's got long fair hair (non “She has the hair long”). Hair è singolare: her hair is long.","Ordine: lunghezza prima del colore: long dark hair. Per dire chi: who per le persone, which per le cose → the man who has a beard."],
gx=["What does your sister look like? — She's short with long curly hair.","What's your boss like? — He's strict but kind.","He's got blue eyes and a beard.","The man who's talking to Anna is my uncle."],
mcq=["What does she ___ like? — She's tall and slim. :: *look / looks / is","What's he ___? — He's very kind. :: *like / look like / as","She's got ___ hair. :: *long dark / dark long / longs dark","My dad ___ a beard. :: *has got / is / have got","The woman ___ lives next door is a nurse. :: *who / which / what","Her hair ___ very long. :: *is / are / have"],
order=["What does he look like?","She's got long curly hair.","What's your sister like?","He's tall and friendly."],
ra="Pensa a una persona famosa (o della classe!). Descrivila al compagno: aspetto e carattere. Non dire il nome!",
rb="Indovina chi è facendo domande: Is he / she tall? Has he / she got…? What's he / she like? Poi tocca a te.",
speak=["Who do you look like in your family?","Describe your best friend: looks and personality.","What kind of people do you like?","Describe a famous person you admire.","Which is more important in a friend: being funny or being kind?"])

U[24] = dict(
warm=["What's the best film you saw this year?","How do you feel on Monday mornings?","What makes you happy?"],
vocab="I think=penso | in my opinion=secondo me | I agree=sono d'accordo | I don't agree=non sono d'accordo | I'm not sure=non sono sicuro | happy=felice | sad=triste | excited=emozionato, entusiasta | bored=annoiato | boring=noioso | tired=stanco | worried=preoccupato | angry=arrabbiato | nervous=nervoso, agitato | surprised=sorpreso | interesting=interessante",
dlg=["Sara: Did you see the new series about the chef?","Luca: Yes! In my opinion it's fantastic. Every episode is so exciting!","Sara: Really? I think it's a bit boring. I was bored after two episodes.","Luca: I don't agree. The story gets better and better!","Sara: Maybe. I'm not sure. The actors are good, I agree with that.","Luca: Give it another chance. Episode four is amazing!","Sara: OK, OK. I'll watch it tonight. But if I'm bored, it's your fault!"],
tf=[("Luca loves the series.",1),("Sara was excited after two episodes.",0),("They both think the actors are good.",1),("Sara is going to watch it tonight.",1)],
gt="Dare opinioni e aggettivi in -ed / -ing",
gr=["Per dare un'opinione: I think…, In my opinion…, I don't think… (non “I think it isn't”).","Per reagire: I agree / I don't agree (non “I'm agree”). Me too / Me neither. I'm not sure.","-ed = come ti senti: I'm bored, I'm interested, I'm tired.","-ing = com'è la cosa: The film is boring, the book is interesting, work is tiring."],
gx=["I think this book is really interesting.","I don't think he's right.","I agree with you.","I was so bored — the lesson was boring!"],
mcq=["___ the film is fantastic. :: *I think / I'm think / In my opinion I think","I ___ with you. :: *agree / am agree / agreeing","The lesson was very ___. :: *boring / bored / bore","I'm ___ in history. :: *interested / interesting / interest","I ___ he's right. :: *don't think / think not / not think","I was so ___ after the long trip. :: *tired / tiring / tire"],
order=["In my opinion it's fantastic.","I don't agree with you.","I'm not sure.","The film was really boring."],
ra="Dai la tua opinione su 3 argomenti: social media, le vacanze in agosto, la pizza con l'ananas. Giustifica con because.",
rb="Reagisci a ogni opinione: I agree / I don't agree / I'm not sure, e spiega perché. A2 review: alla fine raccontate il vostro weekend al passato.",
speak=["What's the most interesting book or series you know?","What makes you angry or worried?","How do you feel before an exam?","In your opinion, is social media good or bad?","A2 review: tell your partner about your last holiday, your plans for next year and a person you admire."])
