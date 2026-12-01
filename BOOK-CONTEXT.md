# What is actually in the books

Read this before writing an image prompt or a caption. Every detail below comes from
the published book, not from memory. Where the books disagree with each other, the
disagreement is noted rather than resolved silently.

Source: the "GDS Readers and Activities" folder in Bridge's Google Drive, read
2026-09-14. Four of the six books are transcribed here. The two All Things Bahamian
interiors are image-only PDFs with no text layer and are NOT covered — see the gap
at the end.

---

## THE GIRL AND THE WHALE (reader)

Story by Zhané Mackey. GDS Reading Series, Level 3.

**Audience:** market it as ages 6–12, grades 1–6, which is what the activity book's
own title page says and what Bridge confirmed on 2026-09-14. The reader's title page
says "Level 3 Reader | Grades 2-3 | Ages 7-9" — that is the outlier, do not quote it.

### People

| Who | What the book says |
|---|---|
| **Anna Lelani Mahoe** | The full name, used by her mother when she is in trouble. "Chocolate-brown skin. Her hair was darker than the stripes on a zebra." Depicted 12–15 (standing rule). **Never write her description from memory — paste `ANNA` from `sched/characters.py` into the prompt.** |
| **Mr. Hooker** | "One of the greatest fishermen in Hawaii", knows many island stories. Tells Anna the legend and gives her the book. |
| **Kelani** | Anna's mother. Sceptical — "You do not think anything is real," Gran Gran tells her. |
| **Gran Gran** | Kelani's mother. Covers for Anna with the mahi-mahi story. |
| **The Cosmic Theseus Finback** | FEMALE — "her fins glowed a cosmic purple". The largest humpback in the world. Took a comet strike to save every sea creature. Her fins "shone brighter than all the stars in the sky combined". |

### The story, in order

1. Anna hears whale song on the beach and follows it to the docks.
2. The docks are empty. Mr. Hooker says she is hallucinating, then mentions the legend.
3. He tells her the Cosmic Finback story and gives her **Hawaii's Book of Legends**.
4. Instruction: do the dance **by the rocks at the edge of the coral reef, at sunset**.
5. Kelani questions where she has been; Gran Gran covers for her.
6. Anna dances at the reef as the sun goes down — "the sky glowed coral and gold".
   Nothing happens. She gives up.
7. A purple glow. The whale appears. Anna screams and falls backwards.
8. The whale lifts her onto a glowing fin and carries her "above the mountains,
   beaches, houses, and sea". The people of Hawaii look up and see her.
9. Kelani and Gran Gran see the light from the window.
10. The whale lands her, then "turned into stardust and floated into the sky".
11. Kelani shouts her full name. Anna admits she wanted her mother to be proud.
    The three of them gaze at the stars.

**Lesson:** "If you believe in something enough, it will come true!"

### Scenes not yet used in any post

The empty docks · Mr. Hooker telling the legend · Hawaii's Book of Legends on a rock ·
the comet striking Cosmic · Gran Gran and the mahi-mahi cover story · the whale
dissolving into stardust · the three of them under the stars afterwards.

### Words to Know
legend · cosmic · comet · hallucinating · mesmerised · sacrifice

---

## SETTING: THE GIRL AND THE WHALE IS HAWAII. EVERYTHING ELSE IS THE BAHAMAS.

Bridge, 1 December 2026:

> "Note the setting for The Girl and The Whale is Hawaii. This is different from
> the Bahamian themed books. Both sets of images should be kept separate. Since
> both settings are island themed we can include water in some 75% of all images
> posted."

She said this after noticing the library had started to look repetitive. The audit
that followed found the cause: SIX Girl and The Whale pictures carried Bahamian
props - a queen conch in five of them, a "cay" in two - and only 30% of the Hawaii
pictures carried any Hawaiian marker at all. The other 70% were generic "island".
The queen conch is a BAHAMIAN NATIONAL SYMBOL and must never appear in this book.

Hawaii: volcanic ridged mountains, black basalt and lava at the shore, water going
deep blue quickly, plumeria, hibiscus, ti, monstera, taro, OUTRIGGER CANOES.
The Bahamas: low flat pale limestone and ironshore, wide turquoise flats, sea grape,
casuarina, SLOOPS, conch, Junkanoo, straw work.

The prompt blocks are `HAWAII` and `BAHAMAS` in `sched/characters.py`, selected by
slug in `SETTING`; `sched/imagegen.py` pastes the right one automatically, and
`sched/verify.py` refuses a Girl and The Whale picture whose alt carries a Bahamian
prop. Do not rely on remembering this.

THE SIX EXISTING ONES ARE NOT BEING FIXED. Bridge, 1 Dec 2026: "no need to fix
hawaii images, just keep a note moving forward." They stay published and stay in
the library exactly as they are:

  book-of-legends-on-the-reef-20261001    conch
  designing-the-finback-20261010          conch
  choosing-the-pages-20261104             conch
  create-your-own-island-legend-20261124  conch, cay
  the-whale-far-offshore-20261127         cay
  the-worn-down-pencils-20261129          conch

This is a decision not to spend effort on them, NOT a decision that the prop is
acceptable. Do not reuse one in a new post - that would republish the error - and
do not edit an alt to get the check to pass: the alt is an accurate description of
what the picture shows, and a wrong alt is worse than a wrong prop. The list lives
in `verify.py` as `_HAWAII_LEGACY` and nothing is ever added to it; a NEW picture
with this fault gets regenerated.

WATER: about 75% of posted images should show water. Measured 1 Dec 2026 at 70%
across the library and 78% across November, so this is a target to keep hitting
rather than a change of direction. An interior or a close-up without water is fine
as the one in four.

---

## THE GIRL AND THE WHALE COLORING & ACTIVITY BOOK

Ages 6–12, grades 1–6. 40 pages.

**Colouring pages:** Anna Hears a Song · A Story at the Docks · The Dance at Sunset ·
The Legend Appears · Anna's Cosmic Ride.

**Activities worth a post:** Listen Like Anna (sit quietly one minute, note four
sounds) · Cosmic Word Search · Crack the Cosmic Code (answer: BELIEVE IN WONDER) ·
Design Anna's Celebration Dress · Coral Reef I-Spy (6 shells, 5 starfish, 4 fish,
3 crabs, 2 sea turtles, 1 tiny legend book) · Label the Humpback Whale · Connect the
Cosmic Finback 1–30 · Design Your Own Cosmic Finback · Create Anna's Island Route
(HOME – DOCKS – CORAL REEF – HOME) · Anna's Feelings · Draw the Family Under the
Stars · Believe Acrostic · Create Your Own Island Legend · Postcard from Hawaii ·
Legend and Reality sorting · Cosmic Bookmarks · certificate.

**Whale facts the book teaches** (safe to use in captions): humpbacks are mammals,
not fish; they breathe air through a blowhole, not gills; the tail is a **fluke**;
whale song travels through water; humpbacks are much larger than dolphins.

---

## GOING TO THE REGATTA (reader)

By Bridgette Skeete-Mackey. GDS Reading Series, Family Reader, ages 5–15.
A TRUE family account illustrated with REAL FAMILY PHOTOGRAPHS.

> **NEVER extract an image from this book.** Nicholas is photographed directly;
> Nicole and Zhané appear in the gallery pages. Use generated illustration and the
> one catalogued colouring page only. This is Rule 1 and it has no exceptions.

### The family
Nicholas · his mother **Nicole** · his sister **Zhané** · Aunties Sharon, Anna and
Angela · **Uncle Dennis** (lives in Boynton Beach, Florida) · cousins **Anthony** and
**Rashaan** · **Aunty Monique "Aunty Nickie"**, 60, Chief Social Worker on Long
Island — she and Nicholas share a nickname, so the family calls them **Big Nick and
Little Nick**. **Aunty Paula** lived in Deadman's Cay with her husband and three
daughters; she did not come on this trip. Grandmother **Dourilease Gray-Skeete**,
raised in Simms by **Typheus** (farmer and fisherman) and **Edla** (homemaker).
Uncle Chesley and Uncle Dennis and Aunty Sharon were born and raised on Long Island.

### The five days
- **Planning.** Tickets bought in January; June flights from Nassau fill fast. Some
  travellers fly to Exuma and continue by ferry.
- **Thursday.** Land at Stella Maris, North Long Island. Four-bedroom house
  overlooking the Atlantic; a rocky path past the backyard leads to the **nature
  bath**, a clear natural pool. Lunch at **Green Leaf**, run by a husband-and-wife
  team. Then the long drive to **Salt Pond** in Central Long Island: food vendors,
  craft and merchandise stalls, racing sloops, private boats carrying spectators,
  Bahamian artists on stage in the evening.
- **Friday.** Nicole and her sisters walk Stella Maris at dawn. Friday soup at Green
  Leaf and a freshly opened coconut. A cousin runs a **hoop-la table** at the
  regatta; Nicholas wins nothing.
- **Saturday.** The nature bath before breakfast — Auntie Sharon stays near the steps,
  unsure about going further. Then **chicken souse** with pepper, lime and allspice,
  and **johnny cake**, "crisp outside, soft inside, and spread with butter". The pan
  is empty before breakfast ends. Final regatta night: results and prizes, music and
  dancing. The drive home after midnight with the fuel gauge dropping — they reach
  the house **with one bar remaining**.
- **Sunday.** Worship at **Beulah Baptist Church, Simms**. Dinner: peas and rice,
  baked chicken, fried fish, plantains, potato salad. Dessert planned, nobody had room.
- **Monday.** Home from **Stella Maris airport** — the only one operating, because
  Deadman's Cay airport was being renovated.

### Regatta history
First recorded organised race at **Deadman's Cay, 1868**. Racing near Salt Pond from
**1967**, when the schools inspector and others began racing; an American businessman
watching offered a trophy, and a three-day event followed. From **1969** Long Island
descendants in New Providence raised money for prizes. **August 1973**: the Long
Islanders Association formed, working on education, recreation, medical assistance
and support for Long Island families.

**Lesson:** "A regatta is more than a race. It is a homecoming where history, family,
and island life meet."

### Places named in the photo gallery (generated illustration only)
Rainbow over the Atlantic · sunrise over the Atlantic · **pink sand at Deals Beach** ·
flags over the regatta grounds · colourful vendor buildings · **Cape Santa Maria** ·
starfish beneath the water · a Long Island church.

### Words to Know
archipelago · descendant · hospitality · regatta · sloop · tradition

---

## GOING TO THE REGATTA COLORING & ACTIVITY BOOK

Ages 6–12, grades 1–6. 40 pages.

### THE SLOOP — GET THIS RIGHT
The book teaches the **C1 class**: **one large mainsail and NO JIB**, one mast, boom,
hull, bow. A generated "Bahamian sloop" came back as a two-masted yacht on 2026-09-06.
Say explicitly: one mast set well forward, one enormous triangular mainsail, no
second sail, a boom running well past the stern, a shallow wooden hull, and a long
pry board out over the windward side. Then LOOK at what comes back.

**Colouring pages:** Nicholas Sees the Sloops · The C1 Sloop Race · Family at the
Regatta · The Nature Bath.

**Activities:** Parts of a C1 Racing Sloop · Decorate the C1 Mainsail · Long Island
Word Search · Crack the Regatta Code (answer: FAMILY TIES US TOGETHER) · Nicholas's
Long Island Route (Cape Santa Maria, Stella Maris, Simms, Salt Pond, Deadman's Cay,
Dean's Blue Hole, South End — "simplified map, not to scale") · My Family Connections ·
Family Roots and Roles · Regatta I-Spy (6 shells, 5 stars, 4 fish, 3 small sloops) ·
Design a Regatta Flag · Nature Pool Observer · Island Compass Challenge · Plan an
Island Meal · Island Food Scramble (fish, coconut, pears, rice, peas) · A Future
Dean's Blue Hole Adventure · postcard · acrostic · bookmarks · certificate.

**The cross-sell, in the book's own words:** the family never reached Dean's Blue
Hole, and the reader sends readers to this book to imagine what Nicholas "might
notice, learn, and remember when he finally gets there".

---

## ALL THINGS BAHAMIAN — both editions

Read 2026-09-15 from the Sample Editions (20 pages each) rendered page by page and
looked at. The sample is a selection from each full book, and each page carries its
real page number from the full edition, so the structure below is the published one.

### THE MOST IMPORTANT FACT: THE TWO BOOKS SHARE THEIR ARTWORK

Same seven sections in the same order, and — on every page checked — **the same
colouring illustrations**. Eleuthera's Glass Window Bridge is page 25 in Upper and
page 17 in Lower, identical drawing. Queen Conch: page 63 and page 41. Boxing Day
Junkanoo Parade: page 86 and page 63. The Historic Places opener and the closing
"Proud to be Bahamian!" page are identical too.

What actually differs is the WRITTEN work around the pictures:

| | Upper Elementary | Lower Elementary |
|---|---|---|
| Pages | 109 | 83 |
| Cover says | AGES 9-12 · GRADES 4-6 | AGES 6-9 · GRADES 1-3 |
| Extra pages | "Key Settlements and Communities" — five named communities per island with a line of description each, and "EXPLORE MORE!" pages of three written-response questions | "Colouring Tips", and simpler design activities such as "Design Your Own Junkanoo Costume" |

**So never write that a page is exclusive to one edition.** "A real page from All
Things Bahamian: Upper Elementary" is true, but the same picture is in the Lower book.
Say what the page shows and name the edition you are selling; do not claim uniqueness.

The two editions remain NOT interchangeable on audience and written content — six
years separate them — but that difference lives in the text, not the art.

**AUDIENCE — SETTLED 25 OCTOBER 2026.** Bridge: "Use 5-9 for ATB Lower going
forward." So the Lower edition is marketed as **AGES 5-9, GRADES 1-3**, and that is
what captions and picture-library bands carry. The printed cover reads AGES 6-9 and
some older captions said 5-8; neither is the band to use. The Upper cover reads
AGES 9-12, which matches how it is marketed, so Upper is unaffected.

Do not re-open this and do not quietly fall back to giving grades only — that was a
dodge while the question was open, and the question is closed.

### The seven sections
1. **Bahamian National Symbols** (Upper 1-8, Lower 1-7) — flag, coat of arms, national
   tree, national flower, national bird, national fish.
2. **Our Beautiful Islands** (Upper 9-49, Lower 8-28) — maps and island scenes.
3. **Historic Places and Landmarks** (Upper 50-59, Lower 29-37) — forts, monuments,
   lighthouses.
4. **Life in Our Bahamian Seas** (Upper 60-75, Lower 38-52) — reefs, conch, turtles,
   sharks, fish.
5. **Junkanoo: Music, Movement and Mas** (Upper 76-87, Lower 53-63).
6. **Fruits of The Bahamas** (Upper 88-104, Lower 64-79) — where each fruit grows and
   when it is in season.
7. **My Bahamas** (Upper 105-109, Lower 80-83) — draw, design, celebrate.

### Pages seen, described from the page itself

**The covers (full colour, not line art).** Upper: four Bahamian children about ten to
thirteen — a boy with binoculars, a girl holding an open map, a girl with a pencil and
notebook, a boy holding a cup of coloured pencils — against turquoise water, cays, a
lighthouse, a sailing boat, a flamingo, a conch and a pineapple. Lower: three younger
children, about six to nine, at a beach table holding crayons, showing a half-finished
colouring page; flamingo, sailboat, pastel harbour houses, pineapple and conch around
them. **Neither cover is catalogued in Cloudinary yet. Both are strong assets.**

**Map of The Bahamas** (Upper p10). A real, correctly labelled line map of the whole
archipelago: Grand Cay, West and East Grand Bahama, Freeport, North/Central/South
Abaco, Green Turtle Cay, Hope Town, Moore's Island, Berry Islands, Bimini, Spanish
Wells, Harbour Island, North/Central/South Eleuthera, New Providence, North/Central/
South Andros, Mangrove Cay, Black Point, Exumas, Cat Island, San Salvador, Rum Cay,
Long Island, Crooked Island, Acklins, Ragged Island, Mayaguana, Inagua. Mercator note,
north arrow, scale bar in km and miles. **This is the Bahamas map asset.** Rule 3
forbids generating a map; this one is real and correct, so use it.

**Eleuthera** (Upper p25 / Lower p17). The Glass Window Bridge from above: a narrow
road on a thin ribbon of rock with a single car on it, dark choppy Atlantic on one
side and calm banks on the other. Caption: "At the Glass Window Bridge, the Atlantic
Ocean and the calm Bight of Eleuthera lie on opposite sides of a narrow strip of rock."

> **HOW TO DRAW IT — BRIDGE, 19 NOVEMBER 2026.** Two corrections, both about the
> CALM side, both made after seeing drafts:
>
> 1. *"On the calm side there aren't so many rocks. Instead its calm ocean that
>    extends as far as the eye can see; similar to the rough side which extends as
>    far as the eye can see."* It is NOT a shallow rocky bay. Both sides are open
>    ocean running to the SAME horizon. The land is only the thin ribbon the road
>    sits on.
> 2. *"The shore line is not in plain sight. The ocean is continuous but one side is
>    rough while the other is calm."* So NO beach, NO sandbank, NO pale shallow
>    shelf and NO visible sea floor on the calm side — and therefore no caustic
>    light patterns, which is what kept producing a shoreline. The colour comes
>    from the water itself, turquoise deepening to blue.
>
> The ONE difference between the two seas is their state. This is also the one
> place in the whole library where rough water is correct (SOCIAL-RUNBOOK rule 4),
> and the calm half still has to MOVE: a long low swell, ripple sets, and foam
> lapping the rock the whole way along.

**The Bahamian Flag** (Upper p2). The flag on a pole, three bands with the triangle at
the hoist. Fact: "Our flag uses aquamarine, gold and black."

**The Queen's Staircase** (Upper p51). A family of four on the steps — a woman in a
tiered dress with a shoulder bag, a man in a floral shirt, a girl and a boy between
them, all turned back toward the viewer, with the cut limestone walls and ferns rising
either side. Fact: "also called the 66 Steps."

**Queen Conch** (Upper p63 / Lower p41). A single large queen conch on the sea floor
with the animal's foot and eyestalks out of the shell, sea grass and small corals
around it. Fact: "A queen conch carries its strong shell wherever it goes."

**Boxing Day Junkanoo Parade** (Upper p86 / Lower p63). A rush on Bay Street: a lead
dancer in a huge fanned headdress mid-stride, drummers, cowbell shakers and horn
players behind, a crowd along the balconied buildings and street lamps either side.
Fact: "Junkanoo fills Bay Street with music, movement and colour." This is almost
certainly the page catalogued as `page-junkanoo-rush-20260830`.

**Eleuthera Pineapple** (Upper p101). A whole pineapple growing in its plant with a
cut half beside it. Facts: "Eleuthera is famous for its sweet Sugar Loaf pineapples.
Where it grows: sunny, rocky red-soil fields in Eleuthera. In season: late spring to
early summer (May-June)."

**Fruits of The Bahamas opener** (Upper p88). Two children behind a big basket holding
a mango, a pineapple, a soursop, a halved coconut, a sugar apple and grapes.

**Proud to be Bahamian!** (Upper p108 / Lower p83). Nine children of mixed ages on a
beach, all waving, two holding Bahamian flags, palms and sea behind.

**Design Your Own Junkanoo Costume** (Lower p82). A blank child figure in a plain
costume base with a collar and headband, four empty geometric shapes around it to fill
in. Tip: "Junkanoo artists build costumes with cardboard, paste and colourful crepe
paper."

**Section openers** each show four thumbnails of that section's artwork with an ABOUT
THIS SECTION box.

### Written material worth a post
- Upper's EXPLORE MORE questions, e.g. "Explain how music, movement and costume design
  work together during a rush-out", "Explain how rainfall, soil and island location
  might affect a fruit harvest."
- Upper's settlement pages, e.g. Eleuthera: Governor's Harbour (administrative, historic
  homes), Gregory Town (pineapple farming and the annual Pineapple Festival), Rock
  Sound (Ocean Hole), Tarpum Bay (fishing traditions), Hatchet Bay (protected harbour).

### Children in these books
Children appear drawn on many pages — the covers, the Queen's Staircase, the fruit
basket, the Junkanoo parade, "Proud to be Bahamian!". These are ILLUSTRATIONS, not
photographs, so Rule 1 does not restrict them. Rule 1 is about photographs of the
family's own children.

## THE RULE THIS DOCUMENT EXISTS TO ENFORCE

On 2026-09-13 a caption described "plates being carried carefully" and "the person
turning round to call someone" on a page where nobody carries a plate and everyone is
posed facing forward. The alt text said "children carrying plates of food"; there is
one child and he is holding a flag. Both were invented from the filename
"page-island-life".

LOOK AT THE PICTURE. Describe what is in it. Alt text especially — a blind reader has
only that.

---

## INSTAGRAM FAILS INTERMITTENTLY AND NOTHING PREDICTS IT

Recorded 2026-09-15, corrected 2026-09-21.

Three assets have failed on Instagram every time they were tried, on derived and plain
URLs alike — `page-island-life-20260830`, `page-junkanoo-rush-20260830` and
`page-watching-the-race-20260830`, all 564x846 greyscale scans. On 15 Sept that looked
like the explanation, because every Instagram post sourced from an RGB image had
published.

THAT READING IS DISPROVED. On 21 Sept `the-empty-docks-20260921` failed with the same
"media could not be fetched" error. It is a newly generated full-colour illustration,
delivered on a derived c_fill URL as HTTP 200, image/jpeg, mode RGB, 1080x1350, 266,598
bytes, progressive, in under half a second, identical on three requests. The same
picture published fine to Facebook and Pinterest that afternoon.

No measured property — size, colour mode, dimensions, ratio, encoding, latency, URL
form — separates a failing Instagram publish from a succeeding one. Roughly 7 of 30
attempts failed in September. Treat it as intermittent and handle it operationally.

What to do:
- Check for errored posts the morning after every publishing day and re-queue any
  failure into the next free slot, using a different encode of the same crop (`q_85`
  instead of `q_auto:good`) so the bytes differ from the file Meta refused. A hedge,
  not a known fix. Never redesign the pipeline over one failure.
- Keep avoiding the three greyscale originals — their record is 0-for-N. Use the RGB
  replacements: `page-junkanoo-rush-rgb-20260915` (re-rendered from the book
  PDF at 220dpi, genuinely sharper than the scan), `page-island-life-rgb-20260915` and
  `page-watching-the-race-rgb-20260915` (the same scans converted to RGB and upscaled —
  no new detail, but they leave the failing profile).
- For any book page or line art going to Instagram, letterbox onto a faint tint so the
  delivered file stays three-channel: `c_pad,b_rgb:fffef8,w_1080,h_1350,f_jpg,q_85`.
- Check before scheduling: download the URL and confirm the image reports mode RGB.

Better source files would fix this properly. The Junkanoo page is now genuine because
the ATB sample PDF contained it. The island-life and sloop-race pages are not in any PDF
we hold, so they remain upscales; a page export from those two books would improve them.

## IMAGE MODEL

`gpt-image-2.5-sunburst` from 2026-09-15, at Bridge's request. `gpt-image-2.5-flare`
returns HTTP 500 on every attempt and must not be used. 2.5 draws Anna noticeably older
than GPT Image 2 did, so the age instruction has to describe the body, not name a number
— see the ANNA rules in the routine brief.

## THE GLAT WORKBOOKS — NOT ON THE ROSTER YET (2 NOVEMBER 2026)

Bridge, 2 Nov 2026: *"Let's stay on free for now. Once we are done with the GLAT
books we will add those to the roster."*

So: Buffer stays on the free plan, and **nothing GLAT is posted until she says
the books are done.** They are in draft — in `gds-curriculum-context` only the
Grade 6 Mathematics source PDF is present, and the recreated answer keys are
marked drafts until a teacher has checked them. Do not announce, tease, or
illustrate a book that does not exist yet.

When they do join, five things are different from every book now on the roster,
and getting any of them wrong would be worse than a drifting character:

1. **Different publisher.** The workbooks are authored by **Bahamian Teachers
   United** and published by **BSM Consulting** — not GDS Publications. Do not
   put the GDS-Images line or a `pictures.gdsbahamas.com` QR on them without
   asking Bridge first; that library is the GDS books' library.
2. **GLAT is the Ministry's exam, not ours.** Their own site carries the line:
   *BSM Consulting is independent and is not affiliated with the Ministry of
   Education. GLAT is administered by the Ministry of Education of The Bahamas.*
   A post must never imply endorsement, affiliation, or that these are official
   papers. They are practice papers **adapted from** past GLAT papers.
3. **Different audience and tone.** Parents, teachers and schools preparing a
   child for an exam — not a child with a crayon. The Reader Engagement and
   Behind the Scenes pillars do not transfer unchanged.
4. **Facts to confirm before any claim.** The new edition runs to two volumes
   (Vol 1 May 2011–May 2018, Vol 2 May 2019 onward), three papers per sitting —
   Mathematical Concepts, Computation, Application. **Which years were actually
   sat must be confirmed with the Ministry**; the README says so. Never state a
   year count from the table alone. The planned spread is Grade 3 and Grade 6
   across Mathematics, Science, Social Studies and Language Arts — planned, not
   published.
5. **The answer-key address changed.** The old edition points at
   `greatminds.teachable.com`. The new one points at `gdsbahamas.com/keys/...`
   with an access code inside the front cover. Never print the old address.

**Buffer capacity when they land.** Free allows 3 channels and 10 posts *queued*
per channel at a time — a queue depth that refills as posts publish, not a
monthly quota. Adding GLAT to the existing Facebook, Instagram and Pinterest
channels needs no upgrade, as long as the Routine keeps queuing a few days at a
time. What *would* force a paid plan is a **separate BSM-branded channel** — a
fourth channel of any kind — which is a real possibility given it is a different
imprint. Raise it with Bridge then, not now.
