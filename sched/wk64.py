# -*- coding: utf-8 -*-
"""Week 64: Thu 10 Dec - Sun 13 Dec 2026. Six slots over four days.
TWO COLLAGE DAYS: Thu 10 (Activity Spotlight) and Sat 12 (Book World).

THE IMAGE ACCOUNT HAS CREDIT AGAIN. It was empty from 6 December and week 63
ran entirely on catalogued artwork. Seven new pictures this week, five of the
six slots carrying at least one.

Thursday takes a collage because the Regatta activity book's Long Island Route
NAMES seven stops in an order, and four of them in that order say more than one
picture can - and because the last of the four is the one the family never
reached, which is the book's own cross-sell. Saturday takes the other because
The Girl and The Whale is a STORY, and four moments in the order they happen is
the shape the book itself has.

SATURDAY'S FOUR PANELS ARE ALL CATALOGUED, AND THAT IS DELIBERATE, not a
shortage. The reader is illustrated end to end - 26 pictures - and the post is
about the ORDER, not about adding a 27th. Thursday runs three new and one
catalogued, so the week is seven new pictures in total.

Six slots, six books, one each. The Girl and The Whale reader and the Regatta
activity book were both due: week 63's four slots could not reach them.

December, and the last full week before Christmas. There is no Promo/CTA slot
this week, so gifting is not pushed anywhere. NO price, NO discount, NO code and
NO deadline in this file.

Every catalogued alt below was substituted from images.json by patch64.py, not
retyped.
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
 # Thu 10 Dec — slot 144 — pillar 4 Activity Spotlight — Regatta activity book — COLLAGE
 dict(day='2026-12-10', base=14, board=B_LI, pad=False, anna_absent=True,
  panels=['gds/regatta-activity/stella-maris-coast-20261210',
          'gds/regatta-activity/salt-pond-shore-20261210-v2',
          'gds/regatta-activity/deadmans-cay-20261210-v2',
          'gds/regatta-activity/deans-blue-hole-20261014'],
  alts=["A quiet stretch of coast at Stella Maris in the north of Long Island. A low grey limestone shelf topped with sea grape and leaning casuarina pines drops to a narrow curve of pale sand. The sea runs from clear green over the shallows to deep blue further out, with a low swell rolling in and small waves tipping over and running up the sand in a thin lace of foam. Early morning light, long shadows across the beach.", "The shore at Salt Pond in the middle of Long Island on a bright day. A wide shallow bay curves away, the water banded from almost white over the sand through pale turquoise to deeper blue. Coconut palms and sea grape line the low green shoreline, with small pastel houses in pink, mint and yellow set back under the trees. A low swell rolls in and small waves run up the pale sand in a lace of foam. Nobody is about.", "A quiet empty sandy lane at Deadman's Cay in the south of Long Island, late in the afternoon. Low pastel houses with white tin roofs and shuttered windows stand on either side, hot pink bougainvillea spilling over a dry stone wall, casuarina pines and a tall coconut palm above. At the end of the lane the turquoise shallows show between the houses, with small waves running in.", "Dean’s Blue Hole on Long Island, a deep dark circle of water ringed by pale turquoise shallows and a curve of white sand, with a low swell rolling in, small waves running up the sand in a thin lace of foam and ripple lines crossing the shallows."],
  collage='gds/regatta-activity/collage-four-stops-on-the-route-20261210',
  alt="Four pictures of Long Island: a grey limestone shore with casuarinas above a curve of pale sand at Stella Maris; the wide shallow turquoise bay at Salt Pond with small pastel houses set back under the palms; an empty sandy lane at Deadman's Cay with hot pink bougainvillea over a stone wall; and the deep dark circle of Dean's Blue Hole ringed by pale turquoise shallows. A low swell is running in all four.",
  fb=tail("The activity book has an activity called Nicholas's Long Island Route, and it names "
    "seven stops. Four of them are above, in the order the route puts them in.\n\n"
    "STELLA MARIS, in the north, where the family landed on the Thursday.\n\n"
    "SALT POND, in the middle, where the racing is.\n\n"
    "DEADMAN'S CAY. The book puts the first recorded organised "
    "race here, in 1868.\n\n"
    "DEAN'S BLUE HOLE — and this is the one the family never reached. The reader sends "
    "readers to the activity book to imagine what Nicholas \"might notice, learn, and "
    "remember when he finally gets there\".\n\nThat is a nice piece of bookmaking, and it is "
    "the book's own idea, not ours: the trip that actually happened stops short of "
    "Dean's Blue Hole, and the activity book picks it up.\n\nThese are our "
    "illustrations of four of its stops. In the book the route is a simplified map, not to "
    "scale.\n\nSwipe for four.\n\nActivity book: " + REGA + "\nReader: " + REG),
  ig=tail("The activity book has an activity called Nicholas's Long Island Route, and it names "
    "seven stops. Here are four, in the route's own order. 🗺️\n\nSTELLA MARIS, in the north, "
    "where the family landed on the Thursday.\n\nSALT POND, in the middle, where the racing "
    "is.\n\nDEADMAN'S CAY — the book puts the first recorded "
    "organised race here, in 1868.\n\nDEAN'S BLUE HOLE, the one the family never reached. "
    "The reader sends you to the activity book to imagine what Nicholas \"might notice, "
    "learn, and remember when he finally gets there\".\n\nThe trip that actually happened "
    "stops short of Dean's Blue Hole, and the activity book picks it up. "
    "That's the book's idea, not ours.\n\nOur illustrations of four of its stops; in the "
    "book the route is a simplified map, not to scale.\n\nSwipe for four.\n\nActivity book: "
    + REGA + "\nReader: " + REG,
    "#GoingToTheRegatta #LongIsland #Bahamas #DeansBlueHole #SaltPond #StellaMaris "
    "#ActivityBook #GDSPublications"),
  pin_t="Four stops on Nicholas's Long Island Route",
  pin=tail("The Going To The Regatta activity book has an activity called Nicholas's Long Island "
    "Route, naming seven stops. Four here in the route's order: Stella Maris, where the "
    "family landed; Salt Pond, where the racing is; Deadman's Cay, site of the first "
    "recorded organised race in 1868; and Dean's Blue Hole, the one the family never "
    "reached. Our illustrations, not pages from the book.\n\n" + REGA),
  pin_url=REGA),

 # Fri 11 Dec — slot 145 — pillar 5 Bahamian Culture — Going To The Regatta reader — HERO
 dict(day='2026-12-11', base=14, pid='gds/regatta/sunday-dinner-20261211',
  pad=False, board=B_CULT, anna_absent=True,
  alt="A Bahamian Sunday dinner laid out on a yellow hibiscus-print cloth, with nobody at the table yet. A white bowl of peas and rice, a dish of baked chicken, a platter of fried fish with lime wedges, a plate of golden fried plantain rounds and a bowl of potato salad, with serving spoons, stacked plates, glasses and a jug of water. A queen conch shell and a straw basket on the sideboard behind, and green garden leaves through a louvred window.",
  fb=tail("The day we keep coming back to is the Sunday.\n\nSunday in Going To The Regatta is "
    "worship at Beulah Baptist Church in Simms, and then dinner: peas and rice, baked "
    "chicken, fried fish, plantains, potato salad.\n\nDessert was planned. Nobody had room "
    "for it.\n\nWe like that the book keeps that in. A travel book that only kept the big "
    "days would have ended on the Saturday night, with the prizes and the music and the "
    "drive home on one bar of fuel. This one goes on to the Sunday, and the Sunday is a "
    "table.\n\nThese are our illustrations; the book itself carries the photographs.\n\n"
    "A true family account of a Long Island regatta trip by Bridgette Skeete-Mackey, "
    "published from Nassau by GDS Publications.\n\nReader: " + REG + "\nActivity book: " + REGA),
  ig=tail("The day we keep coming back to is the Sunday. 🍽️\n\nSunday in Going To The Regatta "
    "is worship at Beulah Baptist Church in Simms, then dinner: peas and rice, baked "
    "chicken, fried fish, plantains, potato salad.\n\nDessert was planned. Nobody had room "
    "for it.\n\nWe like that the book keeps that in. A travel book that only kept the big "
    "days would end on the Saturday night — prizes, music, the drive home on one bar of "
    "fuel. This one goes on to the Sunday, and the Sunday is a table.\n\nThese are our "
    "illustrations; the book itself carries the photographs.\n\nA true family account by "
    "Bridgette Skeete-Mackey, published from Nassau by GDS Publications.\n\nReader: " + REG +
    "\nActivity book: " + REGA,
    "#GoingToTheRegatta #BahamianFood #PeasAndRice #LongIsland #Bahamas #SundayDinner "
    "#GDSPublications"),
  pin_t='Sunday dinner, after church at Simms',
  pin=tail("Sunday in Going To The Regatta: worship at Beulah Baptist Church in Simms, then "
    "dinner — peas and rice, baked chicken, fried fish, plantains, potato salad. Dessert was "
    "planned; nobody had room for it. A true family account of a Long Island regatta trip by "
    "Bridgette Skeete-Mackey. These are our illustrations; the book itself carries the "
    "photographs.\n\n" + REG),
  pin_url=REG),

 # Fri 11 Dec — slot 146 — pillar 6 Classroom & Library — ATB Lower — HERO
 dict(day='2026-12-11', base=19, pid='gds/atb-lower/the-classroom-library-corner-20261211',
  pad=False, board=B_COLOR, anna_absent=True,
  alt="The reading corner of a Bahamian primary classroom. A low wooden shelf holds children's books standing face out in bright plain colours, with a tin of coloured pencils, a conch shell and a stack of thin large-format books on top. A round straw mat, two small wooden chairs and a leaf-print floor cushion sit in front of it, and a louvred window looks out on a sea grape tree and a flowering garden.",
  fb=tail("If you are putting All Things Bahamian on a class shelf, the question is which "
    "edition — and the answer is not about which pictures you want.\n\nThe two editions "
    "SHARE THEIR ARTWORK. Same pictures in both. What differs is the written work.\n\n"
    "LOWER ELEMENTARY: ages 5 to 9, grades 1 to 3, 83 pages, with a Colouring Tips page and "
    "simpler design activities.\n\nUPPER ELEMENTARY: ages 9 to 12, grades 4 to 6, 109 pages, "
    "adding Key Settlements and Communities — five named communities per island, a line each "
    "— and EXPLORE MORE pages of three written-response questions.\n\nSo a Grade 2 shelf and "
    "a Grade 5 shelf can carry the same seven sections and the same drawings, and ask "
    "different things of the children holding them. A school running both is not buying the "
    "same book twice.\n\nAbove is our illustration of a classroom reading corner — not a "
    "page from the book.\n\nLower: " + ATBL + "\nUpper: " + ATBU),
  ig=tail("Putting All Things Bahamian on a class shelf? The question is which edition — and "
    "it isn't about which pictures you want. 📚\n\nThe two editions SHARE THEIR ARTWORK. Same "
    "pictures. What differs is the written work.\n\nLOWER: ages 5–9, grades 1–3, 83 pages, "
    "with a Colouring Tips page and simpler design activities.\n\nUPPER: ages 9–12, grades "
    "4–6, 109 pages, adding Key Settlements and Communities — five named communities per "
    "island, a line each — and EXPLORE MORE pages of three written-response questions.\n\nA "
    "Grade 2 shelf and a Grade 5 shelf can carry the same seven sections and the same "
    "drawings and ask different things of the children holding them.\n\nAbove is our "
    "illustration of a classroom reading corner — not a page from the book.\n\nLower: "
    + ATBL + "\nUpper: " + ATBU,
    "#AllThingsBahamian #Bahamas #BahamianTeachers #ClassroomLibrary #ColouringBook "
    "#GDSPublications"),
  pin_t='Which edition goes on which shelf',
  pin=tail("All Things Bahamian comes in two editions that share their artwork — same "
    "pictures, different written work. Lower Elementary: ages 5 to 9, grades 1 to 3, 83 "
    "pages, with a Colouring Tips page. Upper Elementary: ages 9 to 12, grades 4 to 6, 109 "
    "pages, adding settlement pages and EXPLORE MORE questions. Our illustration of a "
    "classroom reading corner, not a page from the book.\n\n" + ATBL),
  pin_url=ATBL),

 # Sat 12 Dec — slot 147 — pillar 0 Book World — The Girl and The Whale reader — COLLAGE
 dict(day='2026-12-12', base=14, board=B_READ, pad=False, anna_absent=False,
  panels=['gds/girl-whale/anna-follows-the-song-20261108',
          'gds/girl-whale/mr-hooker-tells-the-legend-20260925',
          'gds/girl-whale/the-dance-at-sunset-20261115',
          'gds/girl-whale/turning-into-stardust-20261029'],
  alts=["Anna walking a Hawaiian shoreline early in the morning, mid-stride and turned away from the viewer with her head tilted, listening. She has deep chocolate-brown skin and long black hair loose past her shoulders with a braid across the crown, a white cowrie necklace and a hibiscus sundress, and she is barefoot on black volcanic rock and pale sand. The sea rolls in low with a lace of foam.", "An older fisherman in a straw hat and faded blue floral shirt sits on the edge of a weathered wooden dock at sunset, one hand raised mid-story. Beside him a coil of rope, a folded green net and a battered tackle box; a small boat is tied below. Green volcanic mountains and a low golden sun behind.", "A Hawaiian reef flat at sunset with the sky glowing coral and gold and a long road of light over the water. Anna dances in the middle distance, mid-turn with both arms lifted and one bare foot off the ground, her dress and hair swinging out — deep chocolate-brown skin, long black hair past her shoulders, a hibiscus sundress and a cowrie necklace. The sea rolls in low with a lace of foam and the gold light shifts on the surface.", "An enormous humpback whale high above a dark island, coming apart from the tail forward into drifting motes of silver and violet light that rise among the stars, her head still solid and her long fins still glowing cosmic purple. On the pale beach far below, Anna — a girl with chocolate-brown skin and long black hair in a floral sundress — stands alone looking up, with a low swell running up the sand."],
  collage='gds/girl-whale/collage-four-moments-in-order-20261212',
  alt="Four moments from The Girl and The Whale: a girl with deep chocolate-brown skin and long black hair walking a shoreline with her head tilted, listening; an older fisherman in a straw hat telling a story from the edge of a dock at sunset; the same girl dancing on a reef flat as the sun goes down; and an enormous glowing whale coming apart into drifting stardust in the night sky above a pale beach.",
  fb=tail("The Girl and The Whale is a story, so here are four of its moments in the order "
    "they happen.\n\nONE. Anna hears whale song on the beach and follows it to the docks."
    "\n\nTWO. The docks are empty. Mr. Hooker — one of the greatest fishermen in Hawaii — "
    "tells her the legend of the Cosmic Theseus Finback, and gives her Hawaii's Book of "
    "Legends.\n\nTHREE. The instruction is to do the dance by the rocks at the edge of the "
    "coral reef, at sunset. She does. Nothing happens, and she gives up.\n\nFOUR. At the end, "
    "after carrying her above the mountains and the beaches and the sea, the whale sets her "
    "down, turns into stardust and floats into the sky.\n\nThe book's own "
    "lesson: \"If you believe in something enough, it will come true!\"\n\n"
    "These are our illustrations of four moments from the story, not pages from the book."
    "\n\nStory by Zhané Mackey. GDS Reading Series, Level 3, published from Nassau by GDS "
    "Publications.\n\nSwipe for four.\n\nReader: " + GW + "\nActivity book: " + GWA),
  ig=tail("The Girl and The Whale is a story, so here are four of its moments in the order "
    "they happen. ✨\n\nONE. Anna hears whale song on the beach and follows it to the docks."
    "\n\nTWO. The docks are empty. Mr. Hooker — one of the greatest fishermen in Hawaii — "
    "tells her the legend of the Cosmic Theseus Finback and gives her Hawaii's Book of "
    "Legends.\n\nTHREE. The instruction is to do the dance by the rocks at the edge of the "
    "coral reef, at sunset. She does. Nothing happens, and she gives up.\n\nFOUR. At the end, "
    "after carrying her above the mountains and the beaches and the sea, the whale sets her "
    "down, turns into stardust and floats into the sky.\n\nThe lesson is "
    "lesson: \"If you believe in something enough, it will come true!\"\n\nOur "
    "illustrations of four moments from the story, not pages from the book.\n\nStory by "
    "Zhané Mackey. GDS Reading Series, Level 3.\n\nSwipe for four.\n\nReader: " + GW +
    "\nActivity book: " + GWA,
    "#TheGirlAndTheWhale #ChildrensBooks #StoryTime #Humpback #BahamianPublisher "
    "#GDSPublications"),
  pin_t='Four moments, in the order they happen',
  pin=tail("The Girl and The Whale, four moments in the book's own order: Anna follows the "
    "whale song to the docks; Mr. Hooker tells her the legend of the Cosmic Theseus Finback; "
    "she does the dance by the rocks at the reef at sunset and nothing happens; and at the "
    "end the whale turns into stardust and floats into the sky. Our illustrations of four "
    "moments from the story, not pages from the book. Story by Zhané Mackey.\n\n" + GW),
  pin_url=GW),

 # Sat 12 Dec — slot 148 — pillar 1 Behind the Scenes — Girl & Whale activity book — HERO
 dict(day='2026-12-12', base=19,
  pid='gds/girl-whale-activity/the-whale-at-full-size-20261212-v2',
  pad=False, board=B_COLOR, anna_absent=True,
  alt="A large line drawing of a humpback whale in plain black outline, taped across several sheets of paper and laid out flat on a wooden studio floor, seen from above. The whale has a rounded head with a row of small bumps, long grooves running back along its throat, a pair of very long flippers and a broad notched tail fluke, with no shading and no colour anywhere on it. A roll of masking tape, a long wooden ruler, two sharpened pencils and an eraser lie on the boards around it.",
  fb=tail("A humpback is a difficult shape to get right small.\n\nAbove is our illustration of "
    "one drawn out at full size on a studio floor, taped across several sheets — the "
    "rounded head, the very long flippers, the broad notched tail, all of it at once.\n\nThe activity book is where the "
    "whale facts live. It teaches that humpbacks are MAMMALS, not fish. That they breathe "
    "air through a blowhole rather than gills. That the tail is called a FLUKE. That whale "
    "song travels through water. And that humpbacks are much larger than dolphins.\n\nNone "
    "of that is decoration around the colouring pages. A child who colours a whale and can "
    "also tell you it is a mammal has, to our minds, had two things from the same afternoon.\n\nThis is our "
    "illustration, not a page from the book.\n\n"
    "Activity book: " + GWA + "\nReader: " + GW),
  ig=tail("A humpback is a difficult shape to get right small. 🐋\n\nAbove is our illustration "
    "of one drawn out at full size on a studio floor, taped across several sheets — the "
    "rounded head, the very long flippers, the broad notched tail, all of it at once.\n\nThe activity book is "
    "where the whale facts live. Humpbacks are MAMMALS, not fish. They breathe air through a "
    "blowhole, not gills. The tail is a FLUKE. Whale song travels through water. Humpbacks "
    "are much larger than dolphins.\n\nNone of that is decoration around the colouring "
    "pages. To our minds, a child who colours a whale and can also tell you it's a mammal "
    "has had two things from the same afternoon.\n\nThis is our illustration, not a page from the "
    "book.\n\nActivity book: " + GWA + "\nReader: " + GW,
    "#TheGirlAndTheWhale #Humpback #ActivityBook #ColouringBook #WhaleFacts "
    "#GDSPublications"),
  pin_t='Drawing the whale at full size',
  pin=tail("Our illustration of a humpback drawn out at full size on a studio floor — the "
    "rounded head, the very long flippers, the broad notched tail. The "
    "Girl and The Whale activity book is where the whale facts live: humpbacks are mammals "
    "not fish, they breathe through a blowhole, the tail is a fluke, and whale song travels "
    "through water. This is our illustration, not a page from the book.\n\n" + GWA),
  pin_url=GWA),

 # Sun 13 Dec — slot 149 — pillar 2 Reader Engagement — ATB Upper — HERO
 dict(day='2026-12-13', base=14, pid='gds/atb-upper/a-small-cay-from-the-water-20261213',
  pad=False, board=B_CULT, anna_absent=True,
  alt="A small uninhabited Bahamian cay seen across the shallows. Low grey limestone along the near side, a stand of wind-leaned casuarina pines and a few palmettos on top, and a long pale sand spit curving away from the far end. The water runs in bands from almost white over the sand bar through pale turquoise to deep blue, moving all the way in with a low swell and small waves breaking along the spit in a thin lace of foam.",
  fb=tail("A question for you, and we will read the answers.\n\nWHICH BAHAMIAN ISLAND OR CAY "
    "WOULD YOU WANT TO SEE DRAWN NEXT?\n\nAll Things Bahamian has a section called Our "
    "Beautiful Islands — one of its seven, alongside Bahamian National Symbols, Historic "
    "Places and Landmarks, Life in Our Bahamian Seas, Junkanoo, Fruits of The Bahamas and My "
    "Bahamas.\n\nAbove is our illustration of a small cay: limestone on one side, casuarinas "
    "in the middle, a sand spit running off the other end into the shallows. It is not drawn "
    "from any one real cay and does not stand for one.\n\nTell us the one you would put in "
    "its place. The island you grew up on, the cay you take the children to, the one nobody "
    "writes about. We are drawing more of these.\n\nUpper Elementary is ages 9 to 12, grades "
    "4 to 6, 109 pages. The Lower edition shares the same artwork — ages 5 to 9, grades 1 to "
    "3, 83 pages. Same pictures, different written work.\n\nUpper: " + ATBU + "\nLower: " + ATBL),
  ig=tail("A question for you, and we'll read the answers. 🇧🇸\n\nWHICH BAHAMIAN ISLAND OR "
    "CAY WOULD YOU WANT TO SEE DRAWN NEXT?\n\nAll Things Bahamian has a section called Our "
    "Beautiful Islands — one of its seven, alongside National Symbols, Historic Places and "
    "Landmarks, Life in Our Bahamian Seas, Junkanoo, Fruits of The Bahamas and My Bahamas."
    "\n\nAbove is our illustration of a small cay: limestone on one side, casuarinas in the "
    "middle, a sand spit running off the other end. It isn't drawn from any one real cay and "
    "doesn't stand for one.\n\nTell us the one you'd put in its place. The island you grew "
    "up on, the cay you take the children to, the one nobody writes about.\n\nUpper: ages "
    "9–12, grades 4–6, 109 pages. Lower shares the artwork — ages 5–9, grades 1–3, 83 pages."
    "\n\nUpper: " + ATBU + "\nLower: " + ATBL,
    "#AllThingsBahamian #Bahamas #OutIslands #BahamianCulture #ColouringBook #IslandLife "
    "#GDSPublications"),
  pin_t='Which island or cay should we draw next?',
  pin=tail("All Things Bahamian has a section called Our Beautiful Islands, one of its "
    "seven. Our illustration of a small cay — limestone on one side, casuarinas in the "
    "middle, a sand spit running off the other end into the shallows. It is not drawn from "
    "any one real cay and does not stand for one. Which Bahamian island or cay would you "
    "want to see drawn next?\n\n" + ATBU),
  pin_url=ATBU),
]

if __name__ == '__main__':
    run(S)
