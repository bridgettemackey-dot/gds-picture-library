# -*- coding: utf-8 -*-
"""Week 70: Thu 31 Dec 2026 - Sun 3 Jan 2027. Six slots over four days.
NO COLLAGE DAYS. This week is built to social-dashboard/image-style-guide.md,
which CLAUDE.md makes binding on anything that schedules posts, and which
overrides this Routine's older brief where the two disagree:

  - The brief asked for TWO COLLAGE DAYS. The guide forbids four-panel collages
    outright (section 3): in a 1080x1620 frame each panel is about 540px, which
    is thumbnail size. Six single images instead.
  - No image may run again within 60 days (section 4). 164 distinct images went
    out in the last 60 days against a library of 161, so almost nothing was free.
  - A master must be at least 1600px on the short side (section 1). Of the 33
    images that were free, only FIVE passed, because every picture this pipeline
    had ever uploaded was downsampled to 1536x2304 - 64px under the rule.

Those five are real book material, and the guide asks for real material anyway
(section 6: at least two in five posts). Four of the six slots use it: two
covers, a real page and the activity book's title page. That also satisfies
section 6a, which wants at least every other Pinterest pin to show the actual
book with a "See inside" band - four of six do, and the band is laid on in
Cloudinary so the words stay sharp.

BOOK FAMILY ROTATION (section 5): All Things Bahamian on Thursday, The Girl and
The Whale on Friday and Saturday, All Things Bahamian on Sunday. No family runs
more than two days together.

NEW PICTURES: only two, and neither is a desk scene or a sea backdrop, because
with a batch of two the guide's one-in-six and one-in-three caps allow neither.

PINTEREST COPY IS WRITTEN FOR AN INTERNATIONAL PARENT OR GRANDPARENT (section
6b), not for a Bahamian reader: what it is and the ages first, search words,
Bahamian terms explained, ending "See inside on Amazon." Facebook and Instagram
stay Bahamian-facing.

NEW YEAR: the span holds New Year's Eve and New Year's Day and may mark the turn
warmly and briefly. No price, discount, code, deadline or shipping claim, and no
"new year, new you" aimed at children or parents. Thursday is Classroom and
Library while schools are on holiday, so it is written about a library that is
open, not a class sitting in a room.

Every catalogued alt below was substituted from images.json by patch70.py.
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
 # Thu 31 Dec — slot 174 — pillar 6 Classroom & Library — ATB Lower — NEW
 dict(day='2026-12-31', base=14, pid='gds/atb-lower/the-library-reading-corner-20261231-v2',
  pad=True, board=B_LI, anna_absent=True,
  alt="The children's corner of a small Bahamian public library on a quiet late afternoon, with nobody in the room. Low open shelves hold picture books face out in bright solid colours with blank covers. A round woven rug and four small painted chairs stand around a low table, and a tall louvred window throws long bars of warm light across the tiled floor. A ceiling fan turns above, a potted palm stands in one corner, and a framed print of a yellow hibiscus hangs on the end wall.",
  fb=tail("A library stays open when the school does not.\n\nThe holidays are the stretch "
    "when a child reads what they choose rather than what they are set, and a public "
    "library corner is where that happens — a rug, a few small chairs, and shelves low "
    "enough to reach without asking.\n\nAbove is our illustration of one. It is not a "
    "photograph of a particular library.\n\nAll Things Bahamian was made for exactly that "
    "shelf: a cultural colouring book a child can sit down with on their own. The Lower "
    "Elementary edition runs 83 pages for ages 5 to 9, grades 1 to 3, through seven "
    "sections — Bahamian National Symbols, Our Beautiful Islands, Historic Places and "
    "Landmarks, Life in Our Bahamian Seas, Junkanoo, Fruits of The Bahamas, and My "
    "Bahamas.\n\nIf your library or school would like copies, write to us.\n\nLower: "
    + ATBL + "\nUpper: " + ATBU),
  ig=tail("A library stays open when the school does not. 📚\n\nThe holidays are the "
    "stretch when a child reads what they choose rather than what they are set — a rug, a "
    "few small chairs, and shelves low enough to reach without asking.\n\nAbove is our "
    "illustration of one, not a photograph of a particular library.\n\nAll Things Bahamian "
    "was made for exactly that shelf. The Lower Elementary edition is 83 pages, ages 5–9, "
    "across seven sections — national symbols, our islands, historic places, life in our "
    "seas, Junkanoo, fruits, and My Bahamas.\n\nLower: " + ATBL,
    "#AllThingsBahamian #Bahamas #ColouringBook #LibraryLife #ReadingForKids "
    "#PrimarySchool #GDSPublications"),
  pin_t='Caribbean coloring book for kids ages 5-9 — islands, sea life and Junkanoo',
  pin=tail("All Things Bahamian is a cultural coloring book for children aged 5 to 9, 83 "
    "pages to colour across seven sections: national symbols, the islands, historic places, "
    "sea life, Junkanoo, fruits and My Bahamas. Junkanoo is the Bahamian street parade of "
    "drums, cowbells and huge feathered costumes.\n\nAbove is our illustration of a "
    "children's library corner in The Bahamas.\n\nSee inside on Amazon.\n\n" + ATBL),
  pin_url=ATBL),

 # Fri 1 Jan — slot 175 — pillar 0 Book World — The Girl and The Whale — REAL COVER
 dict(day='2027-01-01', base=14, pid='gds/girl-whale/cover-20260825',
  pad=True, board=B_READ, see_inside=True,
  alt="The cover of The Girl and The Whale. Anna, a girl of about thirteen with deep chocolate-brown skin and long black hair rides astride an enormous humpback whale whose body is a deep purple starfield scattered with stars, flying through the night sky above a moonlit island coast. She wears a floral sundress. The book's title runs across the top and the author's name sits near the foot.",
  fb=tail("Some stories begin with a sound nobody else can hear.\n\nAnna is on a beach in "
    "Hawaii when she hears whale song and follows it down to the docks. The docks are "
    "empty. An old fisherman tells her she is hallucinating — and then tells her the story "
    "of the Cosmic Theseus Finback, the largest humpback in the world, and hands her "
    "Hawaii's Book of Legends.\n\nAbove is the cover of the book itself, not an "
    "illustration we made to go beside it.\n\nThe Girl and The Whale is a children's "
    "reader, ages 6 to 12, grades 1 to 6, published from Nassau by GDS "
    "Publications.\n\nWhatever this year turns out to hold, it can hold a few books. This "
    "is one of ours.\n\nReader: " + GW + "\nActivity book: " + GWA),
  ig=tail("Some stories begin with a sound nobody else can hear. 🐋\n\nAnna is on a beach "
    "in Hawaii when she hears whale song and follows it down to the docks. They're empty. "
    "An old fisherman tells her she's hallucinating — then tells her about the Cosmic "
    "Theseus Finback, the largest humpback in the world, and hands her Hawaii's Book of "
    "Legends.\n\nAbove is the cover of the book itself, not something we drew to go beside "
    "it.\n\nA children's reader, ages 6–12. Published from Nassau.\n\nWhatever this year "
    "holds, it can hold a few books.\n\nReader: " + GW,
    "#TheGirlAndTheWhale #ChildrensBooks #Humpback #OceanStories #ReadingForKids "
    "#IslandStories #GDSPublications"),
  pin_t='Children\u2019s book about a humpback whale — island story for ages 6-12',
  pin=tail("The Girl and The Whale is a children's reader for ages 6 to 12. A girl hears "
    "whale song on the beach, follows it, and meets the whale of an island legend.\n\nAbove "
    "is the book's cover. There is a matching coloring and activity book with 40 activity "
    "pages.\n\nSee inside on Amazon.\n\n" + GW),
  pin_url=GW),

 # Sat 2 Jan — slot 176 — pillar 1 Behind the Scenes — The Girl and The Whale — REAL PAGE
 dict(day='2027-01-02', base=14, pid='gds/girl-whale/page20-riding-the-whale-20260826',
  pad=True, board=B_READ, see_inside=True,
  alt="Page 20 of The Girl and The Whale. Anna, a girl of about thirteen with deep chocolate-brown skin and long black hair sits astride a glowing purple starfield whale as it flies through a starry night sky above a green island, the lights of a town small below. She wears a floral sundress and looks up and ahead. The page number sits in the lower corner.",
  fb=tail("Nearly everything we post is ours. This one is not.\n\nAbove is page 20 of The "
    "Girl and The Whale — an actual page out of the book, not an illustration made for "
    "social media. We say that the other way round most weeks, so it is worth saying "
    "plainly when it is the real thing.\n\nIt is the moment the whale lifts Anna onto a "
    "glowing fin and carries her above the mountains, the beaches, the houses and the sea, "
    "and the people below look up and see her.\n\nWhy we draw our own pictures at all: the "
    "book has its pages, and a page pulled out of a story and put on a feed loses the two "
    "pages either side of it. So most of what you see from us stands beside the book "
    "instead of inside it.\n\nAges 6 to 12, grades 1 to 6.\n\nReader: " + GW
    + "\nActivity book: " + GWA),
  ig=tail("Nearly everything we post is ours. This one isn't. ✨\n\nAbove is page 20 of The "
    "Girl and The Whale — an actual page out of the book, not an illustration made for "
    "social media. We say it the other way round most weeks, so it's worth saying plainly "
    "when it's the real thing.\n\nIt's the moment the whale lifts Anna onto a glowing fin "
    "and carries her above the mountains, the beaches and the sea, and the people below "
    "look up and see her.\n\nMost of what we draw stands beside the book rather than "
    "inside it — a page taken out of a story loses the two pages either side of "
    "it.\n\nAges 6–12.\n\nReader: " + GW,
    "#TheGirlAndTheWhale #ChildrensBooks #PictureBook #Humpback #OceanStories "
    "#BahamianPublisher #GDSPublications"),
  pin_t='Inside a children\u2019s ocean story — a girl rides a glowing humpback whale',
  pin=tail("Ages 6 to 12 \u2014 inside an island story about a girl who follows whale song "
    "out to the docks. This is page 20 of The Girl and The Whale. The whale of the legend lifts the girl onto a glowing fin and carries her above "
    "the island while the people below look up.\n\nThis is page 20 of the book itself, not "
    "an illustration made for social media.\n\nSee inside on Amazon.\n\n" + GW),
  pin_url=GW),

 # Sat 2 Jan — slot 177 — pillar 2 Reader Engagement — G&W activity — REAL TITLE PAGE
 dict(day='2027-01-02', base=19, pid='gds/girl-whale-activity/title-page-20260826',
  pad=True, board=B_COLOR, see_inside=True, anna_absent=True,
  alt="The title page of The Girl and The Whale Coloring and Activity Book, with a whale outline to colour.",
  fb=tail("Here is a small question to start the year with.\n\nAbove is the title page of "
    "The Girl and The Whale Coloring and Activity Book — the real one, the first thing a "
    "child opens to. There is a whale outline on it waiting for colour.\n\nSo: what colour "
    "is a whale that glows?\n\nIn the book, the Cosmic Theseus Finback's fins glow a cosmic "
    "purple and shine brighter than all the stars in the sky combined. That is what the "
    "story says. It is not what a child has to draw.\n\nWe have seen the argument made for "
    "blue, for green, for gold and once, memorably, for pink. Tell us what you would reach "
    "for first.\n\n40 pages, ages 6 to 12, grades 1 to 6. A word search, a code to crack, "
    "an acrostic, a dot-to-dot Finback, bookmarks and a certificate at the end.\n\nActivity "
    "book: " + GWA + "\nReader: " + GW),
  ig=tail("Here's a small question to start the year with. 🎨\n\nAbove is the title page of "
    "The Girl and The Whale Coloring and Activity Book — the real one, the first thing a "
    "child opens to, with a whale outline waiting for colour.\n\nSo: what colour is a whale "
    "that glows?\n\nIn the book the Cosmic Theseus Finback's fins glow a cosmic purple and "
    "shine brighter than all the stars in the sky combined. That's what the story says. "
    "It's not what a child has to draw.\n\nWe've seen the case made for blue, for green, "
    "for gold and once for pink. What would you reach for first?\n\n40 pages, ages "
    "6–12.\n\nActivity book: " + GWA,
    "#TheGirlAndTheWhale #ActivityBook #ColouringBook #KidsActivities #Humpback "
    "#LearnThroughPlay #GDSPublications"),
  pin_t='Ocean animal coloring pages for kids — 40 activity pages, ages 6-12',
  pin=tail("The Girl and The Whale Coloring and Activity Book is 40 activity pages for "
    "children aged 6 to 12: coloring pages, a word search, a code to crack, a dot-to-dot "
    "whale, bookmarks and a certificate.\n\nAbove is the book's own title page, with a "
    "whale outline waiting for colour.\n\nSee inside on Amazon.\n\n" + GWA),
  pin_url=GWA),

 # Sun 3 Jan — slot 178 — pillar 3 Promo/CTA — ATB Lower — REAL COVER
 dict(day='2027-01-03', base=14, pid='gds/atb-lower/cover-20260915',
  pad=True, board=B_COLOR, see_inside=True, anna_absent=True,
  alt="The cover of All Things Bahamian: My First Cultural Coloring Book — three young Bahamian children at a beach table holding crayons and showing a half-finished colouring page, with a flamingo, a sailing boat and pastel harbour houses behind them.",
  fb=tail("Two editions, one set of pictures, two different jobs.\n\nAbove is the cover of "
    "All Things Bahamian, Lower Elementary — the book itself, not our drawing of it.\n\n"
    "LOWER ELEMENTARY. 83 pages, ages 5 to 9, grades 1 to 3. It adds a Colouring Tips page "
    "and simpler design activities.\n\nUPPER ELEMENTARY. 109 pages, ages 9 to 12, grades 4 "
    "to 6. It adds Key Settlements and Communities — five named communities per island — "
    "and EXPLORE MORE! pages of written-response questions.\n\nThe artwork in them is the "
    "SAME. Both run through Bahamian National Symbols, Our Beautiful Islands, Historic "
    "Places and Landmarks, Life in Our Bahamian Seas, Junkanoo, Fruits of The Bahamas, and "
    "My Bahamas.\n\nSo a class of seven-year-olds and a class of eleven-year-olds can "
    "colour the same page and be asked different things about it.\n\nLower: " + ATBL
    + "\nUpper: " + ATBU),
  ig=tail("Two editions, one set of pictures, two different jobs. 🇧🇸\n\nAbove is the cover "
    "of All Things Bahamian, Lower Elementary — the book itself, not our drawing of "
    "it.\n\nLOWER: 83 pages, ages 5–9, with a Colouring Tips page and simpler design "
    "activities.\n\nUPPER: 109 pages, ages 9–12, with Key Settlements and Communities and "
    "EXPLORE MORE! written-response questions.\n\nThe artwork is the SAME in both. Seven "
    "sections: national symbols, our islands, historic places, life in our seas, Junkanoo, "
    "fruits, and My Bahamas.\n\nSo a class of seven-year-olds and a class of eleven-year-"
    "olds can colour the same page and be asked different things about it.\n\nLower: "
    + ATBL + "\nUpper: " + ATBU,
    "#AllThingsBahamian #Bahamas #ColouringBook #BahamianCulture #PrimarySchool "
    "#Teachers #GDSPublications"),
  pin_t='Caribbean coloring book for kids 5-9 — a gift for grandchildren',
  pin=tail("A Caribbean coloring book for ages 5 to 9, and a quiet gift for a grandchild. "
    "All Things Bahamian runs 83 pages across seven sections: national symbols, the islands, historic places, sea life, "
    "Junkanoo, fruits and My Bahamas. Junkanoo is the Bahamian street parade of drums, "
    "cowbells and tall feathered costumes.\n\nA gift for a grandchild who likes "
    "coloring, the sea, or somewhere warm.\n\nSee inside on Amazon.\n\n" + ATBL),
  pin_url=ATBL),

 # Sun 3 Jan — slot 179 — pillar 4 Activity Spotlight — ATB Lower — NEW
 dict(day='2027-01-03', base=19, pid='gds/atb-lower/the-straw-plaiter-20270103-v2',
  pad=True, board=B_CULT, anna_absent=True,
  alt="A grandmother at her stall in a Bahamian straw market, mid-morning, working a long plait of pale straw through her hands. She wears a bright printed dress and a straw hat and looks down at the work with a half smile. The stall is hung with finished straw work — baskets, wide-brimmed hats, woven bags and mats — in shades from cream to honey brown, some banded with bright colour. Two children stand watching her hands, one up on tiptoe.",
  fb=tail("The last section of All Things Bahamian is called My Bahamas, and it does not "
    "hand a child a picture. It asks them to draw, design and celebrate their own.\n\nThat "
    "is a harder page than it looks. It is easy to colour someone else's flamingo. It is "
    "harder to decide what belongs on a page about where you are from.\n\nAbove is our "
    "illustration of one thing that might: a grandmother plaiting straw at her stall, with "
    "two children watching her hands. Straw work is one of the oldest crafts still made and "
    "sold in The Bahamas, and the plait comes before the basket, the hat and the bag.\n\n"
    "It is our picture, not a page from the book.\n\nSo if a child you know were filling in "
    "that page — what would you want them to put on it?\n\nLower Elementary: 83 pages, ages "
    "5 to 9, grades 1 to 3. Upper Elementary: 109 pages, ages 9 to 12.\n\nLower: " + ATBL
    + "\nUpper: " + ATBU),
  ig=tail("The last section of All Things Bahamian is called My Bahamas, and it doesn't "
    "hand a child a picture. It asks them to draw, design and celebrate their own. 🧺\n\n"
    "That's a harder page than it looks. It's easy to colour someone else's flamingo. It's "
    "harder to decide what belongs on a page about where you're from.\n\nAbove is our "
    "illustration of one thing that might: a grandmother plaiting straw at her stall, two "
    "children watching her hands. Straw work is one of the oldest crafts still made and "
    "sold here, and the plait comes before the basket, the hat and the bag.\n\nOur picture, "
    "not a page from the book.\n\nIf a child you know were filling in that page — what "
    "would you want on it?\n\nLower: " + ATBL,
    "#AllThingsBahamian #StrawMarket #Bahamas #BahamianCulture #ColouringBook "
    "#IslandCraft #GDSPublications"),
  pin_t='Bahamian straw market — Caribbean culture coloring book for kids 5-9',
  pin=tail("Ages 5 to 9. The last section of All Things Bahamian does not hand a child a "
    "picture \u2014 it asks them to draw their own Bahamas.\n\nAbove is our illustration "
    "of a grandmother plaiting straw at her market stall while two children watch. Straw "
    "plaiting is one of the oldest crafts still made and sold in the islands — the plait "
    "comes before the basket, the hat and the bag.\n\nSee inside on Amazon.\n\n" + ATBL),
  pin_url=ATBL),
]

if __name__ == '__main__':
    run(S)
