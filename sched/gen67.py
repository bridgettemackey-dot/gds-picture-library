# -*- coding: utf-8 -*-
"""Week 67 artwork: Mon 21 - Wed 23 Dec 2026. Four new pictures.

Tuesday's collage completes Nicholas's Long Island Route. The activity book
names seven stops; 10 December illustrated four of them, and Cape Santa Maria,
Simms and South End had never been drawn under the regatta-activity slug. The
fourth panel is the catalogued Dean's Blue Hole, so the four sit in the route's
own order: Cape Santa Maria, Simms, Dean's Blue Hole, South End.

The three stops must NOT look alike. Deadman's Cay is already a sandy lane of
pastel houses and Salt Pond is already a shallow curving bay, so Simms is a
farm plot and South End is open rocky shore. Cape Santa Maria is the long
beach.

NOSEA is used for the classroom interior, which has no business having a sea
view: on 16 December three fruit pictures opened out into a coastal vista
nobody asked for.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from characters import MOTION
from imagegen import FLAT, NOBIRDS, NOTEXT, PANEL, generate_all

NOBOAT = ("\n\nABSOLUTELY NO BOAT anywhere in this picture, of any size, in any medium: "
          "no boat on the water, no boat in the distance, no boat pulled up on the sand, "
          "no boat painted, printed or drawn on anything, no sail, no mast, no rigging, "
          "no dinghy, no canoe, no outrigger, no jetty with a boat at it.")
NOPEOPLE = ("\n\nABSOLUTELY NO PEOPLE anywhere in this picture: no adults, no children, no "
            "figures in the distance, no silhouettes, nobody on the sand, nobody on the "
            "road, nobody in a doorway or a window, and no people drawn or printed on "
            "anything. The place is empty. No animals either - no dogs, no cats.")
NOSEA = ("\n\nINTERIOR ONLY. NO window onto a landscape, NO doorway, NO view out, and "
         "absolutely NO sea, NO ocean, NO water, NO beach, NO sand, NO horizon and NO palm "
         "trees anywhere in the picture. The room is the whole of it.")

JOBS = {
 # --- Tue 22, Regatta activity book, Long Island Route: the three never drawn ---
 'regatta-activity/cape-santa-maria-20261221':
   ("A long curving beach of fine pale sand running away into the distance under a bright "
    "morning sky, backed by low green scrub and a line of leaning casuarina pines. The sea "
    "runs in clear bands from almost white over the sand through pale turquoise to deep "
    "blue further out. The beach is completely empty."
    + MOTION + NOPEOPLE + NOBOAT + NOBIRDS + NOTEXT + FLAT + PANEL),

 'regatta-activity/simms-20261221':
   ("A small Bahamian farm plot on Long Island seen from the edge of a dry stone wall: "
    "banana plants with broad green leaves, low pigeon pea bushes and a few rows of dark "
    "earth, with a simple weathered wooden gate standing open in the wall. Low green scrub "
    "and casuarina pines behind, a plain blue sky above. Warm mid-morning light. NO sea, no "
    "beach and no horizon over water anywhere in this picture - this is an inland garden "
    "plot."
    + NOPEOPLE + NOBOAT + NOBIRDS + NOTEXT + FLAT + PANEL),

 'regatta-activity/south-end-20261221':
   ("The end of a narrow tarmac road running out across low rocky ground to a rugged dark "
    "limestone shore, where open ocean meets the rock. Salt-bitten scrub and sea grape grow "
    "low either side of the road, bent by the wind. The water is deep blue, with a swell "
    "rolling in and bursting white against the ironshore. Wide open sky, bright afternoon "
    "light. Nobody there."
    + MOTION + NOPEOPLE + NOBOAT + NOBIRDS + NOTEXT + FLAT + PANEL),

 # --- Mon 21, All Things Bahamian Lower, Classroom & Library ---
 'atb-lower/the-reading-shelf-20261221':
   ("A low wooden classroom bookshelf seen straight on, its two shelves filled with upright "
    "books of plain solid colours with blank spines - no lettering of any kind. A woven "
    "basket of coloured pencils and crayons stands on top of the shelf beside a small "
    "potted plant, and a rolled woven mat leans against one end. Plain pale painted wall "
    "behind, a tiled floor, soft even indoor daylight. The room is empty."
    + NOSEA + NOPEOPLE + NOBOAT + NOBIRDS + NOTEXT + FLAT),
}

if __name__ == '__main__':
    generate_all(JOBS, outdir=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                           '..', 'new67'))
