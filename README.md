# Corso di conversazione inglese · A0 → A2/B1

Versione per gli studenti: 36 lezioni da 60 minuti e 9 ripassi di fine modulo, da proiettare in classe e da ripassare a casa.

Ogni lezione ha 14 passaggi: domande per iniziare, parole e frasi con l'audio, scheda ESL Brains (solo in classe, con l'account dell'insegnante), video, dialogo da ascoltare, grammatica, tre esercizi con correzione automatica, roleplay, domande per parlare e compiti.

Ogni pagina dice se si fa in classe (con i minuti: 5 + 5 + 5 + 10 + 10 + 20 + 5 = 60) o a casa (casetta). Il tasto **In classe** in alto fa saltare ad Avanti le pagine da fare a casa.

Ogni 4 lezioni c'è un ripasso (a casa, 15 minuti): grammatica, frase giusta, parole, riordina, parliamo e un risultato che dice quali lezioni rivedere.

## Come si apre
- Online: con GitHub Pages attivo, il link è `https://<utente>.github.io/corso-conversazione-inglese/`.
- Dal computer: doppio clic su `index.html` (le lezioni sono già dentro il file).

## Come si modifica
- `sorgenti/s1.py`, `s2.py`, `s3.py`: parole, dialoghi, grammatica, esercizi, roleplay e domande (lezioni 1–12, 13–24, 25–36).
- `sorgenti/base.json`: titoli, frasi chiave, errori tipici, pronuncia, compiti e link.
- `sorgenti/videos.py`: il video di ogni lezione (YouTube).
- `sorgenti/ripassi.py`: i 9 ripassi di fine modulo.
- Dopo una modifica: `python3 sorgenti/build.py` aggiorna `course.json` e i dati dentro `index.html`.

Dialoghi ed esercizi sono originali. Le schede ESL Brains non sono incluse: c'è solo il link alla lezione.
