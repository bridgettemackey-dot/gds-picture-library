# -*- coding: utf-8 -*-
"""Week 67: Mon 21 Dec - Wed 23 Dec 2026. Four slots over three days.
TWO COLLAGE DAYS: Tue 22 (Book World) and Wed 23 (Behind the Scenes).

Tuesday takes one because Nicholas's Long Island Route is a LIST OF STOPS and
10 December only got through four of its seven; this finishes the set, and a
route wants panels. Wednesday takes the other because the span from a sketch
to a finished bookmark is four separate things and no single picture holds it.

Monday is a single hero: one point, which edition belongs in which classroom.
Wednesday's second slot is a single hero too.

Tuesday runs THREE new and one catalogued - Cape Santa Maria, Simms and South
End had never been drawn under the regatta-activity slug, and Dean's Blue Hole
had. Wednesday runs FOUR catalogued on purpose: the work-behind-the-work is
already illustrated and the post is about the span, not about a 22nd picture.

Two of the four slots carry new work.

IT IS THE WEEK OF CHRISTMAS and pillar 3 does not come round, so there is NO
Promo/CTA slot and NOTHING here mentions gifting. No price, no discount, no
code, no deadline, nothing about shipping in time.

Every catalogued alt below was substituted from images.json by patch67.py.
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
 # Mon 21 Dec — slot 160 — pillar 6 Classroom & Library — ATB Lower — COLLAGE
 dict(day='2026-12-21', base=14, board=B_COLOR, pad=False, anna_absent=True,
  panels=['gds/atb-lower/the-reading-shelf-20261221',
          'gds/atb-lower/the-table-set-out-20261203-v3',
          'gds/atb-lower/the-same-page-in-both-books-20261128',
          'gds/atb-lower/the-finished-work-on-the-wall-20261203-v2'],
  alts=["A low wooden classroom bookshelf with nobody there, its two shelves filled with upright books in plain solid colours with blank spines. A woven basket of coloured pencils and crayons stands on top beside a potted plant, a rolled woven mat leans at one end, and a woven rug lies on the tiled floor. On the pale wall above hang a woven straw star and a framed print of a turquoise cottage with bougainvillea, a palm and the sea behind it.", "A low round classroom table seen from above, set out before a lesson with nobody there. Six cream sheets are laid around it, each printed with a plain black line drawing waiting to be coloured — a queen conch shell with a knobbed spire and broad flared lip, a flamingo, a pineapple, a lighthouse, a hibiscus, and a Bahamian sloop with one mast and one sail. A pot of crayons beside each sheet, a jar of coloured pencils and spare paper in the middle, small painted chairs around.", "Two paperback colouring books lying open side by side on a wooden table, seen from above, both open at the same line drawing — a flamingo standing in shallow water among sea grape leaves, in clean black outline on white. One book is a little larger than the other; both covers are plain. An open tin of crayons, a pink crayon, three coloured pencils and a shell lie around them, with warm afternoon light falling across the table.", "A primary classroom noticeboard covered with children's finished colouring work: twelve cream sheets pinned up in rows, each a child's coloured-in drawing of a Bahamian subject in bright uneven crayon — a queen conch with a broad flared pink lip, a flamingo, a pineapple, a striped reef fish, a green turtle, a hibiscus, a lighthouse, a palm, a Junkanoo costume, a beach, the flag of The Bahamas and an orange starfish. Below, a shelf with crayons and a plant."],
  collage='gds/atb-lower/collage-a-class-and-a-colouring-book-20261221',
  alt="Four pictures of a colouring book in a classroom: a low wooden shelf of bright books with a basket of pencils on top; a round table set out before a lesson with six line drawings and pots of crayons; two editions of the same book lying open at the same flamingo drawing; and a noticeboard of twelve finished sheets coloured in by children.",
  fb=tail("Which edition belongs on which shelf?\n\nAll Things Bahamian comes in two, and "
    "the artwork in them is the SAME. Only the written work differs. Above, in order: the "
    "shelf, a table set out before a lesson, the same page open in both editions, and "
    "twelve finished sheets pinned up.\n\nLOWER ELEMENTARY — 83 pages, ages 5 to 9, "
    "grades 1 to 3. It adds a Colouring Tips page and simpler design activities.\n\n"
    "UPPER ELEMENTARY — 109 pages, ages 9 to 12, grades 4 to 6. It adds Key Settlements "
    "and Communities, and EXPLORE MORE! pages of written-response questions.\n\nBoth run "
    "through the same seven sections: Bahamian National Symbols, Our Beautiful Islands, "
    "Historic Places and Landmarks, Life in Our Bahamian Seas, Junkanoo, Fruits of The "
    "Bahamas, and My Bahamas.\n\nSo a class of seven-year-olds and a class of "
    "eleven-year-olds can colour the same page and be asked different things about it.\n\n"
    "These are our illustrations, not pages from the book.\n\nSwipe for four.\n\n"
    "Lower: " + ATBL + "\nUpper: " + ATBU),
  ig=tail("Which edition belongs on which shelf? 📚\n\nAll Things Bahamian comes in two, "
    "and the artwork in them is the SAME. Only the written work differs. Above, in order: "
    "the shelf, a table set out before a lesson, the same page open in both editions, and "
    "twelve finished sheets pinned up.\n\nLOWER ELEMENTARY — 83 pages, ages 5–9, grades "
    "1–3. Adds a Colouring Tips page and simpler design activities.\n\nUPPER ELEMENTARY — "
    "109 pages, ages 9–12, grades 4–6. Adds Key Settlements and Communities, and EXPLORE "
    "MORE! written-response questions.\n\nBoth run through the same seven sections.\n\n"
    "So a class of seven-year-olds and a class of eleven-year-olds can colour the same page "
    "and be asked different things about it.\n\nOur illustrations, not pages from the "
    "book.\n\nSwipe for four.\n\nLower: " + ATBL + "\nUpper: " + ATBU,
    "#AllThingsBahamian #Bahamas #ClassroomResources #ColouringBook #BahamianTeachers "
    "#PrimarySchool #GDSPublications"),
  pin_t='Which edition for which class?',
  pin=tail("All Things Bahamian comes in two editions sharing the SAME artwork; only the "
    "written work differs. Lower Elementary is 83 pages, ages 5 to 9, grades 1 to 3. Upper "
    "Elementary is 109 pages, ages 9 to 12, grades 4 to 6. Both run through the same seven "
    "sections, so two classes can colour the same page and be asked different things about "
    "it.\n\n" + ATBL),
  pin_url=ATBL),

 # Tue 22 Dec — slot 161 — pillar 0 Book World — Regatta activity book — COLLAGE
 dict(day='2026-12-22', base=14, board=B_LI, pad=False, anna_absent=True,
  panels=['gds/regatta-activity/cape-santa-maria-20261221',
          'gds/regatta-activity/simms-20261221',
          'gds/regatta-activity/deans-blue-hole-20261014',
          'gds/regatta-activity/south-end-20261221'],
  alts=["A long curving beach of fine pale sand running away into the distance, backed by low green sea grape and a line of leaning casuarina pines. The sea runs in clear bands from almost white over the sand through pale turquoise to deep blue further out, with a low swell rolling in and small waves tipping over and running up the sand in a lace of foam. Bright morning light, and nobody there.", "A small inland farm plot behind a dry stone wall, with nobody there. Banana plants with broad green leaves stand at one side, low bushes and neat rows of dark turned earth fill the middle, and a weathered wooden gate stands open in the wall. Hot pink bougainvillea flowers against the stone, with casuarina pines and low green scrub behind under a plain blue sky. No sea is in sight.", "Dean’s Blue Hole on Long Island, a deep dark circle of water ringed by pale turquoise shallows and a curve of white sand, with a low swell rolling in, small waves running up the sand in a thin lace of foam and ripple lines crossing the shallows.", "The end of a narrow tarmac road running out over low rocky ground to a rugged dark limestone shore, with nobody there. Salt-bitten scrub and sea grape grow low either side, bent by the wind. Beyond the rock the open ocean runs turquoise into deep blue, with a swell rolling through it, whitecaps across the surface and water bursting white against the ironshore. Two low wooded cays sit far off on the horizon."],
  collage='gds/regatta-activity/collage-the-rest-of-the-route-20261222',
  alt="Four pictures of Long Island places: a long curving beach of pale sand with a low swell running in; an inland farm plot of banana plants and turned earth behind a dry stone wall; Dean's Blue Hole, a deep dark circle of water ringed by turquoise shallows and white sand; and a narrow road ending at a rugged limestone shore where the open ocean bursts white against the rock.",
  fb=tail("The Going To The Regatta activity book has an activity called Nicholas\u2019s Long "
    "Island Route, and it names seven stops. Earlier this month we showed four of them. "
    "Here are the other three, with Dean\u2019s Blue Hole again to close — which makes "
    "all seven.\n\nCAPE SANTA MARIA.\n\n"
    "SIMMS.\n\nDEAN\u2019S BLUE HOLE.\n\nSOUTH END.\n\nThe family never reached "
    "Dean\u2019s Blue Hole — and the reader sends "
    "you to this book to imagine what Nicholas \u201cmight notice, learn, and remember when "
    "he finally gets there\u201d.\n\nIn the book the route is a simplified map, not to "
    "scale.\n\nThese are our illustrations of four of its stops. None is drawn from the real "
    "place and none stands for it.\n\n40 pages, ages 6 to 12, grades 1 to 6.\n\nSwipe for "
    "four.\n\nActivity book: " + REGA + "\nReader: " + REG),
  ig=tail("The Going To The Regatta activity book has an activity called Nicholas\u2019s Long "
    "Island Route, and it names seven stops. Earlier this month we showed four. Here are "
    "the other three, with Dean’s Blue Hole again to close — which makes all seven. 🗺️"
    "\n\nCAPE SANTA MARIA.\n\nSIMMS.\n\nDEAN\u2019S "
    "BLUE HOLE.\n\nSOUTH END.\n\nThe "
    "family never reached Dean\u2019s Blue Hole — and the reader sends you to this book to "
    "imagine what Nicholas \u201cmight notice, learn, and remember when he finally gets "
    "there\u201d.\n\nIn the book the route is a simplified map, not to scale.\n\nOur "
    "illustrations of four of its stops; none is drawn from the real place.\n\n40 pages, "
    "ages 6–12.\n\nSwipe for four.\n\nActivity book: " + REGA,
    "#GoingToTheRegatta #LongIsland #Bahamas #DeansBlueHole #ActivityBook #IslandLife "
    "#GDSPublications"),
  pin_t='Four more stops on the route',
  pin=tail("The Going To The Regatta activity book names seven stops on Nicholas\u2019s Long "
    "Island Route. The other three here with the blue hole again, in the route’s own "
    "order: Cape Santa Maria, Simms, "
    "Dean\u2019s Blue Hole and South End. The family never reached the blue hole, and the "
    "reader sends you to this book to imagine what Nicholas might notice when he finally "
    "gets there.\n\n" + REGA),
  pin_url=REGA),

 # Wed 23 Dec — slot 162 — pillar 1 Behind the Scenes — Going To The Regatta reader — HERO
 dict(day='2026-12-23', base=14, pid='gds/regatta/writers-desk-longisland-v2-20260905',
  pad=False, board=B_READ, anna_absent=True,
  alt="A writer’s desk at night with a hand-drawn ink map of Long Island, a conch shell and a straw fan.",
  fb=tail("Going To The Regatta did not have to be invented.\n\nIt is a TRUE family "
    "account of a Long Island regatta trip, written by "
    "Bridgette Skeete-Mackey and published from Nassau by GDS Publications. The journey in "
    "it happened. The people in it are a family.\n\nThe book itself carries "
    "the photographs, and not drawings. Everything you see from us alongside it — the "
    "roads, the shoreline, the nature bath, the stage on the regatta ground — is our "
    "illustration, standing beside the account rather than inside it.\n\nAbove is our "
    "illustration of a writer\u2019s desk at night, with a hand-drawn map of Long Island "
    "on it. It is not anybody\u2019s real desk.\n\nGDS Reading Series, a family reader, "
    "ages 5 to 15.\n\nReader: " + REG + "\nActivity book: " + REGA),
  ig=tail("Going To The Regatta didn't have to be invented. ✍🏾\n\nIt is a TRUE "
    "family account of a Long Island regatta trip, written by "
    "Bridgette Skeete-Mackey and published from Nassau by GDS Publications. The journey in "
    "it happened. The people in it are a family.\n\nThe book itself carries "
    "the photographs, and not drawings. Everything you see from us alongside it — the "
    "roads, the shoreline, the nature bath, the stage on the regatta ground — is our "
    "illustration, standing beside the account rather than inside it.\n\nAbove is our "
    "illustration of a writer\u2019s desk at night, with a hand-drawn map of Long Island "
    "on it. It isn't anybody's real desk.\n\nGDS Reading Series, a family reader, ages "
    "5–15.\n\nReader: " + REG,
    "#GoingToTheRegatta #BehindTheScenes #LongIsland #Bahamas #FamilyStories "
    "#BahamianBooks #GDSPublications"),
  pin_t='This one did not have to be invented',
  pin=tail("Going To The Regatta is a true family account of a Long Island regatta trip, "
    "written by Bridgette Skeete-Mackey and published from Nassau. The book itself carries "
    "the photographs, not drawings; everything from us alongside it is illustration. Above "
    "is our illustration of a writer\u2019s desk at night with a hand-drawn map of Long "
    "Island on it.\n\n" + REG),
  pin_url=REG),

 # Wed 23 Dec — slot 163 — pillar 2 Reader Engagement — ATB Lower — HERO
 dict(day='2026-12-23', base=19, pid='gds/atb-lower/proud-to-be-bahamian-20261027-v2',
  pad=False, board=B_CULT, anna_absent=True,
  alt="Nine Bahamian children of mixed ages standing together on a beach, all waving and smiling, two of them holding Bahamian flags lifting in the breeze. Palms lean behind them and clear turquoise sea beyond, where a low swell rolls in and small waves run up the pale sand in a thin lace of foam.",
  fb=tail("Near the end of All Things Bahamian there is a page called Proud to be "
    "Bahamian!\n\nIt is page 83 in the Lower edition and page 108 in the Upper, in the "
    "section called My Bahamas.\n\nNine children stand together on a beach, all waving. Two "
    "of them hold Bahamian flags.\n\nAbove is our illustration of that page. In the book it "
    "is a line drawing waiting for pencils — which means the nine of them are whatever "
    "colours a child decides.\n\nSo: if you were colouring it, which one would you start "
    "with?\n\nAll Things Bahamian, Lower Elementary: 83 pages, ages 5 to 9, grades 1 to 3. "
    "Upper Elementary: 109 pages, ages 9 to 12, grades 4 to 6. Same artwork, different "
    "written work.\n\nLower: " + ATBL + "\nUpper: " + ATBU),
  ig=tail("Near the end of All Things Bahamian there's a page called Proud to be Bahamian! "
    "🇧🇸\n\nIt's page 83 in the Lower edition and page 108 in the Upper, in the section "
    "called My Bahamas.\n\nNine children stand together on a beach, all waving. Two of them "
    "hold Bahamian flags.\n\nAbove is our illustration of that page. In the book it's a "
    "line drawing waiting for pencils — which means the nine of them are whatever colours a "
    "child decides.\n\nSo: if you were colouring it, which one would you start with?\n\n"
    "Lower Elementary: 83 pages, ages 5–9. Upper Elementary: 109 pages, ages 9–12. Same "
    "artwork, different written work.\n\nLower: " + ATBL + "\nUpper: " + ATBU,
    "#AllThingsBahamian #ProudToBeBahamian #Bahamas #ColouringBook #BahamianCulture "
    "#PrimarySchool #GDSPublications"),
  pin_t='Which one would you colour first?',
  pin=tail("Proud to be Bahamian! is page 83 of All Things Bahamian, Lower Elementary and "
    "page 108 of the Upper, in the section called My Bahamas. Nine children stand together "
    "on a beach, all waving, two holding Bahamian flags. Our illustration of that page; in "
    "the book it is a line drawing waiting for pencils.\n\n" + ATBL),
  pin_url=ATBL),
]

if __name__ == '__main__':
    run(S)
