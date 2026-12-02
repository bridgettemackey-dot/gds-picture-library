# -*- coding: utf-8 -*-
"""Week 62: Thu 3 Dec - Sun 6 Dec 2026. Six slots over four days.
TWO COLLAGE DAYS: Sat 5 (Activity Spotlight) and Sun 6 (Classroom & Library).

Saturday takes one because the point is that this activity book asks a child to
do four DIFFERENT things - listen, count, map, sort - and one picture of one
page cannot show a range. Sunday takes the other because a colouring lesson is
a sequence: the table set out, the children working, the crayons afterwards,
the work on the wall. Both are an order, not a set.

Week 61 could only cover four books. ATB Lower and the Girl & Whale activity
book sat out, so both take a collage here and all six books run this week.

December: Promo/CTA on Friday is the gift slot. No price, no discount, no code
and no deadline anywhere in this file.

Every catalogued alt below was emitted from images.json rather than retyped.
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
 # Thu 3 Dec — slot 134 — pillar 1 Behind the Scenes — Going To The Regatta — HERO (new)
 dict(day='2026-12-03', base=14, pid='gds/regatta/beulah-baptist-simms-20261203',
  pad=False, board=B_LI, anna_absent=True,
  alt='A small white island church standing alone beside a quiet sandy road on a Sunday morning, with nobody there. A steep grey pitched roof, a square bell tower over the entrance holding an open bell under a plain cross, tall narrow arched windows with pale green louvred shutters, and steps up to wooden doors standing open onto the dark interior. A low stone wall along the road with bougainvillea flowering against it, coconut palms to one side, deep blue sky.',
  fb=tail("Here is something about how we post this book that is worth saying out loud.\n\n"
    "Going To The Regatta carries photographs. It is a true family account of a trip to the Long "
    "Island regatta, written by Bridgette Skeete-Mackey, and the pictures inside it are "
    "photographs of the real places.\n\nWe do not post those. Everything of this book you see "
    "from us is drawn — our illustration of a place the book names, made fresh. Above is an "
    "island church on a Sunday morning; it is not drawn from Beulah Baptist and does not "
    "stand for it.\n\nThe book's Sunday is worship at Beulah Baptist Church in Simms, and "
    "then dinner: peas and rice, baked chicken, fried fish, plantains, potato salad. Dessert was "
    "planned. Nobody had room.\n\nThat is the part of a regatta weekend that does not make the "
    "highlight reel, and it is the part we keep coming back to. A regatta is more than a "
    "race. It is a homecoming where history, family and island life meet — the book's own "
    "line.\n\nReader: " + REG + "\nActivity book: " + REGA),
  ig=tail("Something about how we post this book, out loud. 🏝️\n\nGoing To The Regatta carries "
    "photographs — it's a true family account of a trip to the Long Island regatta, written by "
    "Bridgette Skeete-Mackey, and the pictures inside are photographs of the real places.\n\nWe "
    "don't post those. Everything of this book you see from us is drawn: our illustration of a "
    "place the book names. Above is an island church on a Sunday morning; it is not drawn from "
    "Beulah Baptist and does not stand for it.\n\nThe book's Sunday is worship at "
    "Beulah Baptist Church in Simms, then dinner — peas and rice, baked chicken, fried fish, "
    "plantains, potato salad. Dessert was planned. Nobody had room.\n\nThat's the part of a "
    "regatta weekend that doesn't make the highlight reel, and it's the part we keep coming "
    "back to. "
    "A regatta is more than a race. It's a homecoming where history, family and island life "
    "meet.\n\nReader: " + REG + "\nActivity book: " + REGA,
    "#GoingToTheRegatta #LongIsland #Bahamas #Simms #FamilyTravel #BahamianAuthors "
    "#GDSPublications"),
  pin_t='The Sunday nobody puts on the highlight reel',
  pin=tail("Going To The Regatta carries photographs of the real places, so everything we post "
    "of it is drawn instead. The church above is not drawn from Beulah Baptist and does not "
    "stand for it. The book's Sunday is "
    "worship at Beulah Baptist Church in Simms, then peas and rice, baked chicken, fried fish, "
    "plantains and potato salad. Dessert was planned; nobody had room.\n\n" + REG),
  pin_url=REG),

 # Fri 4 Dec — slot 135 — pillar 2 Reader Engagement — The Girl and The Whale — HERO (catalogued)
 dict(day='2026-12-04', base=14, pid='gds/girl-whale/the-sea-after-she-is-gone-20261117',
  pad=False, board=B_READ, anna_absent=True,
  alt='A Hawaiian coral reef at night with nobody there: dark volcanic rock in the foreground, clear '
      'shallow water over the reef flat, the silhouette of green mountains along the coast and a low '
      'full moon laying a pale gold road of light across the sea. The water is moving quietly — a low '
      'swell rolling in, a lace of white foam running over the reef and ripple lines crossing the '
      'shallows — under a deep blue sky thick with stars.',
  fb=tail("A question for anyone who has read this one to a child.\n\nAt the end of The Girl and "
    "The Whale, the whale sets Anna down, turns into stardust and floats into the sky. Her "
    "mother shouts her full name. And what Anna says — once the shouting is over — is that she "
    "wanted her mother to be proud of her.\n\nThat is the line we keep coming back to. The whale "
    "is the spectacle. What she says at the end of it is much smaller than that.\n\nSo: when you "
    "read it, which part did the child in front of you ask about? The whale, or the mother?\n\n"
    "Tell us below. We are genuinely curious, because we think it splits.\n\nWritten by Zhané "
    "Mackey and published from Nassau by GDS Publications. GDS Reading Series, Level 3, ages 6 "
    "to 12, grades 1 to 6.\n\nAbove is our illustration of the reef after the whale has gone — "
    "not a page from the book.\n\nReader: " + GW + "\nActivity book: " + GWA),
  ig=tail("A question for anyone who's read this one to a child. 🌙\n\nAt the end of The Girl and "
    "The Whale the whale sets Anna down, turns into stardust and floats into the sky. Her mother "
    "shouts her full name. And what Anna says, once the shouting is over, is that she wanted her "
    "mother to be proud of her.\n\nThat's the line we keep coming back to. The whale is the "
    "spectacle. What she says at the end of it is much smaller than that.\n\nSo — when you read it, "
    "which part did the child in front of you ask about? The whale, or the mother?\n\nTell us "
    "below. We're genuinely curious, because we think it splits.\n\nWritten by Zhané Mackey, "
    "published from Nassau by GDS Publications. Reading Series Level 3, ages 6–12.\n\nOur "
    "illustration of the reef after the whale has gone — not a page from the book.\n\nReader: "
    + GW + "\nActivity book: " + GWA,
    "#TheGirlAndTheWhale #ReadAloud #BahamianAuthors #ChildrensBooks #ReadingSeries #BedtimeStory "
    "#GDSPublications"),
  pin_t='The whale is the spectacle. The reason is smaller.',
  pin=tail("At the end of The Girl and The Whale the whale turns into stardust and floats into "
    "the sky — and what Anna says afterwards is that she wanted her mother to be proud of her. "
    "The whale is the spectacle; what she says at the end of it is much smaller. Written by Zhané "
    "Mackey. Ages 6 to 12. Our illustration of the reef after the whale has gone.\n\n" + GW),
  pin_url=GW),

 # Fri 4 Dec — slot 136 — pillar 3 Promo/CTA — Regatta activity book — HERO (catalogued)
 dict(day='2026-12-04', base=19, pid='gds/regatta-activity/deans-blue-hole-20261014',
  pad=False, board=B_COLOR, anna_absent=True,
  alt='Dean’s Blue Hole on Long Island, a deep dark circle of water ringed by pale turquoise shallows '
      'and a curve of white sand, with a low swell rolling in, small waves running up the sand in a '
      'thin lace of foam and ripple lines crossing the shallows.',
  fb=tail("The family in this book never got to Dean's Blue Hole.\n\nThey were on Long Island "
    "for the regatta. The blue hole is on the same island — the second deepest in the world — "
    "and they did not make it there. The reader says so, and then does something we like: it "
    "sends the child to the activity book to imagine what Nicholas “might notice, learn, and "
    "remember when he finally gets there”.\n\nSo the two books are not a set you buy twice. "
    "The reader hands something to the activity book on purpose.\n\nIf you are putting books "
    "under a tree this month, that is the pair we would put together: the story of the trip, and "
    "the book that asks a child what the next one should be.\n\nGoing To The Regatta Coloring & "
    "Activity Book: 40 pages, ages 6 to 12, grades 1 to 6. Both are on Amazon, and the GDS "
    "Publications picture library is free to browse either way.\n\nReader: " + REG
    + "\nActivity book: " + REGA),
  ig=tail("The family in this book never got to Dean's Blue Hole. 🕳️\n\nThey were on Long Island "
    "for the regatta. The blue hole is on the same island — the second deepest in the world — "
    "and they didn't make it. The reader says so, then does something we like: it sends the "
    "child to the activity book to imagine what Nicholas “might notice, learn, and remember "
    "when he finally gets there”.\n\nSo the two aren't a set you buy twice. The reader hands "
    "something to the activity book on purpose.\n\nIf you're putting books under a tree this "
    "month, that's the pair we'd put together: the story of the trip, and the book that asks a "
    "child what the next one should be.\n\n40 pages, ages 6–12, grades 1–6.\n\nReader: " + REG
    + "\nActivity book: " + REGA,
    "#GoingToTheRegatta #DeansBlueHole #LongIsland #Bahamas #GiftIdeas #ActivityBook "
    "#GDSPublications"),
  pin_t='The book they never got to finish',
  pin=tail("The family in Going To The Regatta never reached Dean's Blue Hole — the second "
    "deepest in the world, on the same island. The reader says so, then sends the child to the "
    "activity book to imagine what Nicholas might notice when he finally gets there. The pair we "
    "would put together. 40 pages, ages 6 to 12.\n\n" + REGA),
  pin_url=REGA),

 # Sat 5 Dec — slot 137 — pillar 4 Activity Spotlight — Girl & Whale activity book — COLLAGE
 dict(day='2026-12-05', base=14, board=B_COLOR, pad=False, anna_absent=True,
  panels=['gds/girl-whale-activity/listen-like-anna-20261110',
          'gds/girl-whale-activity/coral-reef-i-spy-20261017',
          'gds/girl-whale-activity/annas-island-route-20261203',
          'gds/girl-whale-activity/legend-and-reality-cards-20261203'],
  alts=['A quiet spot set up for sitting still and listening: a folded woven mat on a flat warm rock '
        'above a Hawaiian shoreline, with an open blank notebook, a pencil and a cup of coloured '
        'pencils on it, and nobody there. Green mountains and palms behind; below, the sea moves gently '
        'with a low swell and a thin lace of foam running up the pale sand.',
        'A bright coral reef underwater: shells, orange starfish, small striped fish, two crabs among '
        'the rocks and two green sea turtles gliding, with a small leather-bound book resting half '
        'hidden on the sand. Sunlight flickers down in slow shifting bands.',
        "A child's hand-drawn route map on a pale wooden desk, seen from above. On a creased cream sheet, a green island with ridged volcanic peaks and a waterfall is drawn in wax crayon, edged with yellow sand and surrounded by flat crayon turquoise sea. Three places are marked: a small red-roofed house, a short brown jetty, and a patch of orange and pink coral. A red dotted line with arrowheads loops from house to jetty to coral and back. Crayons and a shell lie around it.",
        'A sorting activity on a pale wooden desk, seen from above: two columns of small hand-cut cream cards, each with one coloured-pencil drawing and no words. On the left, four real sea creatures — a grey humpback whale, a green sea turtle with four flippers, a striped fish and an orange starfish. On the right, four things out of the legend — a whale with glowing purple fins, a comet, a starry sky over dark water, and a leather-bound book. Scissors and pencils around the edges.'],
  collage='gds/girl-whale-activity/collage-four-things-to-do-20261205',
  alt="Four pictures side by side: a folded mat, a blank notebook and a cup of pencils set out on a warm rock above a Hawaiian shore with the sea moving below; a bright coral reef with shells, starfish, striped fish, crabs and two green sea turtles; a child's crayon map of an island looping from a house to a jetty to a coral patch and back; and two columns of hand-cut cards sorting real sea creatures from the things in the legend.",
  fb=tail("Not one of these four is a colouring page.\n\nListen Like Anna, Coral "
    "Reef I-Spy, Create Anna's Island Route and the Legend and Reality sorting page are all in "
    "The Girl and The Whale Coloring & Activity Book, and what they have in common is that none "
    "of them is on the book's list of colouring pages.\n\nOne asks a child to sit still for a "
    "minute and "
    "write down four sounds. One asks them to find six shells, five starfish, four fish, three "
    "crabs, two sea turtles and one tiny book of legends. One asks them to map Anna's route — "
    "home, the docks, the coral reef, home. One asks them to sort what is legend from what is "
    "real.\n\nListen, count, map, sort. That is four different kinds of attention in one book, "
    "and it is why we think this one outlasts an afternoon.\n\nSwipe for four. These are our "
    "illustrations "
    "of what those pages ask for, done — not pages from the book.\n\n40 pages, ages 6 to 12, "
    "grades 1 to 6.\n\nActivity "
    "book: " + GWA + "\nReader: " + GW),
  ig=tail("Not one of these four is a colouring page. 🐋\n\nListen Like Anna, Coral "
    "Reef I-Spy, Create Anna's Island Route and the Legend and Reality sorting page are all in "
    "The Girl and The Whale Coloring & Activity Book — and none of them is on the book's list "
    "of colouring pages.\n\nOne asks a child to sit still for a minute and write down four "
    "sounds. One asks "
    "them to find six shells, five starfish, four fish, three crabs, two sea turtles and one "
    "tiny book of legends. One asks them to map Anna's route — home, the docks, the coral reef, "
    "home. One asks them to sort what's legend from what's real.\n\nListen, count, map, sort. "
    "Four different kinds of attention in one book, and it's why we think this one outlasts an "
    "afternoon.\n\nSwipe for four — our illustrations of what those pages ask for, not pages "
    "from the book.\n\n40 pages, ages 6–12.\n\nActivity book: " + GWA + "\nReader: " + GW,
    "#TheGirlAndTheWhale #ActivityBook #ISpy #QuietTime #BahamianAuthors #ChildrensBooks "
    "#GDSPublications"),
  pin_t='Listen, count, map, sort',
  pin=tail("Listen Like Anna, Coral Reef I-Spy, Create Anna's Island Route and the Legend and "
    "Reality sorting page are all in The Girl and The Whale Coloring & Activity Book, and none "
    "of them is on the book's list of colouring pages. Four different kinds of attention in one "
    "book. Our "
    "illustrations of what those pages ask for, not pages from the book. 40 pages, ages 6 to "
    "12.\n\n" + GWA),
  pin_url=GWA),

 # Sat 5 Dec — slot 138 — pillar 5 Bahamian Culture — ATB Upper — HERO (new)
 dict(day='2026-12-05', base=19, pid='gds/atb-upper/the-junkanoo-drums-20261203-v2',
  pad=False, board=B_CULT, anna_absent=True,
  alt='Junkanoo instruments resting in the sun on a paved yard before a parade, with nobody there. Two tall cylindrical goombay drums stand upright, wrapped in bands of bright pink, orange and turquoise crepe paper, with pale stretched hide heads held by a rim and lacing cord; a third, smaller drum lies on its side. In front: four brass cowbells, a pair of brass horns and a whistle on a cord, with loose crepe streamers across the stone.',
  fb=tail("Junkanoo is three things at once, and the costume is only one of them.\n\nAll Things "
    "Bahamian calls the section Junkanoo: Music, Movement and Mas — pages 76 to 87 in the Upper "
    "Elementary edition, 53 to 63 in the Lower. The Boxing Day parade is page 86 Upper, page 63 "
    "Lower.\n\nAnd the Upper edition does not stop at a picture. One of its EXPLORE MORE "
    "questions asks a child to “explain how music, movement and costume design work together "
    "during a rush-out”. That is a written answer, not a colouring-in, and it is the kind of "
    "question we would want asked, because there is a drum under all that crepe paper.\n\nAbove is "
    "our illustration of the music side of it — goombay drums, cowbells and horns, waiting. Our "
    "picture of the things, not a page from the book.\n\nAll Things Bahamian, Upper Elementary: "
    "ages 9 to 12, grades 4 to 6, 109 pages. The Lower edition is ages 5 to 9, grades 1 to 3, 83 "
    "pages, and shares the artwork.\n\nUpper: " + ATBU + "\nLower: " + ATBL),
  ig=tail("Junkanoo is three things at once, and the costume is only one of them. 🥁\n\nAll Things "
    "Bahamian calls the section Junkanoo: Music, Movement and Mas — pages 76–87 Upper, 53–63 "
    "Lower. The Boxing Day parade is p86 Upper, p63 Lower.\n\nAnd the Upper edition doesn't stop "
    "at a picture. One of its EXPLORE MORE questions asks a child to “explain how music, "
    "movement and costume design work together during a rush-out”. That's a written answer, "
    "not a colouring-in — the kind of question we'd want asked, because there's a drum under "
    "all that crepe paper.\n\nOur illustration of the music side: goombay drums, cowbells and "
    "horns, waiting. Our picture of the things, not a page from the book.\n\nUpper: ages 9–12, "
    "109 pages. Lower: ages 5–9, 83 pages, same artwork.\n\nUpper: " + ATBU + "\nLower: " + ATBL,
    "#Junkanoo #AllThingsBahamian #Bahamas #BahamianCulture #Goombay #BoxingDay "
    "#GDSPublications"),
  pin_t='There is a drum under all that crepe paper',
  pin=tail("All Things Bahamian calls the section Junkanoo: Music, Movement and Mas — pages 76 to "
    "87 Upper, 53 to 63 Lower. One of the Upper edition's EXPLORE MORE questions asks a child to "
    "explain how music, movement and costume design work together during a rush-out. Our "
    "illustration of the music side, not a page from the book.\n\n" + ATBU),
  pin_url=ATBU),

 # Sun 6 Dec — slot 139 — pillar 6 Classroom & Library — ATB Lower — COLLAGE
 dict(day='2026-12-06', base=14, board=B_CULT, pad=False, anna_absent=True,
  panels=['gds/atb-lower/the-table-set-out-20261203-v3',
          'gds/atb-lower/the-colouring-lesson-20261203-v3',
          'gds/atb-lower/the-crayon-tin-20261104',
          'gds/atb-lower/the-finished-work-on-the-wall-20261203-v2'],
  alts=['A low round classroom table seen from above, set out before a lesson with nobody there. Six cream sheets are laid around it, each printed with a plain black line drawing waiting to be coloured — a queen conch shell with a knobbed spire and broad flared lip, a flamingo, a pineapple, a lighthouse, a hibiscus, and a Bahamian sloop with one mast and one sail. A pot of crayons beside each sheet, a jar of coloured pencils and spare paper in the middle, small painted chairs around.',
        'Four Bahamian primary-school children sitting around a low round classroom table, heads down, colouring. Each has a cream sheet part filled in with crayon in front of them — a pink flamingo, a yellow pineapple, a red hibiscus, and a Bahamian sloop with one mast and one blue sail — and each is holding a crayon to the paper. One reaches across for a colour from the jar in the middle. Crayons and shavings on the table, a shelf of books and a queen conch behind.',
        'An open tin of well-used crayons on a wooden table seen from above. Some are worn down to '
        'stubs with their paper peeled back — the turquoise, the gold and the pink are the shortest — '
        'while others are nearly full length. Loose crayons lie beside the tin, one broken in two, with '
        'crayon shavings scattered and a cream sheet at the edge carrying a half-coloured drawing of a '
        'conch shell.',
        "A primary classroom noticeboard covered with children's finished colouring work: twelve cream sheets pinned up in rows, each a child's coloured-in drawing of a Bahamian subject in bright uneven crayon — a queen conch with a broad flared pink lip, a flamingo, a pineapple, a striped reef fish, a green turtle, a hibiscus, a lighthouse, a palm, a Junkanoo costume, a beach, the flag of The Bahamas and an orange starfish. Below, a shelf with crayons and a plant."],
  collage='gds/atb-lower/collage-one-colouring-lesson-20261206',
  alt='Four pictures of one colouring lesson in order: a round classroom table set out with six black line drawings and pots of crayons; four Bahamian children sitting round it colouring; an open tin of worn-down crayons with a half-coloured conch sheet beside it; and a classroom noticeboard with twelve finished coloured sheets pinned up.',
  fb=tail("What a class of six-year-olds does with this book, in four pictures and in order.\n\n"
    "The table set out before they come in. The lesson itself. The crayons at the end of it. The "
    "wall afterwards.\n\nThat last one is the part we would point a teacher at. All Things "
    "Bahamian, Lower Elementary runs to 83 pages, and its subjects are Bahamian throughout — the "
    "national symbols, the islands, historic places, life in our seas, Junkanoo and the fruits "
    "of The Bahamas. So a class working through it does not end up with thirty copies of the "
    "same cartoon. It ends up with a wall of The Bahamas, in thirty different colour schemes, "
    "and we would not call any of them the wrong answer.\n\nThe Lower edition also "
    "carries a Colouring Tips page and simpler design activities. Ages 5 to 9, grades 1 to 3.\n\n"
    "It shares its artwork with the Upper Elementary edition — ages 9 to 12, grades 4 to 6, 109 "
    "pages — which adds written-response pages and settlement pages. Same pictures, different "
    "written work, so a mixed-age classroom can run both.\n\nSwipe for four. These are our "
    "illustrations of a classroom using the book, not pages from it.\n\nLower: " + ATBL
    + "\nUpper: " + ATBU),
  ig=tail("What a class of six-year-olds does with this book, in four pictures and in order. "
    "🖍️\n\nThe table set out before they come in. The lesson. The crayons at the end of it. The "
    "wall afterwards.\n\nThat last one is what we'd point a teacher at. All Things Bahamian, "
    "Lower Elementary runs to 83 pages and its subjects are Bahamian throughout — the national "
    "symbols, the islands, historic places, life in our seas, Junkanoo, the fruits of The "
    "Bahamas. So a class working through it doesn't end up with thirty copies of the same "
    "cartoon. It ends up with a wall of The Bahamas in thirty colour schemes, and we wouldn't "
    "call any of them the wrong answer.\n\nThe Lower edition also has a Colouring Tips "
    "page and simpler design activities. Ages 5–9, grades 1–3.\n\nIt shares its artwork with the "
    "Upper edition (ages 9–12, 109 pages), which adds written-response and settlement pages. "
    "Same pictures, different written work — so a mixed-age classroom can run both.\n\nSwipe for "
    "four — our illustrations of a classroom using the book, not pages from it.\n\nLower: "
    + ATBL + "\nUpper: " + ATBU,
    "#AllThingsBahamian #ClassroomIdeas #Teachers #Bahamas #PrimarySchool #ColouringBook "
    "#GDSPublications"),
  pin_t='A wall of The Bahamas in thirty colour schemes',
  pin=tail("One colouring lesson in order: the table set out, the lesson, the crayons at the end, "
    "the wall afterwards. All Things Bahamian, Lower Elementary runs to 83 pages and its "
    "subjects are Bahamian throughout, so a class does not end up with thirty copies of the "
    "same cartoon. Ages 5 to 9. Our illustrations of a classroom using the book, not pages "
    "from it.\n\n" + ATBL),
  pin_url=ATBL),
]

if __name__ == '__main__':
    run(S)
