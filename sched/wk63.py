# -*- coding: utf-8 -*-
"""Week 63: Mon 7 Dec - Wed 9 Dec 2026. Four slots over three days.
TWO COLLAGE DAYS: Mon 7 (Book World) and Wed 9 (Promo/CTA).

Monday takes one because the world of Going To The Regatta is the ISLAND, not
the race, and the book's own photo gallery names eight Long Island places —
four of them here, in the gallery's order. Wednesday takes the other because a
gift post should show what is inside the book, and four of All Things
Bahamian's seven sections in the book's own order does that better than one
picture can.

NO NEW ARTWORK THIS WEEK, AND THAT IS NOT A CHOICE. The image API account ran
out of credit on 6 December (`credit_balance_exhausted`), so all four slots and
both collages are catalogued pictures. The runbook's "at least half the slots
on new work" and "two new, two catalogued" per collage could not be met. The
library is at 134, so this reads fine, but it cannot go on for long: imagegen
now stops the batch at once instead of burning backoff on an empty account.

Four slots cannot cover six books. The Girl and The Whale reader and the
Regatta activity book sit out; both ran on 4 and 5 December.

December: Promo/CTA on Wednesday is the gift slot. No price, no discount, no
code and no deadline anywhere in this file.

Every catalogued alt below was substituted from images.json, not retyped.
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
 # Mon 7 Dec — slot 140 — pillar 0 Book World — Going To The Regatta — COLLAGE
 dict(day='2026-12-07', base=14, board=B_LI, pad=False, anna_absent=True,
  panels=['gds/regatta/rainbow-over-the-atlantic-20261020',
          'gds/regatta/flags-over-the-regatta-20260927',
          'gds/regatta/cape-santa-maria-20260930',
          'gds/regatta/long-island-church-20261103'],
  alts=['A full bright rainbow arching over the Atlantic from the Long Island shore as a shower clears, half the sky still soft grey and half opening to blue, with a low swell rolling in and small waves running up pale sand in a thin lace of foam.', 'Rows of plain coloured bunting strung above a grassy waterfront at a Bahamian regatta. Three wooden sloops with tall masts and white sails race on turquoise water beyond. Coral-pink and yellow vendor stalls stacked with pineapples, coconuts and papaya, a crowd in straw hats watching from the grass.', 'A long curve of pale sand at Cape Santa Maria, Long Island, with water grading from clear turquoise shallows to deep blue. Sea grape bushes along the dune, three coconut palms leaning in the wind, a weathered wooden dinghy pulled up on the sand and conch shells at the tideline in late afternoon light.', 'A small white clapboard island church with a steep red roof, a short square bell tower and arched windows with pale blue shutters, three worn steps up to an open door. A low stone wall runs around a swept sandy yard, with a flowering poinciana and casuarinas beside it and two bicycles leaned against the wall in bright early light.'],
  collage='gds/regatta/collage-four-places-the-gallery-names-20261207',
  alt='Four pictures of Long Island: a full rainbow arching over the Atlantic as a shower clears; rows of bunting over the regatta grounds with three single-sailed sloops racing beyond; the long curve of pale sand at Cape Santa Maria with a dinghy pulled up on it; and a small white clapboard church with a red roof and a swept sandy yard.',
  fb=tail("The book has a photo gallery, and it names eight places on Long Island. Four of "
    "them are above, in the order the gallery puts them in.\n\nA rainbow over the Atlantic. "
    "Flags over the regatta grounds. Cape Santa Maria. A Long Island church.\n\nThat is what "
    "Going To The Regatta is actually about, and it is why we keep calling it a travel book "
    "with a race in it rather than a book about sailing. The racing is part of it. The "
    "island is all of it.\n\nIn the book those four are PHOTOGRAPHS. Ours "
    "are drawings — we do not post the book\'s photographs, so everything of this one you see "
    "from us is an illustration of a place the book names.\n\nA true family account of a "
    "Long Island regatta trip by Bridgette Skeete-Mackey, published from Nassau by GDS "
    "Publications.\n\nSwipe for four.\n\nReader: " + REG + "\nActivity book: " + REGA),
  ig=tail("The book has a photo gallery, and it names eight places on Long Island. Four of "
    "them are here, in the order the gallery puts them in. 🌈\n\nA rainbow over the Atlantic. "
    "Flags over the regatta grounds. Cape Santa Maria. A Long Island church.\n\nThat\'s what "
    "Going To The Regatta is actually about, and why we keep calling it a travel book with a "
    "race in it rather than a book about sailing. The racing is part of it. The island is "
    "all of it.\n\nIn the book those four are PHOTOGRAPHS. Ours are "
    "drawings — we don\'t post the book\'s photographs, so everything of this one you see "
    "from us is an illustration of a place the book names.\n\nA true family account by "
    "Bridgette Skeete-Mackey, published from Nassau by GDS Publications.\n\nSwipe for four."
    "\n\nReader: " + REG + "\nActivity book: " + REGA,
    "#GoingToTheRegatta #LongIsland #Bahamas #CapeSantaMaria #IslandLife #FamilyTravel "
    "#GDSPublications"),
  pin_t='Four of the eight places its gallery names',
  pin=tail("Going To The Regatta has a photo gallery naming eight places on Long Island. Four "
    "of them here, in the gallery\'s own order: a rainbow over the Atlantic, flags over the "
    "regatta grounds, Cape Santa Maria, a Long Island church. In the book they are "
    "photographs; "
    "ours are illustrations of the places the book names.\n\n" + REG),
  pin_url=REG),

 # Mon 7 Dec — slot 141 — pillar 1 Behind the Scenes — ATB Lower — HERO (catalogued)
 dict(day='2026-12-07', base=19, pid='gds/atb-lower/colouring-tips-desk-20261015',
  pad=False, board=B_COLOR, anna_absent=True,
  alt='A worktable seen from above with practice patches of pencil shading — light, medium, pressed dark and a blend — beside a line drawing of a flamingo half coloured in. A jar of coloured pencils, loose pencils, a sharpener with shavings and an eraser around them, and a leafy plant stirring by the window.',
  fb=tail("Not every page in a colouring book is a thing to colour.\n\nAll Things Bahamian, "
    "Lower Elementary carries a Colouring Tips page, and design activities that are simpler "
    "than the ones in the Upper edition. That page is the one we would open first with a "
    "five-year-old, before any of the pictures.\n\nAbove is our illustration of what "
    "practising looks "
    "like — light, medium, pressed dark, and a blend — not a page from the book.\n\nThe two "
    "editions share their artwork. Same pictures, different written work. Lower is ages 5 to "
    "9, grades 1 to 3, 83 pages. Upper is ages 9 to 12, grades 4 to 6, 109 pages, and adds "
    "written-response pages and settlement pages.\n\nLower: " + ATBL + "\nUpper: " + ATBU),
  ig=tail("Not every page in a colouring book is a thing to colour. ✏️\n\nAll Things Bahamian, "
    "Lower Elementary carries a Colouring Tips page, and design activities simpler than the "
    "Upper edition's. It's the page we'd open first with a five-year-old, before any of "
    "the pictures.\n\nOur "
    "illustration of what practising looks like: light, medium, pressed dark, a blend. Not a "
    "page from the book.\n\nThe two editions share their artwork — same pictures, different "
    "written work. Lower: ages 5–9, grades 1–3, 83 pages. Upper: ages 9–12, grades 4–6, 109 "
    "pages.\n\nLower: " + ATBL + "\nUpper: " + ATBU,
    "#AllThingsBahamian #ColouringBook #Bahamas #EarlyYears #ColouringTips #BahamianKids "
    "#GDSPublications"),
  pin_t='The page that is not a thing to colour',
  pin=tail("All Things Bahamian, Lower Elementary carries a Colouring Tips page and design "
    "activities simpler than the Upper edition's. It is the page we would open first with "
    "a five-year-old. Our illustration of what practising looks like, not a page from "
    "the book. "
    "Ages 5 to 9, grades 1 to 3, 83 pages.\n\n" + ATBL),
  pin_url=ATBL),

 # Tue 8 Dec — slot 142 — pillar 2 Reader Engagement — Girl & Whale activity — HERO
 dict(day='2026-12-08', base=14, pid='gds/girl-whale-activity/label-the-humpback-whale-20261120',
  pad=False, board=B_COLOR, anna_absent=True,
  alt='A single humpback whale swimming slowly through clear open blue water, seen from the side and slightly below so the whole animal shows from snout to fluke: two very long pectoral fins, white underneath and knobbly along the front edge, a small stubby dorsal fin set well back on a low hump, a broad notched tail fluke, rounded knobs across the head and jaw and long pleated grooves along the throat. Sunlight comes down in shifting bands.',
  fb=tail("Five things this book teaches about humpbacks. Which one did your child not "
    "know?\n\nHumpbacks are mammals, not fish. They breathe air through a blowhole, not gills. "
    "The tail is called a fluke. Whale song travels through water. And a humpback is much "
    "larger than a dolphin.\n\nAll five are in The Girl and The Whale Coloring & Activity "
    "Book, which has a Label the Humpback Whale page.\n\nTell us below which one got the "
    "biggest reaction in your house. Our guess is the blowhole.\n\nAbove is our "
    "illustration of a humpback "
    "from snout to fluke, not a page from the book.\n\n40 pages, ages 6 to 12, grades 1 to 6. "
    "The story it goes with is The Girl and The Whale, written by Zhané Mackey.\n\nActivity "
    "book: " + GWA + "\nReader: " + GW),
  ig=tail("Five things this book teaches about humpbacks. Which one did your child not know? "
    "🐋\n\nThey're mammals, not fish. They breathe air through a blowhole, not gills. The tail "
    "is called a fluke. Whale song travels through water. And a humpback is much larger than a "
    "dolphin.\n\nAll five are in The Girl and The Whale Coloring & Activity Book, which has a "
    "Label the Humpback Whale page.\n\nTell us below which one got the biggest reaction. Our "
    "guess is the blowhole.\n\nOur illustration of a humpback from snout to fluke, not a "
    "page from the "
    "book.\n\n40 pages, ages 6–12. The story it goes with is written by Zhané Mackey.\n\n"
    "Activity book: " + GWA + "\nReader: " + GW,
    "#TheGirlAndTheWhale #Humpback #ActivityBook #OceanLearning #BahamianAuthors "
    "#ChildrensBooks #GDSPublications"),
  pin_t='Five things about humpbacks, one page',
  pin=tail("Humpbacks are mammals, not fish. They breathe through a blowhole, not gills. The "
    "tail is a fluke. Whale song travels through water. A humpback is much larger than a "
    "dolphin. All five are in The Girl and The Whale Coloring & Activity Book, which has a "
    "Label the Humpback Whale page. Our illustration, not a page from the book.\n\n" + GWA),
  pin_url=GWA),

 # Wed 9 Dec — slot 143 — pillar 3 Promo/CTA — ATB Upper — COLLAGE
 dict(day='2026-12-09', base=14, board=B_CULT, pad=False, anna_absent=True,
  panels=['gds/atb-upper/bahamian-flag-20261012c',
          'gds/atb-upper/sandbar-at-low-tide-20261122',
          'gds/atb-upper/queen-conch-20261018-v5',
          'gds/atb-upper/sugar-loaf-pineapple-20261012c'],
  alts=['The flag of The Bahamas lifting in a light breeze from a white pole — three bands of aquamarine, gold and aquamarine with a black triangle at the hoist — above a calm clear turquoise sea and a pale sand beach, with palm fronds swaying.', 'A wide Bahamian sandbar at low tide seen from low down: a long pale bar curving out into shallow water, ribbed all over with ripple marks left by the tide, with scattered shells and an orange starfish on it and warm shallow pools lying in the dips. The water runs out in bands of near-white, jade, turquoise and deeper blue, with a low swell rolling in and thin lines of foam sliding across the flats. A low green cay on the horizon.', "A live queen conch resting on pale rippled sand in clear shallow turquoise water, seen looking down into the shell's opening. The broad flared lip is spread wide and glossy deep pink, and the animal is nestled inside it: a dark claw-shaped operculum, a mottled olive-brown speckled foot, and at the front a short blunt snout with two golden eyes on short stalks looking out. Sea grass sways and sunlight flickers in slow bands across the sand.", 'Sugar Loaf pineapples growing in red-brown earth in Eleuthera, one whole and one cut in half, their leaves swaying gently with a leaf or two drifting down, and a calm flat band of turquoise sea on the horizon.'],
  collage='gds/atb-upper/collage-four-of-seven-sections-20261209',
  alt='Four pictures from All Things Bahamian: the flag of The Bahamas lifting on a white pole above a turquoise sea; a wide rippled sandbar at low tide with shells and a starfish on it; a live queen conch on pale sand with its broad flared pink lip spread wide; and Sugar Loaf pineapples growing in red-brown Eleuthera earth.',
  fb=tail("If you are buying one book for a Bahamian child this month, this is what is "
    "inside it.\n\nAll Things Bahamian, Upper Elementary runs to 109 pages in seven sections: "
    "Bahamian National Symbols, Our Beautiful Islands, Historic Places and Landmarks, Life in "
    "Our Bahamian Seas, Junkanoo, Fruits of The Bahamas, and My Bahamas.\n\nSwipe for four of "
    "those seven, in the book's own order: the flag, a sandbar, a queen conch and a Sugar Loaf pineapple. "
    "These are our illustrations of four of its subjects; in those sections of the book the "
    "pages are line drawings waiting for pencils.\n\nAges 9 to 12, grades 4 to 6. The Upper "
    "edition adds the written work: EXPLORE MORE pages of written-response questions, and "
    "settlement pages naming five communities on each island with a line about each.\n\n"
    "The Lower edition shares the same "
    "artwork — ages 5 to 9, grades 1 to 3, 83 pages, with a Colouring Tips page and simpler "
    "design activities. Same pictures, different written work, so a household with two "
    "different ages can run both.\n\nUpper: " + ATBU + "\nLower: " + ATBL),
  ig=tail("Buying one book for a Bahamian child this month? Here's what's inside this one. "
    "🇧🇸\n\nAll Things Bahamian, Upper Elementary: 109 pages in seven sections — National "
    "Symbols, Our Beautiful Islands, Historic Places and Landmarks, Life in Our Bahamian Seas, "
    "Junkanoo, Fruits of The Bahamas, My Bahamas.\n\nSwipe for four of those seven in the "
    "book's own order: the flag, a sandbar, a queen conch and a Sugar Loaf pineapple. Our illustrations of "
    "illustrations of four of its subjects; in those sections of the book the pages are line "
    "drawings waiting for pencils.\n\nAges 9–12, grades 4–6. Upper adds the written work: "
    "EXPLORE MORE questions and settlement "
    "pages naming five communities per island.\n\nLower shares the artwork — ages 5–9, 83 "
    "pages, with a Colouring Tips page. Same pictures, different written work, so two "
    "different ages can run both.\n\nUpper: " + ATBU + "\nLower: " + ATBL,
    "#AllThingsBahamian #Bahamas #GiftIdeas #ColouringBook #BahamianCulture #Christmas "
    "#GDSPublications"),
  pin_t='Four of its seven sections, in order',
  pin=tail("All Things Bahamian, Upper Elementary is 109 pages in seven sections. Four of them "
    "here in the book's own order: the flag, a sandbar, a queen conch and a Sugar Loaf pineapple. Our "
    "illustrations of four of its subjects; in those sections of the book the pages are "
    "line drawings waiting for pencils. Ages 9 to 12, grades 4 to 6.\n\n" + ATBU),
  pin_url=ATBU),
]

if __name__ == '__main__':
    run(S)
