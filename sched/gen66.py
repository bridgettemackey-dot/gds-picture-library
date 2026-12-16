# -*- coding: utf-8 -*-
"""Week 66 artwork: Thu 17 - Sun 20 Dec 2026. Six new pictures.

Four of the six slots carry new work. Thursday's collage is three new fruits
plus one catalogued: the Fruits of The Bahamas opener names six fruits and
only the coconut is already drawn under the atb-lower slug, so the other
three had to be made. Saturday's collage is four catalogued activities on
purpose - the Girl and The Whale activity book is illustrated end to end and
the post is about the book's own list, not about adding a 22nd picture.

NO PEOPLE and NO BOAT are forbidden outright wherever the scene invites them.
The one picture that IS a boat pastes SLOOP and counts the sails, because the
mainsail is the whole subject and a jib has arrived uninvited five times.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from characters import MOTION, SLOOP
from imagegen import FLAT, NOBIRDS, NOTEXT, PANEL, generate_all

NOBOAT = ("\n\nABSOLUTELY NO BOAT anywhere in this picture, of any size, in any medium: "
          "no boat on the water, no boat in the distance, no boat pulled up on the sand, "
          "no boat painted, printed or drawn on anything, no sail, no mast, no rigging, "
          "no dinghy, no canoe, no outrigger, no jetty with a boat at it.")
NOPEOPLE = ("\n\nABSOLUTELY NO PEOPLE anywhere in this picture: no adults, no children, no "
            "figures in the distance, no silhouettes, nobody on the sand, nobody on the "
            "road, nobody in a doorway or a window, and no people drawn or printed on "
            "anything. The place is empty. No animals either - no dogs, no cats.")
NOSEA = ("\n\nTHE BACKGROUND IS A PLAIN, SOFT, OUT-OF-FOCUS WALL OF GREEN GARDEN "
         "FOLIAGE AND NOTHING ELSE. Absolutely NO sea, NO ocean, NO water of any "
         "kind, NO beach, NO sand, NO cay, NO island, NO horizon line, NO shoreline, "
         "NO rocks, NO palm trees and NO flowers. Do not open the background out into "
         "a view or a landscape. The background is blurred green leaves only, so that "
         "the fruit is the whole subject of the picture.")

COUNTSAILS = ("\n\nCOUNT THE SAILS ON EVERY BOAT IN THIS PICTURE: EXACTLY ONE EACH. That "
              "includes a boat drawn on a sheet of paper inside the picture, a toy boat on "
              "a shelf, and a boat seen through a window. One mast, one sail. If you have "
              "drawn a second sail forward of the mast, DELETE IT.")

JOBS = {
 # --- Thu 17, ATB Lower, Fruits of The Bahamas: three of the opener's six ---
 'atb-lower/a-mango-on-the-tree-20261217':
   ("A single ripe mango hanging on its branch in a Bahamian garden, close and filling much "
    "of the frame. The fruit is a rounded oval, blushed red and orange over yellow-green, "
    "hanging on a slender stalk among long glossy dark-green mango leaves. Soft warm "
    "daylight."
    + NOSEA + NOPEOPLE + NOBOAT + NOBIRDS + NOTEXT + FLAT + PANEL),

 'atb-lower/a-soursop-on-the-branch-20261217':
   ("A single soursop fruit hanging on its branch, close and filling much of the frame. The "
    "fruit is a large heart-shaped green fruit with a slightly lumpy, leathery skin covered "
    "in short soft curved spines, hanging heavily from a thin stalk among oval glossy "
    "dark-green leaves. Soft warm daylight."
    + NOSEA + NOPEOPLE + NOBOAT + NOBIRDS + NOTEXT + FLAT + PANEL),

 'atb-lower/a-sugar-apple-on-the-branch-20261217':
   ("A single sugar apple fruit on its branch, close and filling much of the frame. The "
    "fruit is round and pale blue-green, its skin made of many rounded knobbly segments "
    "packed together like tight scales, each segment edged with a paler line, hanging among "
    "narrow dull-green leaves. Soft warm daylight."
    + NOSEA + NOPEOPLE + NOBOAT + NOBIRDS + NOTEXT + FLAT + PANEL),

 # --- Thu 17, Regatta activity book, Behind the Scenes: Decorate the C1 Mainsail ---
 'regatta-activity/the-blank-mainsail-20261217':
   ("A single Bahamian C1 racing sloop at rest in shallow clear water close to the shore, "
    "seen from the side, filling the frame. Its one enormous triangular mainsail is hoisted "
    "and completely BLANK - plain undecorated cream canvas with no pattern, no emblem, no "
    "lettering and no number on it anywhere. Bright clear morning light, low green shoreline "
    "behind."
    + SLOOP + COUNTSAILS + MOTION + NOPEOPLE + NOBIRDS + NOTEXT + FLAT),

 # --- Sat 19, The Girl and The Whale reader, Promo/CTA: the gift slot ---
 'girl-whale/a-book-shaped-parcel-20261219':
   ("A book-shaped parcel wrapped in plain brown paper and tied with simple string, lying on "
    "a pale wooden table seen from almost directly above. A small sprig of green leaves is "
    "tucked under the string. Beside the parcel a pair of scissors and a loose coil of the "
    "same string. The parcel is completely plain - no label, no tag, no writing, no printed "
    "pattern. Soft even indoor daylight. INTERIOR ONLY: no window, no doorway, no view out, "
    "no landscape, no sea and no sky anywhere in the picture."
    + NOPEOPLE + NOBOAT + NOBIRDS + NOTEXT + FLAT),

 # --- Sun 20, Going To The Regatta reader, Bahamian Culture ---
 'regatta/the-stage-at-the-regatta-grounds-20261220':
   ("An empty open-air stage on the grass at a Bahamian regatta ground in the early evening, "
    "seen from the front. A simple raised wooden platform under a plain canopy, with stage "
    "lights on a frame above it and loudspeakers either side. Strings of small bulbs and rows "
    "of plain triangular bunting run between poles across the grass. Warm golden light low in "
    "the sky behind, the first lights just coming on. The stage is bare - no instruments, no "
    "banners, no lettering of any kind."
    + NOPEOPLE + NOBOAT + NOBIRDS + NOTEXT + FLAT),
}

if __name__ == '__main__':
    generate_all(JOBS, outdir=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                           '..', 'new66'))
