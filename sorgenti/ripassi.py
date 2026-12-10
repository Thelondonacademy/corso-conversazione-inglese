# Ripasso di fine modulo (uno ogni 4 lezioni). Si fa a casa, circa 15 minuti.
# [n] = lezione da ripassare se la risposta è sbagliata.  * = risposta giusta.
# mcq: una frase con ___ e tre opzioni.  fix: tre frasi, solo una è giusta.
# Nei fix dal modulo 2 in poi le ultime due frasi ripassano moduli precedenti.
R = {}
R[1] = dict(
mcq=["[1] My name ___ Sofia. :: *is / are / am",
     "[2] ___ your parents from Rome? :: *Are / Is / Do",
     "[3] This is Paolo and that's ___ wife, Anna. :: *his / her / their",
     "[3] Is this ___ bag? :: *Maria's / Maria / the Maria",
     "[4] The party is ___ Saturday. :: *on / in / at",
     "[4] My birthday is ___ June. :: *in / on / at"],
fix=["[1] *What's your name? / How do you call? / How you call?",
     "[2] *I'm 25 years old. / I have 25 years. / I have 25 years old.",
     "[2] *She isn't French. / She not is French. / She no is French.",
     "[3] *My mum? Her name is Lucia. / My mum? His name is Lucia. / My mum? She name is Lucia.",
     "[4] *See you on Monday at 8. / See you in Monday at 8. / See you at Monday in 8.",
     "[1] *It's Monday today. / Is Monday today. / Monday is today it."],
order=["My sister is twenty years old.","What's your teacher's name?","The lesson is at half past six.","Are you from Spain?"],
task="Introduce yourself in one minute: name and spelling, age, city, family and your birthday.")

R[2] = dict(
mcq=["[5] ___ any shops near your house? :: *Are there / Is there / There are",
     "[5] My brother ___ got a new car. :: *has / have / is",
     "[6] We ___ go to the cinema. We prefer TV. :: *never / don't never / not never",
     "[7] My mum ___ in a school. She's a teacher. :: *works / work / working",
     "[7] He ___ like football. :: *doesn't / don't / isn't",
     "[8] Where ___ your sister live? :: *does / do / is"],
fix=["[5] *There are two chairs in my room. / There is two chairs in my room. / In my room is two chairs.",
     "[6] *I always drink coffee in the morning. / I drink always coffee in the morning. / I drink coffee always in the morning.",
     "[7] *She doesn't work on Sundays. / She doesn't works on Sundays. / She don't work on Sundays.",
     "[8] *Where do you live? / Where you live? / Where you do live?",
     "[2] *I'm not from Rome. / I no am from Rome. / I don't from Rome.",
     "[4] *My birthday is in May. / My birthday is on May. / My birthday is at May."],
order=["Is there a park near your house?","My dad works in a big office.","How often do you go to the gym?","She doesn't eat meat."],
task="Describe a typical day of a person in your family: where they live, their job and their routine. Six sentences with -s!")

R[3] = dict(
mcq=["[9] How ___ eggs do we need? :: *many / much / lot",
     "[9] Have you got ___ bread? :: *any / a / many",
     "[10] I like these shoes. Can I try ___ on? :: *them / it / they",
     "[10] ___ jacket over there is nice. :: *That / These / Those",
     "[11] I can ___ the guitar. :: *play / to play / playing",
     "[12] Listen! The baby ___. :: *is crying / cries / cry"],
fix=["[9] *We haven't got any milk. / We haven't got some milk. / We haven't got a milk.",
     "[10] *These trousers are nice. / This trousers is nice. / These trousers is nice.",
     "[11] *She can swim. / She cans swim. / She can to swim.",
     "[12] *I know the answer. / I'm knowing the answer. / I am know the answer.",
     "[6] *I always get up early. / I get always up early. / Always I get up early.",
     "[7] *What does he do? — He's a doctor. / What does he do? — He's doctor. / What he does? — He's a doctor."],
order=["How much is this jacket?","I'd like some water, please.","Can you ride a bike?","What are you doing now?"],
task="You're in a shop. Buy one thing to eat and one thing to wear: ask the price, say what you like and what you can't eat.")

R[4] = dict(
mcq=["[13] When I was five, I ___ swim. :: *could / can / was",
     "[13] ___ you happy at school? :: *Were / Was / Did",
     "[14] I ___ my grandparents last Sunday. :: *visited / visit / visiting",
     "[15] We ___ a great film yesterday. :: *saw / see / seen",
     "[15] Did you ___ the bus? :: *take / took / taken",
     "[16] I ___ TV when you called. :: *was watching / watch / am watching"],
fix=["[13] *I was born in 2001. / I am born in 2001. / I born in 2001.",
     "[14] *I didn't watch TV last night. / I didn't watched TV last night. / I not watched TV last night.",
     "[15] *Yesterday I went to the cinema. / Yesterday I have been to the cinema. / Yesterday I go to the cinema.",
     "[16] *What were you doing at 9? / What did you doing at 9? / What you were doing at 9?",
     "[9] *Can I have the bill, please? / Can I have the count, please? / Can I have the account, please?",
     "[11] *I don't like getting up early. / I don't like get up early. / I not like getting up early."],
order=["Where were you born?","I couldn't swim when I was a child.","We went to the beach last summer.","She was reading when I arrived."],
task="Tell your partner about a day you remember: where you were, what you were doing and what happened. Use first, then and in the end.")

R[5] = dict(
mcq=["[17] Go straight on and ___ left at the traffic lights. :: *turn / turning / to turn",
     "[17] The bank is ___ the café and the cinema. :: *between / among / next",
     "[18] I go to school ___ bus. :: *by / with / with the",
     "[19] My brother is ___ than me. :: *taller / more tall / tallest",
     "[19] It's the ___ hotel in the city. :: *most expensive / more expensive / expensivest",
     "[20] ___ you like a coffee? — Yes, please. :: *Would / Do / Are"],
fix=["[17] *Excuse me, where's the station? / Excuse me, where is station? / Excuse me, where the station is?",
     "[18] *I go to work by car. / I go to work with the car. / I go to work by the car.",
     "[19] *Rome is bigger than Florence. / Rome is more big than Florence. / Rome is bigger of Florence.",
     "[20] *Could I have the bill, please? / Could I have the account, please? / Could I to have the bill, please?",
     "[14] *Did you enjoy the film? / Did you enjoyed the film? / Do you enjoyed the film?",
     "[12] *It's raining now. / It rains now. / It's rain now."],
order=["How do I get to the museum?","Take the second street on the right.","This is the best pizza in town.","I'd like the fish, please."],
task="Plan a day out in a city with your partner: explain how to get there, compare two restaurants and order a meal.")

R[6] = dict(
mcq=["[21] Next summer I'm ___ visit my cousins. :: *going to / go to / will",
     "[21] I ___ Sara at 8 tonight. It's in my diary. :: *'m meeting / meet / meeting",
     "[22] How about ___ to the cinema? :: *going / go / to go",
     "[22] Would you like ___ for dinner? :: *to come / come / coming",
     "[23] I've got a friend ___ speaks five languages. :: *who / which / what",
     "[24] The film was really ___. I fell asleep. :: *boring / bored / bore"],
fix=["[21] *Are you going to buy a car? / Do you going to buy a car? / Are you going buy a car?",
     "[22] *Let's go to the beach! / Let's to go to the beach! / Let's going to the beach!",
     "[23] *She's got long dark hair. / She has the hair long and dark. / She's got long darks hair.",
     "[24] *I agree with you. / I'm agree with you. / I am agree with you.",
     "[19] *She's taller than her sister. / She's more tall than her sister. / She's taller of her sister.",
     "[15] *Did you buy anything? / Did you bought anything? / Do you bought anything?"],
order=["I'm going to learn to swim.","Why don't we go out tonight?","What does your brother look like?","I think the book is interesting."],
task="Invite your partner to do something next weekend. Describe a friend who is coming too (looks and personality) and give your opinion about the plan.")

R[7] = dict(
mcq=["[25] Have you ever ___ sushi? :: *eaten / ate / eat",
     "[25] I ___ to London in 2019. :: *went / have been / have gone",
     "[26] I've known Marco ___ ten years. :: *for / since / from",
     "[26] We've lived here ___ 2015. :: *since / for / from",
     "[27] I ___ play tennis, but now I don't. :: *used to / use to / was used to",
     "[28] Sorry, could you ___ more slowly? :: *speak / to speak / speaking"],
fix=["[25] *I went to London last year. / I have been in London last year. / I have gone to London last year.",
     "[26] *I've lived here for ten years. / I live here since ten years. / I'm living here since ten years.",
     "[27] *I didn't use to like coffee. / I didn't used to like coffee. / I not used to like coffee.",
     "[28] *What does this word mean? / What means this word? / What does this word means?",
     "[24] *I'm bored. This lesson is boring. / I'm boring. This lesson is bored. / I'm bored. This lesson is bored.",
     "[21] *I'm going to study tonight. / I'm going study tonight. / I going to study tonight."],
order=["Have you ever been to Scotland?","I've worked here since 2020.","I used to live in the country.","Sorry, I didn't catch that."],
task="Talk about an important experience in your life: what happened, how long ago, and what you used to do before.")

R[8] = dict(
mcq=["[29] I see your ___, but I don't agree. :: *point / idea / reason",
     "[30] If it ___ tomorrow, we'll stay at home. :: *rains / will rain / rained",
     "[30] I'm sure you ___ pass the exam. :: *'ll / are / do",
     "[31] I'd rather ___ at home tonight. :: *stay / staying / to stay",
     "[31] I can't stand ___ in queues. :: *waiting / wait / to waiting",
     "[32] I haven't read the news ___. :: *yet / already / just"],
fix=["[29] *I don't agree with you. / I'm not agree with you. / I no agree with you.",
     "[30] *I'll help you with your bags. / I help you with your bags. / I'll to help you with your bags.",
     "[31] *I prefer walking to driving. / I prefer walk to drive. / I prefer walking than driving.",
     "[32] *The news is very good. / The news are very good. / The new is very good.",
     "[26] *How long have you known her? / How long do you know her? / How long you know her?",
     "[27] *I don't smoke anymore. / I don't smoke still. / I smoke not anymore."],
order=["I see your point, but I disagree.","If it rains, I'll stay at home.","I'd rather eat at home tonight.","They've just opened a new café."],
task="Tell your partner a piece of news, give your opinion about it and make a prediction: what will happen next?")

R[9] = dict(
mcq=["[33] You ___ smoke in the hospital. It's forbidden. :: *mustn't / don't have to / shouldn't to",
     "[33] Do you ___ wear a uniform at school? :: *have to / must to / has to",
     "[34] Hello, ___ Marco Bianchi. I'm calling about my booking. :: *this is / here is / here's",
     "[34] Could you ___ that, please? — B-I-A-N-C-H-I. :: *spell / spelling / to spell",
     "[35] ___ life is beautiful! :: *– / The / A",
     "[36] I ___ English for two years. :: *'ve studied / study / 'm studying"],
fix=["[33] *You don't have to come, but you can. / You mustn't come, but you can. / You don't must come, but you can.",
     "[34] *I'd like to book a double room. / I want book a double room. / I'd like book a double room.",
     "[35] *I go to school by bus. / I go to the school by the bus. / I go at school by bus.",
     "[36] *I've studied English for three months. / Since three months I study English. / I study English since three months.",
     "[25] *Have you ever eaten sushi? / Have you ever ate sushi? / Did you ever eaten sushi?",
     "[30] *If it rains, I'll stay at home. / If it will rain, I'll stay at home. / If it will rain, I stay at home."],
order=["You should drink more water.","I'm calling to book a table.","The flat has got a big balcony.","I've learnt a lot this year."],
task="Final review: give advice to a new student, book a hotel room on the phone with your partner, then talk for two minutes about your English story.")
