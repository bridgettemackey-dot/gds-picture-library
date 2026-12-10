# -*- coding: utf-8 -*-
"""Week 64 artwork: Thu 10 - Sun 13 Dec 2026. Seven new pictures.

The image account had credit again on 9 December, first time since the 6th, so
this week goes back to new work: three panels for Thursday's collage and four
single heroes. Saturday's collage is catalogued on purpose - the Girl and The
Whale reader is illustrated end to end already and the post is about the ORDER
those pictures come in, not about making more of them.

NO BOAT ANYWHERE in the three Long Island route panels. Rule 3's second move,
which is the reliable one: four jibs arrived on 3 December in pictures nobody
thought of as boat pictures, and three coastal panels is exactly that setup.
The caption names the places; it does not claim the water is empty.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from characters import MOTION
from imagegen import FLAT, NOBIRDS, PANEL, generate_all

NOBOAT = ("\n\nABSOLUTELY NO BOAT anywhere in this picture, of any size, in any medium: "
          "no boat on the water, no boat in the distance, no boat pulled up on the sand, "
          "no boat painted or printed on anything, no sail, no mast, no rigging, no dinghy, "
          "no jetty with a boat at it.")
NOSEAVIEW = ("\n\nThe window looks onto a garden and trees, NOT onto the sea. No water and "
             "no horizon visible through any window." + NOBOAT)

JOBS = {
 # --- Thursday's collage: four stops on the activity book's Long Island route ---
 'regatta-activity/stella-maris-coast-20261210':
   ("The coast at Stella Maris in the north of Long Island, The Bahamas, early in the "
    "morning. A low grey limestone bluff with tufted sea grape and leaning casuarina pines "
    "along its edge, dropping to a narrow crescent of pale sand. Beyond it the Atlantic "
    "runs from clear green shallows out to deep blue. Soft gold early light, long shadows "
    "on the sand." + MOTION + NOBOAT + NOBIRDS + FLAT + PANEL),

 'regatta-activity/salt-pond-shore-20261210':
   ("The shore at Salt Pond in the middle of Long Island, The Bahamas, in the middle of the "
    "day. A wide shallow turquoise bay held by a low green shoreline, with coconut palms and "
    "sea grape along the grass and a scatter of small pastel houses - pale pink, mint and "
    "yellow, with white trim and tin roofs - set back from the water. Bright high sunlight, "
    "the shallows pale and banded over sand." + MOTION + NOBOAT + NOBIRDS + FLAT + PANEL),

 'regatta-activity/deadmans-cay-20261210':
   ("The settlement of Deadman's Cay in the south of Long Island, The Bahamas, late in the "
    "afternoon. A quiet sandy road running between low pastel houses with tin roofs and "
    "shuttered windows, bougainvillea in hot pink over a stone wall, casuarina pines and a "
    "lone coconut palm, and a glimpse of shallow turquoise water at the end of the road. "
    "Warm low afternoon light." + MOTION + NOBOAT + NOBIRDS + FLAT + PANEL),

 # --- Friday 14:00, Going To The Regatta reader: the Sunday dinner ---
 'regatta/sunday-dinner-20261211':
   ("A Bahamian Sunday dinner laid out on a table, seen from slightly above. A big bowl of "
    "peas and rice, a platter of baked chicken, a dish of fried fish, a plate of fried "
    "plantains in golden rounds, and a bowl of potato salad. Simple white dishes on a "
    "bright cloth, serving spoons, stacked plates to one side, a jug of water, and a few "
    "plates already set. Warm midday light through a louvred window with green leaves "
    "beyond it. Nobody is at the table yet." + NOSEAVIEW + NOBIRDS + FLAT),

 # --- Friday 19:00, All Things Bahamian Lower: the classroom library corner ---
 'atb-lower/the-classroom-library-corner-20261211':
   ("The reading corner of a Bahamian primary school classroom. A low wooden shelf of "
    "children's books standing face out, their covers plain and blank with no writing on "
    "them at all. A woven straw floor mat, two small wooden chairs, a cushion, a tin of "
    "coloured pencils and a short stack of large thin colouring books on the shelf top. A "
    "louvred window with a sea grape tree and bright green leaves outside it. Clean, tidy, "
    "warm daylight." + NOSEAVIEW + NOBIRDS + FLAT),

 # --- Saturday 19:00, Girl & Whale activity book: behind the scenes ---
 'girl-whale-activity/the-whale-at-full-size-20261212':
   ("A large black-and-white line drawing of a humpback whale, drawn at full size across "
    "several sheets of paper taped together and laid out flat on a studio floor. The whale "
    "is drawn in clean even outline with no shading and no colour: a long humpback body "
    "with a rounded head, a pair of very long flippers each about a third of the body "
    "length, and a broad notched tail fluke. Around the edges of the paper: a roll of "
    "masking tape, a long ruler, two soft pencils and a kneaded eraser. Plain wooden floor "
    "boards, even overhead daylight, seen from above and slightly to one side. No colour "
    "anywhere on the drawing itself." + NOBIRDS + FLAT),

 # --- Sunday 14:00, All Things Bahamian Upper: a cay ---
 'atb-upper/a-small-cay-from-the-water-20261213':
   ("A small uninhabited Bahamian cay seen from the shallow water a little way off. Low grey "
    "limestone along one side, a stand of casuarina pines and a few palmettos in the middle, "
    "and a long pale sand spit curving away from the other end into the shallows. The water "
    "runs in bands from almost white over the sand bar through pale turquoise to deep blue "
    "further out. Bright afternoon light, a few soft white clouds." + MOTION + NOBOAT +
    NOBIRDS + FLAT),
}

if __name__ == '__main__':
    generate_all(JOBS, outdir=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                           '..', 'new64'))
