"""Parte visiva delle lezioni (prototipo: lezione 5).
photo  = foto grande per "Per iniziare" (cartella img/)
icons  = parola inglese -> icona (Fluent Emoji, licenza MIT) oppure 'prep:<preposizione>' (disegno gatto + scatola)
branch = schema a frecce della grammatica; table = tabella affermativa / negativa / domanda;
formula = blocchi colorati (soggetto + verbo + ...)."""
VX = {
 5: dict(
  photo=['img/u05-living-room.jpg', 'Un soggiorno luminoso con divano, tavolino e scala'],
  icons={'house': 'house', 'flat': 'office-building', 'bedroom': 'person-in-bed', 'bathroom': 'bathtub',
         'kitchen': 'cooking', 'living room': 'television', 'garden': 'deciduous-tree', 'sofa': 'couch-and-lamp',
         'bed': 'bed', 'table': 'x-table', 'chair': 'chair', 'shelf': 'books',
         'in': 'prep:in', 'on': 'prep:on', 'under': 'prep:under', 'next to': 'prep:next to',
         'behind': 'prep:behind', 'in front of': 'prep:in front of'},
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
