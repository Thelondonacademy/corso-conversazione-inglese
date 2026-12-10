# Corso di conversazione inglese · A0 → A2/B1

Versione per gli studenti: 36 lezioni da 60 minuti, da proiettare in classe e da ripassare a casa.

Ogni lezione ha 14 passaggi: domande per iniziare, parole e frasi con l'audio, scheda ESL Brains (solo in classe, con l'account dell'insegnante), video, dialogo da ascoltare, grammatica, tre esercizi con correzione automatica, roleplay, domande per parlare e compiti.

## Come si apre
- Online: con GitHub Pages attivo, il link è `https://<utente>.github.io/corso-conversazione-inglese/`.
- Dal computer: doppio clic su `index.html` (le lezioni sono già dentro il file).

## Come si modifica
- `sorgenti/s1.py`, `s2.py`, `s3.py`: parole, dialoghi, grammatica, esercizi, roleplay e domande (lezioni 1–12, 13–24, 25–36).
- `sorgenti/base.json`: titoli, frasi chiave, errori tipici, pronuncia, compiti e link.
- `sorgenti/videos.py`: il video di ogni lezione (YouTube).
- Dopo una modifica: `python3 sorgenti/build.py` aggiorna `course.json` e i dati dentro `index.html`.

Dialoghi ed esercizi sono originali. Le schede ESL Brains non sono incluse: c'è solo il link alla lezione.
