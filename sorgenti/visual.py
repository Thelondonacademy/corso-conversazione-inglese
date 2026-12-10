"""Parte visiva delle lezioni (prototipo: lezione 5).
photo  = foto grande per "Per iniziare" (cartella img/)
pics   = foto per ogni parola (cartella img/, 500x340). Foto: Unsplash (licenza libera) e materiali della scuola
tabs   = due gruppi di schede foto nella pagina "Le parole": [titolo, [parole]]
branch = schema a frecce della grammatica; table = tabella affermativa / negativa / domanda;
formula = blocchi colorati (soggetto + verbo + ...)."""
VX = {
 5: dict(
  photo=['img/u05-living-room.jpg', 'Un soggiorno luminoso con divano, tavolino e scala'],
  tabs=[['La casa', ['house', 'flat', 'garden', 'bedroom', 'bathroom', 'kitchen', 'living room', 'sofa', 'bed', 'table', 'chair', 'shelf']],
        ["Where's the cat?", ['in', 'on', 'under', 'next to', 'behind', 'in front of']]],
  pics={w: 'img/u05-%s.jpg' % w.replace(' ', '-') for w in ['house', 'flat', 'garden', 'bedroom', 'bathroom', 'kitchen', 'sofa', 'bed', 'table', 'chair', 'shelf', 'in', 'on', 'under', 'next to', 'behind', 'in front of']} | {'living room': 'img/u05-living-room-2.jpg'},
  credit='Foto: Unsplash',
  branch=dict(root='THERE', items=[
      dict(h="There is · There's", s='+ a / an + una cosa', it="c'è", x="*There's* a sofa in the living room."),
      dict(h='There are', s='+ due o più cose', it='ci sono', x='*There are* three chairs in the kitchen.')]),
  table=dict(rows=[
      ["*There's* a garden.", "*There isn't* a garden.", '*Is there* a garden?'],
      ['*There are* two chairs.', "*There aren't* any chairs.", '*Are there* any chairs?'],
      ["I*'ve got* a flat.", "I *haven't got* a flat.", '*Have you got* a flat?']]),
  formula=dict(t='have got = avere, possedere', rows=[['I / you / we / they', "'ve got", 'a flat.'], ['he / she / it', "'s got", 'a cat.']]),
 ),
 4: dict(pics={"o'clock": 'clock:3:00', 'quarter past': 'clock:9:15', 'half past': 'clock:6:30', 'quarter to': 'clock:10:45'}),
}
