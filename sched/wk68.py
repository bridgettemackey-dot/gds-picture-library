# -*- coding: utf-8 -*-
"""Week 68: Thu 24 Dec - Sun 27 Dec 2026. Six slots over four days.
TWO COLLAGE DAYS: Fri 25 (Activity Spotlight) and Sun 27 (Book World).

Friday takes one because an activity book is a LIST of things to do and no
single picture is a list. Sunday takes the other because four moments in the
order they happen is a sequence, and a sequence wants panels.

BOXING DAY IS THE SPINE OF THE WEEK. The Boxing Day Junkanoo Parade is a REAL
PAGE of All Things Bahamian - Upper p86, Lower p63 - and Saturday's culture
slot posts the page itself and says so in the first line. Junkanoo was rested
through December so this day could have it. The page was checked against the
served file before scheduling: the title reads "Boxing Day Junkanoo Parade",
the folio reads 86, and the DID YOU KNOW? box reads exactly the sentence quoted
in the caption. pad=True, so Instagram gets the letterboxed RGB copy the
runbook requires for a book page.

Saturday's second slot then stays on Junkanoo without repeating it: the Upper
edition's EXPLORE MORE! question about a rush-out is the thing the two editions
do NOT share, and that is the Classroom and Library post.

THURSDAY IS CHRISTMAS EVE AND IT IS NOT A GIFT PUSH. Pillar 3 comes round, so
there is a Promo/CTA slot, but it says what the book IS. Nothing in it mentions
gifting, shipping, a price, a discount, a code or a deadline.

RULE (e) OF BOOK-CONTEXT IS LIVE ON THURSDAY. The file keeps two things apart:
the Finback "took a comet strike", and Mr. Hooker "tells her the Cosmic Finback
story". That his telling IS the comet story is an inference, so the caption
states each separately and never joins them.

NO CHILD OF THE FAMILY APPEARS ANYWHERE IN THIS WEEK, and nothing here is drawn
from Going To The Regatta's photographs.

Three of the six slots carry new work: Thursday's comet, Saturday's desk and
Sunday's proof pages. Friday and Sunday run catalogued panels on purpose - the
activity book and the reader are both illustrated end to end already, and those
posts are about the set, not about a 158th picture.

Every catalogued alt below was substituted from images.json by patch68.py.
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
 # Thu 24 Dec — slot 164 — pillar 3 Promo/CTA — The Girl and The Whale — HERO
 dict(day='2026-12-24', base=14, pid='gds/girl-whale/the-comet-strikes-cosmic-20261224',
  pad=False, board=B_READ, anna_absent=True,
  alt="The whale of the book’s legend rises from a dark night ocean and turns her body upward to meet a comet falling out of the stars. She is an enormous humpback, deep blue-black, and her long pectoral fins glow a cosmic purple scattered with starlight. The comet is a single brilliant white-gold head with a long streaming tail, low and close, laying a pale path of light across the moving water below. A quiet, awe-struck moment: nobody is there to see it.",
  fb=tail("There is a legend at the centre of The Girl and The Whale.\n\nThe Cosmic Theseus "
    "Finback is the largest humpback in the world. Her fins glow a cosmic purple, and the "
    "book says they shine brighter than all the stars in the sky combined. She took a comet "
    "strike to save every creature in the sea.\n\nAbove is our illustration of that moment. "
    "It is not a page from the book.\n\nThe story itself begins somewhere much quieter. A "
    "girl named Anna hears whale song on a beach in Hawaii and follows it down to the docks. "
    "The docks are empty. An old fisherman, Mr. Hooker, tells her she is hallucinating — and "
    "then he tells her the Cosmic Finback story and hands her Hawaii’s Book of "
    "Legends.\n\nWhat she does with it is the rest of the book.\n\nThe Girl and The Whale — "
    "ages 6 to 12, grades 1 to 6, published from Nassau by GDS Publications.\n\nReader: "
    + GW + "\nActivity book: " + GWA),
  ig=tail("There’s a legend at the centre of The Girl and The Whale. 🐋✨\n\nThe Cosmic "
    "Theseus Finback is the largest humpback in the world. Her fins glow a cosmic purple, "
    "and the book says they shine brighter than all the stars in the sky combined. She took "
    "a comet strike to save every creature in the sea.\n\nAbove is our illustration of that "
    "moment — not a page from the book.\n\nThe story itself begins somewhere much quieter. "
    "Anna hears whale song on a beach in Hawaii and follows it down to the docks. They’re "
    "empty. An old fisherman tells her she’s hallucinating — then tells her the Cosmic "
    "Finback story and hands her Hawaii’s Book of Legends.\n\nWhat she does with it is the "
    "rest of the book.\n\nAges 6–12, grades 1–6. Published from Nassau.\n\nReader: " + GW,
    "#TheGirlAndTheWhale #ChildrensBooks #Humpback #IslandStories #ReadingForKids "
    "#BahamianPublisher #GDSPublications"),
  pin_t='The legend at the centre of the book',
  pin=tail("The Girl and The Whale turns on a legend: the Cosmic Theseus Finback, the largest "
    "humpback in the world, whose fins glow a cosmic purple and who took a comet strike to "
    "save every creature in the sea. Our illustration of that moment; it is not a page from "
    "the book. Ages 6 to 12.\n\n" + GW),
  pin_url=GW),

 # Fri 25 Dec — slot 165 — pillar 4 Activity Spotlight — G&W activity book — COLLAGE
 dict(day='2026-12-25', base=14, board=B_COLOR, pad=False, anna_absent=True,
  panels=['gds/girl-whale-activity/label-the-humpback-whale-20261120',
          'gds/girl-whale-activity/cosmic-bookmarks-20261017',
          'gds/girl-whale-activity/legend-and-reality-cards-20261203',
          'gds/girl-whale-activity/postcard-from-hawaii-20261110'],
  alts=["A single humpback whale swimming slowly through clear open blue water, seen from the side and slightly below so the whole animal shows from snout to fluke: two very long pectoral fins, white underneath and knobbly along the front edge, a small stubby dorsal fin set well back on a low hump, a broad notched tail fluke, rounded knobs across the head and jaw and long pleated grooves along the throat. Sunlight comes down in shifting bands.", "Four finished paper bookmarks laid out on a pale wooden desk, decorated by hand with a whale tail, a starry night sky, a pattern of small waves and a ribbon of starlight, with scissors, a ball of twine and a jar of coloured pencils beside them.", "A sorting activity on a pale wooden desk, seen from above: two columns of small hand-cut cream cards, each with one coloured-pencil drawing and no words. On the left, four real sea creatures — a grey humpback whale, a green sea turtle with four flippers, a striped fish and an orange starfish. On the right, four things out of the legend — a whale with glowing purple fins, a comet, a starry sky over dark water, and a leather-bound book. Scissors and pencils around the edges.", "A completely blank cream postcard with a thin printed border lying on a pale wooden desk, seen from above. A pen rests across one corner, with two small shells, a sprig of dried seaweed and a striped jar of coloured pencils around it, and warm light coming in from a window to one side."],
  collage='gds/girl-whale-activity/collage-four-more-activities-20261225',
  alt="Four pictures from an activity book: a humpback whale side on in clear blue water with its long fins and fluke showing; four paper bookmarks decorated with a whale tail, a starry sky, waves and a ribbon of starlight; two columns of small hand-cut cards, real sea creatures on one side and a glowing cosmic whale and a comet on the other; and a blank cream postcard on a desk with a pen, two shells and a sprig of dried seaweed.",
  fb=tail("Four more things to do in The Girl and The Whale Coloring and Activity Book. "
    "Above, in order:\n\nLABEL THE HUMPBACK WHALE. One whale side on, the whole animal "
    "showing from snout to fluke — and the parts to name. The book is firm that the tail is "
    "a fluke, that humpbacks are mammals and not fish, and that they breathe air through a "
    "blowhole.\n\nCOSMIC BOOKMARKS. Four to cut out and decorate.\n\nLEGEND AND REALITY "
    "SORTING. Two columns of cards: the real sea creatures on one side, the Cosmic Finback "
    "and the comet on the other. Which is which, and how do you know?\n\nPOSTCARD FROM "
    "HAWAII. A blank card, and whatever Anna would have written on it.\n\nThere are also a "
    "word search, a code to crack, an acrostic, a dot-to-dot Finback and a certificate at "
    "the end.\n\nThese are our illustrations of the activities, not pages from the "
    "book.\n\n40 pages, ages 6 to 12, grades 1 to 6.\n\nSwipe for four.\n\nActivity book: "
    + GWA + "\nReader: " + GW),
  ig=tail("Four more things to do in The Girl and The Whale activity book. ✏️🐋\n\nAbove, in "
    "order:\n\nLABEL THE HUMPBACK WHALE — one whale side on, snout to fluke, and the parts "
    "to name. The book is firm: the tail is a fluke, humpbacks are mammals not fish, and "
    "they breathe air through a blowhole.\n\nCOSMIC BOOKMARKS — four to cut out and "
    "decorate.\n\nLEGEND AND REALITY SORTING — real sea creatures on one side, the Cosmic "
    "Finback and the comet on the other. Which is which?\n\nPOSTCARD FROM HAWAII — a blank "
    "card, and whatever Anna would have written on it.\n\nThere’s also a word search, a code "
    "to crack, an acrostic, a dot-to-dot Finback and a certificate at the end.\n\nOur "
    "illustrations of the activities, not pages from the book.\n\n40 pages, ages 6–12.\n\n"
    "Swipe for four.\n\nActivity book: " + GWA,
    "#TheGirlAndTheWhale #ActivityBook #ColouringBook #Humpback #KidsActivities "
    "#LearnThroughPlay #GDSPublications"),
  pin_t='Four more things to do in the activity book',
  pin=tail("Four activities from The Girl and The Whale Coloring and Activity Book: Label the "
    "Humpback Whale, Cosmic Bookmarks, Legend and Reality sorting, and Postcard from Hawaii. "
    "Our illustrations of the activities, not pages from the book. 40 pages, ages 6 to "
    "12.\n\n" + GWA),
  pin_url=GWA),

 # Sat 26 Dec — slot 166 — pillar 5 Bahamian Culture — ATB Upper — HERO (REAL book page)
 dict(day='2026-12-26', base=14, pid='gds/atb-upper/page-junkanoo-rush-rgb-20260915',
  pad=True, board=B_CULT, anna_absent=True,
  alt="A colouring page: a Junkanoo rush out on Bay Street, Nassau, with drummers and a feathered costume.",
  fb=tail("It is Boxing Day, and this is page 86.\n\nNot an illustration we made to go "
    "alongside the book — an actual page out of All Things Bahamian, Upper Elementary. The "
    "page is headed Boxing Day Junkanoo Parade. In the Lower Elementary edition it is page "
    "63.\n\nA lead dancer in a huge fanned headdress, mid-stride. Drummers behind, cowbell "
    "shakers, horn players. A crowd along the balconied buildings, street lamps either side, "
    "Bay Street underfoot.\n\nThe DID YOU KNOW? box at the foot of the page reads: “Junkanoo "
    "fills Bay Street with music, movement and colour.”\n\nIn the book it is a line drawing "
    "waiting for pencils — which means every costume on that street is whatever colours a "
    "child decides.\n\nIt sits in section five, Junkanoo: Music, Movement and Mas, which "
    "runs pages 76 to 87 in the Upper edition and 53 to 63 in the Lower.\n\nUpper "
    "Elementary: 109 pages, ages 9 to 12, grades 4 to 6.\nLower Elementary: 83 pages, ages 5 "
    "to 9, grades 1 to 3.\nSame artwork, different written work.\n\nUpper: " + ATBU
    + "\nLower: " + ATBL),
  ig=tail("It’s Boxing Day, and this is page 86. 🇧🇸🪘\n\nNot an illustration we made to go "
    "alongside the book — an actual page out of All Things Bahamian, Upper Elementary, "
    "headed Boxing Day Junkanoo Parade. In the Lower edition it’s page 63.\n\nA lead dancer "
    "in a huge fanned headdress, mid-stride. Drummers behind, cowbell shakers, horn players. "
    "A crowd along the balconied buildings, Bay Street underfoot.\n\nThe DID YOU KNOW? box "
    "reads: “Junkanoo fills Bay Street with music, movement and colour.”\n\nIn the book it’s "
    "a line drawing waiting for pencils — so every costume on that street is whatever "
    "colours a child decides.\n\nSection five: Junkanoo: Music, Movement and Mas.\n\nUpper: "
    "109 pages, ages 9–12. Lower: 83 pages, ages 5–9. Same artwork, different written "
    "work.\n\nUpper: " + ATBU + "\nLower: " + ATBL,
    "#Junkanoo #BoxingDay #Bahamas #BayStreet #AllThingsBahamian #BahamianCulture "
    "#ColouringBook #GDSPublications"),
  pin_t='Boxing Day Junkanoo Parade — page 86',
  pin=tail("An actual page from All Things Bahamian, Upper Elementary: Boxing Day Junkanoo "
    "Parade, page 86, and page 63 in the Lower edition. A rush on Bay Street in line "
    "drawing, waiting for pencils. The DID YOU KNOW? box reads: “Junkanoo fills Bay Street "
    "with music, movement and colour.”\n\n" + ATBU),
  pin_url=ATBU),

 # Sat 26 Dec — slot 167 — pillar 6 Classroom & Library — ATB Upper — HERO
 dict(day='2026-12-26', base=19, pid='gds/atb-upper/the-explore-more-desk-20261226',
  pad=False, board=B_LI, anna_absent=True,
  alt="A school desk seen from above in warm daylight, with nobody there. A colouring book lies open on the left at a line drawing of a pastel Bahamian house with a palm, sea grape and a queen conch shell, part of it already filled in with bright crayon and the rest still white. On the right a ruled exercise book lies open at a completely blank double page with a yellow pencil across it. Coloured pencils and a sharpener sit between them.",
  fb=tail("The two editions of All Things Bahamian carry the SAME artwork. What separates "
    "them is what a child is asked to do once the colouring stops.\n\nUpper Elementary "
    "carries pages headed EXPLORE MORE! — three written-response questions at a time. One of "
    "them, in the Junkanoo section we posted from this morning: “Explain how music, movement "
    "and costume design work together during a rush-out.”\n\nThat is not a colouring "
    "instruction. It is a short-answer question, and it wants a sentence or two in the "
    "child’s own words.\n\nAbove is our illustration of what that looks like on a desk: the "
    "colouring page on one side, part done, and a ruled page on the other with nothing on it "
    "yet.\n\nUpper Elementary also carries Key Settlements and Communities — five named "
    "communities per island, a line of description each. 109 pages, ages 9 to 12, grades 4 "
    "to 6.\n\nLower Elementary has a Colouring Tips page and simpler design activities "
    "instead, such as Design Your Own Junkanoo Costume. 83 pages, ages 5 to 9, grades 1 to "
    "3.\n\nSo the same page of artwork can serve a class of seven-year-olds and a class of "
    "eleven-year-olds, and ask each of them something different.\n\nUpper: " + ATBU
    + "\nLower: " + ATBL),
  ig=tail("Both editions of All Things Bahamian carry the SAME artwork. What separates them "
    "is what a child is asked to do once the colouring stops. 📝\n\nUpper Elementary carries "
    "pages headed EXPLORE MORE! — three written-response questions at a time. One of them, "
    "in the Junkanoo section: “Explain how music, movement and costume design work together "
    "during a rush-out.”\n\nThat’s not a colouring instruction. It wants a sentence or two "
    "in the child’s own words.\n\nAbove is our illustration of what that looks like on a "
    "desk — the colouring page part done, and a ruled page with nothing on it yet.\n\nUpper: "
    "109 pages, ages 9–12, plus Key Settlements and Communities. Lower: 83 pages, ages 5–9, "
    "with Colouring Tips and simpler design activities.\n\nUpper: " + ATBU + "\nLower: "
    + ATBL,
    "#AllThingsBahamian #PrimarySchool #ClassroomResources #Bahamas #ColouringBook "
    "#Teachers #GDSPublications"),
  pin_t='What EXPLORE MORE! actually asks',
  pin=tail("All Things Bahamian Upper Elementary carries EXPLORE MORE! pages — three "
    "written-response questions at a time, such as “Explain how music, movement and costume "
    "design work together during a rush-out.” Same artwork as the Lower edition, different "
    "written work. Our illustration of a desk, part coloured and part still blank.\n\n"
    + ATBU),
  pin_url=ATBU),

 # Sun 27 Dec — slot 168 — pillar 0 Book World — The Girl and The Whale — COLLAGE
 dict(day='2026-12-27', base=14, board=B_READ, pad=False,
  panels=['gds/girl-whale/empty-docks-at-dawn-20261108',
          'gds/girl-whale/the-purple-glow-20261109',
          'gds/girl-whale/annas-cosmic-ride-20261117',
          'gds/girl-whale/the-sea-after-she-is-gone-20261117'],
  alts=["A small Hawaiian fishing dock at first light with nobody on it: weathered grey planks and pilings running out over the water, a coil of rope and a folded net, and two tied-up skiffs rocking slowly against their lines. Green mountains stand behind under a pale gold and rose sky, and the sea is plainly moving — a low swell lifting the boats and a thin lace of foam running up the sand.", "A Hawaiian coral reef at dusk with a huge cosmic purple glow rising from under the water, lighting the sea from beneath in violet and lilac; nothing that makes the glow is visible. Anna stands small on dark volcanic rock in the middle distance, seen from behind with one hand lifted — deep chocolate-brown skin, long black hair past her shoulders, a hibiscus sundress, barefoot. The sky still glows coral and gold low down and a low swell rolls in over the reef flat.", "An enormous cosmic humpback whale flying through a star-filled night sky high above a moonlit island, her body deep purple starfield and her long fins glowing violet. Anna rides small and high on the whale's back near the shoulders, leaning forward with one hand down and her hair and dress streaming back — deep chocolate-brown skin, long black hair, a hibiscus sundress and a cowrie necklace, lit warm by the whale's glow.", "A Hawaiian coral reef at night with nobody there: dark volcanic rock in the foreground, clear shallow water over the reef flat, the silhouette of green mountains along the coast and a low full moon laying a pale gold road of light across the sea. The water is moving quietly — a low swell rolling in, a lace of white foam running over the reef and ripple lines crossing the shallows — under a deep blue sky thick with stars."],
  collage='gds/girl-whale/collage-four-moments-20261227',
  alt="Four pictures from a children's story, in order: a weathered fishing dock at first light with two tied-up skiffs and nobody on it; a girl standing small on dark rocks at dusk as a huge purple glow rises from under the reef; the same girl riding high on the fin of an enormous cosmic whale flying above a moonlit island; and the same reef at night, empty, under a low full moon.",
  fb=tail("Four moments from The Girl and The Whale, in the order they happen. Above:\n\n"
    "THE EMPTY DOCKS. Anna follows the whale song down to the water and finds nobody there. "
    "Mr. Hooker tells her she is hallucinating.\n\nTHE PURPLE GLOW. She has done the dance "
    "by the rocks at the edge of the coral reef at sunset, the way the Book of Legends said "
    "to. Nothing happened, and she gave up. Then the water starts to glow.\n\nTHE RIDE. The "
    "whale lifts her onto a glowing fin and carries her above the mountains, beaches, houses "
    "and sea. The people of Hawaii look up and see her.\n\nTHE SEA AFTERWARDS. The whale has "
    "turned into stardust and floated into the sky. This is what is left.\n\nEarlier this "
    "month we showed four different moments from the same book. These are four more, and "
    "they are not the same four.\n\nOur illustrations, not pages from the book.\n\nAges 6 to "
    "12, grades 1 to 6.\n\nSwipe for four.\n\nReader: " + GW + "\nActivity book: " + GWA),
  ig=tail("Four moments from The Girl and The Whale, in the order they happen. 🌊✨\n\nTHE "
    "EMPTY DOCKS — Anna follows the whale song down to the water and finds nobody there. Mr. "
    "Hooker tells her she’s hallucinating.\n\nTHE PURPLE GLOW — she has done the dance by "
    "the rocks at the edge of the reef at sunset, the way the Book of Legends said to. "
    "Nothing happened, and she gave up. Then the water starts to glow.\n\nTHE RIDE — the "
    "whale lifts her onto a glowing fin and carries her above the mountains, beaches, houses "
    "and sea.\n\nTHE SEA AFTERWARDS — the whale has turned into stardust and floated into "
    "the sky. This is what’s left.\n\nEarlier this month we showed four different moments "
    "from the same book. These are four more.\n\nOur illustrations, not pages from the "
    "book.\n\nAges 6–12.\n\nSwipe for four.\n\nReader: " + GW,
    "#TheGirlAndTheWhale #ChildrensBooks #Humpback #IslandStories #StoryTime "
    "#ReadingForKids #GDSPublications"),
  pin_t='Four moments, in order',
  pin=tail("Four moments from The Girl and The Whale in the order they happen: the empty "
    "docks, the purple glow at the reef, the ride on a glowing fin above the island, and the "
    "sea afterwards. Our illustrations, not pages from the book. Ages 6 to 12.\n\n" + GW),
  pin_url=GW),

 # Sun 27 Dec — slot 169 — pillar 1 Behind the Scenes — ATB Lower — HERO
 dict(day='2026-12-27', base=19, pid='gds/atb-lower/the-proof-pages-20261227',
  pad=False, board=B_COLOR, anna_absent=True,
  alt="A publisher’s worktable seen from above under a brass lamp, with nobody there. Printed proof sheets are fanned across the worn pale wood, each carrying a single black line drawing with a wide clean margin — a queen conch shell, a pastel house with a shingled roof, a basket of fruit, a hibiscus. A sharpened red pencil lies across the top sheet with two red ticks in its margin, a bulldog clip holds one corner, and a white enamel mug stands at the edge.",
  fb=tail("Before a colouring book is a colouring book, it is a stack of paper.\n\nA proof "
    "pass is the step where the drawings stop being files and get printed, laid out and "
    "looked at again at the size a child will actually colour them. It matters for a "
    "colouring book more than for most books, because the thing being judged is the line "
    "itself: a line that reads beautifully on a screen can close up, thicken or go muddy "
    "once it is ink on paper, and a shape that looked generous can turn out too tight to "
    "take a crayon.\n\nAbove is our illustration of that step. It is not a photograph of "
    "anybody’s desk, and the drawings on those sheets are not pages from the book.\n\nAll "
    "Things Bahamian, Lower Elementary: 83 pages, ages 5 to 9, grades 1 to 3, across seven "
    "sections — Bahamian National Symbols, Our Beautiful Islands, Historic Places and "
    "Landmarks, Life in Our Bahamian Seas, Junkanoo, Fruits of The Bahamas, and My "
    "Bahamas.\n\nLower: " + ATBL + "\nUpper: " + ATBU),
  ig=tail("Before a colouring book is a colouring book, it’s a stack of paper. 📄✏️\n\nA "
    "proof pass is where the drawings stop being files and get printed, laid out and looked "
    "at again at the size a child will actually colour them.\n\nIt matters more for a "
    "colouring book than for most books, because the thing being judged is the line itself. "
    "A line that reads beautifully on a screen can close up, thicken or go muddy once it’s "
    "ink on paper — and a shape that looked generous can turn out too tight to take a "
    "crayon.\n\nAbove is our illustration of that step. Not a photograph of anybody’s desk, "
    "and those aren’t pages from the book.\n\nAll Things Bahamian, Lower Elementary: 83 "
    "pages, ages 5–9, seven sections.\n\nLower: " + ATBL,
    "#AllThingsBahamian #BehindTheScenes #ColouringBook #Bahamas #Publishing "
    "#IndiePublisher #GDSPublications"),
  pin_t='The proof pages',
  pin=tail("A proof pass is where a colouring book’s drawings get printed and looked at again "
    "at the size a child will actually colour them — because a line that reads beautifully "
    "on a screen can close up or go muddy once it is ink on paper. Our illustration of that "
    "step, not a photograph of anybody’s desk.\n\n" + ATBL),
  pin_url=ATBL),
]

if __name__ == '__main__':
    run(S)
