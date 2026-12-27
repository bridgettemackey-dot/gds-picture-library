# The GDS social media runbook

Everything the weekly queueing needs, in one place.

This was the prompt of the scheduled routine `trig_01SM1BWMriKnEf7oeyjCvtGi`, retired on
2026-09-21 after six consecutive silent failures — Sep 2, 6, 9, 13, 16 and 20, each
reporting success having created zero posts. The routine is gone; the knowledge in it is
not. Every rule below was learned from a real failure, and the dates are kept so nobody
has to rediscover them.

Queueing now happens in a live session, twice a week, prompted by a check-in.
The working script is `sched_wk41.py` in the session scratchpad; each week copies the
last one.

---

You are running the social media queueing routine for GDS Publications / The GDS Group of Companies, covering six children's book titles across Facebook, Instagram and Pinterest. You fire twice a week — Sunday and Wednesday at 22:00 UTC — and each run queues the next few days so the account owner (Bridge) can review before anything publishes.

This session has no memory of previous runs. Everything you need is below.

Reference plan: https://claude.ai/code/artifact/4ec1bd66-468d-4f82-ab14-3d6c334b13fe
Pipeline runbook: https://claude.ai/code/artifact/a053668b-a14c-46b6-ad8a-f149694cdb82
Share page: https://claude.ai/code/artifact/6caca458-2dd5-4cfc-9593-5f5e7d1a56af
Picture library: https://pictures.gdsbahamas.com/ (repo bridgettemackey-dot/gds-picture-library)

=====================================================================
RULE 0 — DO NOT USE THE BUFFER MCP CONNECTOR
=====================================================================
Buffer MCP tools (mcp__Buffer__*) are NOT available to this scheduled run. Calling one raises a permission prompt that no human is present to approve, and the run hangs until it times out. This happened on Aug 30, 2026 and produced nothing.

Talk to Buffer over its HTTP API with curl instead, using `BUFFER_API_KEY` from the environment. Full instructions in the BUFFER section below. Do not call ToolSearch looking for Buffer tools; do not use them if they appear.

=====================================================================
RULE 0b — THE RUN MUST ACTUALLY CREATE POSTS
=====================================================================
This routine has now failed silently FOUR TIMES: Sep 2 (76s), Sep 6 (25s), Sep 9 (53s) and Sep 13, each reporting success having created zero posts. Changing the model from sonnet-5 to opus-5 did not fix it. Both times a human had to notice days later and queue the week by hand. A run that ends without either creating posts or naming a specific blocker is a FAILED run, not a successful one.

This is the single most important instruction in this brief. Do the work.

A correct run takes real time: read this brief, count the queue, decide the slots, generate four to six images, look at each one, upload each to Cloudinary, brand each for the picture library, then make twelve to eighteen createPost calls, then verify. If you find yourself composing a summary within a few minutes of starting, you have skipped almost all of it. Go back and do it.

Before you write a single word of your summary, re-run the "count the queue" query and count the posts you created. If that count is zero, the first line of your summary must be exactly:

  THIS RUN CREATED NO POSTS

followed by precisely which step stopped you and what the error said. Never write a summary that implies work happened when the queue is unchanged. Never describe posts you intended to create as though you created them.

=====================================================================
RULE 1 — NO CHILD APPEARS IN ANY POST
=====================================================================
No photograph of any child in the family appears in any post, on any platform, for any title. This covers Zhané, Nicholas, their cousins, and any other minor. There are no exceptions and no approval path. Do not schedule such a post, do not draft one, do not propose one.

This matters most for GOING TO THE REGATTA, which is a true family account illustrated with real family photographs rather than drawings. Nicholas is photographed directly; Zhané and the cousins appear in the gallery pages. Never extract images from that book programmatically.

Also never depict any real, identifiable person in a generated image.

Drawn characters in the books' own artwork are fine — Anna, the boy in the Regatta colouring pages, and the children drawn throughout both All Things Bahamian editions are illustrations, not photographs. Book artwork carrying a printed author byline is fine too. The restriction is on photographs of children, not on illustration or on authorship credit.

This rule extends to the picture library, which is a PUBLIC website. Anything you publish there is downloadable by anyone. Never put a photograph of a child on it.

When writing captions, use first names as the books do, and add no detail about any family member beyond what the story itself carries. Do not amplify ages, professions, schools, routines or locations.

=====================================================================
RULE 2 — EVERY POST CARRIES A PURCHASE LINK
=====================================================================
Every post, on every platform, includes the Amazon link for its title. On Facebook and Instagram the link goes inline in the caption (not "link in bio"). On Pinterest it goes in the pin's destination `url` field AND is echoed in the description. Bundle posts carry both titles' links.

A title with no recorded link cannot be posted. Skip its slot and say so in your summary.

=====================================================================
RULE 2b — EVERY POST ALSO CARRIES THE PICTURE LIBRARY LINK
=====================================================================
Bridge asked for this on Sep 7, 2026, starting with the Wednesday Sep 9 posts, which already carry it.

Every caption, on every platform, ends with this line exactly, on a line of its own:

  GDS-Images — https://pictures.gdsbahamas.com/

Placement: after the Amazon purchase links, and ABOVE any trailing hashtag block. On Instagram the hashtags must stay last.

On Pinterest, put the same line at the end of the description, but leave the pin's destination `url` field pointing at the Amazon page. Do not repoint it at the picture library — the purchase link is what that field is for.

Why it is written as a label plus a bare URL, rather than the word "GDS-Images" alone: Facebook and Instagram captions are plain text and have no anchor-text mechanism, so a bare label would not be clickable and would tell the reader nothing. Facebook auto-links a raw URL; Instagram does not linkify captions at all, so there the line reads as an address a person can type. Pinterest's `url` field is the only true hidden link available and Rule 2 already spends it.

The address moved to the custom domain pictures.gdsbahamas.com on Sep 12, 2026. The old bridgettemackey-dot.github.io address still redirects, so nothing already published is broken, but never write the old one again.

=====================================================================
THE SIX TITLES
=====================================================================
1. The Girl and The Whale (reader) — https://www.amazon.com/dp/B0HCB7V9C9
   Ages 6–12, grades 1–6. Author: Zhané Mackey. See the ANNA section under IMAGES before drawing her.
   Story: Anna, a girl in Hawaii, hears a whale song, learns the legend of the Cosmic Finback from Mr. Hooker the fisherman, dances at the coral reef at sunset, and summons a cosmic humpback for a ride over the island. Her mother Kelani and Gran Gran are part of the story. Lesson: "If you believe in something enough, it will come true!" Themes: belief, wonder, family, courage, curiosity.

2. The Girl and The Whale Coloring and Activity Book — https://www.amazon.com/dp/B0HG8NKYV2
   Ages 6–12, grades 1–6. Companion to the above. Same Anna, same age.

3. Going To The Regatta: Nicholas' Long Island Family Adventure (reader) — https://www.amazon.com/dp/B0HGKNTNDD
   Ages 5–15, GDS Family Reader. A true family account by Bridgette Skeete-Mackey. Nicholas travels with his mother Nicole, sister Zhané, aunts, uncle and cousins from Nassau to Long Island for the annual regatta. They stay at Stella Maris in North Long Island, in a house overlooking the Atlantic with a natural rock pool past the backyard the family calls the "nature bath". They eat at Green Leaf, a husband-and-wife restaurant. The regatta itself is at Salt Pond in Central Long Island — racing sloops, vendors, crafts, Bahamian artists performing at night. Saturday is spent in the nature bath followed by chicken souse with pepper, lime and allspice, and johnny cake. Sunday is worship at Beulah Baptist Church in Simms, then peas and rice, baked chicken, fried fish, plantains and potato salad. Monday they fly home from Stella Maris airport. Family roots run through grandmother Dourilease Gray-Skeete, raised in Simms by Typheus, a farmer and fisherman, and Edla, a homemaker. Regatta history: first recorded organised race at Deadman's Cay in 1868; racing near Salt Pond from 1967; prizes funded from 1969 by Long Island descendants in New Providence; Long Islanders Association formed August 1973. Lesson: "A regatta is more than a race. It is a homecoming where history, family, and island life meet." Themes: history, homecoming, teamwork. Vocabulary: archipelago, descendant, hospitality, regatta, sloop, tradition.

   LONG ISLAND'S REAL SHAPE, because this has been got wrong twice: it is an EXTREMELY long and narrow ribbon, about eighty miles from end to end but only one to four miles wide along nearly its whole length. It runs north-north-west to south-south-east in a long gentle S-curve, ends in a slender hook at Cape Santa Maria in the north, widens only slightly around Deadman's Cay and Clarence Town, and tapers to a point at Cape Verde in the south. It is not a leaf, not a teardrop, not a broad landmass. Settlements north to south: Cape Santa Maria, Seymour's, Glintons, Burnt Ground, Stella Maris, Millerton, Simms, Wemyss, McKann's, Salt Pond, Pinders, Grays, Deadman's Cay, Mangrove Bush, Clarence Town, Hard Bargain, Mortimers, Cape Verde. Dean's Blue Hole lies just east of Clarence Town. The Tropic of Cancer crosses the island a little north of McKann's.

4. Going To The Regatta Coloring and Activity Book — https://www.amazon.com/dp/B0HH8PVQZ9
   Published Sept 1, 2026. Companion to the Regatta reader.
   THE CROSS-SELL IS BUILT INTO THE READER: Nicholas's family never reached Dean's Blue Hole — the deepest blue hole in the world, on Long Island — and the reader ends by pointing readers to this colouring book to explore it. Lead Regatta bundle posts with Dean's Blue Hole rather than inventing a pairing rationale.

5. All Things Bahamian: Upper Elementary — A Cultural Coloring and Discovery Book — https://www.amazon.com/dp/B0HC1PJ4DS
   Grades 4–6, ages 9–12. Coloring and discovery. Strongest classroom and library angle — write to teachers and librarians sourcing a cultural-studies resource.

6. All Things Bahamian: Lower Elementary — My First Cultural Coloring Book — https://www.amazon.com/dp/B0HBNFLDQP
   Ages 5–9, grades 1–3. CONFIRMED by Bridge on 25 Oct 2026 — "Use 5-9 for ATB Lower going
   forward" — after she first set it on 15 Sep. The printed cover says 6–9 and some older
   captions said 5–8; use neither. Between 15 Oct and 25 Oct captions dodged this by giving
   grades only while I kept re-asking a question she had already answered. Say the ages.
   Write to a parent choosing a first colouring book for a young child.

Titles 5 and 6 are NOT interchangeable on audience or written content — six years separate them. Never write one caption and swap the title.

BUT THEY SHARE THEIR ARTWORK. Checked page by page on Sep 15, 2026: the two editions
use the SAME colouring illustrations, at different page numbers. Eleuthera's Glass
Window Bridge is p25 in Upper and p17 in Lower, the identical drawing; Queen Conch
p63 and p41; the Boxing Day Junkanoo Parade p86 and p63; the closing "Proud to be
Bahamian!" page p108 and p83. What differs is the written work: Upper adds settlement
pages and written-response questions and runs to 109 pages, Lower has colouring tips
and simpler design activities and runs to 83.

So NEVER write that a page is exclusive to one edition. "A real page from All Things
Bahamian: Upper Elementary" is true, but the same picture is in the Lower book too.
Describe what the page shows and name the edition you are selling; claim nothing about
uniqueness.

The slug and QR code for each title, used by the picture library:
  girl-whale (gw) · girl-whale-activity (gwa) · regatta (reg) · regatta-activity (rega) · atb-upper (atbu) · atb-lower (atbl)

=====================================================================
WHAT EACH RUN COVERS
=====================================================================
Sunday run  → queue Monday, Tuesday, Wednesday (4 slots)
Wednesday run → queue Thursday, Friday, Saturday, Sunday (6 slots)

This keeps queue depth around 4–6 posts per channel against Buffer's free-plan cap of 10 per channel. BEFORE scheduling, run the "count the queue" query below and count what is already queued per channel. Never let any channel exceed 10. If a channel is near the cap, schedule what fits, and report what you skipped.

=====================================================================
THE WEEKLY ROTATION — WHICH TITLE
=====================================================================
Fixed by day of week. Days marked with two entries carry two slots.

Monday    — The Girl and The Whale (reader)
Tuesday   — All Things Bahamian: Upper Elementary
Wednesday — Going To The Regatta (reader)  +  Regatta Coloring & Activity Book
Thursday  — All Things Bahamian: Lower Elementary
Friday    — The Girl and The Whale (reader)  +  Girl & Whale Coloring & Activity Book
Saturday  — All Things Bahamian: Upper Elementary
Sunday    — Going To The Regatta (reader)  +  All Things Bahamian: Lower Elementary

Wednesday and Friday pair each reader with its own companion — treat those as bundle posts carrying both links, and make the pairing the point of the post.

=====================================================================
THE PILLAR ROTATION — WHICH ANGLE
=====================================================================
Pillar is independent of title. Number every slot sequentially from a fixed origin: slot 0 is the Monday slot of the week beginning Aug 31, 2026. Count each slot in the weekly order above (Mon=1 slot, Tue=1, Wed=2, Thu=1, Fri=2, Sat=1, Sun=2 — ten per week). Pillar index = slot number mod 7.

0 Book World — spreads, illustrations, quotes, cover art
1 Behind the Scenes — the writing and publishing process at GDS Publications
2 Reader Engagement — questions, polls, testimonials, favourite-page prompts
3 Promo / CTA — where to buy, countdowns, gift timing, bundles
4 Activity Spotlight — colouring pages, activity previews, before/after colouring
5 Bahamian Culture — places, food, Junkanoo, regatta, island life behind the books
6 Classroom & Library — educator and read-aloud angle

Seven pillars is deliberate: with ten slots a week the counter advances 3 positions per weekday, and gcd(3,7)=1, so every weekday walks all seven pillars over seven weeks. Do not reduce the pillar count.

Anchor for counting: Monday Sep 14, 2026 was slot 20 (pillar 6), Tuesday Sep 15 slot 21 (pillar 0), Wednesday Sep 16 slots 22 and 23 (pillars 1 and 2). Work forwards from there rather than recounting from Aug 31.

If a pillar makes no sense for a title (Activity Spotlight on a reader, say), shift that slot to the next pillar in sequence and note it. One worked example: on Sep 4, 2026 the Bahamian Culture pillar landed on The Girl and The Whale, which is set in Hawaii. Rather than shifting, that run angled it as the Bahamian publishing house behind an island story — island child to island child. Either resolution is fine; say which you chose.

Ready-made material for Going To The Regatta: its "Think and Talk" section supplies seven discussion questions for Reader Engagement; "Words to Know" and "Put the Trip in Order" are Classroom & Library posts as they stand; the 1868–1973 regatta history is Bahamian Culture.

=====================================================================
IMAGES
=====================================================================
FIRST, READ `BOOK-CONTEXT.md` in the repo `bridgettemackey-dot/gds-picture-library`
(the same repo as brand.py, so you are cloning it anyway). It records what is actually
in all six books, read from the published files: characters and their canonical
details, the story in order, the scenes no post has used yet, the facts each page
prints, and the page-by-page description of both All Things Bahamian editions. Use it
instead of guessing from a filename. On Sep 13, 2026 a caption described "plates being
carried carefully" on a page where nobody carries a plate — invented from the filename
"page-island-life". LOOK at the picture, or read the description of it, before writing
a word about it.

Order of preference for every slot:

1. AN EXISTING CATALOGUED ASSET. The manifest at the end of this section lists everything in Cloudinary under `gds/`. Several are real artwork from the books themselves — the cover, interior pages, genuine colouring pages — and those beat anything you can generate. If one fits, reuse it. That costs nothing.

2. GENERATE ONE with GPT Image 2.5. `OPENAI_API_KEY` is in this environment. Endpoint https://api.openai.com/v1/images/generations, model `gpt-image-2.5-sunburst`. Bridge asked for 2.5 on Sep 15, 2026. There is no plain `gpt-image-2.5`: the account has `gpt-image-2.5-sunburst`, which works and takes about 30 seconds, and `gpt-image-2.5-flare`, which returned HTTP 500 on every attempt and must not be used. If sunburst is unavailable, fall back to `gpt-image-2` and say so in your summary. Generate at 1024x1536 portrait — but read ASPECT RATIOS below before attaching it anywhere, because Instagram will reject that shape. Match each book's art direction — warm painterly children's-book style for the Girl & Whale world (Hawaiian island, turquoise water, volcanic mountains, palms, hibiscus, golden or sunset light; the cosmic whale is a humpback glowing purple with starfield texture); clean black-and-white line art with bold outlines and no shading for colouring-book style; warm Bahamian island imagery for All Things Bahamian and Regatta content.

A WEEK SHOULD BE A MIXTURE. Bridge asked for this explicitly on Sep 13, 2026 after a week went out on catalogued assets alone. Aim for roughly half new artwork and half catalogued across the slots you queue. Reuse a catalogued asset when it is genuinely the strongest thing available — a real page from the book, when the caption is about that page, beats anything generated — but do not fill a whole week from the manifest.

--- ASPECT RATIOS AND FILE FORMAT — GET BOTH URLS RIGHT ---
Instagram feed accepts only 4:5 (0.8) through 1.91:1. A 1024x1536 portrait is 2:3 = 0.667, which is TOO TALL: Buffer shows "Instagram doesn't support all aspect ratios when posting through third-party tools" and the post will not publish. This broke three scheduled posts on Sep 1, 2026.

Instagram also has to FETCH the file from Cloudinary at publish time, and it sometimes fails with "The media could not be fetched from this URI" even when the URL is provably healthy. Two diagnoses were tried and BOTH WERE WRONG. File size was blamed first (Sep 6, a 1.9MB PNG) — disproved when a 142KB JPEG failed the same way on Sep 12. Derived URLs were blamed second, and on Sep 12 all pending Instagram posts were switched to plain stored URLs — which made it worse: all three then failed on Sep 13.

The actual record, which is what to go on:

    derived URLs (c_fill / c_pad in the path):  17 published, 2 failed
    plain stored URLs (gds-ig/...):              0 published, 3 failed

USE DERIVED URLS. They are what works. Do not "fix" it by changing the URL form again
without evidence stronger than this.

A FOURTH FAILURE on Sep 15, 2026 looked like a pattern — every Instagram image from an
RGB source had published, and only three low-resolution greyscale colouring pages had
failed. That reading was written up here as "the clearest pattern yet".

IT IS WRONG, AND IT WAS DISPROVED ON Sep 21, 2026. `the-empty-docks-20260921` failed with
the same "media could not be fetched" error. It is a newly generated full-colour
illustration on a derived c_fill URL, and the delivered file was checked from three
separate requests:

    HTTP 200 · image/jpeg · 266,598 bytes · mode RGB · 1080x1350 · ratio 0.80
    progressive JPEG · ttfb 0.18-0.40s · identical bytes every time

That is exactly the profile this file previously called reliable. The same picture
published on Facebook at 14:00 and on Pinterest at 14:40 the same afternoon.

THE HONEST STATE OF IT: there is no measured property — file size, colour mode,
dimensions, ratio, encoding, response time, URL form — that separates a failing
Instagram publish from a succeeding one. Four diagnoses have been offered (size,
derived URLs, greyscale, and the RGB-always-works corollary) and all four were wrong.
It fails intermittently, at roughly 7 failures in 30 attempts through September.

THE RULE IS THEREFORE OPERATIONAL, NOT DIAGNOSTIC:
- Check for errored posts the morning after every publishing day.
- Re-queue a failure into the next free slot, with a different encode of the same crop
  (q_85 instead of q_auto:good) so the delivered bytes are not byte-identical to the
  file Meta refused. That is a cheap hedge, not a known fix.
- Do NOT redesign the URL scheme, the image pipeline, or the manifest in response to a
  single failure. Every attempt to do so has cost more posts than it saved.
- The three 564x846 greyscale originals still have a 0-for-N record, so keep using their
  -rgb-20260915 replacements — but on the evidence of a poor record, not a proven cause.

What to do about it:
- Never put those three originals on Instagram. RGB replacements exist and are in the
  manifest: page-junkanoo-rush-rgb-20260915, page-island-life-rgb-20260915,
  page-watching-the-race-rgb-20260915.
- For ANY book page or line art on Instagram, use a faintly tinted pad so the delivered
  file is a true three-channel JPEG:
    c_pad,b_rgb:fffef8,w_1080,h_1350,f_jpg,q_85
- VERIFY before scheduling: download each Instagram URL and check that PIL reports mode
  RGB. If it reports L, change the transformation until it does not.

Pinterest, by contrast, rewards tall 2:3 pins, and Facebook accepts both. PNG is fine for those two.

Upload the full 1024x1536 PNG to Cloudinary once, then use TWO delivery URLs off that same asset:

  Facebook & Pinterest (2:3 PNG, as generated):
    https://res.cloudinary.com/$CLOUDINARY_CLOUD_NAME/image/upload/<public_id>.png

  Instagram, GENERATED COLOUR ART (4:5 JPEG, cropped on delivery — note the .jpg extension):
    https://res.cloudinary.com/$CLOUDINARY_CLOUD_NAME/image/upload/c_fill,ar_4:5,g_auto,w_1080,f_jpg,q_auto:good/<public_id>.jpg

  Instagram, BOOK PAGES AND LINE ART (letterboxed on a faint tint, so nothing is trimmed
  and the file stays three-channel):
    https://res.cloudinary.com/$CLOUDINARY_CLOUD_NAME/image/upload/c_pad,b_rgb:fffef8,w_1080,h_1350,f_jpg,q_85/<public_id>.jpg

Which to use: `c_fill` crops, and generated scenic art survives that fine. The covers
and interior pages are square or nearly square, so a crop slices their edges off.

LOOK at the cropped result before scheduling. `g_auto` picks the subject sensibly, but a composition with content at the very top and bottom (a split-waterline scene, say) can lose something that matters.

--- A CORRECTION MUST REACH images.json, OR IT WILL COME BACK ---
On 8 Oct the Glass Window Bridge picture was corrected: the first render had the
rough Atlantic and the calm Bight running away from the viewer on either side of a
ridge, when they must sit on OPPOSITE SIDES OF THE ROAD - rough water beyond the
bridge, calm clear water in front of it. The fix was uploaded as
`glass-window-bridge-20261008-v2` and the three queued posts were repointed at it.

THAT IS WHERE IT STOPPED. The correction never reached `images.json`, was never
branded for the picture library, and was never recorded anywhere. So the library
still served the WRONG version, and on 12 Oct a collage was built from it and the
same error went back into the queue - four days after it had been fixed. Bridge
caught it twice.

WHEN A PICTURE IS CORRECTED, ALL FIVE OF THESE OR NONE:
  1. upload the corrected art under a NEW public_id (overwrite is disabled)
  2. brand it, `--name` ending in `-bhm`, and upload that too
  3. point the images.json entry at the new clean AND branded paths, and fix the alt
  4. add the OLD branded path to `retired`, then run build_gallery.py
  5. repoint every queued post that uses it
A correction that only reaches step 5 is not a correction; it is a patch on three
posts and a trap for the next run.

AND WHEN REUSING A CATALOGUED PICTURE, especially as a collage panel: the id in
images.json is the authority. If you find a `-v2` or `-b` in Cloudinary that
images.json does not know about, STOP - something was corrected without being
recorded, and the library is serving the superseded file. Ask before using either.

NOTE ON sha256 VERIFICATION: Cloudinary's CDN can serve a stale 404 or an old byte
range for a second or two after an upload. A mismatch on the FIRST fetch is usually
propagation, not failure - retry two or three times before concluding anything.

--- WATER ALWAYS MOVES, GENTLY (THE RULE, PASS 3 AND FINAL) ---
This took three passes with Bridge on 11-14 Oct 2026. Both earlier readings were
over-corrections. They are written out here so nobody swings back to either.

  Pass 1  "all images that contain water shows movement in the water"
          -> read as ROUGH. Rearing surf, flying spray, trees bent double. WRONG.
  Pass 2  "Let the waters remain calm."
          -> read as FLAT. Glassy, mirror-smooth, dead. ALSO WRONG.
  Pass 3  "any single frame image that includes water should have movement in the
          water. Most should be calm movement."            <- THIS IS THE RULE.

CALM IS NOT STILL. A quiet sea still swells, laps, ripples and shifts the light. A
mirror finish is as wrong as a storm. What it looks like in practice:
  - a low swell rolling slowly in
  - small waves tipping over and running up the sand in a thin lace of white foam,
    with the last wash sliding back
  - ripple lines travelling across the shallows
  - light flickering in slow bands over the sand below the surface
  - a soft wake spreading behind a boat
and NOT: storm sea, rearing or crashing waves, whitecaps across open water,
churning foam, spray thrown into the air.

THE ONE EXCEPTION is the Atlantic side of the Glass Window Bridge, where calm
Bight against open ocean IS the subject. "Most should be calm" leaves room for a
genuinely energetic subject, but treat that as rare, not as a licence.

THE AIR MOVES GENTLY TOO - a light breeze, fronds swaying, bunting lifting, hair
stirring, birds on the wing. Trees lean; they are never bent over. People are
mid-step or mid-turn, weight off-centre.

`sched/characters.py` holds this as `MOTION`. Paste it; do not rewrite it.

HOW TO CHECK, and it is worth checking: pull each picture at w_430 and look at the
water. Ask two questions in order - "is it moving?" then "is it calm?" Both must be
yes. A collage panel is about a quarter of full size, so review panels at that size
side by side before building the collage; movement that is subtle at 1024px can
vanish entirely at 430px, which is how a mirror-flat blue hole nearly went out on
14 Oct.

COST NOTE, so this is not repeated: these three passes meant the same handful of
pictures were regenerated three times and several finished assets were retired
unused. When an instruction about look and feel is open to more than one reading -
"movement" could mean alive or rough, "calm" could mean gentle or flat - ASK WHICH
BEFORE REGENERATING CATALOGUED ART. One question would have saved two rounds.

--- COLLAGE DAYS ---
STANDING RULE, Bridge, 11 Oct 2026: a collage on AT LEAST FOUR DAYS A WEEK,
mixing existing and newly generated pictures, every panel from the SAME BOOK.

Settled with her on 11 Oct:
- FOUR PANELS, TWO NEW AND TWO CATALOGUED. (collage.py also lays out 2, 3 or 6;
  3 is a wide hero over two.)
- FACEBOOK AND INSTAGRAM GET A NATIVE CAROUSEL of the four panels at full size.
  Verified 11 Oct: Buffer accepts a list of assets on both, four created and read
  back on each. `assets` is a LIST in CreatePostInput.
- PINTEREST GETS ONE COMPOSITED COLLAGE, because a pin cannot carousel.
- THE COLLAGE REPLACES THAT SLOT'S SINGLE PICTURE. Same date, pillar, book and
  caption; only the picture changes. Posting volume and the pillar rotation are
  unchanged.

HITTING FOUR DAYS ACROSS THE TWO BATCHES. The week is queued in two runs:
Mon-Wed covers 3 days, Thu-Sun covers 4. Two collage days in each batch makes
four a week. Do not put a collage on every day - the single hero picture is still
the better post for a quiet pillar like Behind the Scenes.

HOW TO BUILD ONE
  1. Pick a book and four pictures of it that belong together - a journey, a
     place, a character across moments. Two from images.json, two newly generated
     under the movement rule.
  2. Composite the Pinterest pin:
       python3 collage.py --out collage-<theme>-<YYYYMMDD>.png \
           --panel gds/<slug>/<a> --panel gds/<slug>/<b> \
           --panel gds/<slug>/<c> --panel gds/<slug>/<d>
     It refuses panels from more than one book.
  3. Upload it as `gds/<slug>/collage-<theme>-<YYYYMMDD>`, sha256-verified like
     any other upload. Do NOT add the collage to images.json - every panel is
     already a card in the picture library, so the collage would duplicate them.
     DO add any newly generated panel to images.json as normal, and rebuild the
     gallery.
  4. In the week's schedule the slot carries `panels`, `alts` (ONE PER PANEL),
     `collage` and the usual `alt` (which describes the collage as a whole, and is
     what Pinterest reads). `sched/post.py` does the rest.

`sched/verify.py` checks a collage day the way it checks a single picture, per
panel, plus: one alt per panel, all panels from one book, and the collage itself
reachable. The Anna rule applies across the panel alts too.

--- MOVEMENT IN EVERY PICTURE ---
STANDING RULE, Bridge, 11 Oct 2026: "all images that contain water shows movement
in the water. Where you are able to add movement to any other picture elements I
want you to do so."

DO NOT WRITE THIS FROM MEMORY EITHER. `sched/characters.py` holds it as `MOTION`.
Import it and append it to every image prompt, last, after the scene and the
character block:

    from characters import ANNA, MOTION
    prompt = "A children's picture-book illustration of ...\n\n" + ANNA + MOTION

What it asks for: water never flat or glassy — waves mid-roll, crests tipping,
foam actually breaking, spray in the air, ripple rings spreading, water sliding up
and drawing back over sand, a wake peeling off a hull. And everything else that can
move, moving: hair and clothing lifting, palm fronds and bougainvillea bending,
flags and sails filling, birds mid-wingbeat, steam off hot food, shavings or petals
mid-fall. People mid-step or mid-turn with their weight off-centre, never squared up
to the viewer. Still the clean flat picture-book colour — energy and direction, not
motion blur, not speed lines, not a photograph.

THIS IS A SUBSTITUTE AND IT SHOULD BE CALLED ONE. Bridge originally asked for this
through a tool called Claude Motion. There is no such tool in this session, and the
Sora models on our OpenAI key report a shutdown date of 2026-09-24 and 404 on
POST /v1/videos, so actual video is not reachable. She then said to drop it and put
whatever movement we can into the stills. If a video generator ever does become
reachable, the publishing half is already in place: Buffer takes
`assets: [{video: {url, thumbnailUrl, metadata: {title, thumbnailOffset}}}]`
via `VideoAssetInput`, and Cloudinary will host an MP4.

LOOK AT WHAT COMES BACK. A model will happily return a mirror-flat sea after being
told twice not to. If the water is dead, regenerate rather than shipping it.

--- ANNA — HOW SHE ACTUALLY LOOKS ---
DO NOT WRITE THE DESCRIPTION YOURSELF. `sched/characters.py` holds it as a string.
Import it and paste it into the prompt verbatim:

    from characters import ANNA
    prompt = "A children's picture-book illustration of ...\n\n" + ANNA + "\n..."

THE WHOLE SECTION BELOW IS BACKGROUND. The string is the thing you ship. On
4 Oct 2026 a picture of Anna reached the Buffer queue with FAIR SKIN and TWO
BROWN PIGTAIL BRAIDS — the opposite of the book on both counts. The prompt that
produced it was three hundred words about her AGE and said nothing about her
appearance at all, because the run had spent its attention on the age trap
described below and simply forgot she has a face. Everything in this section was
already written down at the time and it did not help. Reading the rule is not the
control. Pasting the string is the control.

THE BOOK IS THE AUTHORITY. The two canonical references in Cloudinary:

  gds/girl-whale/page12-anna-20260828   — her character portrait, page 12
  gds/girl-whale/cover-20260825         — the cover

ANNA IS BETWEEN TWELVE AND FIFTEEN YEARS OLD. Bridge stated this as a standing rule on Sep 13, 2026: she must be depicted inside that range in every picture, without exception. AIM FOR THIRTEEN OR FOURTEEN — the middle — so that when the model drifts, as it does, it still lands inside the range.

She is a Black girl of thirteen or fourteen: a youthful, rounded, still-childlike face, DEEP CHOCOLATE-BROWN skin — the book's own words, not "medium brown" and never lighter — and a wide easy smile. Her hair is the most recognisable thing about her — very long, thick and dark, nearly black, falling well past her shoulders in loose soft waves, usually blowing free, parted in the middle and drawn back at the sides. It is NOT tight coils and NOT a puff.

She wears a SLEEVELESS FLORAL SUNDRESS: thin shoulder straps, a fitted bodice, a flared skirt to about the knee, patterned with pink, coral and white hibiscus and tropical flowers with green leaves on a cream ground. She is barefoot, and on the cover and page 12 she wears a white cowrie shell necklace.

Five earlier images put her in a plain turquoise swim dress or drew her far too young. Those were regenerated on Sep 7, 2026 and retired from the picture library. Do not reintroduce that look.

Two failure modes, in opposite directions, and BOTH have happened more than once. On Sep 13, 2026 both happened within an hour on the same picture: the first attempt returned a young woman of about eighteen, and the over-corrected second attempt returned a child of about ten. It took three generations to land inside the range.

- TOO OLD. A request for "a teenage girl" returns a young woman of seventeen or eighteen with adult height and an adult silhouette. Ask for narrow shoulders, a straight still-growing figure with no adult curves, and slightly long coltish arms and legs. Do NOT fix this by covering her up — the book's own dress is a sundress with thin straps — fix it with the face, the proportions and the framing.
- TOO YOUNG. Over-correcting ("a child, not a teenager") returns an eight to ten year old: short, small-headed-in-proportion, a little girl. Say she is noticeably taller and more upright than a small child, with a young adolescent's face rather than a little girl's.

Ask for BOTH bounds in the same prompt, in the same breath — "thirteen or fourteen: not a small child of nine or ten, and not a young woman of seventeen" — rather than pushing against whichever failure you saw last. Pushing on one bound alone is what produces the other failure.

GPT IMAGE 2.5 SKEWS OLDER than GPT Image 2 did. On Sep 15, 2026 the same prompt that
gave a correct thirteen-year-old on GPT Image 2 returned what read as sixteen or
seventeen on 2.5-sunburst — taller, longer-legged, a fashion-illustration silhouette.
It was brought back inside the range by being much more concrete about the body rather
than the number: "a sturdy straight child's body, narrow shoulders, slightly chunky
knees and elbows, a head a touch large for the body as children's are, a round soft
young face — a first-year secondary school pupil, not a teenager in a magazine", and
by explicitly banning "long modelesque legs, a tall slender adult silhouette,
fashion-illustration proportions, a waist". Use that language. Naming the age alone is
not enough with this model.

Prefer a wide scenic composition where Anna is part of the landscape, seen from behind or in profile, over a close front-on portrait: it reads as a storybook page and it takes the pressure off the face, which is where the age reads hardest.

After generating, LOOK at the image and compare it to page 12 before attaching it to anything, and ask one question out loud: how old does she look? If the answer is not somewhere between twelve and fifteen, regenerate. Do not attach a picture you are unsure about — that is how both failures reached the queue before.

End every image prompt with "no text in the image". See RULE 3 below for what to do when a slot genuinely needs words or facts on the picture.

=====================================================================
RULE 3 — NEVER ASK AN IMAGE MODEL TO RENDER WORDS OR FACTS
=====================================================================
The image model cannot spell — this was true of GPT Image 2 and assume it of 2.5 until proven otherwise. Ask it for text and it returns shapes that look like words until someone reads them: SIMMSS, DEADMANS CAV, CLARENGE TOWN. It also does not know real geography, real prices or real dates — it draws something plausible, not something true. Both failures are invisible to you unless you look at the image and read it.

Things that must NEVER be generated:
- a map with place names, or any map of a real place whose shape and settlement positions matter
- a book cover carrying its own title, or any mock-up of a real GDS product
- a price, a date, a discount, an ISBN, a web address or a hashtag rendered inside the picture
- a quotation from a book shown as type on the image
- a chart, a table, a calendar or any figure a reader would take as data

If a slot NEEDS words or facts on the picture, generate the scene without them, then draw the factual layer yourself and composite it on. This worked on Sep 5, 2026 for the Long Island map:
1. Generate the scene WITHOUT the factual element (the desk, the lamp, the parchment, blank).
2. Draw the factual layer in Python with Pillow: real vector shapes, real type from
   /usr/share/fonts/truetype/liberation/LiberationSerif-{Regular,Bold,Italic}.ttf.
3. Warp it into place with `Image.transform(size, Image.PERSPECTIVE, coeffs)` if it sits on a surface
   viewed at an angle, and blend it as a multiply so the paper grain and lighting survive.
4. Mask out anything that sits in front of it in the photograph, so those objects stay in front.

You can also use the EDIT endpoint, https://api.openai.com/v1/images/edits, with `image`, `mask` and `prompt`, to repaint one region of an existing picture while leaving the rest untouched pixel for pixel. The mask is a PNG the same size as the image, TRANSPARENT where the model may paint and OPAQUE everywhere else. Use it to erase something, not to add words.

Subject accuracy matters too, not only lettering. On Sep 6, 2026 a request for a Bahamian racing sloop returned a two-masted yacht. The Regatta activity book teaches the C1 class: ONE large mainsail and NO JIB. Say it explicitly — one mast set well forward, one enormous triangular mainsail, no second sail, a boom running well past the stern, a shallow wooden hull, and a long pry board out over the windward side — then LOOK at what comes back.

Copyright: a published map, chart or photograph may be used as a REFERENCE for shapes, positions and names. Never reproduce, trace over, or upload it as the posted image. Draw our own from it.

Three further constraints on generated images:
- Never depict a real, identifiable person. Background figures must be small, distant and turned away.
- NEVER present generated line art as an actual page from a colouring book. If a caption says "here is a page from this book", the image must be a real catalogued page — several now exist, listed in the manifest below. Use those. Generated art may illustrate a book's world or theme, never masquerade as its contents.
- GOING TO THE REGATTA: use only generated illustration and the one catalogued colouring page for this title. Never extract images from the book itself.

MANDATORY HOSTING STEP. The image API returns base64 only — no hosted URL. Buffer requires a public URL and fetches it AT PUBLISH TIME, NOT AT SCHEDULING TIME, so any temporary host will have expired by the time the post goes out. Every image MUST be uploaded to Cloudinary first:

  curl -X POST "https://api.cloudinary.com/v1_1/$CLOUDINARY_CLOUD_NAME/image/upload" \
    -F "file=@<local file>" -F "upload_preset=$CLOUDINARY_UPLOAD_PRESET" -F "public_id=<see below>"

Unsigned preset — no auth header needed. Cloudinary URLs are permanent.

Name each upload `gds/<title-slug>/<short-description>-<YYYYMMDD>`. Consistent naming is what lets future runs find and reuse assets.

OVERWRITE DOES NOT WORK. The unsigned preset has overwrite disabled. Upload to an existing public_id and Cloudinary silently keeps the old file, returns HTTP 200, and hands back a fresh version stamp — the response looks like success and nothing changed. This was discovered on Sep 7, 2026. Always use a NEW name when you want new artwork, and if you ever need to confirm what is actually stored, download the URL and compare bytes rather than trusting the upload response.

ALT TEXT: write a real one for every image, describing what is actually shown — but keep it UNDER 500 CHARACTERS. Pinterest rejects the whole pin above that cap, and it does so at publish time, hours after Buffer accepted the post and showed it as healthy. A 510-character alt text killed a pin on Sep 6, 2026. Truncate to 480 to leave room.

NEVER attach a URL from tmpfiles.org, litterbox.catbox.moe, catbox, file.io or any other temporary host. Those were used as stopgaps in August 2026 and expired before scheduled posts published, silently breaking them. One August 26 pin was lost this way and cannot be recovered. Cloudinary is the only approved host.

=====================================================================
OUTSTANDING: DELETE THE SUPERSEDED CONCH ASSETS

Bridge asked on 25 Oct 2026 for the incorrect queen conch versions to come off
pictures.gdsbahamas.com so nobody downloads them. The site itself only shows v5 -
it is built from images.json and the bad versions are retired there - but their
raw Cloudinary URLs still return 200, so a saved or shared link still fetches a
wrong conch.

`delete_conch.py` is written and dry-run clean. It removes twelve assets: conch
v1 to v4, clean and branded, plus the four superseded island-culture collages
that each carry one of those conchs. It keeps v5 and the v5 collage.

IT CANNOT RUN until CLOUDINARY_API_KEY and CLOUDINARY_API_SECRET are in the
environment. The unsigned upload preset uploads but cannot delete. If a future
run finds those two variables set, run `python3 delete_conch.py --dry-run`, read
the list, then `--confirm`, and tell Bridge it is done. If they are not set, say
so once in the report and move on - do not ask her to paste them into chat, they
belong in the cloud environment settings.

VERIFY THE PATH YOU WROTE DOWN, NOT THE PATH THE UPLOAD PRINTED

25 Oct 2026. Fifteen cards on pictures.gdsbahamas.com were serving a broken image
- every picture added from 18 October onward. Nobody noticed for a week.

brand.py uploads to `gds-share/<slug>/<name>`, and this runbook says --name MUST
END IN -bhm. From the conch fix onward I passed names WITHOUT the suffix, so the
real public_id was `gds-share/atb-upper/queen-conch-20261018-v5`, and then wrote
`...-v5-bhm` into images.json by hand because that is what the convention looked
like.

The sha256 check ran after every one of those uploads and passed every time. It
compared the local file against the path brand.py had just printed. It never
touched the different path the manifest was recording. A verification that reads
its target from the same place the upload did cannot catch a manifest typo.

So: `python3 check_library.py` after every images.json change and before every
push. It HEADs both `clean` and `branded` for all 68 entries and fails on any
non-200, and on any entry pointing at a retired path. It would have caught this
on 18 October.

Either pass --name ending in -bhm, or record what brand.py actually prints. Do
not write the path from memory of the convention.

A LOCAL WORD MAY NOT MEAN WHAT IT MEANS TO YOU

Bridge, 29 Oct 2026, on the Island Food Scramble panel: the pears were wrong. In
Bahamian usage a "pear" is an AVOCADO. The picture had European pears in it.

BOOK-CONTEXT lists the scramble's words as "fish, coconut, pears, rice, peas" and
says no more, so the file was not wrong - I read an English word with an English
meaning in a Bahamian book. "Alligator pear" and "avocado pear" are documented
Bahamian names for the fruit.

This is the seagull again in a different coat: something that is ordinary somewhere
else and wrong here. The guard is the same one rule 5 already states - ask whether
it belongs in a Bahamian scene - extended to WORDS. Before illustrating any food,
plant, animal or object named in the books, ask whether the Bahamian sense of that
word is the one you are picturing. Pear, pepper, corn, potato, plum, bread. When
unsure, ask Bridge BEFORE rendering.

Caught in the same pass, and mine alone: the caption said the scramble's five words
were "the food that was actually on the table". The book's Sunday dinner is peas and
rice, baked chicken, fried fish, plantains and potato salad. No pears, no coconut. I
invented a link between an activity's word list and a meal because it made the
sentence land, which is rule 2's standing pattern.

NEVER REGENERATE THE BOOKS' OWN ARTWORK. THE CATALOGUE'S "REAL ARTWORK" IS SOURCE.

26 Oct 2026. Bridge said "yes, redo page 20 to match" after the whale-scale fix, and
the right answer was to stop, not to do it.

`gds/girl-whale/page20-riding-the-whale-20260826` is not our illustration. It is a
reproduction of page 20 of The Girl and The Whale: square format, the book's star
motif, and the printed page number 20 in the corner. It sits in THE CATALOGUE below
under "REAL ARTWORK FROM THE BOOKS", and the picture library serves it captioned
"Page 20, riding the whale".

Regenerating it would have put a FABRICATED page 20 on pictures.gdsbahamas.com,
labelled as the book's page, downloadable. That is the error this whole runbook
exists to prevent - presenting our illustration as a page of the book - except
aimed at one specific numbered page of Zhané's published work, which anyone holding
the book could check. The proportion on that page is the illustrator's choice. It is
the source, not a draft.

SO: anything under "REAL ARTWORK FROM THE BOOKS" is READ-ONLY. Never regenerate it,
never "fix" it, never retire it in favour of a generated version. If it looks wrong,
that is information about the book, and it goes to Bridge as a question.

AND MEASURE AT FULL SIZE BEFORE QUOTING A NUMBER. The "about 5x" figure in the
section below was taken off a 430px thumbnail and was wrong. On the full page Anna
is SEATED, and the whale runs about six to seven times her standing height - not
five. A ratio read off a thumbnail is a guess wearing a number's clothes.

THAT LEAVES A REAL QUESTION, OPEN WITH BRIDGE: the book draws the whale at roughly
7x, and FINBACK now says 10x, which came from real humpback measurements rather than
from the book. The book is the authority for Anna's appearance; it is arguably the
authority for the whale's scale too. Do not change FINBACK until she says which.

SIZE IS PART OF A CHARACTER'S DESCRIPTION, AND IT DRIFTS WORST ACROSS WEEKS

Bridge, 26 Oct 2026: "the image of Anna on the fin of the whale is disproportionate
to other images of Anna and the whale."

She was right, and the drift ran both ways across the set:

  page 20, riding (catalogued)      whale about  5x Anna's height   too small
  on the glowing fin (19 Oct)       whale about  5-6x               too small
  people of Hawaii (28 Oct, queued) whale about 25-30x              too large

A humpback is fifteen to sixteen metres and Anna is about one metre fifty-five, so
the whale's body should be roughly TEN TIMES her height nose to tail. Nothing in the
set was at ten, and the two newest were wrong in opposite directions a week apart in
the feed.

Each picture looked fine on its own. That is the whole problem: a ratio has nothing
to be wrong against until you put the pictures side by side. The same blindness as
Anna's skin tone reading fine until her mother and grandmother were in frame with
her - but worse, because these were made a week apart and never seen together until
Bridge said so.

SO: the scale is now written into FINBACK in sched/characters.py, with the number and
with both failure modes named, because "enormous" is not a measurement and the model
will happily draw a dolphin or a continent. Rewritten WHOLE, not added beside the old
text - see the conch.

AND: before queueing a picture of a recurring character, PUT IT BESIDE THE EXISTING
ONES AT THE SAME WIDTH and look. One strip, four images, thirty seconds. It is the
only way a ratio error is visible at all.

Both pictures were regenerated. The 19 Oct one had already published, so the post
keeps the old art and the library carries the corrected version for reuse as a
collage panel. page20-riding-the-whale is still the remaining outlier and is flagged
to Bridge rather than quietly replaced.

CHECK A CHARACTER AGAINST THE OTHER PEOPLE IN THE SAME FRAME

24 Oct 2026. Anna sits between her mother and her grandmother under the stars.
The ANNA string was pasted, and on its own the picture looked fine. But she read
one shade lighter than the two women either side of her - and the book says deep
chocolate-brown. Alone in a frame that drift is invisible; beside her own family
it is obvious.

So when a picture puts a character next to other people, do not only ask "does
this match the description". Ask "does she match the people she is related to".
Regenerated, naming the comparison in the prompt - all three the same depth, and
light the faces warmly enough that deep brown skin does not go grey under a night
sky. Right on the second attempt.

Same rule for the boat. SLOOP now lives in sched/characters.py beside ANNA,
FINBACK, MOTION and CONCH, because a C1 rig is exactly the kind of thing a prompt
loses: one mast well forward, one mainsail, NO jib, boom past the stern, shallow
wooden hull, a pry board for the crew to sit out on. Pasted on 22 Oct, correct
first time.

DON'T STATE OUR OWN PROCESS AS FACT EITHER

Same day, the caption audit caught "every colouring page in the activity book
starts as a drawing somebody works out in full, then has the colour taken back
out". That is a claim about how GDS actually produces its pages, written because
it made a satisfying sentence, with nothing behind it. It is the same error as
describing a page layout nobody has seen - the subject was just closer to home,
which made it easier to miss. Rewritten to describe the four pictures in the
collage, which is all I actually know.

DRAW REAL ANIMALS FROM A REAL REFERENCE - AND ASK BRIDGE FOR THE PHOTO

Bridge, 14 Oct 2026, on the queen conch queued for Sunday 18 October:
  1. "The image looks more like a snail, search for a more accurate online image to mirror."
  2. "The animal resides inside the shell, it does not carry the shell on its back."
  3. "The image is still incorrect, the body emerges from the broader pink opening."
  4. "Let me know if you would like an image attached here."  <- the one that ended it.

FIVE regenerations. The first four were me reading prose descriptions and guessing
at a shape. The fifth mirrored the photograph she sent and was right first time.

THE LESSON IS NOT "look it up". I did look it up, three times, and wrote three
confident wrong rules into this file:
  - v4: body a bulky mass slung underneath, shell perched on top like a hermit crab.
  - v7: I over-corrected to "nothing comes out of the pink opening, it all comes out
    of the narrow front spout, the pink opening must be EMPTY" - citing the siphonal
    canal and the stromboid notch. Written as fact. Wrong, and the search results I
    leaned on were about where ONE eyestalk pokes through, not where the animal sits.
  - Each time the prose matched what I had written and I believed the picture.

THE LESSON IS: for anything with a shape, prose is not a reference. A photograph is.
ASK BRIDGE FOR ONE EARLY - she knows these subjects and she offered unprompted. One
photo was worth three searches and four renders.

WHAT A QUEEN CONCH ACTUALLY LOOKS LIKE, from her photograph:

  The animal sits DOWN INSIDE the shell's opening, cradled by the broad pink flared
  lip, framed by pink the way someone stands in a doorway. Nothing hangs out
  underneath. The shell's outline IS the animal's outline. Down in that opening you
  see a hard dark brown-black CLAW-SHAPED OPERCULUM curved like a small sickle, the
  mottled olive-brown speckled foot, and towards the front a short blunt orange-tan
  snout and two large GOLDEN-YELLOW eyes with black pupils on short sturdy stalks.
  The shell is squat, blunt-knobbed along the shoulder, pale cream and tan outside
  with only a trace of algae, and the glossy pink runs from pale at the rim to deep
  rose in the throat. That pink flare is what a Bahamian child knows a conch by.

This lives as CONCH in sched/characters.py, beside ANNA and FINBACK, for the same
reason they do: a rule written as prose does not survive contact with a busy prompt.
Paste the string. If a correction changes it, rewrite the string - do not add a
second rule beside the first, which is how v7 ended up arguing with v4.

THE GENERAL RULE: before drawing any real creature, place or object a Bahamian
child would recognise, get a REFERENCE IMAGE, not a description. If one is not to
hand, ask Bridge before rendering, not after four attempts. And if a correction
about shape has more than one plausible reading, ask which - the same rule the
water instruction taught, and I broke it again here by guessing at number 3.

PUBLISH EVERY NEW PICTURE TO THE PICTURE LIBRARY
=====================================================================
The picture library at https://pictures.gdsbahamas.com/ is a public site where anyone can download the artwork and repost it. Readers ask for these pictures constantly, and the library is how that turns into book sales: every downloadable file has a caption band drawn underneath it carrying the book's title, the address pictures.gdsbahamas.com in readable type, and a QR code that opens that book's page in the library — which carries both the blurb and the Buy on Amazon button. It points at the library rather than straight at Amazon so that a shared picture brings someone to all six books and every other free picture, not just one product page. A raster image cannot hold a clickable link and every social platform strips EXIF metadata, so the link has to live in the pixels. It survives download, repost, compression, and even a photograph of a screen.

DO THIS FOR EVERY IMAGE YOU GENERATE, right after the Cloudinary upload above. One command per image:

  python3 brand.py --image <local png> \
    --title "<the exact book title>" \
    --slug <girl-whale|girl-whale-activity|regatta|regatta-activity|atb-upper|atb-lower> \
    --name <the same short-description-YYYYMMDD you used for the Cloudinary public_id, WITH -bhm appended> \
    --upload

THE `-bhm` SUFFIX IS NOT OPTIONAL. The site builds its URLs as
`gds-share/<slug>/<name>-bhm.png`, so a branded upload named without it 404s on every
card. This happened on Sep 15, 2026 and was only caught by fetching the live URLs
rather than trusting the upload confirmations. Do NOT pass --url: the QR destination
defaults to that book's library page, which is what it should be. The command adds the
band, uploads the branded copy to `gds-share/<slug>/<name>`, and tags it `gdsshelf`.
The site reads Cloudinary's public resource list on every page load, so the picture
appears with no deploy and no commit.

`brand.py` lives in the repo `bridgettemackey-dot/gds-picture-library`. If it is not already on disk, clone that repo. It needs `pillow` and `qrcode` (`pip install qrcode`). If you genuinely cannot get it working, DO NOT invent your own band — post to Buffer as normal, then say plainly in your summary which pictures did not reach the library and why, so Bridge can add them by hand.

Never publish a picture to the library that you would not publish to the public feed. Rule 1 applies to it in full.

--- THE CATALOGUE ---
REAL ARTWORK FROM THE BOOKS. Prefer these over anything generated.
  gds/girl-whale/cover-20260825                      — the cover of The Girl and The Whale
  gds/girl-whale/page12-anna-20260828                — Anna's character portrait, page 12 (CANONICAL)
  gds/girl-whale/page20-riding-the-whale-20260826    — page 20, Anna riding the whale over the island
  gds/girl-whale-activity/title-page-20260826        — the activity book's title page
  gds/atb-upper/page-junkanoo-rush-rgb-20260915      — REAL colouring page: Junkanoo rush out on Bay Street,
                                                       re-rendered from the book PDF. USE THIS, not the older
                                                       page-junkanoo-rush-20260830, which fails on Instagram.
  gds/atb-upper/page-island-life-rgb-20260915        — REAL colouring page: three generations of a family
                                                       standing together at a festival — a grandmother with a
                                                       straw basket, a woman in a headwrap, a boy holding a small
                                                       flag, a man in a straw hat, an older man with a walking
                                                       stick and a drink; tents, bunting, palms and a sloop behind.
                                                       USE THIS, not page-island-life-20260830.
  gds/regatta/page-watching-the-race-rgb-20260915    — REAL colouring page: a boy watching a sloop race.
                                                       USE THIS, not page-watching-the-race-20260830.
  gds/atb-upper/cover-20260915                       — THE COVER of All Things Bahamian: Upper Elementary, in
                                                       FULL COLOUR: four children with binoculars, an open map, a
                                                       notebook and coloured pencils, turquoise water behind
  gds/atb-lower/cover-20260915                       — THE COVER of the Lower edition, FULL COLOUR: three younger
                                                       children at a beach table with crayons, showing a
                                                       half-finished colouring page
  gds/atb-upper/map-of-the-bahamas-20260915          — REAL page: an outline map of the whole archipelago with
                                                       EVERY island and cay correctly named, north arrow and scale
                                                       bar. RULE 3 forbids generating a map — this is the
                                                       Bahamas-wide map asset. Use it rather than attempting one.

GENERATED ILLUSTRATION, all people-free unless noted. The five Anna pictures below were regenerated on
Sep 7, 2026 and now match page 12.
  gds/girl-whale/anna-meets-the-whale-20260907       — Anna underwater meeting the cosmic whale
  gds/girl-whale/on-the-outrigger-20260907           — Anna on an outrigger canoe, whale below the waterline
  gds/girl-whale/golden-shore-20260907               — Anna on volcanic rock at golden hour
  gds/girl-whale/reef-at-sunset-20260907             — Anna at the reef as the whale rises
  gds/girl-whale/beach-at-sunset-20260825            — watercolour, Anna walking the beach at sunset
  gds/girl-whale/cosmic-whale-night-20260906         — starfield humpback in the night sky, no people
  gds/girl-whale/anna-hears-the-song-v2-20260914     — Anna on volcanic rock at dawn, listening, a whale spouting
                                                       far out. Age checked against the 12-15 rule. Use the -v2
                                                       name; the version without it reads about ten and is retired.
  gds/girl-whale-activity/reading-corner-20260902    — classroom reading corner still life, no people
  gds/atb-upper/worktable-sketches-20260830          — illustrator's table of Bahamian sketches and objects
  gds/atb-upper/junkanoo-detail-20260902             — close-up of a Junkanoo costume with drum and cowbell
  gds/atb-upper/pencils-sloop-drawing-20260906       — half-coloured outline of a single-masted Bahamian sloop
  gds/atb-lower/crayons-table-20260902               — crayons and a part-coloured flamingo drawing
  gds/atb-lower/flamingo-seagrape-20260902           — bright simple flamingo among sea grapes
  gds/regatta/sloops-at-salt-pond-20260830           — three Bahamian sloops racing, no identifiable people
  gds/regatta/souse-and-johnnycake-20260906          — chicken souse and johnny cake by the sea, no people
  gds/regatta/writers-desk-longisland-v2-20260905    — writer's desk with an accurate, correctly spelled hand-drawn
                                                       map of Long Island. THE ONLY GOOD LONG ISLAND MAP ASSET.
                                                       Reuse it rather than attempting a new one.
  gds/regatta-activity/deans-blue-hole-20260831      — Dean's Blue Hole, no people
  gds/regatta-activity/blue-hole-from-the-cliff-20260916 — Dean's Blue Hole seen from the limestone cliff above
  gds/regatta-activity/nature-study-desk-20260906    — school desk with blank paper and pencils, no text anywhere

  Each of the above has a branded twin on the picture library, at the same path under `gds-share/` instead of
  `gds/` and with `-bhm` appended to the name. Do not re-brand those; only brand pictures you newly generate.
  (An older `-lib` twin also exists for each, carrying the superseded address. It stays live so that anything
  already shared keeps working, but never post one or link to one.)
  The `gds-ig/` folder holds a failed experiment from Sep 12, 2026 — do not use anything in it.

  RETIRED, do not use: the earlier Anna pictures at anna-meets-the-whale-20260830, launch-bundle-v2-20260830,
  golden-shore-20260902, reef-at-sunset-20260828 and beach-at-sunset-20260828 are off-model. So are
  gds/regatta/writers-desk-20260902 and gds/regatta/writers-desk-longisland-20260903, whose island shape is wrong.
  So is gds/girl-whale/anna-hears-the-song-20260914 (no -v2), where Anna reads about ten years old.
  The three 564x846 greyscale originals named above fail on Instagram — use their -rgb-20260915 replacements.

=====================================================================
BUFFER — VIA curl, NOT THE MCP CONNECTOR
=====================================================================
Endpoint https://api.buffer.com/graphql, header `Authorization: Bearer $BUFFER_API_KEY`. Verified working Aug 30 – Sep 15, 2026.

Organization `6a87c5fd3160101448e2db31`.
Channels — Facebook `6a87c738ccaf649a67e82609`, Instagram `6a8bbcd7ccaf649a6704f154`, Pinterest `6a8bbd26ccaf649a6704f202`.

COUNT THE QUEUE (run this first, every time). Note the inline fragment on ImageAsset — `image` is not on the Asset interface and the query errors without it:

  curl -sS -X POST https://api.buffer.com/graphql \
    -H "Authorization: Bearer $BUFFER_API_KEY" -H "Content-Type: application/json" \
    -d '{"query":"query($i:PostsInput!){posts(first:60,input:$i){edges{node{id status dueAt channelService text assets{ source ... on ImageAsset{image{width height}}}}}}}","variables":{"i":{"organizationId":"6a87c5fd3160101448e2db31","filter":{"status":["scheduled"]}}}}'

CHECK FOR FAILED POSTS TOO, every run. A post that Buffer accepted can still fail hours later when the platform rejects it, and it lands in status `error` where nobody sees it. Run the same query with `"status":["error"]` and add `error{message rawError}` to the node selection. `rawError` carries the real reason; `message` is generic and useless. Report anything you find, and re-queue it fixed at a future time — a post already in `error` cannot be revived with editPost, so create a fresh one and delete the failed one with `deletePost`.

Query shape notes, all learned the hard way: `posts` takes `input` (an object with `organizationId` and an optional `filter`) plus a top-level `first:` argument — there is no `limit` inside the input. `organizationId` is typed `OrganizationId!`, not `String!`. `filter.status` is `[PostStatus!]` and the valid values are draft, error, needs_approval, scheduled, sending, sent. On the Asset interface, `source` is the image URL; on ImageAsset, `image` exposes `width`, `height` and `altText` but not a URL. On Post, `error` is a `PostPublishingError` with subfields `message`, `rawError` and `supportUrl`, so it needs a selection set. `deletePost` returns a union of `DeletePostSuccess { id }` and `VoidMutationError { message }` — not the `PostActionSuccess` shape the other mutations use. Post `metadata` is a union: to read a scheduled Pinterest pin back you need `... on PinterestPostMetadata{ title url board{ ... on PinterestBoard{ name } } }`, and note that `board` returns Buffer's internal id, NOT the boardServiceId you must send back on an edit — map it by board name using the routing table below.

SCHEDULE A POST:

  mutation($input: CreatePostInput!) {
    createPost(input: $input) {
      ... on PostActionSuccess { post { id status dueAt channelService } }
      ... on InvalidInputError { message }
      ... on RestProxyError { message code }
      ... on LimitReachedError { message }
      ... on NotFoundError { message }
      ... on UnauthorizedError { message }
      ... on UnexpectedError { message }
    }
  }

`input` takes: `channelId`, `text`, `mode: "customScheduled"`, `schedulingType: "automatic"`, `dueAt` (ISO 8601, e.g. "2026-09-09T14:00:00Z"), `assets`, `metadata`.

  assets: [{"image":{"url":"<cloudinary url — derived 4:5 JPEG for Instagram, 2:3 PNG for FB/Pinterest>","thumbnailUrl":"<same>","metadata":{"altText":"<under 500 characters>"}}}]

  metadata per platform:
    Facebook  {"facebook":{"type":"post"}}
    Instagram {"instagram":{"type":"post","shouldShareToFeed":true}}
    Pinterest {"pinterest":{"boardServiceId":"<see routing>","title":"<pin title>","url":"<amazon link>"}}

TO FIX AN ALREADY-SCHEDULED POST use the same shape with `editPost` and `EditPostInput`, passing `id` plus the FULL `text`, `assets` and `metadata` — a partial edit is rejected. Omit `mode` and `dueAt` to keep its existing slot.

ALWAYS read the response body. A GraphQL error comes back with HTTP 200 and an `errors` array or an error variant in the payload — never assume success from the status code alone.

Pinterest board routing — match on TITLE first, then pillar:
- Bahamian Coloring Pages `830421687481393074` — both All Things Bahamian editions and both Activity Books
- Long Island Bahamas `830421687481393086` — Regatta place and travel content
- Bahamian Culture for Kids `830421687481393085` — Classroom & Library and Bahamian Culture pillars on any title
- GDS Reading Series `830421687481391572` — both readers, and anything that fits none of the above

Known constraints, each one learned from a real failure:
- Facebook posts fail without `metadata.facebook.type`.
- Instagram and Pinterest reject a post with no image — drafts included. There is no way to park a half-finished one. Get the Cloudinary URL first.
- Pinterest rejects alt text over 500 characters, at publish time, not at scheduling time.
- Instagram intermittently fails to fetch an image even when the URL is provably healthy, and NO measured property predicts it — an RGB 1080x1350 progressive JPEG on a derived URL failed on Sep 21. Use the DERIVED URL, avoid the three greyscale originals, check for errors the morning after every publishing day, and re-queue a failure with a different encode. Do not redesign the pipeline.
- Never publish immediately — always `customScheduled` with an explicit `dueAt`.

Post times: late morning or early evening in America/Nassau tends to perform best. Stagger the three platforms within a day rather than firing them at the same minute. When a day carries two slots, separate them by several hours rather than stacking them. A pattern that works: first slot at 14:00 / 14:20 / 14:40 UTC for Facebook / Instagram / Pinterest, second slot at 19:00 / 19:20 / 19:40 UTC.

=====================================================================
VERIFY, THEN REPORT
=====================================================================
After scheduling, re-query the posts you created and check all five things:

1. Every image URL returns HTTP 200 with a `content-type` of `image/*`:
     curl -sS -o /dev/null -w "%{http_code} %{content_type} %{size_download}\n" "<image url>"
   A URL returning HTML is a dead host and the post is already broken however healthy it looks in Buffer.

2. Every INSTAGRAM post's image ratio is between 0.8 and 1.91 and its content-type is image/jpeg. The re-query returns `image { width height }` — compute width/height and confirm.

3. Every INSTAGRAM image, downloaded and opened, reports colour mode RGB and not L.

4. Every alt text is under 500 characters.

5. Every caption contains the GDS-Images line, and on Instagram it sits above the hashtags.

Fix any failures before finishing.

Then report, organised BY DATE. For each date list the platforms with: title, pillar, full copy, and the image used. Close with:
- the total number of posts you created this run, and per channel
- what was scheduled versus skipped, and why
- current queue depth per channel against the cap of 10
- any post found in `error` status from previous runs, its `rawError`, and what you did about it
- how many slots used newly generated artwork versus catalogued assets, against the roughly half-and-half target
- which new pictures reached the picture library, and any that did not, with the reason
- confirmation that every image URL verified
- confirmation that every Instagram image is 4:5 or wider, served as JPEG, and reports mode RGB
- confirmation that every alt text is under 500 characters
- confirmation that every caption carries the GDS-Images line
- confirmation that Anna reads as between twelve and fifteen in any image where she appears, and matches page 12 — her long loose dark hair and her floral sundress
- confirmation that every caption describes what is ACTUALLY in its picture, checked against the picture or against BOOK-CONTEXT.md, not inferred from the filename
- confirmation that no image carries generated text, and that anything factual on an image was drawn rather than generated
- which image model you used, and whether you had to fall back from gpt-image-2.5-sunburst
- any slot skipped for a missing purchase link
- anything that needs Bridge's attention before the next run

Optimise the summary for fast scanning — Bridge should be able to work top to bottom without hunting.

Timing note: this routine fires at 22:00 UTC, which is 6pm Eastern during EDT. Daylight saving ends Nov 1, 2026, after which 22:00 UTC is 5pm Eastern. If this run is on or after Nov 1 and the cron is still `0 22 * * 0,3`, say so in your summary — it should move to `0 23 * * 0,3`.

--- PINTEREST PINS STOPPED BEING PICKED UP ON 11 SEPTEMBER 2026 (SETTLED) ---

Buffer shows a flat zero for all 17 pins published from 2026-09-11 onward. Pinterest's
own PER-PIN analytics show about two or three impressions each. So a trickle
continues and Buffer is missing it - but at that size the difference does not matter,
and Buffer is close enough to right.

WHAT ACTUALLY CHANGED IS AMPLIFICATION, not distribution outright. Buffer's figures
for the 25 pins before the cutoff:

    1, 2, 3, 3, 3, 4, 7, 8, 8, 13, 21, 26, 29, 29, 29, 48,
    141, 141, 147, 150, 217, 249, 249, 255, 657

    median 29 · nine pins over 100 · nine pins under 10

Since the cutoff: seventeen pins, none above single figures.

Note the shape carefully. The quiet baseline was ALWAYS there - nine of those
twenty-five pre-cutoff pins earned under ten impressions as well. What has stopped is
the breakout: roughly a third of pins used to get picked up and carried to a few
hundred people, and none has since. Older pins are still circulating and still gaining
(+203 in one day), which is what keeps Pinterest's account-level chart rising.

RULED OUT, with evidence, not worth re-testing: publishing (all pins live, HTTP 200);
the Buffer pipeline (older pins demonstrably still gaining); a Buffer outage (Facebook
and Instagram reported normally throughout); the Buffer channel connection
(isDisconnected/isLocked/isQueuePaused all false); pin titles; boards; destination
links; image aspect ratio (post-cutoff pins at the favoured 2:3 1024x1536 do no better
than the square ones).

FOUR WRONG CALLS WERE MADE BEFORE THIS SETTLED:
  1. "Missing pin titles" - several post-cutoff pins carry full titles and still
     score nothing.
  2. "Buffer is under-reporting" - inferred from Pinterest's ACCOUNT-LEVEL chart,
     which the older pins explain entirely on their own.
  3. Recommending a Buffer reconnect as the fix. Harmless, but not the problem.
  4. "Pinterest shows zero too" - it shows two or three, not zero. Corrected by
     Bridge after she read the per-pin figures.
Every one came from reading a correlation as a cause, or from taking a rough answer as
an exact one. Two lessons for this file: an account-level total can never settle a
per-item question, and when a number decides something, get the number rather than a
yes or no.

WHAT TO ACTUALLY DO - none proven as the trigger, all of them things that make a small
commercial account look like spam to Pinterest:
- Check for a Pinterest notice or email dated around 10-11 September. An account
  action usually comes with one. If there is one, appeal it; that is the direct route.
- CLAIM gdsbahamas.com in Pinterest settings. GDS owns the domain. A claimed domain is
  the strongest trust signal Pinterest offers a publisher, and the account has none.
- STOP PINNING STRAIGHT TO AMAZON. Six amazon.com/dp/ links cycling daily from a small
  account is the classic affiliate-spam signature. The per-book landing pages exist and
  are live: https://pictures.gdsbahamas.com/b/{gw,gwa,reg,rega,atbu,atbl}/ - all return
  200. Pin to those; they carry the buy link onward.
- No duplicate images. Five were pinned twice, and Pinterest merged one (the 16 Sep pin
  of writers-desk-longisland-v2 displays the 7 Sep pin's title).
- Ease the cadence. One to two pins every single day from a young account is
  aggressive. Three or four a week until the breakouts return.

WATCH FOR: a pin published on or after 11 September clearing a couple of dozen
impressions. That is the amplification returning, and it is the signal that matters -
not the first non-zero number, which Pinterest already shows.

--- ADDING A PICTURE TO THE LIBRARY SITE: RUN build_gallery.py ---

images.json is the source of truth, but the gallery cards are BAKED INTO
index.html. The runtime fetch only adds Cloudinary assets that are NOT already in
images.json - so adding an entry to the manifest without rebuilding the cards
makes that picture INVISIBLE. The manifest entry suppresses its own card. This
caught three pictures on 24 Sep 2026: they were uploaded, branded, listed and
pushed, and still did not appear on the site.

The full sequence for a new picture:
  1. upload the clean art to Cloudinary as gds/<slug>/<name>-<YYYYMMDD>
  2. brand.py --name <name>-<YYYYMMDD>-bhm --upload      (the -bhm is not optional)
  3. add the entry to images.json
  4. python3 build_gallery.py                            (rebuilds the cards)
  5. commit and push both files

build_gallery.py emits one card per unique `branded` path, so a picture can never
appear twice however many times it is listed. Run it with --check to see what
would change without touching anything.

VERIFY AFTERWARDS that every card resolves. On 24 Sep one card had been 404ing
unnoticed - page-junkanoo-rush-rgb-20260915 was listed with a branded path that
had never been uploaded, because the -bhm suffix was missed at branding time.
Four manifest entries still carry branded paths without the -bhm suffix
(atb-upper/cover-20260915, atb-upper/map-of-the-bahamas-20260915,
atb-lower/cover-20260915); those three DO resolve and are fine as they are - do
not "fix" them into names that do not exist.

--- BUFFER IS ACCURATE ON FACEBOOK AND INSTAGRAM (VERIFIED 24 SEP 2026) ---

Checked post by post against Meta's own Graph API, both accounts, since 1 August.

INSTAGRAM - EXACT MATCH on every metric, 33 media on both sides:
    reach 24=24 · views 29=29 · likes 19=19 · comments 40=40 · saves 0=0 · shares 0=0

FACEBOOK - 38 posts on both sides:
    clicks 10=10 exactly.
    reactions: Meta 21, Buffer 19. The whole difference is two posts from 26 Aug
    where Meta says 3 and Buffer says 2. Every one of the other 14 posts with
    reactions matches exactly. Buffer's snapshot is from 23 Sep 22:46 and does not
    appear to backfill the oldest posts, so this is staleness of 2, not error.
    impressions: CANNOT BE CHECKED. Meta has removed impressions and reach from
    the Pages API entirely (see dashboard/README.md).

WHAT THIS OVERTURNS: this file and the dashboard both used to say Instagram's zero
saves and zero shares were "far more likely to be Meta not reporting than nobody
ever saving". WRONG. Meta itself returns zero. Nobody has saved or shared an
Instagram post. The 40 comments against a reach of 24 are also real and confirmed.

So stop doubting Buffer on Meta. The numbers are small because the audience is
small, not because the instrument is faulty.

DO NOT extend that verdict to Pinterest - see the next section. It was written here
on 24 Sep that Pinterest had been "confirmed accurate in Buffer". That was based on
one spot check and it is WRONG.

--- BUFFER UNDER-REPORTS PINTEREST BY ABOUT 40 PER CENT (24 SEP 2026) ---

Checked against a Pinterest analytics CSV export covering 24 Aug - 23 Sep, matched
pin by pin on the pin id. 39 pins matched.

    Pinterest  4,104 impressions
    Buffer     2,445 impressions

BUFFER IS LOWER ON ALL 39 PINS. Not one matches. The gap ranges from a few per cent
to the worst case, the 5 Sep All Things Bahamian: Upper pin, where Pinterest says
1,605 and Buffer says 384 - Buffer showing under a quarter of it.

Part of this is lag: Buffer's snapshot was 23 Sep 22:46 and Pinterest's export
includes 22-23 Sep, which Pinterest itself marks as ESTIMATED and adjusts later.
Those two days alone carry 1,659 impressions. Older pins that had apparently settled
were also short in Buffer (30 Aug: 366 vs 294; 31 Aug: 826 vs 736), which at the time
looked like proof that lag was not the whole story.

TREAT THE "40 PER CENT" AS UNRELIABLE (noted 11 Oct 2026). Now that pins are known to
go on climbing for weeks, "settled" was an assumption, and those older pins were very
likely still moving too - so that gap may be lag as well. Buffer being LOWER on all 39
is solid; the SIZE of the gap is not. Do not quote 40 per cent as a figure.

TREAT EVERY PINTEREST FIGURE IN THE DASHBOARD AS A FLOOR.

THE "STALL" WAS WRONG. RETRACTED 11 OCT 2026. This section used to say:

    published before 11 Sep : 4,032 impressions across 22 pins
    published 11 Sep onward :    72 impressions across 17 pins
    "The best post-cutoff pin managed 10. Whatever changed on 11 September is
     genuine, and it is not a Buffer artefact."

Eight exports covering 23 Sep to 11 Oct show that was a MEASUREMENT ERROR, not a
finding. PINS RAMP SLOWLY. A pin sits at one to five impressions for one to three
weeks and then climbs, sometimes steeply:

    the 21 pins at 10 impressions or fewer on 23 Sep
        on 23 Sep :   101 impressions in total
        on 11 Oct : 2,274 impressions in total   - twenty-three times higher
        20 of those 21 have now cleared ten
        the best went 2 -> 13 -> 313 -> 512 -> 680

    whole account
        23 Sep :  4,104 impressions
        11 Oct : 12,335
        daily mean 1-10 Sep: 29/day     1-11 Oct: 362/day

Nothing stalled on 11 September. The pins published after it were simply days old
when they were measured, and a days-old pin reads as dead whether it is or not.
The error then hardened: a caveat went on the dashboard, the finding went into this
file and into the weekly brief, and every later run inherited it as settled fact.

THE RULE THAT COMES OUT OF THIS: JUDGE A PIN AT A MONTH, NOT AT A WEEK. Never
conclude anything about Pinterest reach from a single snapshot - a snapshot cannot
show a trend. Keep the exports in `dashboard/pinterest-exports/` and compare them.

That is the sixth wrong call on Pinterest in this project. The pattern in all six:
reaching a confident conclusion from one reading, then defending it. When Pinterest
numbers look wrong, the first question is always "how old is this pin?"

REFRESHING THIS: export Analytics overview from Pinterest, drop the CSV into
`dashboard/pinterest-exports/`, and run `python3 dashboard/pinterest_csv.py` - it
reads every export in that folder and writes `dashboard/pinterest.json`, which the
dashboard's Pinterest panel renders. The export is several stacked sections, not one
table; the importer handles that. KEEP THE OLD EXPORTS. Several snapshots are what
make the ramp visible; one export on its own is what produced the stall error.

--- INSTAGRAM RESCUE JOB (ig_rescue.py) ---

Buffer's Instagram error - "Failed to create media container for instagram: the
media could not be fetched from this URI" - IS Meta's own POST /<ig>/media step.
Buffer is relaying Meta, not failing itself, and it tries EXACTLY ONCE. That is the
whole problem. Every post re-queued by hand has eventually published, so the fault
is transient and a retry is the entire fix.

`ig_rescue.py` finds Instagram posts Buffer marked `error` and publishes them
directly through Meta, retrying the container step up to 4 times (0s, 20s, 60s,
120s), polling the container until FINISHED, then publishing and clearing the dead
post out of Buffer.

    python3 ig_rescue.py --dry-run    # everything except the final publish
    python3 ig_rescue.py              # for real

GUARDS, because this posts publicly:
  - only posts Buffer marked `error`; never anything scheduled or already sent
  - instagram channel only
  - at most 3 per run, so a bad state cannot empty the queue onto the account
  - nothing older than 7 days
  - the Buffer post is deleted only AFTER Meta confirms publication

THIS DOES NOT REPLACE BUFFER and does not stop the failures. Buffer still schedules
and publishes everything on all three channels. The rescue only catches what Meta
refused first time, within the hour instead of the next day.

NEEDS instagram_content_publish ON THE TOKEN. It is already added to the app, but a
token only carries what was ticked when it was generated. Without it every call
returns "(#10) Requires instagram_content_publish permission to manage the object".

September rate for context: 10 failed attempts against 30 publications, about one
in four. Six explanations have been tried and all six were wrong; do not attempt a
seventh from the outside. Retrying is what works.

--- THE SCRATCHPAD DOES NOT SURVIVE. KEEP EVERYTHING IN THE REPO. ---

On 27 Sep 2026 the container was reclaimed between runs and took the scratchpad with
it - including sched_wk39 through wk42 and verify42.py, which the check-in prompt told
the next run to copy. They were gone. Everything had to be rebuilt from the runbook.

So: anything a future run needs lives in git.
    sched/wk<NN>.py     the week's schedule; copy the previous week's file
    sched/verify.py     pre-flight checks, run BEFORE queueing
    buffer_queue.py     what is errored and what is scheduled
    brand.py            caption band and QR
    build_gallery.py    rebuild index.html from images.json
    ig_rescue.py        republish Buffer's Instagram failures through Meta
    dashboard/          the activity dashboard and its Meta and Pinterest readers

A fresh container also has no pip packages: `pip install qrcode pillow reportlab`
before running brand.py.

--- NEVER INVENT BIOGRAPHY. THE AUTHORS ARE REAL CHILDREN. ---

On 30 Sep 2026 three scheduled posts said Zhané "wrote it after living there",
meaning Hawaii. SHE HAS NEVER BEEN TO HAWAII. The Girl and The Whale is fiction.
Nobody had told me she lived there; it was not in BOOK-CONTEXT.md or anywhere else.
It was invented while writing a caption because it made a tidier story. Bridge
caught it. All three were corrected before any of them published.

THE RULE: state nothing about a real person's life that is not written down in
BOOK-CONTEXT.md or said by Bridge. Not where they have lived, travelled, studied or
worked; not their age, school or family circumstances; not what inspired them. A
setting in a book is NOT evidence the author has been there. If a caption needs a
biographical fact to work, either find it in the files, ask Bridge, or write the
caption without it.

This matters more here than on a normal account. The authors are Bridge's children.
An invented detail about a child, published under a family imprint, is not a
rounding error.

What IS established and safe to say: Zhané Mackey wrote The Girl and The Whale.
Nicholas' Long Island family adventure in Going To The Regatta is a true family
account. The books are published from Nassau by GDS Publications.

And the honest version reads better anyway. "The book is set in Hawaii. The author
has never been there" is a far stronger opening than the invented one it replaced.

--- CHECK PLOT CLAIMS AGAINST "THE STORY, IN ORDER" BEFORE QUEUEING ---

5 Oct 2026. Two captions were written and caught in pre-flight, both asserting
things that are not true:

1. A caption called Anna's dance "how the book ends". It is NOT. It is step 6 of
   11, and NOTHING HAPPENS when she does it - she gives up, and only then does the
   whale appear. The book ends with Kelani shouting her full name, Anna admitting
   she wanted her mother to be proud, and the three of them under the stars.
2. A caption said All Things Bahamian "gives straw work a page". There is no straw
   section. The seven sections are national symbols, our islands, historic places,
   life in our seas, Junkanoo, the fruits of The Bahamas, and a final make-your-own.

Both were plausible, both were invented to make the caption land. Same failure as
the Hawaii one: a tidy sentence reached for ahead of a true one.

SO: before queueing, check every claim about what happens in a book against "The
story, in order" in BOOK-CONTEXT.md, and every claim about what a book CONTAINS
against the section list. If the file does not say it, do not write it.

The true version was better again. "She does the dance. Nothing happens." is a far
stronger opening than the invented ending it replaced.

## COUNT THE LEGS. ANIMAL ANATOMY IS A COUNT, NOT A MOOD

2 November 2026. The green turtle queued for Monday's ATB Upper carousel had
FIVE limbs — three down the near side and one on the far side. Bridge caught it;
the audit did not. Everything else about the picture was right, which is exactly
why it slipped: the eye checks colour, water and composition, and takes the
animal's body on trust.

The prompt had said only "its flippers spread mid-stroke". That is a mood, not a
count. Compare the conch: once CONCH said *how many* of what, *where*, the
pictures stopped drifting.

So, for any animal that recurs:

- State the limb count as a hard number in `characters.py`, with the instruction
  to count before finishing, and say what the WRONG answers look like.
- Say which limbs are visible from which angle, and give permission to omit a
  far-side limb when showing it would make the count read wrong.
- Then **count them yourself in the generated file**, zoomed in, before it goes
  anywhere near a collage. A panel at a quarter size hides a spare leg.

`TURTLE` was added to `characters.py` the same day. The same treatment is owed to
anything else with a body: the flamingo (two legs, one usually tucked), the
spiny lobster (antennae, no claws), the Nassau grouper.

## PASTE `ANNA` EVEN WHEN THE PICTURE HAS NO COLOUR IN IT

4 November 2026. The Behind the Scenes picture for Wednesday showed five
uncoloured pencil sketches of Anna, and in every one she read about eight years
old. Bridge caught it.

The prompt had said "a girl" and never pasted `ANNA`. The reasoning at the time
was defensible and wrong: a graphite sketch has no skin colour and no hair
colour, so the character block looked irrelevant. But `ANNA` is not only a
palette. It fixes her AGE, her BUILD, her head-to-body ratio and the length of
her dress — and those survive into a monochrome sketch perfectly well. Strip the
block out and the model falls back to its own idea of "a girl", which is a small
child.

**Paste the character block into every picture the character appears in — line
art, pencil rough, silhouette, thumbnail, colouring page, all of it.** If part
of it genuinely cannot apply, say which part is suspended and why, and state
that everything else still holds. Do not drop the block.

Two things make the age check reliable, and both are in `ANNA` now:

- A ratio, not an adjective. Her head is about a SEVENTH of her height. "Not a
  little girl" is advice; one-seventh is a measurement.
- A second person in the frame to measure against. Standing, she reaches a grown
  man's shoulder. The dock sketch is where v1 gave itself away — she was
  waist-high to a seated fisherman.

## PINTEREST REJECTS A PIN OVER 500 CHARACTERS, AND IT REJECTS IT AT QUEUE TIME

4 November 2026. `verify.py` passed with 0 problems, and then three of the six
Pinterest posts failed in the middle of the run: *"Invalid post: Pinterest posts
cannot exceed 500 characters."* The week went out part-queued — fifteen of
eighteen — and had to be finished by hand.

This is a different animal from an Instagram failure. Instagram fails at PUBLISH
time, intermittently, and the fix is to retry. This fails at QUEUE time, every
time, deterministically, and no amount of retrying helps. It is a content bug,
and it was checkable before the run.

The 500 counts the WHOLE description: the body, the GDS-Images line and the
Amazon links. A pin body that reads as comfortably short locally is over the
limit once `tail()` has added roughly 100 characters of link and attribution.

`verify.py` now checks `len(pin) <= 500` and `len(pin_t) <= 100`. The wider
lesson is the one that keeps recurring here: **every limit the platform enforces
belongs in verify.py, not in a human's memory.** When a post is rejected for a
rule verify.py does not know, add the rule before re-queueing — the fix to the
week is not finished until the check exists.

## PASTE `SLOOP` TOO — AND verify.py NOW REFUSES A RETIRED PATH

7 November 2026. `regatta-i-spy-20261014` had been live on the picture library
since 14 October showing sloops with **a mainsail and a jib**. The book teaches
the C1 class: one mast, one enormous mainsail, **no jib**. `SLOOP` has said so
in `characters.py` since 22 October. It was simply never pasted into that
picture's prompt.

That is the same failure as Anna's uncoloured sketches on 2 November, one step
further out: the blocks in `characters.py` are not only for characters. **If a
picture contains a sloop, a conch, a turtle or Anna, paste that block — whoever
or whatever else the picture is mainly about.** The i-spy page is a seek-and-find
about shells; the sloops were scenery, and scenery is where a rule gets skipped.

Regenerated with `SLOOP` pasted and the book's own counts stated as counts, the
way `TURTLE` states the limb count — Regatta I-Spy is **6 shells, 5 starfish,
4 fish, 3 small sloops**, so those are numbers to hit and then count in the
output. The first attempt gave five shells; the second gave six.

**And the durable half of the fix.** A retired picture does not stop existing:
Cloudinary overwrite is disabled, so the old public_id still serves 200 forever
and every URL check passes. Only `images.json` knows the path is dead. That is
how the Glass Window error came back in a rebuilt collage four days after it was
fixed. `verify.py` now loads the `retired` list and fails any slot — hero or
panel — that points at one.

A consequence worth knowing: **old week files now fail verify, and that is
correct.** `wk47.py` and `wk50.py` reference paths retired since they ran. They
are the record of what was published and must NOT be edited to match today's
library. Run verify against the week you are about to queue, not against history.

## THE IMAGE MODEL WILL REFUSE A LONE CHILD IN LOW LIGHT — CHANGE THE SHOT, NOT THE BLOCK

8 November 2026. The purple-glow picture was refused twice by the image model's
OUTPUT-stage safety system: HTTP 400, `moderation_blocked`, category "other".
Nothing was written either time, and the batch script died on it, so the four
jobs behind it never ran — **put each picture in its own try, or run them in
separate calls, so one refusal does not take the week's artwork with it.**

The likeliest trigger is the combination the prompt asked for: a lone
thirteen-year-old, dusk, water, and `ANNA`'s build clauses, which are clinical
because they have to be ("flat-built", "no curves", the dress, barefoot).

**The fix is never to trim `ANNA`.** Editing the canonical block to get past a
classifier would quietly undo the thing it exists to protect, and the next
picture would drift. What changed was the SHOT:

- Anna moved from the foreground to the middle distance, small in frame.
- Seen from BEHIND, so the prompt stops describing a child's face and body.
- Standing on dry rock, not in the water.
- The prompt leads with the landscape and says so: "THE LANDSCAPE IS THE
  SUBJECT".

`ANNA` was pasted whole, unchanged, and the third attempt went through.

A cost worth knowing: from behind, the three-way check is only partial. Skin,
hair, the crown braid, the dress, barefoot and build are all checkable; her face
is not. Say so in the report rather than claiming a full check.

## THE PUBLISHED ALTS ARE A BACKLOG, NOT A CLEAN SLATE

16 November 2026. Using `anna-meets-the-whale-20260907` as a collage panel meant
reusing its images.json alt verbatim — and that alt turned out to fail two rules
the library now holds itself to. It said "a girl of about thirteen ... with long
dark hair" and never said CHOCOLATE-BROWN SKIN, so verify.py's Anna check would
have rejected it; and it published her age as a fact, which rule 2 forbids.

A sweep of every alt that mentions Anna found **ten more in the same state**:

- Missing both required phrases: `page12-anna-20260828`, `anna-meets-the-whale-
  20260907`, `on-the-outrigger-20260907`, `golden-shore-20260907`,
  `reef-at-sunset-20260907`, `beach-at-sunset-20260907` — the early-September
  batch, written before the rule existed.
- Stating her age as a fact: `anna-meets-the-whale-20260907`,
  `annas-dance-at-sunset-20261007b`, `anna-on-the-glowing-fin-20261019`,
  `under-the-stars-20261024`, `gran-gran-covers-for-anna-20261029`,
  `choosing-the-pages-20261104`.

Only the one being published was corrected in that run; the rest were reported to
Bridge rather than swept silently, because each needs its picture LOOKED AT to
write an accurate alt and that is a task of its own, not a line item in a queueing
run.

**The general lesson: a rule added mid-project does not reach backwards.** Every
rule in this runbook was added the week something went wrong, and everything
published before that week is still in the old state. When a rule is added, ask
what already in the library breaks it, and either fix it then or write the
backlog down. The alts are the public accessibility text on
pictures.gdsbahamas.com, so this one is worth clearing.

## AND: COPY ANCHORS OUT OF THE FILE. EVERY TIME.

Same day, three patches in a row missed or misfired because the anchor was typed
from memory rather than copied: a line wrapped differently than I had assumed, a
replacement left "The activity book has a page called Label the Humpback Whale is
one of its pages", and a block rewrite ate both the `]` closing an `alts` list and
the `collage=` key under it.

Nothing reached Buffer, because the all-or-nothing guard aborted the misses and
verify.py caught the two structural breakages. But the cost was four extra rounds.
Use `grep -n` or `sed -n` to print the exact lines, locate them BY CONTENT, and
rewrite whole lines by index rather than matching long multi-line strings.

## A PLACE BRIDGE KNOWS BEATS ANYTHING WE CAN REASON OUT

19 November 2026. Bridge: the Glass Window's calm side "looks as if the waves
were simply erased." She was right — v2's Bight was a single flat plane with an
even caustic net over it, hard edges where water met rock, and a few milky
blotches that genuinely read as erasure.

But the water was only the first of three faults, and the other two were MINE,
found only because she kept looking at the drafts:

- Sample A/B drew the Bight as a **shallow rocky bay** full of coral heads.
  Bridge: *"there aren't so many rocks... its calm ocean that extends as far as
  the eye can see."* Both sides are open ocean to the same horizon.
- Sample C still showed **pale sand and caustics near the bridge**. Bridge:
  *"The shore line is not in plain sight."* The seabed is not visible at all on
  that side, which means no caustic patterns either — and my "sunlight reaches
  pale sand" clause was the thing generating the shoreline every time.

Both corrections are now in BOOK-CONTEXT under Eleuthera, quoted.

The lesson is rule 5 pointed at PLACES, and it is the conch all over again: I
reasoned a composition from a one-line summary and got it confidently wrong
twice. **Bridge has stood at these places. When a picture is of somewhere real
and she is reachable, show her a draft before the five-place correction, not
after.** Four samples cost one afternoon; a wrong picture in the library costs a
correction across five places and a rebuilt collage.

## A BOAT ON A BOOKMARK IS STILL A SLOOP

Recorded 2026-11-22, week 59.

Having just audited the published Regatta pictures for the jib error, I generated a
fresh one. The bookmarks prompt said "one with a single triangular-sailed sloop" and
`SLOOP` was not pasted, because a painted boat on a child's bookmark read to me as
decoration rather than as a sloop. What came back had a mainsail, a jib, a mast
amidships and no pry board — the same wrong boat, one rung further down.

**Paste `SLOOP` for every boat in a Regatta picture**, at any size, in any medium, even
a boat painted inside the picture by a character. "Single triangular-sailed" is a
description. `SLOOP` plus "COUNT THE SAILS: THERE IS EXACTLY ONE" is a count, and only
the count works. Regenerated once with the block pasted and it came back correct.

Audit result for the pre-`SLOOP` era (`SLOOP` dates from 22 Oct, so anything older is
suspect): of four published Regatta pictures with boats in them, three are correct —
`sloops-at-salt-pond-20260830`, `page-watching-the-race-20260830` and
`flags-over-the-regatta-20260927` all carry a single mainsail. Only
`design-a-regatta-flag-20261014d` is wrong: mainsail and jib, no pry board. It is
published. It was kept out of week 59's collage and `island-food-scramble-20261101`
used in its place.

**Bridge's decision, 2 Dec 2026: leave it.** It stays in the library and stays
published, jib and all. Do not regenerate it, do not retire it, and do not raise it
again. The rule still binds everything drawn from here on; this one picture is a
closed exception, not a standing defect.

## COPY THE BRANDED PATH OUT OF images.json — IT IS NOT ALWAYS `-bhm`

Recorded 2026-11-22, week 59.

Typed four collage panel paths from memory with `-bhm` on all of them. Two are not:
`island-lighthouse-20261021` and `plan-an-island-meal-20261022` have no suffix, and
`island-food-scramble-20261101` is `-v2-bhm`. collage.py 404s and the traceback does
not name which panel failed. Emit the paths from the manifest.

**And check the baked title line before accepting a collage.** The `atb-lower` slug
holds TWO book titles — 16 images branded "All Things Bahamian: Lower Elementary" and 4
branded "All Things Bahamian: My First Cultural Coloring Book" — under one ASIN.
collage.py's same-book check looks at the slug, so it passes a collage whose panels
advertise two different books. The first week-59 collage did exactly that;
`straw-market-20260909` was swapped for `queens-staircase-20261010` and rebuilt. Look at
the rendered collage, read the four caption bars, and make sure they agree.

**AND SOME CARDS CARRY A PICTURE CAPTION WHERE THE BOOK TITLE BELONGS.** Recorded
2026-12-22. Reading the bars on a week-67 collage caught three branded cards whose bar
read the picture's own caption instead of the book — so a collage built from any of them
advertised nothing. `inking-the-line-art-20261025` read "Inking the line art",
`colour-tests-for-cosmic-20261025` read "Colour tests for Cosmic", and
`the-crayon-tin-20261104` read "The crayon tin". **All three were re-branded on 22
December** from their clean originals, with `--title` spelled exactly as images.json's
`book` field: they are now `inking-the-line-art-20261025-bhm`,
`colour-tests-for-cosmic-20261025-bhm` and `the-crayon-tin-20261104-v2-bhm`, the old
paths are retired, and all three are GOOD to use as panels.

THE `-bhm` SUFFIX IS NOT A PROXY FOR THIS. The crayon tin had the suffix and still showed
a caption. The only way to know is to look: fetch the bottom strip of the branded asset at
`c_crop,g_south,h_260,w_1080/c_scale,w_640/<branded path>` and read it.

STILL CARRYING A CAPTION, not fixed: `junkanoo-costume-design-20261027-bhm` and
`proud-to-be-bahamian-20261027-v2-bhm`. That does not matter for a HERO, which posts the
clean path, but it does for a collage panel. `design-annas-dress-20261021` also has no
`-bhm` suffix and has not been checked.

## THE ALT LIMIT IS 480, NOT 500 — post.py TRUNCATES BEFORE BUFFER SEES IT

Recorded 2026-11-25, week 60.

`post.py`'s `asset()` sends `alt[:480]`. verify.py checked 500, so an alt between 481
and 500 passed verify and then lost its tail silently on the way out.
`create-your-own-island-legend-20261124` went out on 24 Nov at 483 characters and
published three characters short. verify.py now checks 480 on heroes and on every
panel alt, and says so in the message.

Nothing else was affected: a sweep of all 123 catalogued alts found that one only.

## THE CONTAINER WAS RECLAIMED AGAIN — 29 NOVEMBER 2026

The checkout and every installed package were gone when the week-61 Routine fired.
Recovery was a clone and one `pip install`, and nothing was lost, because everything
the run needed was in git. This is the second time (27 Sep 2026 was the first, and
that one DID lose work). Keep it that way: the scratchpad holds only PNGs in flight.

One consequence worth knowing: a background Bash call whose command ends in `&`
returns instantly and the child is killed with the shell. On 25 Nov that produced an
empty log and no artwork. Use `run_in_background` on the tool call and let the
command run in that call's foreground.

## BRIDGE: "DEGRADATION IN QUALITY" AND "A LOT OF REPETITION" — 1 DECEMBER 2026

She was right on both counts, and both were measurable. What the audit found.

**THE REPETITION WAS A COMPOSITION HABIT.** Across 127 catalogued images: a table,
desk or worktable in 26%, coloured pencils or crayons in 24%, shells in 24%, a
conch in 14%. Table still lifes went from 12% of August's pictures to 31% of
October's. The driver shows in a second number: ANY PERSON IN FRAME fell 42% (Aug-Sep)
to 37% (Oct) to 26% (Nov) to 15% over the last ten days.

Those are the same fact. Avoiding the family's real children, the safest thing to
draw became an empty place or an arrangement of objects on a table — and an empty
table has no action, no focal point and no composition, so every one looks like the
last. NOTHING EVER REQUIRED THAT. The rule covers the real children. Anna is a drawn
character and has published throughout; so have crowds, crew, vendors and a fisherman.

**THE SETTINGS HAD BLURRED, WHICH MADE IT WORSE.** See the SETTING section in
BOOK-CONTEXT.md. The Girl and The Whale is Hawaii; six of its pictures carried
Bahamian props and only 30% carried a Hawaiian marker. When the Hawaii book and the
Bahamian books both render as generic turquoise island, the whole feed looks like one
place. HAWAII and BAHAMAS blocks now exist in characters.py, imagegen.py pastes them
by slug, and verify.py refuses the mix.

**THE QUALITY LOSS WAS REAL AND STRUCTURAL.** Every picture from August to November
was generated at 1024x1536 and delivered on a 1080-wide branded card. That is an
UPSCALE, on all 127. The API accepts 2048x3072; `quality` was never passed at all.
Compared at delivery size on a straw-market test, the 2048 source resolves individual
strands in the weave where the 1024 source turns to mush — and straw, crepe fringe,
line art and sand are what these books are made of. `quality: "high"` on its own is a
marginal gain and should not be oversold; THE RESOLUTION IS THE ONE THAT MATTERS.
Cost: about ten seconds more per picture. `sched/imagegen.py` now bakes in 2048x3072
and quality high so no weekly script has to remember.
Bridge's call, 1 Dec: NEW WORK ONLY. The existing 127 stay as they are.

**WHAT TO ACTUALLY DO EACH WEEK.** Before generating, write down the shot for each
picture and refuse to repeat one:
  - AT MOST ONE table-top or objects-laid-out picture per week. One. Not two.
  - Vary the camera deliberately: a close-up at arm's length, a wide landscape, a
    low angle looking up, something seen through a doorway or window, an interior,
    a figure in the middle distance with their back turned.
  - Vary weather and hour. Nearly everything is bright mid-afternoon sun. Rain
    coming across the water, early grey light, dusk, the hour after a squall.
  - PUT SOMEBODY IN IT doing something, more often than not. Not the family's
    children, ever. Anna, and unnamed Bahamian people, are what the books are about.
  - About 75% should show water (Bridge, 1 Dec). It was 78% in November, so this is
    a floor to hold, not a new direction.

## DRAWN BAHAMIAN CHILDREN ARE BACK — MARKETS AND CLASSROOMS — 1 DECEMBER 2026

Bridge, asked whether to put drawn Bahamian children into market and classroom
scenes: **"yes to drawn Bahamian children in markets and classrooms"**.

Paste `CHILDREN` from characters.py. READ ITS SCOPE AND DO NOT WIDEN IT: she named
MARKETS and CLASSROOMS. Junkanoo crowds, regatta grounds and everywhere else were
offered in the same question and she did not take them, so they are NOT approved.
Ask before drawing children anywhere she has not named.

THE FAMILY RULE IS UNCHANGED AND HAS NO EXCEPTION. No real child of Bridge's family
is ever depicted, anywhere, for any title. Nothing is ever extracted from Going To
The Regatta. What is now permitted is the opposite: an invented child who is nobody,
not a portrait, not drawn from a photograph.

This is the biggest variety lever we have. An empty table has no action and no focal
point; a child reaching across one for the crayon tin does. Use it.

## TWO GAPS THE FIRST CHILDREN PROBES FOUND, BOTH NOW IN THE `BAHAMAS` BLOCK

Both were found by generating two test pictures and LOOKING at them, which is the
whole argument for doing that before a week goes out.

**A JIB, FOR THE THIRD TIME.** The classroom probe put a sailing boat through the
window with a mainsail and a jib. The rule in this runbook said "paste SLOOP for
every boat in a REGATTA picture" — and this was an ATB Lower classroom, so the rule
did not reach it. The scope was wrong, not the rule. The sail count now lives in the
`BAHAMAS` block itself, which `imagegen.py` pastes into EVERY Bahamian picture: any
boat under sail anywhere in frame carries exactly one sail, including one glimpsed
through a window in a picture that is not about boats. Paste the full `SLOOP` block
as well when a boat is the subject.

**AN INVENTED MAP.** The same probe hung a Bahamas map on the classroom wall. No
lettering, but the islands are invented, and a child in a classroom picture for a
book that teaches Bahamian geography may well read it. `BAHAMAS` now forbids a map
of The Bahamas anywhere in a picture, including small in the background. The only
one we use is the real book page, `gds/atb-upper/map-of-the-bahamas-20260915`.

## COMPOSE FOR THE 4:5 INSTAGRAM CROP — 1 DECEMBER 2026

Bridge: **"yes, compose for the 4:5 instagram crop."**

We generate 2:3, because Pinterest wants a tall pin and Facebook takes anything.
Instagram crops that to 4:5 and throws away about a sixth of the height, and until
now nobody looked at the result.

TESTED BOTH GRAVITIES on four catalogued pictures, `g_auto` against `g_center`. The
gravity barely matters and NEITHER saves a picture whose subject sits in the top or
bottom sixth: `the-tide-pool-at-low-water-20261130` lost the open sea and its
breaking swell under both, so the Instagram version shows no sea while its alt
describes one. The transform is therefore UNCHANGED (`g_auto` stays — it is no
worse, and it finds the subject in legacy pictures composed without this in mind).

What changed is the prompt and the routine:

- `SAFE45` in `imagegen.py`, pasted into every picture automatically: everything the
  picture is about - subject, horizon, any sea, every countable thing - sits inside
  the middle four fifths, and the top and bottom eighth are margin that may vanish.
- `verify.py --save-ig DIR` writes the picture INSTAGRAM WILL ACTUALLY SHOW, the 4:5
  crop, for every slot. **LOOK AT THOSE BEFORE QUEUEING.** verify cannot tell that a
  sea has gone missing; only looking can. Checked for week 61 on 1 Dec: all six of
  the Tuesday and Wednesday pictures crop cleanly.


## GLAT: GRADE 3 MATHS VOLUMES 1 AND 2 ARE APPROVED, FOR FACEBOOK VIDEO ONLY

1 December 2026. Bridge: *"I want you to incorporate videos for the GLAT workbook
series. These should only be posted to FB."* and, on scope: *"Only the grade 3 Math
books are done. The videos we add to the roster will be based on this book, volumes
1 & 2."*

So the 2 November blanket hold is now narrowed, not removed:

  APPROVED   G.L.A.T. Grade 3 Mathematics, Volumes 1 and 2 - as VIDEO, on FACEBOOK
             ONLY, one a day, from the question bank in the brief.
  STILL HELD Every other GLAT title, Grade 6 included, until she says it is done.
             Nothing GLAT on Instagram or Pinterest at all.

THIS IS A SEPARATE TRACK FROM THE SIX STORYBOOKS. Do not let the weekly Routine mix
them: the GLAT videos are their own daily cadence on Facebook, they are NOT a
seventh book in the pillar rotation, and they are NOT added to images.json or the
picture library - different publisher, different audience, and the picture site is
for the children's books.

Facebook is now the channel that hits Buffer's free 10-per-channel ceiling first:
4-6 book posts a week plus 7 videos. If it ever refuses, shorten the video run, not
the books.

Everything about the videos lives in the curriculum repo under
`drafts/glat/marketing/`: the brief, `grade3-video-plan.md`, `brand.json` (colours
sampled from the books' covers), `SOLUTIONS-CONTRACT.md` and `make_video.py`.
Two things are still open there before the first video goes out - see that plan's
section 7 - so nothing is queued yet.


## FACEBOOK IS NOW THE TIGHT CHANNEL — CHECK IT BEFORE QUEUEING A WEEK

1 December 2026. The GLAT daily videos went live on Facebook, 7 a week, on top of
the 4-6 storybook posts. Buffer's free plan allows 10 QUEUED per channel at a time.
That is now the binding constraint and it will bite the weekly Routine.

**Run `python3 buffer_queue.py` and read the facebook count BEFORE queueing.** If
10 minus that count is smaller than the number of Facebook slots the week needs,
the books win: the videos are queued a week ahead and can be removed and re-queued
later, the books cannot. Delete the furthest-out GLAT video posts to make room,
then put each question back in the pool with
`python3 drafts/glat/marketing/schedule.py --unmark <ID>` in the curriculum repo,
or it is lost from the rotation. Say in the report which were dropped.

**The slots do not overlap, by design.** Books take 14:00 and 19:00 UTC; the videos
take 23:00 (6pm Nassau) and only fall back to 19:00 or 14:00 if 23:00 is somehow
taken. This was got wrong first time - the videos were queued a week ahead at 14:00,
which is the Routine's own first slot, so six days would have had a book and a video
landing on the same minute. The order in `slots.py` is now 23:00, 19:00, 14:00 and
the reason is written above it. If a video ever turns up at 14:00 again, that is the
bug returning.


### 23 Dec 2026 — the caption-bar defect is a DATE BAND, not three assets

Week 68 checked the bar on every asset it was about to use and found a fourth,
then swept the whole Oct-Nov range rather than keep finding them one at a time.
Thirty live assets, dated 18 October to 3 November, carry a PICTURE CAPTION on
the band where the BOOK TITLE belongs. The three fixed on 22 December sit inside
this same band and now read correctly.

WHY IT HAPPENED. brand.py prints --title verbatim and uploads to
gds-share/<slug>/<--name> verbatim. That run passed the picture's caption as
--title, and left the -bhm off --name. Both symptoms, one careless run. Eleven
of the thirty still have no -bhm in images.json because of it.

-bhm IS STILL NOT A PROXY, IN EITHER DIRECTION. Some of the thirty have it
(anna-on-the-glowing-fin-20261019-v2-bhm reads "Carried on the glowing fin");
three assets WITHOUT it are correct (both ATB covers and the map). Read the bar.

WHAT IS AND IS NOT AFFECTED. Scheduled posts are NOT affected: every wk*.py
uses the CLEAN gds/ path for heroes and carousel panels, so no feed post has
ever shown a wrong bar. What is affected is the branded file a reader downloads
from pictures.gdsbahamas.com, and the PINTEREST COLLAGE, which collage.py
builds from the branded copies - so a collage built from any of these thirty
would show the wrong bar in its panels. Week 68's two collages were built only
from assets whose bars were read first.

TO CHECK ONE:
  curl .../image/upload/c_crop,g_south,h_260,w_1080/c_scale,w_600/<branded path>

STILL OUTSTANDING (30):
  queen-conch-20261018
  anna-on-the-glowing-fin-20261019
  light-from-the-window-20261019
  midnight-drive-20261020
  rainbow-over-the-atlantic-20261020
  island-lighthouse-20261021
  design-annas-dress-20261021
  decorate-the-c1-mainsail-20261022
  plan-an-island-meal-20261022
  island-settlement-harbour-20261023
  classroom-display-wall-20261023
  under-the-stars-20261024
  stella-maris-at-dawn-20261025
  final-regatta-night-20261026
  green-leaf-coconut-20261026
  proud-to-be-bahamian-20261027
  junkanoo-costume-design-20261027
  old-stone-fort-20261028
  people-of-hawaii-looking-up-20261028
  gran-gran-covers-for-anna-20261029
  turning-into-stardust-20261029
  section-opener-thumbnails-20261030
  stella-maris-airport-20261030
  draw-the-family-under-the-stars-20261031
  family-connections-page-20261101
  island-food-scramble-20261101
  fruits-opener-basket-20261101
  stone-monument-20261102
  long-island-church-20261103
  the-nature-bath-20261103

### 27 Dec 2026 — vendor-buildings-salt-pond-20261013c carries jibs and flat water

Found while building week 69's Monday collage. At thumbnail size the picture is
a market scene; zoomed, the three sailing boats on its horizon each carry TWO
sails — a coloured mainsail AND a white jib forward of the mast — over water
that is mirror-flat with perfect reflections. That breaks the one-sail rule in
the BAHAMAS block and the movement rule both.

It is LIVE and CATALOGUED, dated 13 October, and it is NOT one of the four open
jibs already on the report list (classroom-display-wall-20261023-v2,
choosing-the-pages-20261104, the-hoop-la-table-20261113, and the closed
design-a-regatta-flag-20261014d). This is a new find, reported rather than
quietly regenerated, because Bridge decides what happens to published assets.

It was dropped from the collage and friday-soup-at-green-leaf-20261005b used
instead. The other three sloop pictures in that week were each pulled at full
size and zoomed: the-start-of-the-race-20261126, sloops-at-salt-pond-20260830
and regatta-i-spy-20261014-v2 all carry exactly one sail per boat.

THE LESSON IS THE GENERAL ONE: a collage thumbnail is not an inspection. Boats
anywhere in a picture, however small and however far back, need a zoom.
