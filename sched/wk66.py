# -*- coding: utf-8 -*-
"""Week 66: Thu 17 Dec - Sun 20 Dec 2026. Six slots over four days.
TWO COLLAGE DAYS: Thu 17 (Book World) and Sat 19 (Activity Spotlight).

Thursday takes one because Fruits of The Bahamas is a SECTION, and a section
is a list - four panels say that better than one fruit. Saturday takes the
other because the activity book's strength is the number of different things
it asks a child to do, which is also a list.

Thursday's collage runs THREE new and one catalogued: the section's opening
page names six fruits and only the coconut was already drawn under this slug,
so the mango, the soursop and the sugar apple had to be made. Saturday's runs
FOUR catalogued on purpose - the activity book is illustrated end to end and
the post is about the book's own list, not about adding a 22nd picture.

Four of the six slots carry new work.

December, and the last weekend before Christmas. Saturday's Promo/CTA is the
only slot where gifting belongs and the only one that mentions it. NO price,
NO discount, NO code, NO deadline and nothing about shipping in time.

Every catalogued alt below was substituted from images.json by patch66.py.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from post import run, STD, IGC, IGP

B_COLOR, B_READ, B_LI, B_CULT = ('830421687481393074','830421687481391572',
                                 '830421687481393086','830421687481393085')
GW   = 'https://www.amazon.com/dp/B0HCB7V9C9'; GWA  = 'https://www.amazon.com/dp/B0HG8NKYV2'
REG  = 'https://www.amazon.com/dp/B0HGKNTNDD'; REGA = 'https://www.amazon.com/dp/B0HH8PVQZ9'
ATBU = 'https://www.amazon.com/dp/B0HC1PJ4DS'; ATBL = 'https://www.amazon.com/dp/B0HBNFLDQP'
GDSI = 'GDS-Images — https://pictures.gdsbahamas.com/'
tail = lambda t, tags=None: t + "\n\n" + GDSI + (("\n\n" + tags) if tags else "")

S = [
 # Thu 17 Dec — slot 154 — pillar 0 Book World — All Things Bahamian Lower — COLLAGE
 dict(day='2026-12-17', base=14, board=B_COLOR, pad=False, anna_absent=True,
  panels=['gds/atb-lower/a-mango-on-the-tree-20261217',
          'gds/atb-lower/a-soursop-on-the-branch-20261217',
          'gds/atb-lower/coconuts-at-the-roadside-20261116',
          'gds/atb-lower/a-sugar-apple-on-the-branch-20261217'],
  alts=["A single ripe mango hanging from its branch, close up and filling most of the frame. The fruit is a smooth rounded oval blushed red and orange over yellow and green and flecked with tiny pale dots, hanging from a short green stalk among long glossy dark-green mango leaves. Behind it a soft out-of-focus wall of green garden leaves in warm daylight. No sea and no sky are visible.", "A single soursop hanging from its branch, close up and filling most of the frame. The fruit is large and heart-shaped, green with a leathery skin covered all over in short soft curved spines, hanging from a thin woody stalk among broad glossy dark-green leaves. Behind it a soft out-of-focus wall of green garden leaves in warm daylight. No sea and no sky are visible.", "A small roadside coconut stand with nobody there: a weathered wooden table and a crate heaped with big green drinking coconuts, two of them opened at the top, a cutlass laid flat beside them and a blue cooler box on the ground. A leaning coconut palm above, sea grape and dry grass at the edge of the tarmac, and clear turquoise water beyond with a low swell and a line of foam along the sand.", "A single sugar apple hanging from a thick brown branch, close up and filling most of the frame. The fruit is round and pale blue-green, its skin made of many rounded knobbly segments packed tightly together and edged with paler lines, with pointed green leaves around it. Behind it a soft out-of-focus wall of green garden leaves in warm daylight. No sea and no sky are visible."],
  collage='gds/atb-lower/collage-four-of-the-fruits-20261217',
  alt="Four pictures from a Bahamian colouring book's fruit section: a ripe mango hanging on its branch against green leaves; a green heart-shaped soursop covered in soft curved spines; a roadside stand with a crate of green drinking coconuts beside turquoise water; and a round pale green sugar apple with knobbly segmented skin.",
  fb=tail("All Things Bahamian has a whole section called Fruits of The Bahamas.\n\n"
    "Its opening page puts six of them in one basket: a mango, a pineapple, a soursop, a "
    "halved coconut, a sugar apple and a bunch of grapes.\n\nFour of those six are above — "
    "the mango, the soursop, the coconut and the sugar apple.\n\nThe section tells you "
    "where each fruit grows and when it is in season.\n\n"
    "These are our illustrations of four of its subjects; in that section of the book the "
    "pages are line drawings waiting for pencils.\n\nAll Things Bahamian, Lower Elementary: "
    "83 pages, ages 5 to 9, grades 1 to 3. The Upper edition shares the same artwork — "
    "109 pages, ages 9 to 12, grades 4 to 6. Same pictures, different written work.\n\n"
    "Swipe for four.\n\nLower: " + ATBL + "\nUpper: " + ATBU),
  ig=tail("All Things Bahamian has a whole section called Fruits of The Bahamas. 🥭\n\n"
    "Its opening page puts six of them in one basket: a mango, a pineapple, a soursop, a "
    "halved coconut, a sugar apple and a bunch of grapes.\n\nFour of those six here — the "
    "mango, the soursop, the coconut and the sugar apple.\n\nThe section tells you where "
    "each fruit grows and when it's in season.\n\n"
    "These are our illustrations of four of its subjects; in that section of the book the "
    "pages are line drawings waiting for pencils.\n\nLower Elementary: 83 pages, ages 5–9, "
    "grades 1–3. Upper shares the artwork — 109 pages, ages 9–12, grades 4–6.\n\nSwipe for "
    "four.\n\nLower: " + ATBL + "\nUpper: " + ATBU,
    "#AllThingsBahamian #Bahamas #BahamianFruit #ColouringBook #Mango #Soursop "
    "#GDSPublications"),
  pin_t='Four of the fruits in one basket',
  pin=tail("All Things Bahamian has a section called Fruits of The Bahamas. Its opening "
    "page puts six in one basket — mango, pineapple, soursop, halved coconut, sugar apple "
    "and grapes. Four of those six here. The section "
    "tells you where each grows and when it is in season. Our illustrations; in the book "
    "those pages are line drawings.\n\n" + ATBL),
  pin_url=ATBL),

 # Thu 17 Dec — slot 155 — pillar 1 Behind the Scenes — Regatta activity book — HERO
 dict(day='2026-12-17', base=19, pid='gds/regatta-activity/the-blank-mainsail-20261217',
  pad=False, board=B_LI, anna_absent=True,
  alt="A Bahamian C1 racing sloop at rest in shallow water near the shore, seen from the side. One mast set well forward carries a single enormous triangular mainsail of plain undecorated cream canvas, with the boom running well past the stern and no second sail of any kind. The open wooden hull is varnished above a white and blue waterline, with a pry board angled out over the side. Clear turquoise water ripples and moves over pale sand, a low green shore behind.",
  fb=tail("Above is our illustration of a C1 racing sloop with its mainsail left plain.\n\n"
    "The rig is not a style choice. The Going To The Regatta activity book teaches the C1 "
    "class, and names its parts: mast, mainsail, boom, hull and bow. One large mainsail "
    "and NO JIB. Nothing forward of the mast at all.\n\nWe draw it the way the class "
    "races — one mast set well forward, the boom running well past the stern, a shallow "
    "open hull, and a long pry board out over the windward side for the crew to sit out "
    "on.\n\nWe count the sails on every boat we "
    "draw. A second one has crept in more than once, and at thumbnail size it is the "
    "easiest thing in the world to miss.\n\nThe book has an activity called Decorate the "
    "C1 Mainsail. We left this one blank.\n\nGoing To The Regatta Coloring and Activity "
    "Book: 40 pages, ages 6 to 12, grades 1 to 6.\n\nActivity book: " + REGA +
    "\nReader: " + REG),
  ig=tail("Our illustration of a C1 racing sloop with its mainsail left plain. ⛵\n\n"
    "The rig isn't a style choice. The Going To The Regatta activity book teaches the C1 "
    "class and names its parts: mast, mainsail, boom, hull and bow. One large mainsail and "
    "NO JIB. Nothing forward of the mast at all.\n\nWe draw it the way the class races — "
    "one mast set well forward, the boom running well past the stern, a shallow open hull, "
    "and a long pry board out over the windward side.\n\nWe count the sails on every boat "
    "we draw. A second one has crept in "
    "more than once.\n\nThe book has an activity called Decorate the C1 Mainsail. We left "
    "this one blank.\n\n40 pages, ages 6–12, grades 1–6.\n\nActivity book: " + REGA,
    "#GoingToTheRegatta #BahamianSloop #C1Sloop #LongIsland #Bahamas #ActivityBook "
    "#GDSPublications"),
  pin_t='One mast, one sail, no jib',
  pin=tail("The Going To The Regatta activity book teaches the C1 class and names its "
    "parts: mast, mainsail, boom, hull and bow — one large mainsail and no jib. We draw "
    "it the way the class races: the boom well past the stern, a shallow open hull and a "
    "long pry board out over the "
    "windward side. Our illustration, with the mainsail left plain. 40 pages, ages 6 to "
    "12.\n\n" + REGA),
  pin_url=REGA),

 # Fri 18 Dec — slot 156 — pillar 2 Reader Engagement — ATB Upper — HERO
 dict(day='2026-12-18', base=14, pid='gds/atb-upper/glass-window-bridge-20261008-v3',
  pad=False, board=B_CULT, anna_absent=True,
  alt="The Glass Window Bridge in Eleuthera from high above, looking along the narrow neck of land: a two-lane road on a thin ribbon of dark ironshore rock running to the horizon, with a short bridge over the gap and a single car crossing. The same ocean lies either side and runs unbroken to the same horizon — the rough navy Atlantic on one side, whitecapped and bursting against the rock, the calm turquoise Bight of Eleuthera on the other, moving with a low swell.",
  fb=tail("One page of All Things Bahamian carries this line:\n\n\u201cAt the Glass Window "
    "Bridge, the Atlantic Ocean and the calm Bight of Eleuthera lie on opposite sides of a "
    "narrow strip of rock.\u201d\n\nAbove is our illustration of it. The same ocean runs to "
    "the same horizon on both sides. The only difference between them is their state — "
    "navy and breaking on one side, turquoise and quiet on the other.\n\nSo: which side "
    "would you colour first?\n\nThe page is in both editions — Upper page 25, Lower page "
    "17 — and in the book it is a line drawing waiting for pencils.\n\nUpper Elementary: "
    "ages 9 to 12, grades 4 to 6. Lower Elementary: ages 5 to 9, grades 1 to 3. Same "
    "artwork, different written work.\n\nUpper: " + ATBU + "\nLower: " + ATBL),
  ig=tail("One page of All Things Bahamian carries this line: 🇧🇸\n\n\u201cAt the Glass "
    "Window Bridge, the Atlantic Ocean and the calm Bight of Eleuthera lie on opposite "
    "sides of a narrow strip of rock.\u201d\n\nAbove is our illustration of it. The same "
    "ocean runs to the same horizon on both sides. The only difference between them is "
    "their state — navy and breaking on one side, turquoise and quiet on the other.\n\nSo: "
    "which side would you colour first?\n\nThe page is in both editions — Upper page 25, "
    "Lower page 17 — and in the book it's a line drawing waiting for pencils.\n\nUpper: "
    "ages 9–12. Lower: ages 5–9.\n\nUpper: " + ATBU + "\nLower: " + ATBL,
    "#AllThingsBahamian #GlassWindowBridge #Eleuthera #Bahamas #ColouringBook "
    "#BahamianCulture #GDSPublications"),
  pin_t='Which side would you colour first?',
  pin=tail("All Things Bahamian: \u201cAt the Glass Window Bridge, the Atlantic Ocean and "
    "the calm Bight of Eleuthera lie on opposite sides of a narrow strip of rock.\u201d Our "
    "illustration of it — the same ocean to the same horizon on both sides, and the only "
    "difference is their state. The page is Upper 25, Lower 17, a line drawing waiting for "
    "pencils.\n\n" + ATBU),
  pin_url=ATBU),

 # Sat 19 Dec — slot 157 — pillar 3 Promo/CTA — The Girl and The Whale reader — HERO
 dict(day='2026-12-19', base=14, pid='gds/girl-whale/a-book-shaped-parcel-20261219',
  pad=False, board=B_READ, anna_absent=True,
  alt="A book-shaped parcel wrapped in plain brown paper and tied with string in a simple bow, lying on a pale wooden table seen from directly above. A sprig of green leaves is tucked under the string. Scissors with wooden handles and a loose coil of the same string lie beside it, with monstera leaves, a red hibiscus and white frangipani at the corners. Soft even daylight; the parcel carries no label and no writing.",
  fb=tail("Giving a book this Christmas? Here is what is inside this one.\n\nThe Girl and "
    "The Whale is about Anna, who hears whale song on a beach in Hawaii and follows it to "
    "the docks.\n\nThe docks are empty. Mr. Hooker tells her she is hallucinating — then "
    "tells her the legend of the Cosmic Finback, and gives her Hawaii\u2019s Book of "
    "Legends.\n\nShe is to do the dance by the rocks at the edge of the coral reef, at "
    "sunset. She does. Nothing happens. She gives up.\n\nThen the whale comes.\n\nThe "
    "book\u2019s lesson is one line: \u201cIf you believe in something enough, it will "
    "come true!\u201d\n\nWritten by Zhan\u00e9 Mackey. Published from Nassau by GDS "
    "Publications.\n\nAbove is our illustration — a parcel the shape of a book. What goes "
    "inside is up to you.\n\nReader: " + GW + "\nActivity book: " + GWA),
  ig=tail("Giving a book this Christmas? Here's what's inside this one. 🎁\n\nThe Girl and "
    "The Whale is about Anna, who hears whale song on a beach in Hawaii and follows it to "
    "the docks.\n\nThe docks are empty. Mr. Hooker tells her she's hallucinating — then "
    "tells her the legend of the Cosmic Finback, and gives her Hawaii\u2019s Book of "
    "Legends.\n\nShe's to do the dance by the rocks at the edge of the coral reef, at "
    "sunset. She does. Nothing happens. She gives up.\n\nThen the whale comes.\n\nThe "
    "book\u2019s lesson is one line: \u201cIf you believe in something enough, it will "
    "come true!\u201d\n\nWritten by Zhan\u00e9 Mackey, published from Nassau by GDS "
    "Publications.\n\nOur illustration — a parcel the shape of a book. What goes inside is "
    "up to you.\n\nReader: " + GW + "\nActivity book: " + GWA,
    "#TheGirlAndTheWhale #BahamianBooks #GiftIdeas #ChildrensBooks #Nassau #Bahamas "
    "#GDSPublications"),
  pin_t='A parcel the shape of a book',
  pin=tail("The Girl and The Whale: Anna hears whale song on a beach in Hawaii and follows "
    "it to the docks. Mr. Hooker tells her she is hallucinating, then tells her the legend "
    "of the Cosmic Finback. She dances at the reef at sunset. Nothing happens. Then the "
    "whale comes. Written by Zhan\u00e9 Mackey, published from Nassau.\n\n" + GW),
  pin_url=GW),

 # Sat 19 Dec — slot 158 — pillar 4 Activity Spotlight — Girl & Whale activity — COLLAGE
 dict(day='2026-12-19', base=19, board=B_COLOR, pad=False, anna_absent=True,
  panels=['gds/girl-whale-activity/listen-like-anna-20261110',
          'gds/girl-whale-activity/coral-reef-i-spy-20261017',
          'gds/girl-whale-activity/a-childs-cosmic-finback-20261129',
          'gds/girl-whale-activity/annas-island-route-20261203'],
  alts=["A quiet spot set up for sitting still and listening: a folded woven mat on a flat warm rock above a Hawaiian shoreline, with an open blank notebook, a pencil and a cup of coloured pencils on it, and nobody there. Green mountains and palms behind; below, the sea moves gently with a low swell and a thin lace of foam running up the pale sand.", "A bright coral reef underwater: shells, orange starfish, small striped fish, two crabs among the rocks and two green sea turtles gliding, with a small leather-bound book resting half hidden on the sand. Sunlight flickers down in slow shifting bands.", "A child's own wax-crayon drawing taped up crooked on a pale wall: a big purple whale with long fins, drawn in bold waxy strokes with the paper showing through, surrounded by yellow stars and blue scribbled water. Two smaller crayon drawings are taped below it, one of a sun and flowers and one of a rainbow. A corner of a wooden shelf with building blocks and a soft toy shows at the bottom, in soft daylight.", "A child's hand-drawn route map on a pale wooden desk, seen from above. On a creased cream sheet, a green island with ridged volcanic peaks and a waterfall is drawn in wax crayon, edged with yellow sand and surrounded by flat crayon turquoise sea. Three places are marked: a small red-roofed house, a short brown jetty, and a patch of orange and pink coral. A red dotted line with arrowheads loops from house to jetty to coral and back. Crayons and a shell lie around it."],
  collage='gds/girl-whale-activity/collage-four-of-its-activities-20261219',
  alt="Four pictures from a children's activity book: a folded mat on a warm rock above a moving sea with an open blank notebook and pencils on it; a bright coral reef with shells, starfish, fish, crabs and two turtles; a child's purple crayon whale taped up on a wall beside two smaller drawings; and a hand-drawn crayon island map on a desk with a dotted route looping from house to jetty to coral and back.",
  fb=tail("Four of the activities in The Girl and The Whale Coloring and Activity "
    "Book.\n\nLISTEN LIKE ANNA.\n\nCORAL REEF I-SPY.\n\nDESIGN "
    "YOUR OWN COSMIC FINBACK.\n\nCREATE ANNA\u2019S ISLAND ROUTE — home, docks, coral "
    "reef, home.\n\nThose are four out of a book that also holds a word search, a code to "
    "crack, a whale to label, a dot-to-dot, an acrostic, a sorting activity, bookmarks, a "
    "postcard and a certificate.\n\nThese are our illustrations of four of its activities, "
    "not pages from the book.\n\n40 pages, ages 6 to 12, grades 1 to 6.\n\nSwipe for four."
    "\n\nActivity book: " + GWA + "\nReader: " + GW),
  ig=tail("Four of the activities in The Girl and The Whale Coloring and Activity "
    "Book. 🐋\n\nLISTEN LIKE ANNA.\n\nCORAL REEF I-SPY.\n\nDESIGN "
    "YOUR OWN COSMIC FINBACK.\n\nCREATE ANNA\u2019S ISLAND ROUTE — home, docks, coral "
    "reef, home.\n\nFour out of a book that also holds a word search, a code to crack, a "
    "whale to label, a dot-to-dot, an acrostic, a sorting activity, bookmarks, a postcard "
    "and a certificate.\n\nOur illustrations of four of its activities, not pages from the "
    "book.\n\n40 pages, ages 6–12, grades 1–6.\n\nSwipe for four.\n\nActivity book: " + GWA,
    "#TheGirlAndTheWhale #ActivityBook #ChildrensBooks #ColouringBook #Bahamas "
    "#KidsActivities #GDSPublications"),
  pin_t='Four of its activities, in order',
  pin=tail("Four of the activities in The Girl and The Whale Coloring and Activity "
    "Book: Listen Like Anna, Coral Reef I-Spy, Design Your Own "
    "Cosmic Finback, and Create Anna\u2019s Island Route — home, docks, coral reef, home. "
    "Our illustrations of four of its activities, not pages from the book. 40 pages, ages "
    "6 to 12.\n\n" + GWA),
  pin_url=GWA),

 # Sun 20 Dec — slot 159 — pillar 5 Bahamian Culture — Going To The Regatta reader — HERO
 dict(day='2026-12-20', base=14, pid='gds/regatta/the-stage-at-the-regatta-grounds-20261220',
  pad=False, board=B_LI, anna_absent=True,
  alt="An empty open-air stage on grass at a regatta ground in the early evening, with nobody there. A bare raised wooden platform under a plain white canopy, stage lights on a frame above it and a tall loudspeaker either side. Strings of small bulbs and rows of triangular bunting run between poles across the grass. Behind, the sun sits low over turquoise water that ripples and moves under a broken path of light.",
  fb=tail("Going To The Regatta carries the history of the thing it is named after.\n\n"
    "1868 — the first recorded organised race, at Deadman\u2019s Cay.\n\n1967 — racing "
    "near Salt Pond, after the schools inspector and others began racing. An American "
    "businessman watching offered a trophy, and a three-day event followed.\n\n1969 — Long "
    "Island descendants living in New Providence raised money for the prizes.\n\nAugust "
    "1973 — the Long Islanders Association formed, working on education, recreation, "
    "medical assistance and support for Long Island families.\n\nThe book\u2019s lesson is "
    "one line: \u201cA regatta is more than a race. It is a homecoming where history, "
    "family, and island life meet.\u201d\n\nAbove is our illustration of a stage on a "
    "regatta ground, empty before the evening. The book\u2019s Thursday at Salt Pond "
    "includes Bahamian artists on stage in the evening. It is not drawn from any one real "
    "regatta ground and does not stand for one.\n\nA true family account of a Long Island "
    "regatta trip by Bridgette Skeete-Mackey, published from Nassau by GDS Publications."
    "\n\nReader: " + REG + "\nActivity book: " + REGA),
  ig=tail("Going To The Regatta carries the history of the thing it's named after. 🇧🇸\n\n"
    "1868 — the first recorded organised race, at Deadman\u2019s Cay.\n\n1967 — racing "
    "near Salt Pond, after the schools inspector and others began racing. An American "
    "businessman watching offered a trophy, and a three-day event followed.\n\n1969 — Long "
    "Island descendants living in New Providence raised money for the prizes.\n\nAugust "
    "1973 — the Long Islanders Association formed, working on education, recreation, "
    "medical assistance and support for Long Island families.\n\nThe book\u2019s lesson is "
    "one line: \u201cA regatta is more than a race. It is a homecoming where history, "
    "family, and island life meet.\u201d\n\nOur illustration of a stage on a regatta "
    "ground, empty before the evening. It isn't drawn from any one real regatta ground and "
    "doesn't stand for one.\n\nA true family account by Bridgette Skeete-Mackey.\n\n"
    "Reader: " + REG,
    "#GoingToTheRegatta #LongIsland #Bahamas #BahamianCulture #Regatta #IslandLife "
    "#GDSPublications"),
  pin_t='A regatta is more than a race',
  pin=tail("Going To The Regatta carries the history: the first recorded organised race at "
    "Deadman\u2019s Cay in 1868, racing near Salt Pond from 1967, money raised in New "
    "Providence for prizes from 1969, and the Long Islanders Association formed in August "
    "1973. Our illustration of a stage on a regatta ground, empty before the evening.\n\n"
    + REG),
  pin_url=REG),
]

if __name__ == '__main__':
    run(S)
