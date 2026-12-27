# -*- coding: utf-8 -*-
"""Week 69: Mon 28 Dec - Wed 30 Dec 2026. Four slots over three days.
TWO COLLAGE DAYS: Mon 28 (Reader Engagement) and Wed 30 (Activity Spotlight).

Going To The Regatta and its activity book had first claim - neither had been
used since 23 December - and both collages are SETS the library already holds,
so the new work went to the two hero slots instead.

NOTHING HERE TREATS THE YEAR AS OVER. New Year's Eve is the Thursday after this
span ends. No year in review, no resolutions, no countdown, and Wednesday the
30th is an ordinary Wednesday. Tuesday is a Promo/CTA and says what the book IS:
no price, no discount, no code, no deadline, no shipping claim.

JUNKANOO IS RESTING AGAIN after Boxing Day, so Wednesday's culture slot takes
the national flower instead - section one of All Things Bahamian is Bahamian
National Symbols, and of the six the book names we had drawn only the flag and
the bird.

MONDAY'S FOURTH PANEL WAS SWAPPED DURING THE RUN. The collage was first built
with vendor-buildings-salt-pond-20261013c, and zooming it showed the sloops on
its horizon carry TWO sails each - a coloured mainsail and a white jib - over
mirror-flat water. That breaks the one-sail rule and the movement rule both. It
is a 13 October asset, live and catalogued, and is NOT on the four known open
jibs; it is a new find and is reported, not quietly fixed. Friday soup at Green
Leaf took its place, and the three remaining sloop pictures were each zoomed to
full size and carry exactly one sail per boat.

Every catalogued alt below was substituted from images.json by patch69.py.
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
 # Mon 28 Dec — slot 170 — pillar 2 Reader Engagement — Regatta reader — COLLAGE
 dict(day='2026-12-28', base=14, board=B_READ, pad=False, anna_absent=True,
  panels=['gds/regatta/sunrise-over-the-atlantic-20261016',
          'gds/regatta/friday-soup-at-green-leaf-20261005b',
          'gds/regatta/the-start-of-the-race-20261126',
          'gds/regatta/sloops-at-salt-pond-20260830'],
  alts=["Sunrise over the Atlantic from the rocky Long Island shore: the sun just clear of the horizon, the sky banded apricot and gold, a low swell rolling in and small waves running up the pale sand in a thin lace of foam. Dark ironshore rock in front, casuarinas leaning, two seabirds on the wing.", "A deep white enamel bowl of thick Bahamian soup with chunks of root vegetable, a wedge of lime on the rim, beside a fresh green coconut cut open with a straw in it, a folded paper napkin with a spoon resting on it, and a scattering of pigeon peas on a worn wooden table. Behind, the open serving window of a mint green and coral building with bougainvillea against the wall.", "Three wooden Bahamian racing sloops just after the start of a race off Long Island, seen from the shore. Each carries one tall triangular mainsail on a single mast set well forward, with no second sail, and each is heeled over with its crew of grown men sitting right out on the long pry board over the windward side. Bright turquoise water with a short chop, spray off the bows and white wake behind. Rocks, a pale beach and casuarinas in the foreground.", "Three Bahamian sloops under full sail racing past a line of festival tents."],
  collage='gds/regatta/collage-four-from-the-trip-20261228',
  alt="Four pictures from a Long Island regatta trip: an empty beach at sunrise with the sun low over the Atlantic and small waves running up the sand; a bowl of Friday soup with a lime and an opened green coconut on a weathered table outside a pink and green roadside kitchen; three C1 racing sloops at the start, each with one mast and one sail, crews out on the pry boards; and three sloops under full sail off Salt Pond.",
  fb=tail("Four pictures from the world of Going To The Regatta. Above, in order:\n\n"
    "SUNRISE OVER THE ATLANTIC. One of the places the book’s photo gallery names.\n\n"
    "FRIDAY SOUP AT GREEN LEAF. On the Friday, the family stops for soup at Green Leaf "
    "and a freshly opened coconut.\n\nTHE START OF THE RACE.\n\nTHE SLOOPS AT SALT POND. "
    "Racing near Salt Pond goes back to 1967, when the schools inspector and others began "
    "racing there. An American businessman watching offered a trophy, and a three-day "
    "event followed.\n\nSo here is the question. If you were going down to Long Island "
    "for the regatta, which of those four would you not want to miss — the quiet morning, "
    "the soup, the start, or the racing itself?\n\nTell us below.\n\nThese are our "
    "illustrations. The book itself carries the family’s own photographs.\n\nGoing To The "
    "Regatta is a TRUE account of a Long Island regatta trip. GDS Reading Series, a family "
    "reader, ages 5 to 15.\n\nSwipe for four.\n\nReader: " + REG + "\nActivity book: "
    + REGA),
  ig=tail("Four pictures from the world of Going To The Regatta. ⛵️🇧🇸\n\nSUNRISE OVER THE "
    "ATLANTIC — one of the places the book’s photo gallery names.\n\nFRIDAY SOUP AT GREEN "
    "LEAF — on the Friday the family stops for soup and a freshly opened coconut.\n\nTHE "
    "START OF THE RACE.\n\nTHE SLOOPS AT SALT POND — racing there goes back to 1967, when "
    "the schools inspector and others began racing. Someone watching offered a trophy, and "
    "a three-day event followed.\n\nSo: if you were going down to Long Island for the "
    "regatta, which would you not want to miss — the quiet morning, the soup, the start, "
    "or the racing?\n\nTell us below. 👇🏾\n\nOur illustrations; the book carries the "
    "family’s own photographs.\n\nA TRUE family account. Ages 5–15.\n\nSwipe for four.\n\n"
    "Reader: " + REG,
    "#GoingToTheRegatta #LongIsland #Bahamas #Regatta #BahamianSloop #FamilyStories "
    "#GDSPublications"),
  pin_t='Four from Going To The Regatta',
  pin=tail("Four pictures from the world of Going To The Regatta: sunrise over the "
    "Atlantic, Friday soup at Green Leaf with a fresh coconut, the start of the race, and "
    "the sloops at Salt Pond. Racing near Salt Pond goes back to 1967. Our illustrations; "
    "the book carries the family’s own photographs.\n\n" + REG),
  pin_url=REG),

 # Tue 29 Dec — slot 171 — pillar 3 Promo/CTA — Regatta reader — HERO
 dict(day='2026-12-29', base=14, pid='gds/regatta/watching-from-the-shore-20261229',
  pad=False, board=B_READ, anna_absent=True,
  alt="A crowd of Bahamian adults watching a sloop race from the low limestone shore on a breezy afternoon, seen from behind. Fifteen or so people of a range of ages, several elderly, stand and sit in bright summer clothes and straw hats — one pointing out to the water, two leaning together talking, one on a folding chair. Three C1 racing sloops run before the wind beyond them, each with one mast and one sail, over turquoise shallows that deepen to blue. Bunting lifts overhead.",
  fb=tail("“A regatta is more than a race. It is a homecoming where history, family, and "
    "island life meet.”\n\nThat is the lesson Going To The Regatta ends on, in the book’s "
    "own words.\n\nAbove is our illustration of what a homecoming looks like from the "
    "shore — people who came back for it, watching the sloops go by. It is not a page from "
    "the book, and it is not anybody’s photograph.\n\nThe book is a TRUE account of a Long "
    "Island regatta trip, written by Bridgette Skeete-Mackey and published from Nassau by "
    "GDS Publications. The journey in it happened, and the people in it are a "
    "family.\n\nThe regatta has its own history, and the book tells it. The first recorded "
    "organised race was at Deadman’s Cay in 1868. Racing near Salt Pond began in 1967. "
    "From 1969, Long Island descendants living in New Providence raised money for prizes. "
    "In August 1973 the Long Islanders Association was formed, working on education, "
    "recreation, medical assistance and support for Long Island families.\n\nGDS Reading "
    "Series, a family reader, ages 5 to 15.\n\nReader: " + REG + "\nActivity book: "
    + REGA),
  ig=tail("“A regatta is more than a race. It is a homecoming where history, family, and "
    "island life meet.” 🇧🇸\n\nThat’s the lesson Going To The Regatta ends on, in the "
    "book’s own words.\n\nAbove is our illustration of what a homecoming looks like from "
    "the shore — people who came back for it, watching the sloops go by. Not a page from "
    "the book, and not anybody’s photograph.\n\nThe book is a TRUE account of a Long "
    "Island regatta trip, written by Bridgette Skeete-Mackey and published from "
    "Nassau.\n\nThe regatta has its own history: first recorded organised race at "
    "Deadman’s Cay in 1868, racing near Salt Pond from 1967, and in August 1973 the Long "
    "Islanders Association formed to support Long Island families.\n\nA family reader, "
    "ages 5–15.\n\nReader: " + REG,
    "#GoingToTheRegatta #LongIsland #Bahamas #Regatta #Homecoming #BahamianAuthor "
    "#GDSPublications"),
  pin_t='More than a race',
  pin=tail("“A regatta is more than a race. It is a homecoming where history, family, and "
    "island life meet.” The lesson Going To The Regatta ends on. Our illustration of a "
    "homecoming seen from the shore — not a page from the book. A TRUE Long Island family "
    "account, ages 5 to 15.\n\n" + REG),
  pin_url=REG),

 # Wed 30 Dec — slot 172 — pillar 4 Activity Spotlight — Regatta activity — COLLAGE
 dict(day='2026-12-30', base=14, board=B_COLOR, pad=False, anna_absent=True,
  panels=['gds/regatta-activity/parts-of-a-c1-sloop-20261115',
          'gds/regatta-activity/regatta-i-spy-20261014-v2',
          'gds/regatta-activity/nature-pool-observer-20261018',
          'gds/regatta-activity/the-finished-flags-flying-20261125'],
  alts=["A single Bahamian C1 racing sloop at rest in clear shallow turquoise water, side on and close so the whole boat shows from bow to the end of the boom: one mast set well forward, one large triangular mainsail and no jib, a long boom running past the stern, a shallow open wooden hull and a pry board out over the side. The water is calm but moving, with ripple lines and light shifting over the sand.", "Looking down into clear shallow turquoise water over rippled sand: six shells, three fluted scallops and three pink-mouthed conch, five orange starfish and four small striped fish mid-dart, with three Bahamian C1 racing sloops on the calm surface beyond — each with one mast, one large triangular mainsail and no jib. A low swell rolls in and light flickers in bands across the sand.", "A clear natural rock pool on the Long Island shore, with pale sand and stones on the bottom, a few tiny fish, a small crab and green weed moving slowly. Fine ripple rings spread across the surface. An open blank notebook with a pencil and a magnifying glass rest on the rock at the near edge.", "Seven hand-painted triangular pennants strung on a rope between two wooden poles above a regatta ground, seen from below against a bright blue sky. Each carries a different design — turquoise stripes, a gold scallop shell, coral zigzags, a yellow sun, a coral hibiscus, white starfish on gold, and turquoise waves — and they lift in the breeze. Casuarina pines lean in behind them, and below the line the clear turquoise sea runs in to a pale beach with low surf breaking."],
  collage='gds/regatta-activity/collage-four-more-activities-20261230',
  alt="Four pictures from an activity book: a C1 racing sloop at anchor in clear shallow water, one mast, one mainsail and a long pry board; a shallow sandy seabed scattered with conch shells, scallop shells and starfish with small striped fish above it and three sloops on the horizon; a rock pool with a crab and small fish beside an open blank notebook and a magnifying glass; and a line of handmade bunting flags above a beach.",
  fb=tail("Four more things to do in the Going To The Regatta Coloring and Activity Book. "
    "Above, in order:\n\nPARTS OF A C1 RACING SLOOP. The class the regatta races, and the "
    "book is strict about it: one mast set well forward, one enormous mainsail and NO jib, "
    "a boom running well past the stern, a shallow open wooden hull, and a long pry board "
    "out over the windward side for the crew to sit on.\n\nREGATTA I-SPY. Six shells, five "
    "stars, four fish and three small sloops — that is what the book asks a child to find."
    "\n\nNATURE POOL OBSERVER. Find a rock pool, sit still, and write down what "
    "moves.\n\nDESIGN A REGATTA FLAG. Above, the finished flags flying.\n\nThere is also a "
    "Long Island word search, a code to crack, an acrostic, bookmarks and a certificate at "
    "the end.\n\nOur illustrations of the activities, not pages from the book.\n\n40 "
    "pages, ages 6 to 12, grades 1 to 6.\n\nSwipe for four.\n\nActivity book: " + REGA
    + "\nReader: " + REG),
  ig=tail("Four more things to do in the Going To The Regatta activity book. ⛵️✏️\n\nPARTS "
    "OF A C1 RACING SLOOP — the class the regatta races, and the book is strict: one mast "
    "set well forward, one enormous mainsail and NO jib, a boom running past the stern, a "
    "shallow wooden hull, and a long pry board for the crew to sit out on.\n\nREGATTA "
    "I-SPY — six shells, five stars, four fish and three small sloops to find.\n\nNATURE "
    "POOL OBSERVER — find a rock pool, sit still, write down what moves.\n\nDESIGN A "
    "REGATTA FLAG — above, the finished flags flying.\n\nThere’s also a word search, a code "
    "to crack, an acrostic, bookmarks and a certificate at the end.\n\nOur illustrations of "
    "the activities, not pages from the book.\n\n40 pages, ages 6–12.\n\nSwipe for four."
    "\n\nActivity book: " + REGA,
    "#GoingToTheRegatta #ActivityBook #BahamianSloop #KidsActivities #ColouringBook "
    "#LongIsland #GDSPublications"),
  pin_t='Four more things to do',
  pin=tail("Four activities from the Going To The Regatta Coloring and Activity Book: "
    "Parts of a C1 Racing Sloop, Regatta I-Spy, Nature Pool Observer, and Design a Regatta "
    "Flag. The C1 carries one mast and one mainsail with no jib. Our illustrations of the "
    "activities, not pages from the book. 40 pages, ages 6 to 12.\n\n" + REGA),
  pin_url=REGA),

 # Wed 30 Dec — slot 173 — pillar 5 Bahamian Culture — ATB Lower — HERO
 dict(day='2026-12-30', base=19, pid='gds/atb-lower/the-yellow-elder-20261230',
  pad=False, board=B_CULT, anna_absent=True,
  alt="A yellow elder shrub in full bloom, filling the picture. Clusters of bright butter-yellow trumpet-shaped flowers hang among the leaves, each flaring to five rounded lobes with faint orange lines in the throat. The leaves are long and compound, many small pointed green leaflets in pairs along a central stem, and a few slim green seed pods hang among the flowers. Behind it a plain pale limestone wall in soft sunlight.",
  fb=tail("All Things Bahamian opens with Bahamian National Symbols — the flag, the coat "
    "of arms, the national tree, the national flower, the national bird and the national "
    "fish. It is pages 1 to 7 in the Lower Elementary edition and pages 1 to 8 in the "
    "Upper.\n\nAbove is our illustration of the yellow elder, the national flower of The "
    "Bahamas.\n\nIt is a shrub rather than a tree. It flowers in bright yellow trumpets "
    "that flare out into five rounded lobes, with faint orange lines running down inside "
    "the throat. The leaves are compound — many small pointed leaflets set in pairs along "
    "a central stem — and once it has bloomed, slim green seed pods hang among the "
    "flowers.\n\nIn the book the national symbols are line drawings waiting for pencils, "
    "which means the yellow in them is whatever yellow a child decides on.\n\nLower "
    "Elementary: 83 pages, ages 5 to 9, grades 1 to 3.\nUpper Elementary: 109 pages, ages "
    "9 to 12, grades 4 to 6.\nSame artwork, different written work.\n\nLower: " + ATBL
    + "\nUpper: " + ATBU),
  ig=tail("All Things Bahamian opens with Bahamian National Symbols — the flag, the coat "
    "of arms, the national tree, the national flower, the national bird and the national "
    "fish. 🌼🇧🇸\n\nAbove is our illustration of the yellow elder, the national flower of "
    "The Bahamas.\n\nIt’s a shrub rather than a tree. It flowers in bright yellow trumpets "
    "that flare into five rounded lobes, with faint orange lines inside the throat. The "
    "leaves are compound — small pointed leaflets in pairs along a central stem — and slim "
    "green seed pods hang among the flowers once it has bloomed.\n\nIn the book the "
    "national symbols are line drawings waiting for pencils, so the yellow in them is "
    "whatever yellow a child decides on.\n\nLower: 83 pages, ages 5–9. Upper: 109 pages, "
    "ages 9–12. Same artwork, different written work.\n\nLower: " + ATBL + "\nUpper: "
    + ATBU,
    "#AllThingsBahamian #YellowElder #Bahamas #NationalSymbols #ColouringBook "
    "#BahamianCulture #GDSPublications"),
  pin_t='The yellow elder',
  pin=tail("All Things Bahamian opens with Bahamian National Symbols — the flag, the coat "
    "of arms, the national tree, flower, bird and fish. Our illustration of the yellow "
    "elder, the national flower of The Bahamas: a shrub whose bright yellow trumpets flare "
    "into five rounded lobes. In the book it is a line drawing waiting for pencils.\n\n"
    + ATBL),
  pin_url=ATBL),
]

if __name__ == '__main__':
    run(S)
