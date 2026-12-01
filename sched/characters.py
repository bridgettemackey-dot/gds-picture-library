# -*- coding: utf-8 -*-
"""Prompt blocks pasted verbatim into image prompts: characters, and motion.

PASTE THESE INTO EVERY IMAGE PROMPT THAT CONTAINS THE CHARACTER. Do not
paraphrase them, do not summarise them, and do not write your own from memory.

Why this file exists: on 4 Oct 2026 a picture of Anna went into the Buffer queue
with fair skin and two brown pigtail braids. The prompt that produced it spent
its whole length on her AGE and never mentioned her appearance at all, even
though BOOK-CONTEXT.md and SOCIAL-RUNBOOK.md both carried the description.
Knowing the rule was not enough; the prompt has to carry it. So it lives here as
a string a script imports, not as prose a future run has to remember to re-derive.

    from characters import ANNA, MOTION
    prompt = "A children's picture-book illustration of ...\n\n" + ANNA + MOTION
"""

# The Girl and The Whale. The book says: "Chocolate-brown skin. Her hair was
# darker than the stripes on a zebra." Canonical references in Cloudinary:
#   gds/girl-whale/page12-anna-20260828   (her character portrait, page 12)
#   gds/girl-whale/cover-20260825         (the cover)
ANNA = (
 "ANNA'S APPEARANCE IS FIXED BY THE BOOK AND MUST NOT BE CHANGED:\n"
 "- SKIN: deep chocolate-brown skin. She is a Black Pacific-island girl. Her skin is "
 "rich warm dark brown, NOT fair, NOT light, NOT olive, NOT tan.\n"
 "- HAIR: jet black with a blue-black sheen, darker than the stripes on a zebra. It is "
 "LONG and falls loose past her shoulders, thick and softly wavy, parted in the middle, "
 "with a single braid running back across the crown of her head like a headband. NOT "
 "brown hair, NOT two pigtails, NOT twin braids, NOT short hair, NOT tight coils, NOT a puff.\n"
 "- EYES: large warm dark brown eyes. Round soft face, full lips, a few freckles across "
 "the nose.\n"
 "- CLOTHES: a knee-length sundress with thin spaghetti straps in a bright hibiscus and "
 "plumeria print - coral, pink and white flowers with green leaves on a cream ground - "
 "and a white cowrie shell necklace at her throat. Barefoot.\n"
 "- AGE: she is THIRTEEN. Halfway between a child and a teenager and neither extreme. "
 "Not a little girl: no toddler proportions, no oversized head, no baby face. Not "
 "fifteen or older: no long slender legs, no tall elegant silhouette, no defined waist, "
 "no curves, no make-up, nothing fashion-illustration-like. A shortish, straight, "
 "flat-built girl with slightly knobbly knees and elbows and an unselfconscious grin - "
 "a first-year secondary school pupil.\n")

# The Girl and The Whale. FEMALE. "Her fins glowed a cosmic purple."
FINBACK = (
 "THE COSMIC THESEUS FINBACK IS FIXED BY THE BOOK: an enormous humpback whale, the "
 "largest HUMPBACK in the world (not the largest whale in the world - say it the "
 "book's way), SHE not he. Her body is deep ocean blue-black and her long pectoral "
 "fins glow a cosmic purple scattered with starlight, brighter than all the stars in "
 "the sky combined. She carries the scar of a comet strike.\n"
 "- SCALE, AND THIS KEEPS DRIFTING, SO SET IT DELIBERATELY: a humpback is about "
 "fifteen metres long and Anna is a girl of thirteen, so THE WHALE'S BODY IS ABOUT "
 "TEN TIMES ANNA'S HEIGHT FROM NOSE TO TAIL. Picture ten of her laid end to end "
 "along the whale. Not five - that makes a dolphin with a girl draped over it. Not "
 "twenty-five - that makes her a speck and loses her face. Each long pectoral fin is "
 "roughly a THIRD of the body, so a fin alone is about three times her height: "
 "standing on one she takes up about a third of its length, and she reads clearly as "
 "a girl, with her face visible.\n"
 "- Hold that ratio whatever the camera is doing. If she must be far away, bring the "
 "WHALE closer rather than shrinking her to a dot.\n")

# ---------------------------------------------------------------------------
# MOTION. This took three passes with Bridge on 11-14 Oct 2026 and the THIRD is
# the live one. The two earlier readings were both over-corrections, so they are
# written out here to stop anyone swinging back to either.
#
#   1. "all images that contain water shows movement in the water"  -> read as
#      ROUGH. Rearing surf, flying spray, trees bent double. Wrong.
#   2. "Let the waters remain calm"                                 -> read as
#      FLAT. Glassy, mirror-smooth, dead. Also wrong.
#   3. "any single frame image that includes water should have movement in the
#      water. Most should be calm movement."                        <- THIS ONE.
#
# So: water ALWAYS moves, and the movement is almost always GENTLE. Calm is not
# the same as still. A quiet sea still swells, laps, ripples and shifts the light;
# that is what she wants, and a mirror finish is as wrong as a storm.
#
# The one place rough water belongs is the Atlantic side of the Glass Window
# Bridge, where calm Bight against open ocean IS the subject. Name it in the scene
# text. "Most should be calm" leaves room for a genuinely energetic subject, but
# treat that as the rare exception, not a licence.
#
# She also asked for real animation, through a tool called Claude Motion. It is not
# reachable here and Sora 404s on our key, so this is movement rendered into a
# still. Buffer would take a video (VideoAssetInput) if a generator ever appears.
MOTION = (
 "\n\nMOVEMENT - THIS APPLIES TO EVERY PICTURE:\n"
 "- THE WATER IS ALWAYS MOVING, AND THE MOVEMENT IS GENTLE. Never a mirror, never "
 "glassy, never dead flat - but never rough either. A low swell rolling slowly in; "
 "small waves tipping over and running up the sand in a thin lace of white foam, "
 "with the last wash sliding back; ripple lines travelling across the shallows; "
 "light shifting and flickering in bands over the sand below; a soft wake "
 "spreading behind a boat. Calm, clear Bahamian turquoise - alive, not agitated. "
 "NO storm sea, NO rearing or crashing waves, NO whitecaps across open water, NO "
 "churning foam, NO spray thrown into the air.\n"
 "- THE AIR IS MOVING, GENTLY. A light breeze: hair and a dress stirring, palm "
 "fronds and leaves swaying, a flag or bunting lifting and rippling, birds on the "
 "wing, steam drifting off hot food, a leaf or petal falling. Trees lean a little; "
 "they are never bent over.\n"
 "- PEOPLE ARE MID-ACTION. Mid-step, mid-turn, mid-reach or mid-laugh, weight a "
 "little off-centre - never standing squarely facing the viewer.\n"
 "Clean flat picture-book colour. A quiet moment that is plainly in motion - not "
 "motion blur, not speed lines, not a photograph."
)

CHARACTERS = {'anna': ANNA, 'finback': FINBACK}



# A queen conch is NOT a garden snail. The 18 Oct render gave it a broad gliding
# sole, thin curved antennae and black beady eyes, because the prompt said only
# "its foot and two eyestalks are out of the shell" and the model filled in the
# only snail it knew. Paste this whenever a LIVE conch appears.
CONCH = (
 "\n\nTHE QUEEN CONCH IS NOT A SNAIL. DRAW IT FROM LIFE, MIRRORING A REAL PHOTOGRAPH:\n"
 "- THE ANIMAL SITS DOWN INSIDE THE SHELL'S OPENING. This is the thing that keeps going wrong. "
 "The shell is its house. The soft body is nestled DOWN IN the aperture - the deep channel "
 "running along the shell, cradled by the broad pink flared lip - and you see it in there, "
 "framed by pink, the way you see someone standing in a doorway. It does NOT hang out "
 "underneath. It does NOT sit on top of a body with the shell perched on its back like a hermit "
 "crab. Nothing of the animal reaches beyond the outline of the shell except the slim parts "
 "named below. The shell's silhouette is the animal's silhouette.\n"
 "- WHAT YOU CAN SEE OF IT, down in that opening: a hard, dark brown-black CLAW-SHAPED "
 "OPERCULUM, curved like a small sickle; the mottled olive-brown and grey foot, speckled with "
 "darker flecks, glossy and wet; and towards the FRONT end of the opening the head - a short, "
 "blunt, paler orange-tan snout, and the eyes.\n"
 "- EYES: two LARGE, BRIGHT GOLDEN-YELLOW eyes, each with a small round black pupil, like two "
 "little lamps, each on a short sturdy stalk with a slender sensory tentacle branching off it. "
 "The eyes look OUT of the opening. NOT black beady dots, NOT long thin curved antennae, NOT a "
 "snail's tentacles sweeping backwards.\n"
 "- THE SNOUT is a SHORT, THICK, blunt proboscis reaching only a little way out and down - not a "
 "long thin tube, nothing insect-like or spidery.\n"
 "- A conch does NOT glide or creep like a snail. It digs that claw-shaped operculum into the "
 "sand and VAULTS. Show the narrow foot and the dark claw, never a wide creeping snail-foot "
 "spread out flat on the sand.\n"
 "- THE SHELL: heavy, solid and SQUAT. A short conical spire with a row of BLUNT knob-like "
 "spines along the shoulder, and the opposite, front end drawn out into a narrow pointed spout. "
 "The flared lip is BROAD and ROUNDED and sweeps out wide, so the whole conch reads as a chunky "
 "near-TRIANGLE, wide at the lip and tapering to the spire. Not a long narrow spiral, not a "
 "whelk.\n"
 "- COLOUR: the OUTSIDE is pale cream, tan and soft orange, only lightly dusted with sand and a "
 "faint trace of algae, so the shape reads clearly. NO heavy green algae. The glossy PINK is "
 "inside the opening and across the inner face of the flared lip, pale cream-pink at the rim and "
 "deepening to rich rose in the throat. That pink flare is the thing a Bahamian child "
 "recognises a queen conch by - never let camouflage accuracy cost it.\n"
 "- Keep it appealing and alive for young children, the way a good natural-history picture in a "
 "children's book looks.\n")

# BOOK-CONTEXT: "THE SLOOP - GET THIS RIGHT". A generated "Bahamian sloop" came back
# as a two-masted yacht on 6 Sep 2026. The book teaches the C1 class. Paste this
# whenever a racing sloop appears, then LOOK at the rig in what comes back.
SLOOP = (
 "\n\nTHE BOAT IS A BAHAMIAN C1 RACING SLOOP AND ITS RIG IS FIXED:\n"
 "- ONE mast only, set well FORWARD near the bow. NOT two masts. NOT a modern yacht with "
 "a tall metal mast.\n"
 "- ONE enormous triangular mainsail and NO JIB - no second sail of any kind, nothing at "
 "all forward of the mast.\n"
 "- A long boom running well PAST THE STERN.\n"
 "- A shallow open WOODEN hull.\n"
 "- A long PRY BOARD sticking out over the windward side, for the crew to sit out on.\n")

CHARACTERS['sloop'] = SLOOP

CHARACTERS['conch'] = CONCH

if __name__ == '__main__':
    for k, v in CHARACTERS.items():
        print('=== %s ===\n%s' % (k, v))
    print('=== motion ===%s' % MOTION)

# Added 2 November 2026. The first green turtle we drew for the Life in Our
# Bahamian Seas panel came back with FIVE limbs - three down the near side and
# one on the far side - and Bridge caught it. A sea turtle's limb count is the
# kind of thing the model will quietly get wrong while everything else about
# the picture is right, so it is stated here as a hard count, the way the conch
# is, rather than left to a passing phrase like "flippers spread mid-stroke".
TURTLE = (
 "\n\nTHE GREEN SEA TURTLE'S ANATOMY IS FIXED AND THE LIMB COUNT IS NOT NEGOTIABLE:\n"
 "- EXACTLY FOUR LIMBS. Not five. Not six. Count them before you finish the picture: TWO long "
 "front flippers, shaped like broad wings, set just behind the head; and TWO much SHORTER, "
 "smaller, rounder rear flippers set near the back of the shell. Four limbs in total, plus a "
 "SHORT pointed tail at the very back. There is no extra flipper in the middle of the body, no "
 "spare limb behind the front flipper, and no second pair of front flippers.\n"
 "- In a side-on view the near front flipper and the near rear flipper are fully visible; the "
 "FAR front flipper may show past the far side of the shell, and the far rear flipper is usually "
 "HIDDEN behind the body. If showing the far limbs makes the animal look as though it has more "
 "than four, LEAVE THEM OUT - a clean four-limbed turtle matters more than completeness.\n"
 "- The front flippers both sweep in the SAME direction at the same moment, the way a bird's "
 "wings do - one raised and one lowered is a swimming stroke, but they both belong to the FRONT "
 "of the animal, level with each other on the body.\n"
 "- The shell is a smooth low OVAL dome of neat plates, olive and gold, widest behind the "
 "middle; the head is small and blunt with a beaked mouth and dark eyes; the neck is short. The "
 "shell has a clean unbroken edge with no limb breaking through it.\n")
CHARACTERS['turtle'] = TURTLE

# Added 23 November 2026. SOCIAL-RUNBOOK has owed the spiny lobster a count block
# since 2 Nov, alongside the flamingo and the Nassau grouper. The failure mode here
# is specific and very likely: asked for "a lobster", the model draws a MAINE
# lobster with two big claws. The Bahamian crawfish has none, and a child who
# colours one with claws has learned the wrong animal.
LOBSTER = (
 "\n\nTHE CARIBBEAN SPINY LOBSTER - THE BAHAMIAN CRAWFISH - AND ITS ANATOMY IS FIXED:\n"
 "- IT HAS NO CLAWS. NONE. Not big ones, not small ones, not pincers of any kind on any leg. "
 "This is the single most important thing: it is NOT a Maine or European lobster. If you have "
 "drawn a claw, you have drawn the wrong animal.\n"
 "- TWO ENORMOUSLY LONG, THICK, SPINY ANTENNAE sweeping forward and out, each about as long as "
 "the whole body. These are the feature you notice first and they must be unmistakable.\n"
 "- A hard, knobbly, SPINY carapace over the front half, with forward-pointing horns above the "
 "two small stalked eyes.\n"
 "- FIVE PAIRS of plain walking legs - ten legs in total, all ending in simple points.\n"
 "- A segmented abdomen ending in a broad FAN TAIL.\n"
 "- COLOUR: mottled brown, rust and olive with scattered pale cream SPOTS, and a pair of larger "
 "cream spots on the tail segments. Not bright red - that is a cooked lobster.\n")
CHARACTERS['lobster'] = LOBSTER


# ---------------------------------------------------------------------------
# SETTING. Bridge, 1 December 2026:
#
#   "Note the setting for The Girl and The Whale is Hawaii. This is different
#    from the Bahamian themed books. Both sets of images should be kept
#    separate. Since both settings are island themed we can include water in
#    some 75% of all images posted."
#
# An audit that day found SIX Girl and The Whale pictures carrying Bahamian
# props - a queen conch in five of them, a "cay" in two - and only 30% of the
# Hawaii pictures carrying any Hawaiian marker at all. The other 70% were
# generic "island", which is a large part of why the whole library had started
# to look like one place. The conch is a BAHAMIAN NATIONAL SYMBOL and has no
# business in a story set in Hawaii.
#
# PASTE THE RIGHT ONE INTO EVERY PROMPT. Pick by book, not by what the picture
# shows:
#     girl-whale, girl-whale-activity          -> HAWAII
#     regatta, regatta-activity, atb-*         -> BAHAMAS
# ---------------------------------------------------------------------------

HAWAII = (
 "\n\nTHE SETTING IS HAWAII, NOT THE BAHAMAS, AND THE TWO MUST NOT BE MIXED:\n"
 "- The land is VOLCANIC. Steep green ridged mountains and cliffs behind the shore, dark "
 "basalt and lava rock at the water's edge, deep valleys, waterfalls in the distance. NOT "
 "the low flat pale limestone of a Bahamian cay.\n"
 "- The sand may be golden, dark grey or black volcanic; the water goes deep blue quickly "
 "because the land shelves away steeply. NOT a mile of pale turquoise flats.\n"
 "- Plants: plumeria, hibiscus, ti leaves, monstera, banana and taro, coconut palms, "
 "ironwood. NOT sea grape and NOT casuarina scrub.\n"
 "- Boats are OUTRIGGER CANOES. There is NO Bahamian sloop anywhere in this book.\n"
 "- ABSOLUTELY NO QUEEN CONCH SHELL. The conch is a Bahamian national symbol and must "
 "never appear in a Girl and The Whale picture - not on a desk, not on a shelf, not on the "
 "sand, not as an ornament at the edge of the frame. Use a cowrie, a puka shell, a nautilus "
 "or a piece of coral instead.\n"
 "- No Junkanoo, no straw market, no pastel Bahamian harbour houses, no 'cay'.\n"
 "- The word for the land here is ISLAND or SHORE, never 'cay'.")

BAHAMAS = (
 "\n\nTHE SETTING IS THE BAHAMAS, NOT HAWAII, AND THE TWO MUST NOT BE MIXED:\n"
 "- The land is LOW AND FLAT. Pale limestone and ironshore, scrub and low green cays on the "
 "horizon. NO volcanic mountains, NO cliffs of black lava, NO waterfalls, NO steep green "
 "ridges behind the shore.\n"
 "- The water is the giveaway: wide shallow flats running through near-white, jade and "
 "turquoise before they reach deep blue.\n"
 "- Plants: sea grape, casuarina, coconut palm, silver thatch, bougainvillea.\n"
 "- Boats are BAHAMIAN SLOOPS or small wooden dinghies. No outrigger canoes.\n"
 "- ANY BOAT UNDER SAIL ANYWHERE IN THIS PICTURE CARRIES EXACTLY ONE SAIL. One. Including a "
 "boat far out through a window, a boat on the horizon, a boat painted on something inside "
 "the picture, a boat the picture is not even about. There is NO second sail forward of the "
 "mast - no jib, no foresail, no headsail, no small triangle between the mast and the bow. "
 "If you have drawn a sail forward of a mast, DELETE IT. For a boat that is actually the "
 "SUBJECT of the picture, paste the full SLOOP block as well.\n"
 "- NO MAP OF THE BAHAMAS, not even small on a wall or a page in the background. An invented "
 "map puts islands in the wrong places and a child may read it. The only Bahamas map we use "
 "is the real book page, gds/atb-upper/map-of-the-bahamas-20260915.\n"
 "- The queen conch belongs here, and so do Junkanoo, straw work and pastel harbour houses.")

SETTING = {
    'girl-whale': HAWAII,
    'girl-whale-activity': HAWAII,
    'regatta': BAHAMAS,
    'regatta-activity': BAHAMAS,
    'atb-upper': BAHAMAS,
    'atb-lower': BAHAMAS,
}

# WATER. Bridge, 1 Dec 2026: about 75% of posted images should show water.
# Measured that day: 70% of the whole library, 78% across November. This is a
# target to keep hitting, not a licence to put a sea behind every worktable -
# an interior or a close-up without water is fine as the one in four.


# ---------------------------------------------------------------------------
# DRAWN BAHAMIAN CHILDREN. Bridge, 1 December 2026, asked whether to put drawn
# Bahamian children back into market and classroom scenes:
#
#   "yes to drawn Bahamian children in markets and classrooms"
#
# READ THE SCOPE AND DO NOT WIDEN IT. She named MARKETS and CLASSROOMS. She did
# not say Junkanoo crowds, regatta grounds or anywhere else, and this block is
# not a general licence to draw children. If a picture wants children somewhere
# she has not named, ASK HER FIRST. (Distant crowd figures in already-published
# pictures such as final-regatta-night-20261026 are what they are; that is not a
# precedent for new work.)
#
# THIS CHANGES NOTHING ABOUT THE FAMILY. The standing rule is untouched and has
# no exception: NO REAL CHILD OF BRIDGE'S FAMILY IS EVER DEPICTED, in any post,
# on any platform, for any title. Zhané, Nicholas and the cousins are never
# drawn, never photographed, never extracted from a book, never used as a
# likeness or a reference. Going To The Regatta is illustrated with the family's
# own photographs and NOTHING IS EVER EXTRACTED FROM IT. What this block permits
# is the opposite kind of figure: an invented child who is nobody.
#
# Anna is a separate case with her own block - paste ANNA for her.
# ---------------------------------------------------------------------------

CHILDREN = (
 "\n\nTHE CHILDREN IN THIS PICTURE ARE INVENTED BAHAMIAN CHILDREN:\n"
 "- They are NOT portraits. They do not resemble any specific real child, and no face is "
 "drawn from a photograph. They are ordinary, unremarkable, not posed for a camera.\n"
 "- Bahamian children, with a RANGE of deep brown skin tones across the group - not all the "
 "same shade - and black hair worn in the ways Bahamian children actually wear it: braids "
 "with beads, cornrows, twists, puffs, a short fade, a neat side part.\n"
 "- Ages five to twelve, and they should look it: shorter limbs, rounder faces, big heads "
 "relative to their bodies. A head height of about one sixth to one seventh of the whole "
 "child. They are CHILDREN, not small adults.\n"
 "- IN A CLASSROOM: a plain school uniform - a collared shirt with a skirt or with shorts, "
 "in a plain colour. NO crest, NO badge, NO school name, NO lettering of any kind; the "
 "picture must not look like any one real school.\n"
 "- IN A MARKET: everyday clothes, t-shirts, cotton dresses, sandals or bare feet.\n"
 "- THEY ARE DOING SOMETHING, and that is the whole point of including them: reaching for "
 "something, leaning over a table to see, carrying something awkward, counting on fingers, "
 "arguing, showing another child a thing they have found. NOT lined up facing the viewer. "
 "NOT standing still and smiling. Give the picture an action to be about.\n"
 "- Faces may be turned away, in profile, or absorbed in what they are doing. Nobody poses.")

CHARACTERS['children'] = CHILDREN
