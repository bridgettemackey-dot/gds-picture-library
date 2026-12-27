# -*- coding: utf-8 -*-
"""Week 69 artwork: Mon 28 - Wed 30 Dec 2026. Two new pictures.

Going To The Regatta and its activity book had first claim this week, and both
collage days run entirely on catalogued panels - the activity book's activities
and a day at the regatta are both SETS, and the library already holds them. The
new work goes to the two hero slots instead.

1. WATCHING FROM THE SHORE. Tuesday's Promo/CTA. The reader's own lesson line is
   "A regatta is more than a race. It is a homecoming where history, family, and
   island life meet," and we have drawn the boats, the stalls, the stage and the
   food but never the people the homecoming is actually about. ADULTS ONLY: the
   standing rule allows drawn Bahamian children in markets and classrooms, and a
   regatta shore is neither, so there are none here.

2. THE YELLOW ELDER. Wednesday's Bahamian Culture slot, and Junkanoo is resting
   again after Boxing Day. Section one of All Things Bahamian is Bahamian
   National Symbols - flag, coat of arms, national tree, national flower,
   national bird, national fish. We have drawn the flag and the flamingo. The
   national flower had never been drawn.

   The caption keeps two things apart on purpose: the section list is the BOOK's
   (BOOK-CONTEXT line 264), while "the yellow elder is the national flower of
   The Bahamas" is a fact about the country. Nothing claims this picture matches
   the book's own page, because that page has not been seen.

   NO COAT OF ARMS, ever: it needs a reference we do not have and an invented one
   is worse than none.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from characters import MOTION, SLOOP
from imagegen import FLAT, NOBIRDS, NOTEXT, generate_all

COUNTSAILS = ("\n\nCOUNT THE SAILS ON EVERY BOAT IN THIS PICTURE: EXACTLY ONE EACH. That "
              "includes a boat far out on the horizon and a boat half hidden behind "
              "another. One mast, one sail. If you have drawn a second sail forward of "
              "the mast, DELETE IT.")
NOCHILDREN = ("\n\nEVERY PERSON IN THIS PICTURE IS A GROWN ADULT. No children, no babies, "
              "no teenagers, nobody small, and no child in a pushchair, on a shoulder or "
              "held by the hand. Adults only, of a range of ages up to elderly.")
NOPEOPLE = ("\n\nABSOLUTELY NO PEOPLE anywhere in this picture: no adults, no children, no "
            "figures in the distance and nobody drawn or printed on anything.")

JOBS = {
 # --- Tue 29, Going To The Regatta reader, Promo/CTA: the homecoming ---
 'regatta/watching-from-the-shore-20261229':
   ("A gathering of Bahamian adults watching a sloop race from the low rocky shore at "
    "Salt Pond, Long Island, on a bright breezy afternoon, seen from behind and to one "
    "side so the water and the boats fill the upper half of the picture. Fifteen or so "
    "people of a range of ages, several elderly, stand and sit along the shore in bright "
    "summer clothes and straw hats - some shading their eyes, one pointing out to the "
    "water, two leaning together mid-conversation, one sitting on a folding chair under a "
    "wide straw hat. A few hold cold drinks. Out on the water three Bahamian C1 racing "
    "sloops run before the wind across pale turquoise shallows that deepen to blue, with a "
    "low green cay on the horizon. Casuarina pines lean behind the people, and a line of "
    "small bright triangular bunting flags lifts in the breeze overhead. Warm, unhurried, "
    "sociable - a homecoming rather than a sporting crowd. Nobody is cheering or shouting."
    + SLOOP + COUNTSAILS + MOTION + NOCHILDREN + NOBIRDS + NOTEXT + FLAT),

 # --- Wed 30, All Things Bahamian Lower, Bahamian Culture: the national flower ---
 'atb-lower/the-yellow-elder-20261230':
   ("A yellow elder shrub in full bloom, close and filling most of the picture: clusters "
    "of bright butter-yellow trumpet-shaped flowers, each flower flaring to five rounded "
    "lobes with faint warm orange lines running down into the throat, hanging in loose "
    "bunches among long compound leaves of many small pointed bright green leaflets "
    "arranged in pairs along a central stem. A few slim green seed pods hang among the "
    "flowers. Behind it, a plain pale limestone garden wall washed in soft sunlight and "
    "an unfocused wash of green foliage. Bright, clean mid-morning light, a light breeze "
    "stirring the leaves. Nothing else in the picture competes with the flowers.\n\n"
    "THIS IS A SHRUB, NOT A TREE: no trunk, no branches overhead, no canopy. There is NO "
    "sea, NO beach, NO sand, NO horizon and NO building other than the plain wall."
    + NOPEOPLE + NOBIRDS + NOTEXT + FLAT),
}

if __name__ == '__main__':
    generate_all(JOBS, outdir=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                           '..', 'new69'))
