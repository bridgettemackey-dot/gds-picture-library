# -*- coding: utf-8 -*-
"""Week 65: Mon 14 Dec - Wed 16 Dec 2026. Four slots over three days.
TWO COLLAGE DAYS: Mon 14 (Promo/CTA) and Tue 15 (Activity Spotlight).

Monday takes one because the gift slot's job is to say what is inside, and
Going To The Regatta is a TRIP - four of its five days in the book's own order
says that better than any single picture. Tuesday takes the other because the
activity book's strength is the sheer number of different things it asks a
child to do, which is a list, and a list wants four panels.

Wednesday's two slots are single heroes on purpose: each makes one point.

MONDAY'S FOUR PANELS ARE ALL CATALOGUED. The reader's days are already
illustrated - the post is about the SEQUENCE, not about adding a picture to it.
Tuesday runs one new and three catalogued. Three of the four slots carry new
work.

December, and the last full week before Christmas. Monday is the only slot
where gifting belongs and it is the only one that mentions it. NO price, NO
discount, NO code, NO deadline and nothing about shipping in time.

Every catalogued alt below was substituted from images.json by patch65.py.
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
 # Mon 14 Dec — slot 150 — pillar 3 Promo/CTA — Going To The Regatta reader — COLLAGE
 dict(day='2026-12-14', base=14, board=B_LI, pad=False, anna_absent=True,
  panels=['gds/regatta/the-drive-south-20261113',
          'gds/regatta/green-leaf-coconut-20261026',
          'gds/regatta/the-nature-bath-before-breakfast-20261202',
          'gds/regatta/beulah-baptist-simms-20261203'],
  alts=["A long afternoon drive down a narrow two-lane Long Island road, seen from the verge as a single car passes. Low scrub, leaning casuarinas and sea grape line the road, telephone poles run along it and a few pastel houses sit back from the tarmac. Clear turquoise water shows between the trees, moving gently with a low swell and a thin line of foam along the shore.", "A table outside a small Bahamian restaurant at lunchtime: a bowl of soup with a spoon on a folded napkin, a plate of bread, and a fresh green coconut opened at the top with a straw in it, beads of water on its skin, with more coconuts in a basket, painted shutters and bougainvillea behind.", "The nature bath on Long Island early in the morning: a clear natural pool held in pale limestone just back from the sea, with worn stone steps going down into it at one end and a folded blue-and-white towel on the rock beside them. The water is green-blue and clear to the bottom, its surface rippling gently. Beyond a low rocky lip the open sea runs turquoise to deep blue with a quiet swell breaking white. Sea grape and casuarinas around it, a house up on the point behind.", "A small white island church standing alone beside a quiet sandy road on a Sunday morning, with nobody there. A steep grey pitched roof, a square bell tower over the entrance holding an open bell under a plain cross, tall narrow arched windows with pale green louvred shutters, and steps up to wooden doors standing open onto the dark interior. A low stone wall along the road with bougainvillea flowering against it, coconut palms to one side, deep blue sky."],
  collage='gds/regatta/collage-four-of-the-five-days-20261214',
  alt="Four pictures of a Long Island trip: a quiet two-lane coast road running south with one car on it; a table outside a small restaurant with a bowl of soup, a plate of bread and a green coconut opened at the top; a clear natural rock pool held in pale limestone just back from a moving sea; and a small white island church with a bell tower and open doors beside a sandy road.",
  fb=tail("Giving one book this Christmas? Here is what is actually inside this one.\n\n"
    "Going To The Regatta is a TRIP, not a race report. Four of its days are above, in the "
    "order they happened.\n\n"
    "THURSDAY. The long drive south to Salt Pond, after landing at Stella Maris and lunch "
    "at Green Leaf.\n\nFRIDAY. Soup at Green Leaf, and a coconut opened fresh.\n\nSATURDAY. The nature bath before breakfast — Auntie Sharon stays near the "
    "steps, unsure about going further.\n\nSUNDAY. Worship at Beulah Baptist Church in "
    "Simms.\n\nThat is four of the five days. The fifth is the journey home from Stella "
    "Maris airport, the only one operating, because Deadman's Cay was being renovated.\n\n"
    "These are our illustrations; the book itself carries the photographs. The church above "
    "is ours — it is not drawn from Beulah Baptist and does not stand for it.\n\nA true "
    "family account of a Long Island regatta trip by Bridgette Skeete-Mackey, published "
    "from Nassau by GDS Publications.\n\nSwipe for four.\n\nReader: " + REG +
    "\nActivity book: " + REGA),
  ig=tail("Giving one book this Christmas? Here's what's actually inside this one. 🎁\n\n"
    "Going To The Regatta is a TRIP, not a race report. Four of its days here, in order.\n\nTHURSDAY. The long drive south to Salt "
    "Pond, after landing at Stella Maris and lunch at Green Leaf.\n\nFRIDAY. Soup at Green "
    "Leaf, and a coconut opened fresh.\n\nSATURDAY. The nature bath "
    "before breakfast — Auntie Sharon stays near the steps, unsure about going further."
    "\n\nSUNDAY. Worship at Beulah Baptist Church in Simms.\n\nThe fifth day is the journey "
    "home from Stella Maris airport, the only one operating.\n\nThese are our illustrations; "
    "the book itself carries the photographs. The church above is ours — it isn't drawn "
    "from Beulah Baptist and doesn't stand for it.\n\nA true family account by Bridgette "
    "Skeete-Mackey.\n\nSwipe for four.\n\nReader: " + REG + "\nActivity book: " + REGA,
    "#GoingToTheRegatta #LongIsland #Bahamas #FamilyTravel #BahamianBooks #GiftIdeas "
    "#GDSPublications"),
  pin_t='Four of the five days of the trip',
  pin=tail("Going To The Regatta follows the days of a Long Island trip. Four of "
    "them here, in order: Thursday's drive south to Salt Pond, Friday's soup at Green Leaf "
    "with a coconut opened fresh, Saturday's nature bath before breakfast, and Sunday's worship "
    "at Beulah Baptist Church in Simms. Our illustrations; the book itself carries the "
    "photographs.\n\n" + REG),
  pin_url=REG),

 # Tue 15 Dec — slot 151 — pillar 4 Activity Spotlight — Regatta activity book — COLLAGE
 dict(day='2026-12-15', base=14, board=B_COLOR, pad=False, anna_absent=True,
  panels=['gds/regatta-activity/the-postcard-home-20261215',
          'gds/regatta-activity/the-compass-on-the-rock-20261106',
          'gds/regatta-activity/plan-an-island-meal-20261022',
          'gds/regatta-activity/regatta-bookmarks-20261125'],
  alts=["A blank cream postcard lying on a weathered blue-painted wooden table outdoors, seen from above, with nothing printed or written on it. A sharpened yellow pencil lies beside it, a large pink-mouthed queen conch shell and two small shells to one side, a sprig of sea grape leaves and an enamel mug with a blue rim. Beyond the table, pale sand, a low green shore and clear turquoise water where a low swell moves over the shallows.", "An old brass pocket compass lying open on warm pale limestone at the edge of a Long Island shore, its plain dial carrying a red-and-white needle and a simple star, with a knotted cord, two small shells and a sprig of sea grape leaves beside it. Beyond the rock, clear turquoise shallows where a low swell rolls in and ripple lines travel across the sand.", "A Bahamian family meal laid out on a wooden table outdoors, seen from above: a whole fried fish, peas and rice, baked chicken, fried plantains, potato salad, a halved coconut and a jug of juice with cut limes, with enamel plates, forks and hibiscus flowers between the dishes under dappled afternoon light.", "Four hand-decorated paper bookmarks laid in a row on a scrubbed wooden table, each with a twine tassel at the top. One is painted with a Bahamian sloop under a single tall triangular sail on blue water, one with a pink-mouthed conch shell among green leaves, one with a row of small coloured pennants, and one with a pattern of blue and turquoise waves. A ball of twine, a jar of coloured pencils and a pair of scissors lie beside them in warm afternoon light."],
  collage='gds/regatta-activity/collage-four-of-its-activities-20261215',
  alt="Four pictures from an activity book: a blank cream postcard and a pencil on a weathered table above turquoise water; an open brass compass lying on pale limestone at the shore; a Bahamian family meal on a wooden table with fried fish, peas and rice, chicken, plantains and an opened coconut; and four hand-decorated paper bookmarks with twine tassels, one of them painted with a sloop under a single sail.",
  fb=tail("A colouring book that only asked a child to colour would be finished in an "
    "afternoon.\n\nThe Going To The Regatta activity book names a long list of things to "
    "do. Four of them are above.\n\nTHE POSTCARD. A blank one, waiting.\n\nISLAND COMPASS "
    "CHALLENGE.\n\nPLAN AN ISLAND MEAL.\n\nBOOKMARKS.\n\nAlongside those the book names "
    "Parts of a C1 Racing Sloop, Decorate the C1 Mainsail, a Long Island Word Search, Crack "
    "the Regatta Code, Nicholas's Long Island Route, My Family Connections, Family Roots "
    "and Roles, Regatta I-Spy, Design a Regatta Flag, Nature Pool Observer, Island Food "
    "Scramble, A Future Dean's Blue Hole Adventure, an acrostic and a certificate.\n\nThat "
    "is one book, 40 pages, ages 6 to 12, grades 1 to 6. Its four colouring pages are "
    "Nicholas Sees the Sloops, The C1 Sloop Race, Family at the Regatta and The Nature "
    "Bath — everything else on that list is something other than colouring in.\n\nThese "
    "are our illustrations of four of its activities; in the book the pages are line "
    "drawings waiting for pencils.\n\nSwipe for four.\n\nActivity book: " + REGA +
    "\nReader: " + REG),
  ig=tail("A colouring book that only asked a child to colour would be finished in an "
    "afternoon. ✏️\n\nThe Going To The Regatta activity book names a long list of things "
    "to do. Four of them here: THE POSTCARD, blank and waiting · ISLAND COMPASS CHALLENGE · "
    "PLAN AN ISLAND MEAL · BOOKMARKS.\n\nAlongside them the book names Parts of a C1 Racing "
    "Sloop, Decorate the C1 Mainsail, a Long Island Word Search, Crack the Regatta Code, "
    "Nicholas's Long Island Route, My Family Connections, Family Roots and Roles, Regatta "
    "I-Spy, Design a Regatta Flag, Nature Pool Observer, Island Food Scramble, A Future "
    "Dean's Blue Hole Adventure, an acrostic and a certificate.\n\n40 pages, ages 6–12, "
    "grades 1–6. Its four colouring pages are Nicholas Sees the Sloops, The C1 Sloop Race, "
    "Family at the Regatta and The Nature Bath — everything else on that list is something "
    "other than colouring in.\n\nOur illustrations of four of its activities; in the book "
    "not pages from the book.\n\nSwipe for four.\n\nActivity book: "
    + REGA + "\nReader: " + REG,
    "#GoingToTheRegatta #ActivityBook #Bahamas #LongIsland #ColouringBook #KidsActivities "
    "#GDSPublications"),
  pin_t='Four of the things it asks you to do',
  pin=tail("The Going To The Regatta activity book names a long list of things to do. Four "
    "of them here: the postcard, the Island Compass Challenge, Plan an Island Meal and the "
    "bookmarks. 40 pages, ages 6 to 12. Only four of its pages are colouring pages; "
    "everything else is something other than colouring in. Our illustrations of four of its "
    "activities, not pages from the book.\n\n" + REGA),
  pin_url=REGA),

 # Wed 16 Dec — slot 152 — pillar 5 Bahamian Culture — ATB Upper — HERO
 dict(day='2026-12-16', base=14, pid='gds/atb-upper/the-lighthouse-on-the-point-20261216',
  pad=False, board=B_CULT, anna_absent=True,
  alt="A tall white Bahamian lighthouse with a red band near the top and a glazed lantern room inside a railed gallery, standing on a low limestone point. A small whitewashed keeper's cottage with a red roof sits beside it behind a dry stone wall, with sea grape and a leaning coconut palm. Below the point the sea runs from clear turquoise over sand to deep blue, with a low swell rolling in and small waves breaking white along the rock.",
  fb=tail("A lighthouse is on the cover of All Things Bahamian, Upper Elementary, among the "
    "turquoise water, "
    "the cays, the flamingo, the conch and the pineapple.\n\nIt earns its place. The "
    "Bahamas is an archipelago, and to our minds a light on a point is not scenery here. It "
    "is infrastructure.\n\nAbove is "
    "our illustration of one. It is not drawn from any one real Bahamian lighthouse and "
    "does not stand for one.\n\nAll Things Bahamian, Upper Elementary: 109 pages in seven "
    "sections — Bahamian National Symbols, Our Beautiful Islands, Historic Places and "
    "Landmarks, Life in Our Bahamian Seas, Junkanoo, Fruits of The Bahamas, My Bahamas. "
    "Ages 9 to 12, grades 4 to 6.\n\nThe Lower edition shares the same artwork — ages 5 to "
    "9, grades 1 to 3, 83 pages. Same pictures, different written work.\n\nUpper: " + ATBU +
    "\nLower: " + ATBL),
  ig=tail("A lighthouse is on the cover of All Things Bahamian, Upper Elementary, among the "
    "turquoise water, "
    "the cays, the flamingo, the conch and the pineapple. 🇧🇸\n\nIt earns its place. The "
    "Bahamas is an archipelago, and to our minds a light on a point isn't scenery here. It's "
    "infrastructure.\n\nAbove is "
    "our illustration of one. It isn't drawn from any one real Bahamian lighthouse and "
    "doesn't stand for one.\n\nUpper Elementary: 109 pages in seven sections — National "
    "Symbols, Our Beautiful Islands, Historic Places and Landmarks, Life in Our Bahamian "
    "Seas, Junkanoo, Fruits of The Bahamas, My Bahamas. Ages 9–12, grades 4–6.\n\nLower "
    "shares the artwork — ages 5–9, grades 1–3, 83 pages.\n\nUpper: " + ATBU + "\nLower: "
    + ATBL,
    "#AllThingsBahamian #Bahamas #Lighthouse #BahamianCulture #ColouringBook #OutIslands "
    "#GDSPublications"),
  pin_t='Why a lighthouse is on the cover',
  pin=tail("A lighthouse sits on the cover of All Things Bahamian, Upper Elementary, among the "
    "turquoise "
    "water, the cays, the flamingo, the conch and the pineapple. The Bahamas is an "
    "archipelago, and to our minds a light on a point is not scenery there but "
    "infrastructure. "
    "Our illustration of one; it is not drawn from any one real Bahamian lighthouse and "
    "does not stand for one. Ages 9 to 12, grades 4 to 6.\n\n" + ATBU),
  pin_url=ATBU),

 # Wed 16 Dec — slot 153 — pillar 6 Classroom & Library — Girl & Whale reader — HERO
 dict(day='2026-12-16', base=19, pid='gds/girl-whale/the-words-to-know-desk-20261216',
  pad=False, board=B_READ, anna_absent=True,
  alt="A school desk seen from above with an exercise book open on it, both pages blank and faintly ruled with nothing written on them. A sharpened pencil and a pink eraser lie to one side, two closed exercise books in blue and green and a glass of water to the other, and a leafy plant stands at the edge of the desk. A wooden chair with a blue back is drawn up to it on a woven mat. Warm, even daylight indoors.",
  fb=tail("Six words. That is what The Girl and The Whale puts on its Words to Know list:"
    "\n\nLEGEND · COSMIC · COMET · HALLUCINATING · MESMERISED · SACRIFICE\n\nLook at that "
    "list as a teacher for a second. Those are not words a Grade 3 reader runs into every "
    "day, and they are not there for decoration. Mr. Hooker tells Anna she is "
    "HALLUCINATING. The whale took a comet strike to save every sea creature. The LEGEND "
    "is the thing the whole book turns on.\n\nA reader that sends a child to the "
    "dictionary six times has, we think, done something a worksheet cannot.\n\nAbove is our illustration of a desk — not a page from the book.\n\nStory by "
    "Zhané Mackey. GDS Reading Series, Level 3, published from Nassau by GDS Publications. "
    "Ages 6 to 12, grades 1 to 6.\n\nReader: " + GW + "\nActivity book: " + GWA),
  ig=tail("Six words. That's the whole Words to Know list in The Girl and The Whale: 📖"
    "\n\nLEGEND · COSMIC · COMET · HALLUCINATING · MESMERISED · SACRIFICE\n\nLook at that "
    "as a teacher for a second. Those aren't words a Grade 3 reader runs into every day, and "
    "they're not there for decoration. Mr. Hooker tells Anna she is HALLUCINATING. The "
    "whale took a comet strike to save every sea creature. The LEGEND is the thing the "
    "whole book turns on.\n\nA reader that sends a child to the dictionary six times has, "
    "we think, done something a worksheet can't.\n\nAbove is "
    "our illustration of a desk — not a page from the book.\n\nStory by Zhané Mackey. GDS "
    "Reading Series, Level 3. Ages 6–12, grades 1–6.\n\nReader: " + GW + "\nActivity book: "
    + GWA,
    "#TheGirlAndTheWhale #ChildrensBooks #Vocabulary #ClassroomLibrary #ReadingLevel3 "
    "#GDSPublications"),
  pin_t='The six words this reader teaches',
  pin=tail("The Girl and The Whale puts six words on its Words to Know list: legend, "
    "cosmic, comet, hallucinating, mesmerised and sacrifice. Those are not words a Grade 3 "
    "reader runs into every day, and they are not there for decoration. Our "
    "illustration of a desk, not a page from the book. Story by Zhané Mackey, GDS Reading "
    "Series Level 3.\n\n" + GW),
  pin_url=GW),
]

if __name__ == '__main__':
    run(S)
