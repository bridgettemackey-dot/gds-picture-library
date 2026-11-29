# -*- coding: utf-8 -*-
"""Week 61: Mon 30 Nov - Wed 2 Dec 2026. Four slots over three days.
TWO COLLAGE DAYS: Mon 30 (Activity Spotlight) and Wed 2 (Book World).

Activity Spotlight takes one because the point is that this activity book sends a
child OUT OF THE HOUSE, and one picture of one rock pool does not show a habit.
Book World takes the other because the world here is a DAY - Saturday on Long
Island, from the nature bath before breakfast to the drive home after midnight -
and a day is four pictures, in order.

Four slots cannot cover six books. ATB Lower and the Girl & Whale activity book
sit out; both ran on 28 and 29 Nov.

December opens on the Tuesday, so Bahamian Culture takes Junkanoo, which the book
places on Boxing Day. No discount, no code, no deadline anywhere this week.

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
 # Mon 30 Nov — slot 130 — pillar 4 Activity Spotlight — Regatta Activity Book — COLLAGE
 dict(day='2026-11-30', base=14, board=B_COLOR, pad=False, anna_absent=True,
  panels=['gds/regatta-activity/the-compass-on-the-rock-20261106',
          'gds/regatta-activity/pink-sand-at-deals-beach-20261004',
          'gds/regatta-activity/the-tide-pool-at-low-water-20261130',
          'gds/regatta-activity/beach-finds-to-sort-20261130'],
  alts=['An old brass pocket compass lying open on warm pale limestone at the edge of a Long Island '
        'shore, its plain dial carrying a red-and-white needle and a simple star, with a knotted '
        'cord, two small shells and a sprig of sea grape leaves beside it. Beyond the rock, clear '
        'turquoise shallows where a low swell rolls in and ripple lines travel across the sand.',
        'The pink sand at Deals Beach, Long Island, with clear calm shallow water washing quietly '
        'up over it.',
        'A clear natural rock pool on a Bahamian shore at low water, seen from just above the rim. '
        'Through the shallow water the living things are easy to count: one orange starfish, two '
        'small black-and-yellow striped fish, a hermit crab in a spiralled shell, a spiny sea '
        'urchin in a crevice, green and rust-red weed round the edges and small shells on the pale '
        'sandy bottom. Seawater runs in over the rock from the blue sea beyond, where a low swell '
        'breaks. Nobody in the picture.',
        'A morning\'s beach finds laid out in neat rows on a faded blue-and-white striped cloth on a '
        'wooden step, seen from above: a ridged scallop shell, a spiralled shell and a small '
        'pink-mouthed one; two pieces of pale bleached coral; a dried coral sea fan; three smooth '
        'sea-worn pebbles each with a pale band; a dark sea bean; a small dried starfish; and a '
        'little heap of pink-tinged sand. A brass magnifying glass and a yellow pencil lie at one '
        'edge in warm morning light.'],
  collage='gds/regatta-activity/collage-go-outside-and-look-20261130',
  alt='Four island scenes: a brass compass open on pale limestone above turquoise shallows, the '
      'pink sand at Deals Beach with clear water washing over it, a rock pool at low water with a '
      'starfish, two striped fish, a hermit crab and a sea urchin in it, and a morning\'s shells, '
      'coral and pebbles laid out in rows on a striped cloth.',
  fb=tail("Two of the pages in this activity book cannot be finished indoors.\n\nNature Pool "
    "Observer and Island Compass Challenge are both in the Going To The Regatta Coloring & "
    "Activity Book, and what they have in common is that a child has to go somewhere and look at "
    "something before the page means anything.\n\nThat is unusual in a book of this kind, and it "
    "is the thing we would point a parent at. A word search can be done in a car. A rock pool "
    "cannot.\n\nAnd the looking is the skill. A child who has counted what is in one pool — one "
    "starfish, two striped fish, a hermit crab, an urchin wedged in a crack — has learned "
    "something a picture of a reef cannot teach them, which is that you have to wait and keep "
    "looking before the pool shows you what is in it.\n\nSwipe for four. These are our "
    "illustrations of what those pages point a child at, not pages from the book.\n\n40 pages, "
    "ages 6 to 12, grades 1 to 6.\n\nActivity book: " + REGA + "\nReader: " + REG),
  ig=tail("Two of the pages in this activity book can't be finished indoors. 🔍\n\nNature Pool "
    "Observer and Island Compass Challenge are both in the Going To The Regatta Coloring & "
    "Activity Book, and what they have in common is that a child has to go somewhere and look at "
    "something before the page means anything.\n\nThat's unusual in a book like this, and it's "
    "what we'd point a parent at. A word search can be done in a car. A rock pool can't.\n\nAnd "
    "the looking is the skill. A child who has counted what's in one pool — one starfish, two "
    "striped fish, a hermit crab, an urchin wedged in a crack — has learned something a picture "
    "of a reef can't teach them: you have to wait and keep looking before the pool shows you "
    "what's in it.\n\nSwipe for four — our illustrations of what those pages point a child at, "
    "not pages from the book.\n\n40 pages, ages 6–12.\n\nActivity book: " + REGA + "\nReader: "
    + REG,
    "#GoingToTheRegatta #ActivityBook #RockPool #OutdoorLearning #Bahamas #BahamianKids "
    "#GDSPublications"),
  pin_t='Two pages you cannot finish indoors',
  pin=tail("Nature Pool Observer and Island Compass Challenge are both in the Going To The "
    "Regatta Coloring & Activity Book, and both need a child to go somewhere and look at "
    "something first. A word search can be done in a car; a rock pool cannot. Our illustrations "
    "of what those pages point a child at, not pages from the book. 40 pages, ages 6 to 12.\n\n"
    + REGA),
  pin_url=REGA),

 # Tue 1 Dec — slot 131 — pillar 5 Bahamian Culture — ATB Upper — HERO (catalogued)
 dict(day='2026-12-01', base=14, pid='gds/atb-upper/junkanoo-headdress-on-the-stand-20261111',
  pad=False, board=B_CULT, anna_absent=True,
  alt='A finished Junkanoo headdress standing ready on a wooden stand in a workshop, seen from '
      'the front and slightly below so it towers: an enormous fanned crown of fringed crepe paper '
      'in hot pink, orange, turquoise and white built over a cardboard frame, with scrolled and '
      'spiralled paper shapes across it. Rolls of crepe paper, a pot of paste and card offcuts on '
      'the bench behind.',
  fb=tail("It is December, which means somewhere in Nassau a shack is already full of crepe paper "
    "and nobody in it is sleeping much.\n\nJunkanoo: Music, Movement and Mas runs pages 76 to 87 "
    "in All Things Bahamian, Upper Elementary, and pages 53 to 63 in the Lower edition. The "
    "Boxing Day Junkanoo Parade is page 86 in the Upper and page 63 in the Lower — a rush on Bay "
    "Street. The book's own line is that Junkanoo fills Bay Street with music, movement and "
    "colour.\n\nWhat a colouring page can do here that a photograph cannot is slow a child down "
    "to the construction. Cardboard, paste and fringed crepe, built up in rows, on a frame "
    "somebody designed.\n\nAbove is our illustration of a finished headdress on its stand — our "
    "picture of the thing, not a page from the book.\n\nAll Things Bahamian, Upper Elementary. "
    "Ages 9 to 12, grades 4 to 6. 109 pages.\n\nUpper: " + ATBU + "\nLower: " + ATBL),
  ig=tail("It's December, which means somewhere in Nassau a shack is already full of crepe paper "
    "and nobody in it is sleeping much. 🥁\n\nJunkanoo: Music, Movement and Mas runs pages 76–87 "
    "in All Things Bahamian, Upper Elementary, and 53–63 in the Lower edition. The Boxing Day "
    "Junkanoo Parade is p86 Upper, p63 Lower — a rush on Bay Street. The book's own line: "
    "Junkanoo fills Bay Street with music, movement and colour.\n\nWhat a colouring page does "
    "here that a photograph doesn't is slow a child down to the construction. Cardboard, paste "
    "and fringed crepe, built up in rows, on a frame somebody designed.\n\nOur illustration of a "
    "finished headdress on its stand — our picture of the thing, not a page from the "
    "book.\n\nAges 9–12, grades 4–6, 109 pages.\n\nUpper: " + ATBU + "\nLower: " + ATBL,
    "#Junkanoo #AllThingsBahamian #Bahamas #BahamianCulture #BoxingDay #ColouringBook "
    "#GDSPublications"),
  pin_t='Cardboard, paste and fringed crepe',
  pin=tail("Junkanoo: Music, Movement and Mas runs pages 76 to 87 in All Things Bahamian, Upper "
    "Elementary, and 53 to 63 in the Lower. The Boxing Day Junkanoo Parade is page 86 Upper and "
    "page 63 Lower — a rush on Bay Street. Our illustration of a finished headdress on its "
    "stand, not a page from the book. Ages 9 to 12, 109 pages.\n\n" + ATBU),
  pin_url=ATBU),

 # Tue 1 Dec — slot 132 — pillar 6 Classroom & Library — The Girl and The Whale — HERO
 dict(day='2026-12-01', base=19, pid='gds/girl-whale/mr-hooker-tells-the-legend-20260925',
  pad=False, board=B_READ, anna_absent=True,
  alt='An older fisherman in a straw hat and faded blue floral shirt sits on the edge of a '
      'weathered wooden dock at sunset, one hand raised mid-story. Beside him a coil of rope, a '
      'folded green net and a battered tackle box; a small boat is tied below. Green volcanic '
      'mountains and a low golden sun behind.',
  fb=tail("The legend in this book does not arrive on the page. It arrives out of somebody's "
    "mouth.\n\nMr. Hooker tells Anna the legend. That is how she gets it, and we think it is "
    "why the book reads aloud as well as it does — a story about being told a story tends "
    "to.\n\nFor a classroom or a library that matters practically. The Girl and The Whale is "
    "GDS Reading Series, Level 3, ages 6 to 12, grades 1 to 6, and it is short enough to finish "
    "in a session, which means a class can hear the whole thing and then argue about it while it "
    "is still in the room.\n\nThere is a companion activity book if the arguing needs somewhere "
    "to go afterwards.\n\nWritten by Zhané Mackey and published from Nassau by GDS Publications. "
    "Above is our illustration of a moment from the story, not a page from the book.\n\nReader: "
    + GW + "\nActivity book: " + GWA),
  ig=tail("The legend in this book doesn't arrive on the page. It arrives out of somebody's "
    "mouth. 🎣\n\nMr. Hooker tells Anna the legend. That's how she gets it — and we think it's "
    "why the book reads aloud as well as it does. A story about being told a story tends "
    "to.\n\nFor a classroom or a library that matters practically. The Girl and The Whale is GDS "
    "Reading Series, Level 3, ages 6–12, grades 1–6, and short enough to finish in a session — "
    "so a class can hear the whole thing and then argue about it while it's still in the "
    "room.\n\nThere's a companion activity book if the arguing needs somewhere to go "
    "afterwards.\n\nWritten by Zhané Mackey, published from Nassau by GDS Publications. Our "
    "illustration of a moment from the story, not a page from the book.\n\nReader: " + GW
    + "\nActivity book: " + GWA,
    "#TheGirlAndTheWhale #ReadAloud #ClassroomIdeas #Librarians #BahamianAuthors #ReadingSeries "
    "#GDSPublications"),
  pin_t='The legend arrives out of somebody’s mouth',
  pin=tail("Mr. Hooker tells Anna the legend — that is how she gets it, and we think it is why "
    "The Girl and The Whale reads aloud as well as it does. GDS Reading Series, Level 3, ages 6 "
    "to 12, short enough for a class to finish in one session. Written by Zhané Mackey, "
    "published from Nassau by GDS Publications. Our illustration, not a page from the book.\n\n"
    + GW),
  pin_url=GW),

 # Wed 2 Dec — slot 133 — pillar 0 Book World — Going To The Regatta (reader) — COLLAGE
 # Four panels, all SATURDAY, in order: pool, breakfast, the last night, the drive home.
 dict(day='2026-12-02', base=14, board=B_LI, pad=False, anna_absent=True,
  panels=['gds/regatta/the-nature-bath-before-breakfast-20261202',
          'gds/regatta/chicken-souse-and-johnny-cake-20261202',
          'gds/regatta/final-regatta-night-20261026',
          'gds/regatta/midnight-drive-20261020'],
  alts=['The nature bath on Long Island early in the morning: a clear natural pool held in pale '
        'limestone just back from the sea, with worn stone steps going down into it at one end and '
        'a folded blue-and-white towel on the rock beside them. The water is green-blue and clear '
        'to the bottom, its surface rippling gently. Beyond a low rocky lip the open sea runs '
        'turquoise to deep blue with a quiet swell breaking white. Sea grape and casuarinas around '
        'it, a house up on the point behind.',
        'A Bahamian breakfast on a shaded porch table: a white enamel pot of chicken souse, the '
        'broth clear and pale with pieces of chicken, sliced onion, carrot, potato and whole small '
        'yellow and red peppers, a ladle resting in it. Beside it a plate of thick golden johnny '
        'cake, one piece broken open to show the soft pale crumb, a dish of butter and a halved '
        'lime. Enamel bowls and spoons around it on a striped cloth. Beyond the porch rail the '
        'turquoise sea runs in with a low swell.',
        'The last night of a Bahamian regatta at Salt Pond: a lit stage with a band playing, people '
        'of all ages dancing on the grass in front of it, families watching from folding chairs, '
        'strings of lights between poles and food and craft stalls glowing at the side, with the '
        'dark harbour and moored boats beyond.',
        'A car driving home late at night on a narrow Long Island road, its headlights lighting the '
        'empty road ahead, which is lined with low scrub and leaning palms, enormous field of '
        'stars.'],
  collage='gds/regatta/collage-one-saturday-20261202',
  alt='One Saturday on Long Island in four pictures: a clear natural rock pool with stone steps '
      'and a folded towel early in the morning, a porch table set with a pot of chicken souse and '
      'a plate of johnny cake, the last night of the regatta with a band playing and people '
      'dancing under strings of lights, and a car driving home on a dark road under a field of '
      'stars.',
  fb=tail("This is one Saturday, in order.\n\nFirst the nature bath before breakfast — a clear "
    "natural pool in the rock behind the house. Auntie Sharon stays near the steps, unsure about "
    "going further.\n\nThen chicken souse with pepper, lime and allspice, and johnny cake, which "
    "the book describes as crisp outside, soft inside, and spread with butter. The pan is empty "
    "before breakfast ends.\n\nThen the final regatta night: results and prizes, music and "
    "dancing.\n\nThen the drive home after midnight with the fuel gauge dropping. They reach the "
    "house with one bar remaining.\n\nThat is the shape of the book — not a plot, a week of real "
    "days, written down by somebody who was there. Going To The Regatta is a true family account "
    "of five days on Long Island by Bridgette Skeete-Mackey.\n\nSwipe for all four. These are our "
    "illustrations; the book itself carries the family's photographs.\n\nGDS Reading Series, "
    "Family Reader. Ages 5 to 15.\n\nReader: " + REG + "\nActivity book: " + REGA),
  ig=tail("This is one Saturday, in order. 🌅\n\nFirst the nature bath before breakfast — a clear "
    "natural pool in the rock behind the house. Auntie Sharon stays near the steps, unsure about "
    "going further.\n\nThen chicken souse with pepper, lime and allspice, and johnny cake: crisp "
    "outside, soft inside, spread with butter. The pan is empty before breakfast ends.\n\nThen "
    "the final regatta night — results and prizes, music and dancing.\n\nThen the drive home "
    "after midnight with the fuel gauge dropping. They reach the house with one bar "
    "remaining.\n\nThat's the shape of the book. Not a plot — a week of real days, written down "
    "by somebody who was there.\n\nSwipe for all four. Our illustrations; the book carries the "
    "family's photographs.\n\nAges 5–15.\n\nReader: " + REG + "\nActivity book: " + REGA,
    "#GoingToTheRegatta #LongIsland #Bahamas #TrueStory #BahamianFood #FamilyStories "
    "#GDSPublications"),
  pin_t='One Saturday on Long Island',
  pin=tail("The nature bath before breakfast. Chicken souse with pepper, lime and allspice, and "
    "johnny cake — crisp outside, soft inside, spread with butter; the pan empty before breakfast "
    "ends. The final regatta night. Then the drive home after midnight, reaching the house with "
    "one bar of fuel left. A true family account by Bridgette Skeete-Mackey. Our illustrations; "
    "the book carries the photographs.\n\n" + REG),
  pin_url=REG),
]

if __name__ == '__main__':
    run(S)
