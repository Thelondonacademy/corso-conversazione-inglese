"""Parte visiva delle lezioni (prototipo: lezione 5).
photo  = foto grande per "Per iniziare" (cartella img/)
scene  = disegno della lezione con le etichette delle parole (funzione SCENES in index.html)
preps  = preposizioni disegnate (gatto e scatola, funzione PREP in index.html)
branch = schema a frecce della grammatica; table = tabella affermativa / negativa / domanda;
formula = blocchi colorati (soggetto + verbo + ...)."""
VX = {
 5: dict(
  photo=['img/u05-living-room.jpg', 'Un soggiorno luminoso con divano, tavolino e scala'],
  scene='house',
  preps=['in', 'on', 'under', 'next to', 'behind', 'in front of'],
  branch=dict(root='THERE', items=[
      dict(h="There is · There's", s='+ a / an + una cosa', it="c'è", x="There's a sofa in the living room."),
      dict(h='There are', s='+ due o più cose', it='ci sono', x='There are three chairs in the kitchen.')]),
  table=dict(rows=[
      ["There's a garden.", "There isn't a garden.", 'Is there a garden?'],
      ['There are two chairs.', "There aren't any chairs.", 'Are there any chairs?'],
      ["I've got a flat.", "I haven't got a flat.", 'Have you got a flat?']]),
  formula=[['I / you / we / they', "'ve got", 'a flat'], ['he / she / it', "'s got", 'a cat']],
 ),
}
