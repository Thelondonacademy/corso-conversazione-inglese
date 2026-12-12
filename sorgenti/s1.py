U = {}
U[1] = dict(
warm=["Hello! What's your name?","How are you today?","Can you say the alphabet in English?"],
vocab="hello=ciao | hi=ciao (informale) | good morning=buongiorno | good afternoon=buon pomeriggio | good evening=buonasera | goodbye=arrivederci | see you=ci vediamo | name=nome | first name=nome | surname=cognome | spell=fare lo spelling | nice to meet you=piacere di conoscerti | thanks=grazie | fine=bene",
dlg=["Anna: Hi! I'm Anna. What's your name?","Luca: Hello, Anna. My name's Luca.","Anna: Nice to meet you, Luca.","Luca: Nice to meet you too. How are you?","Anna: I'm fine, thanks. And you?","Luca: I'm OK, thanks. What's your surname?","Anna: It's Moretti. M-O-R-E-T-T-I.","Luca: Thanks. See you next week, Anna!","Anna: Bye, Luca! Have a nice evening!"],
tf=[("The man's name is Marco.",0),("Anna is not fine.",0),("Anna's surname is Moretti.",1),("They meet again tomorrow.",0)],
gt="Il verbo be (I am, you are) e il soggetto",
gr=["I am → I'm · you are → you're · it is → it's. Quando parli, le forme brevi sono normali.","In inglese il soggetto c'è sempre: It's Monday, non “Is Monday”.","Per chiedere il nome: What's your name? (non “How do you call?”)."],
gx=["I'm Marco. I'm from Rome.","You're in my class!","It's nice to meet you.","What's your name? — My name's Sara."],
mcq=["Hi! ___ Marco. :: *I'm / I / Is","What's your ___? — Sara. :: *name / call / spell","Nice to ___ you. :: *meet / meets / meeting","How ___ you? — Fine, thanks. :: *are / is / am","How do you ___ that? — S-A-R-A. :: *spell / say / call","___ Monday today. :: *It's / Is / It"],
order=["What's your name?","Nice to meet you too.","How do you spell that?","See you next week!"],
ra="Sei un nuovo studente. Saluta, presentati, chiedi nome e cognome e come si scrivono. Scrivi il nome del compagno.",
rb="Sei un altro studente. Rispondi, fai lo spelling del tuo cognome e chiedi: How are you? Alla fine saluta.",
speak=["What's your name?","How do you spell your surname?","How are you today?","What's your teacher's name?","How do you say goodbye in English? Find three ways."])

U[2] = dict(
warm=["Where are you from?","Which countries can you say in English?","Can you count to ten in English?"],
vocab="Italy=Italia | Italian=italiano | Spain=Spagna | Spanish=spagnolo | France=Francia | French=francese | England=Inghilterra | English=inglese | Germany=Germania | German=tedesco | the USA=gli Stati Uniti | American=americano | country=paese, nazione | city=città | number=numero | twelve / twenty=dodici / venti | thirteen / thirty=tredici / trenta | old=vecchio (I'm 20 = ho 20 anni)",
dlg=["Tom: Hi, are you a new student?","Elena: Yes, I am. I'm Elena.","Tom: Hi, Elena. I'm Tom. Where are you from?","Elena: I'm from Spain, from Valencia. Are you English?","Tom: No, I'm not. I'm American, from Boston.","Elena: Oh, cool! How old are you, Tom?","Tom: I'm nineteen. And you?","Elena: I'm eighteen. What's your phone number?","Tom: It's three, four, seven, two, zero, nine, one, five."],
tf=[("Elena is from Spain.",1),("Tom is English.",0),("Tom is nineteen.",1),("Elena is eighteen.",1)],
gt="Il verbo be: frasi, domande e negativi",
gr=["Affermativo: I am, you are, he / she / it is, we / they are.","Domanda: inverti verbo e soggetto → Are you Italian? Is she from Milan?","Negativo: aggiungi not → I'm not, she isn't, they aren't.","Età: I'm 25 (years old). Non si usa have: “I have 25 years” è sbagliato."],
gx=["Are you from Rome? — Yes, I am. / No, I'm not.","She's Italian. She isn't French.","We're from Naples.","How old is he? — He's twelve."],
mcq=["I ___ from Milan. :: *am / is / are","___ you Spanish? — No, I'm not. :: *Are / Is / Do","She ___ French, she's Italian. :: *isn't / aren't / not","I ___ 30 years old. :: *am / have / has","They're from Berlin. They're ___. :: *German / Germany / Germans","Where ___ he from? :: *is / are / does"],
order=["Where are you from?","I'm not from Rome.","Is she Italian?","How old are you?"],
ra="Prendi un'identità nuova: nome, paese, città, età (scegli tu!). Rispondi alle domande del compagno.",
rb="Fai domande per scoprire chi è il compagno: Where are you from? How old are you? Are you…? Alla fine presentalo alla classe: This is…, he's / she's from…",
speak=["Where are you from?","Where is your family from?","What's your favourite city?","Count from 0 to 20 with your partner: one number each!","Which countries in Europe can you name in English?"])

U[3] = dict(
warm=["Is your family big or small?","Have you got brothers or sisters?","Who is your favourite person in your family?"],
vocab="mother / mum=madre / mamma | father / dad=padre / papà | parents=genitori | brother=fratello | sister=sorella | son=figlio | daughter=figlia | husband=marito | wife=moglie | grandmother=nonna | grandfather=nonno | aunt=zia | uncle=zio | cousin=cugino / cugina | only child=figlio unico",
dlg=["Sara: Who's this in the photo?","Ben: This is my family. This is my mum, Linda, and this is my dad, Peter.","Sara: And who's the girl?","Ben: That's my sister, Emma. She's sixteen.","Sara: And is this your brother?","Ben: No, he's my cousin, Jack. He's my uncle's son.","Sara: Oh, nice! And the dog?","Ben: That's Max. He's my grandmother's dog."],
tf=[("Ben's dad is Jack.",0),("Emma is Ben's cousin.",0),("Jack is Ben's uncle's son.",1),("Max is Ben's grandmother's dog.",1)],
gt="Aggettivi possessivi e 's",
gr=["my, your, his (di lui), her (di lei), its, our, their. Non cambiano mai: my brothers, my sister.","his o her dipende da chi possiede, non dalla cosa: Marco and his mother; Anna and her father.","Per dire “di qualcuno” usa 's: Anna's brother = il fratello di Anna. Con un plurale in -s: my parents' house.","Niente articolo davanti al possessivo: my car (non “the my car”)."],
gx=["This is my sister. Her name is Giulia.","Luca's dad is a teacher.","Their house is big.","Is this your bag? — No, it's Tom's."],
mcq=["This is my brother. ___ name is Paolo. :: *His / Her / Its","Anna loves ___ father. :: *her / his / their","This is ___ car. :: *my brother's / the brother of me / my brother","My mother's sister is my ___. :: *aunt / cousin / niece","We love ___ grandparents. :: *our / we / us","Is this ___ phone? :: *your / you / you're"],
order=["This is my sister.","Her name is Emma.","He's my uncle's son.","Their house is very big."],
ra="Disegna l'albero della tua famiglia (vera o inventata). Spiega al compagno chi sono le persone: This is my…, his / her name is…",
rb="Ascolta e fai domande: Who's this? How old is he / she? What's his / her name? Poi disegna l'albero del compagno e controllate insieme.",
speak=["How many people are there in your family?","What are your parents' names?","Have you got any cousins? How many?","Who is the oldest person in your family?","Describe a photo of your family to your partner."])

U[4] = dict(
warm=["What day is it today?","What time do you usually get up?","When is your birthday?"],
vocab="Monday=lunedì | Tuesday=martedì | Wednesday=mercoledì | Thursday=giovedì | Friday=venerdì | Saturday=sabato | Sunday=domenica | the weekend=il fine settimana | o'clock=in punto | half past=e mezza | quarter past=e un quarto | quarter to=meno un quarto | birthday=compleanno | month=mese | today=oggi | tomorrow=domani",
dlg=["Paolo: Excuse me, what time is it?","Lisa: It's quarter past six.","Paolo: Thanks! Our English class is at seven, right?","Lisa: Yes, on Tuesdays and Thursdays at seven o'clock.","Paolo: And when is the next holiday?","Lisa: It's in December, on the eighth.","Paolo: Great! It's my birthday on the eighth too!","Lisa: Really? Happy birthday in advance!"],
tf=[("It's quarter past six.",1),("The class is at seven o'clock.",1),("The class is on Mondays and Wednesdays.",0),("Paolo's birthday is in November.",0)],
gt="L'ora e le preposizioni in / on / at",
gr=["Che ore sono? What time is it? → It's six o'clock · It's half past six (6:30) · It's quarter to seven (6:45).","at + ora: at 7 o'clock, at night, at the weekend.","on + giorno o data: on Monday, on 8th December, on my birthday.","in + mese, anno, stagione, parte del giorno: in May, in 2027, in summer, in the morning.","Le date si dicono con gli ordinali: the first, the second, the third, the eighth."],
gx=["The film starts at nine o'clock.","I go to the gym on Mondays.","My birthday is in April.","When is your birthday? — It's on 3rd May."],
mcq=["The lesson is ___ 7 o'clock. :: *at / on / in","I play football ___ Saturday. :: *on / in / at","My birthday is ___ July. :: *in / on / at","6:30 → It's ___ past six. :: *half / quarter / thirty","7:45 → It's quarter ___ eight. :: *to / past / at","I study ___ the evening. :: *in / on / at"],
order=["What time is it?","It's half past six.","My birthday is in May.","The class is on Monday."],
ra="Scrivi la tua agenda della settimana: 4 impegni con giorno e ora. Il compagno vuole vederti: rispondi I'm busy oppure I'm free.",
rb="Vuoi prendere un caffè con il compagno. Chiedi: Are you free on…? What time? Trovate un giorno e un'ora liberi per tutti e due.",
speak=["What time is it now?","What's your favourite day of the week? Why?","When is your birthday?","What time do you have lunch?","What do you do at the weekend?"])

U[5] = dict(
warm=["Do you live in a house or a flat?","What's your favourite room?","What's in your bag right now?"],
vocab="house=casa | flat=appartamento | bedroom=camera da letto | bathroom=bagno | kitchen=cucina | living room=soggiorno | garden=giardino | sofa=divano | bed=letto | table=tavolo | chair=sedia | shelf=mensola | in=dentro | on=sopra | under=sotto | next to=accanto a | behind=dietro | in front of=davanti a",
dlg=["Kate: So, this is my new flat!","Marco: Wow, it's nice! How many bedrooms are there?","Kate: There are two bedrooms and one bathroom.","Marco: Is there a garden?","Kate: No, there isn't, but there's a big balcony.","Marco: I love the kitchen! Have you got a dishwasher?","Kate: Yes, I have. It's under the window, next to the fridge.","Marco: And where's your cat?","Kate: Ha! He's on the sofa, as usual."],
tf=[("There are three bedrooms.",0),("There's a big balcony.",1),("The dishwasher is next to the door.",0),("The cat is on the sofa.",1)],
gt="There is / there are e have got",
gr=["C'è = there is (singolare) · ci sono = there are (plurale). Domanda: Is there…? Are there…? Negativo: there isn't, there aren't.","In italiano diciamo “in cucina c'è un tavolo”: in inglese serve sempre there → In the kitchen there's a table (non “In the kitchen is a table”).","have got = avere, possedere: I've got a car, she's got a cat. Domanda: Have you got…? — Yes, I have / No, I haven't.","Per dire dove sono le cose: in, on, under, next to, behind, in front of → My keys are on the table."],
gx=["There's a sofa in the living room.","There are three chairs in the kitchen.","Is there a lift? — No, there isn't.","I've got two brothers. She's got a cat."],
mcq=["___ a big table in the kitchen. :: *There's / There are / It has","There ___ two bathrooms. :: *are / is / be","___ you got a garden? :: *Have / Has / Do","She ___ got a new phone. :: *has / have / is","In my bedroom ___ a big bed. :: *there's / is / it's","The cat is ___ the bed. (sotto) :: *under / on / behind"],
order=["There are two bedrooms.","Is there a garden?","I've got a small flat.","My keys are on the table."],
ra="Descrivi la tua casa ideale: stanze, mobili e dove sono le cose. Il compagno deve disegnarla.",
rb="Ascolta e disegna la casa del compagno. Fai domande: Is there…? Are there any…? Where's the…? Alla fine confrontate il disegno.",
speak=["Describe your bedroom.","What is there in your kitchen?","What have you got in your bag?","Is there a park near your home?","What's your dream house like? Three things!"])

U[6] = dict(
warm=["What time do you get up?","Are you a morning person or a night person?","What do you do every day?"],
vocab="get up=alzarsi | wake up=svegliarsi | have a shower=fare la doccia | get dressed=vestirsi | have breakfast=fare colazione | go to work=andare al lavoro | have lunch=pranzare | get home=arrivare a casa | cook dinner=preparare la cena | watch TV=guardare la TV | go to bed=andare a letto | always=sempre | usually=di solito | often=spesso | sometimes=a volte | never=mai",
dlg=["Interviewer: What's your daily routine, Giulia?","Giulia: Well, I usually get up at seven.","Interviewer: Do you have breakfast?","Giulia: Yes, I always have breakfast. Coffee and toast!","Interviewer: How do you go to work?","Giulia: I go by bus. I never drive in the city.","Interviewer: What do you do in the evening?","Giulia: I sometimes go to the gym. Then I cook dinner and go to bed at eleven."],
tf=[("Giulia usually gets up at seven.",1),("She never has breakfast.",0),("She drives to work.",0),("She goes to bed at eleven.",1)],
gt="Present Simple (I, you, we, they) e avverbi di frequenza",
gr=["Il Present Simple serve per abitudini e routine: I work, we study, they live in Rome.","Negativo: don't + verbo → I don't drive. Domanda: Do you…? → Do you work? — Yes, I do.","Gli avverbi di frequenza vanno PRIMA del verbo: I always get up early. Ma DOPO be: I'm always tired.","never è già negativo: I never eat meat (non “I don't never”).","Niente articolo in molte frasi della routine: I go to school, I go to bed, I have breakfast (non “the breakfast”)."],
gx=["I get up at 7 every day.","We don't work on Sundays.","Do you have breakfast? — Yes, I do.","They usually go to bed late."],
mcq=["I ___ up at 7 o'clock. :: *get / gets / getting","We ___ work on Sundays. :: *don't / doesn't / not","___ you have breakfast every day? :: *Do / Does / Are","I ___ late for work. :: *am never / never am / don't never","They ___ go to the gym. :: *often / are often / often are","I ___ TV in the evening. :: *watch / watches / am watch"],
order=["I usually get up at seven.","Do you have breakfast?","We never watch TV.","I go to bed at eleven."],
ra="Sei un giornalista: intervista il compagno sulla sua giornata (What time do you…? Do you…? How often…?). Prendi appunti.",
rb="Rispondi sulla tua giornata usando always, usually, sometimes, never. Poi scambiatevi i ruoli e trovate 3 cose che fate tutti e due.",
speak=["What time do you get up on weekdays? And at the weekend?","What do you usually have for breakfast?","How do you go to work or school?","What do you never do in the morning?","What's your favourite part of the day? Why?"])

U[7] = dict(
warm=["What do you do? (= qual è il tuo lavoro?)","What jobs do people in your family do?","What's your dream job?"],
vocab="teacher=insegnante | doctor=medico | nurse=infermiere / infermiera | engineer=ingegnere | shop assistant=commesso / commessa | waiter=cameriere | chef=cuoco, chef | police officer=agente di polizia | student=studente | office=ufficio | hospital=ospedale | shop=negozio | work=lavorare | job=lavoro, impiego | retired=in pensione | unemployed=disoccupato",
dlg=["Sam: What does your sister do?","Chiara: She's a nurse. She works in a big hospital.","Sam: Does she work at night?","Chiara: Yes, she does, sometimes. She doesn't like it!","Sam: And your brother?","Chiara: He's an engineer. He works for a car company in Turin.","Sam: Does he live in Turin?","Chiara: No, he doesn't. He lives in Milan and goes to work by train."],
tf=[("Chiara's sister is a nurse.",1),("She likes working at night.",0),("Chiara's brother works for a car company.",1),("He lives in Turin.",0)],
gt="Present Simple: he / she / it",
gr=["Con he, she, it il verbo prende -s: she works, he lives. Attenzione: have → has, go → goes, do → does, study → studies, watch → watches.","Negativo: doesn't + verbo base → She doesn't work (non “doesn't works”).","Domanda: Does + soggetto + verbo base → Does he live here? — Yes, he does / No, he doesn't.","Per chiedere il lavoro: What does she do? — She's a doctor. Con i lavori serve a / an: I'm a teacher (non “I'm teacher”)."],
gx=["My dad works in an office.","She doesn't eat meat.","Does he speak English? — Yes, he does.","What does your mum do? — She's an engineer."],
mcq=["My brother ___ in a bank. :: *works / work / working","She ___ like coffee. :: *doesn't / don't / isn't","___ he live in London? :: *Does / Do / Is","Tom ___ TV every evening. :: *watches / watchs / watch","My sister is ___. She works in a hospital. :: *a doctor / doctor / an doctor","What does your father ___? :: *do / does / doing"],
order=["She works in a hospital.","Does he speak English?","My dad doesn't drive.","What does your sister do?"],
ra="Pensa a un lavoro segreto. Il compagno ti fa domande: rispondi solo Yes, I do / No, I don't.",
rb="Indovina il lavoro del compagno in massimo 10 domande: Do you work in an office? Do you wear a uniform? Do you work at night?",
speak=["What do you do? Where do you work or study?","What does your best friend do?","Which jobs are difficult? Why?","Which job is perfect for you?","Describe the job of someone in your family: three sentences with -s!"])

U[8] = dict(
warm=["What do you like doing at the weekend?","Do you like music? What kind?","What don't you like?"],
vocab="what=che cosa | where=dove | when=quando | who=chi | why=perché | how=come | how often=quanto spesso | what time=a che ora | music=musica | film=film | read=leggere | listen to=ascoltare | play=giocare, suonare | go out=uscire | free time=tempo libero | twice a week=due volte a settimana",
dlg=["Max: What do you do in your free time, Laura?","Laura: I love music. I play the guitar.","Max: Really? Where do you play?","Laura: In a small band, with my friends.","Max: When do you practise?","Laura: On Friday evenings. What about you? Do you like music?","Max: Yes, I do, but I don't play an instrument. I listen to podcasts and I go running.","Laura: How often do you go running?","Max: Three times a week."],
tf=[("Laura plays the guitar.",1),("She plays alone.",0),("Max plays an instrument.",0),("Max goes running three times a week.",1)],
gt="Domande al Present Simple e parole interrogative",
gr=["Struttura: parola interrogativa + do / does + soggetto + verbo. Where do you live? What does she like?","Le domande sì / no iniziano con Do / Does: Do you like jazz? — Yes, I do.","Con be non si usa do: Where are you from? (non “Where do you are from?”).","Risposte brevi: Yes, I do / No, I don't · Yes, she does / No, she doesn't."],
gx=["Where do you work?","What time does the film start?","Why do you study English?","How often do you go to the cinema?"],
mcq=["___ do you live? — In Bologna. :: *Where / When / Who","What ___ she like? :: *does / do / is","___ you like pizza? — Yes, I do. :: *Do / Are / Does","___ do you go to the gym? — Twice a week. :: *How often / How / When time","Who ___ your English teacher? :: *is / does / do","Why ___ you study English? :: *do / are / does"],
order=["What do you do in your free time?","Where does she live?","How often do you go out?","Do you like rock music?"],
ra="Scrivi 5 attività (plays tennis, likes jazz, reads comics…). Gira per la classe e trova chi le fa: Do you…? Scrivi i nomi.",
rb="Rispondi con risposte brevi (Yes, I do / No, I don't) e aggiungi un dettaglio. Poi fai tu una domanda con where, when o how often.",
speak=["What do you do in your free time?","What kind of music do you like?","How often do you go to the cinema?","Who do you go out with at the weekend?","Ask your partner three questions with different question words."])

U[9] = dict(
warm=["What do you usually have for breakfast?","Do you prefer tea or coffee?","What's your favourite snack?"],
vocab="coffee=caffè | tea=tè | milk=latte | water=acqua | orange juice=succo d'arancia | sandwich=panino, tramezzino | cake=torta | biscuit=biscotto | sugar=zucchero | bread=pane | cheese=formaggio | a cup of=una tazza di | a glass of=un bicchiere di | a bottle of=una bottiglia di | How much…? / How many…?=Quanto…? / Quanti…? | the bill=il conto | to take away=da portare via",
dlg=["Waiter: Hi! What can I get you?","Customer: Hi! I'd like a cappuccino, please.","Waiter: Sure. Anything to eat?","Customer: Have you got any cheese sandwiches?","Waiter: Sorry, we haven't got any. But we've got some cheese toasties.","Customer: OK, a toastie, please.","Waiter: To have here or to take away?","Customer: To have here. How much is that?","Waiter: That's six pounds fifty, please."],
tf=[("The customer wants a cappuccino.",1),("The café hasn't got any cheese sandwiches.",1),("The customer takes the food away.",0),("It costs five pounds fifty.",0)],
gt="Countable / uncountable, some / any, I'd like",
gr=["Countable (si contano): a sandwich, two sandwiches. Uncountable (non si contano): water, milk, bread, sugar → senza a / an e senza plurale.","some nelle frasi positive: I'd like some water. any nelle domande e nei negativi: Have you got any milk? We haven't got any.","How much + non numerabile (How much sugar?) · How many + plurale (How many eggs?). Nelle frasi positive: a lot of → I drink a lot of coffee.","I'd like (= I would like) è più gentile di I want. Per offrire: Would you like some cake?"],
gx=["I'd like a coffee and some water, please.","Have you got any biscuits?","How many sandwiches would you like? — Two, please.","Can I have the bill, please?"],
mcq=["I'd like ___ bread with my soup. :: *some / a / any","Have you got ___ milk? :: *any / some / a","How ___ sugar do you want? :: *much / many / lot","Can I have ___ ham sandwich? :: *a / an / some","___ a coffee, please. :: *I'd like / I like / I'd liking","Can I have the ___, please? (il conto) :: *bill / count / account"],
order=["I'd like a cup of tea, please.","Have you got any cake?","Can I have the bill, please?","Is it to take away?"],
ra="Sei il cliente. Ordina da bere e da mangiare, chiedi se hanno qualcosa (Have you got any…?), chiedi il prezzo e il conto.",
rb="Sei il barista. Prepara un piccolo menu con 6 cose e i prezzi. Una cosa è finita: rispondi Sorry, we haven't got any…",
speak=["What do you usually order in a café?","Coffee or tea? How do you take it?","What's your favourite café? Why?","What do you have for breakfast on Sundays?","Is breakfast in Italy different from breakfast in England? How?"])

U[10] = dict(
warm=["What are you wearing today?","Do you like shopping for clothes?","What's your favourite colour?"],
vocab="T-shirt=maglietta | shirt=camicia | jumper=maglione | jacket=giacca | coat=cappotto | trousers=pantaloni | jeans=jeans | dress=vestito (da donna) | skirt=gonna | shoes=scarpe | trainers=scarpe da ginnastica | size=taglia | try on=provare (un capo) | changing room=camerino | expensive=caro | cheap=economico",
dlg=["Assistant: Hello, can I help you?","Customer: Yes, how much are these jeans?","Assistant: They're forty-five euros.","Customer: Can I try them on?","Assistant: Of course. What size are you?","Customer: Medium, I think. And how much is that jacket over there?","Assistant: That one is ninety euros.","Customer: Oh, it's a bit expensive. Just the jeans, then. Where's the changing room?","Assistant: It's over there, on the left."],
tf=[("The jeans are fifty-five euros.",0),("The customer is size medium.",1),("The jacket is forty euros.",0),("The customer buys only the jeans.",1)],
gt="this / that / these / those e i prezzi",
gr=["this (questo, vicino) · that (quello, lontano) → singolare. these (questi) · those (quelli) → plurale.","jeans, trousers, shorts e glasses sono sempre plurali: These jeans are nice. How much are they?","Pronomi dopo il verbo: me, you, him, her, it, us, them → I like it. Can I try them on? Do you know him?","Il colore va prima della cosa: a red dress (non “a dress red”). Prezzi: It's 20 euros. / They're 35 euros."],
gx=["How much is this T-shirt?","I like those shoes!","These jeans are great. Can I try them on?","That's my teacher. Do you know her?"],
mcq=["How much ___ these shoes? :: *are / is / be","I like ___ jacket over there. :: *that / these / this","___ jeans are too big. :: *These / This / That","I'd like a ___. :: *black jacket / jacket black / black jackets","Can I try ___ on? (questi pantaloni) :: *them / it / they","That's my brother. Do you know ___? :: *him / he / his"],
order=["How much are these shoes?","Can I try this on?","I like that red dress.","Where's the changing room?"],
ra="Sei il cliente. Vuoi comprare due capi per una festa. Chiedi prezzo, taglia e colore, prova qualcosa e decidi.",
rb="Sei il commesso. Decidi i prezzi e scrivili. Una cosa non c'è nella taglia del cliente: proponi un altro colore.",
speak=["What are you wearing today? Use colours!","What clothes do you wear at the weekend?","Where do you usually buy clothes?","Do you shop online? Why or why not?","What's the most expensive thing in your wardrobe?"])

U[11] = dict(
warm=["What can you do well?","What can't you do?","What do you love doing at the weekend?"],
vocab="swim=nuotare | dance=ballare | sing=cantare | cook=cucinare | drive=guidare | ride a bike=andare in bici | play the piano=suonare il piano | speak=parlare | ski=sciare | draw=disegnare | love=amare | like=piacere | don't mind=non mi dispiace | hate=odiare | well=bene | a little=un po'",
dlg=["Jess: Can you swim, Matteo?","Matteo: Yes, I can. I love swimming in the sea!","Jess: Me too. Can you ski?","Matteo: No, I can't. I hate the cold! What about you?","Jess: I can ski a little. But I can't cook at all!","Matteo: Really? I love cooking. I can make great pasta.","Jess: Can you teach me?","Matteo: Sure! Come to my place on Saturday."],
tf=[("Matteo can swim.",1),("Matteo can't ski.",1),("Jess can't cook.",1),("Jess can teach Matteo to cook.",0)],
gt="can / can't e love, like, hate + -ing",
gr=["can = sapere, potere. È uguale per tutte le persone: I can, she can (mai “she cans”). Dopo can il verbo è base: She can swim (non “can to swim”).","Negativo: can't. Domanda: Can you drive? — Yes, I can / No, I can't.","Dopo love, like, don't mind, hate si usa il verbo con -ing: I love dancing, she hates cooking.","Pronuncia: nella frase can è debole /kən/, can't è forte /kɑːnt/."],
gx=["I can speak three languages.","He can't drive.","Can you play the guitar?","I don't mind cooking, but I hate washing up."],
mcq=["She ___ swim very well. :: *can / cans / can to","___ you ride a bike? — Yes, I can. :: *Can / Do / Are","I can't ___ the piano. :: *play / playing / to play","I love ___ in the sea. :: *swimming / swim / to swimming","He hates ___ up early. :: *getting / get / gets","Can he drive? — No, he ___. :: *can't / doesn't / isn't"],
order=["Can you speak Spanish?","I can't drive.","I love dancing.","She hates cooking."],
ra="Dirigi un villaggio turistico e cerchi un animatore. Fai il colloquio: Can you…? Do you like…? Alla fine decidi se lo assumi.",
rb="Vuoi il lavoro da animatore! Parla di 3 cose che sai fare, 2 che non sai fare e di cosa ti piace fare.",
speak=["What can you do very well?","What can't you do but want to learn?","What do you love doing on holiday?","What housework do you hate doing?","Can anyone in your family speak another language?"])

U[12] = dict(
warm=["What's the weather like today?","What are you doing this week?","What's your favourite season?"],
vocab="sunny=soleggiato | cloudy=nuvoloso | rainy=piovoso | windy=ventoso | foggy=nebbioso | hot=caldo | warm=tiepido | cold=freddo | it's raining=piove | it's snowing=nevica | umbrella=ombrello | spring=primavera | summer=estate | autumn=autunno | winter=inverno | right now=proprio adesso",
dlg=["Mum: Hi, Luca! Where are you? What are you doing?","Luca: Hi, Mum! I'm in London. I'm sitting in a café near the river.","Mum: Lovely! What's the weather like?","Luca: It's cloudy and a bit cold. And now it's raining!","Mum: Oh no! Are you wearing your jacket?","Luca: Yes, I am. Don't worry. Anna and Tom are visiting a museum and I'm waiting for them.","Mum: OK. Here it's sunny and hot. Your dad is working in the garden.","Luca: Lucky you! Talk soon, Mum!"],
tf=[("Luca is in London.",1),("It's sunny in London.",0),("Anna and Tom are visiting a museum.",1),("Luca's dad is working in the office.",0)],
gt="Present Continuous: quello che succede adesso",
gr=["Si usa per azioni in corso adesso: I'm working, she's sleeping, they're playing.","Forma: am / is / are + verbo in -ing. Negativo: I'm not working, he isn't listening. Domanda: Are you working? What are you doing?","Ortografia: make → making, sit → sitting, swim → swimming.","Confronta: I usually work in Milan (abitudine, Present Simple), but today I'm working at home (adesso, Present Continuous)."],
gx=["It's raining. Take an umbrella!","What are you doing? — I'm cooking.","She isn't listening to me.","We're staying in a small hotel."],
mcq=["Look! It ___. :: *'s snowing / snows / snowing","What ___ you doing? :: *are / do / is","I ___ TV right now. :: *'m watching / watch / watching","She ___ sleeping. She's reading. :: *isn't / doesn't / not","I usually ___ the bus, but today I'm walking. :: *take / am taking / taking","What's the weather ___? :: *like / as / how"],
order=["What are you doing?","It's raining today.","I'm sitting in a café.","They aren't working now."],
ra="Sei in vacanza in una città che scegli tu. Telefoni al compagno: descrivi il tempo, dove sei e cosa state facendo tu e i tuoi amici.",
rb="Sei a casa. Fai domande (Where are you? What are you doing? What's the weather like?) e racconta cosa stai facendo tu.",
speak=["What's the weather like today where you are?","What is your family doing right now? Guess!","What's your favourite weather? Why?","What do you wear when it's cold?","A1 review: introduce yourself in 6 sentences (name, country, family, job, routine, likes)."])
