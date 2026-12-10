# -*- coding: utf-8 -*-
"""Week 64, second pass. Three pictures came back wrong on the first run.

1 and 2. SALT POND and DEADMAN'S CAY both drew PEOPLE that were never asked
   for - two children collecting shells on the beach, and a woman walking with
   a child and a dog running down a lane. Bridge, 1 Dec 2026: invented Bahamian
   children are allowed in MARKETS AND CLASSROOMS ONLY. A beach is neither and a
   settlement road is neither. This is the same shape as the jib: the scene
   invites the thing, so the prompt has to forbid it outright rather than simply
   not ask for it.

3. THE WHALE AT FULL SIZE put a Hawaiian seascape and an outrigger canoe
   outside the studio. Two faults in one. The caption calls it OUR studio floor,
   and our studio is in Nassau, not Hawaii - the slug pastes the HAWAII setting
   block, which is right for the story and wrong for a behind-the-scenes shot.
   And a boat arrived uninvited again, in a picture about a sheet of paper.
   The fix is to shut the room: no window, no view, no outside at all.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from characters import MOTION
from imagegen import FLAT, NOBIRDS, PANEL, generate_all

NOBOAT = ("\n\nABSOLUTELY NO BOAT anywhere in this picture, of any size, in any medium: "
          "no boat on the water, no boat in the distance, no boat pulled up on the sand, "
          "no boat painted or printed on anything, no sail, no mast, no rigging, no dinghy, "
          "no canoe, no outrigger, no jetty with a boat at it.")
NOPEOPLE = ("\n\nABSOLUTELY NO PEOPLE anywhere in this picture: no adults, no children, no "
            "figures in the distance, no silhouettes, nobody on the sand, nobody on the "
            "road, nobody in a doorway or a window, and no people drawn or printed on "
            "anything. The place is empty. No animals either - no dogs, no cats.")

JOBS = {
 'regatta-activity/salt-pond-shore-20261210-v2':
   ("The shore at Salt Pond in the middle of Long Island, The Bahamas, in the middle of the "
    "day. A wide shallow turquoise bay held by a low green shoreline, with coconut palms and "
    "sea grape along the grass and a scatter of small pastel houses - pale pink, mint and "
    "yellow, with white trim and tin roofs - set back from the water. Bright high sunlight, "
    "the shallows pale and banded over sand." + MOTION + NOBOAT + NOPEOPLE + NOBIRDS +
    FLAT + PANEL),

 'regatta-activity/deadmans-cay-20261210-v2':
   ("The settlement of Deadman's Cay in the south of Long Island, The Bahamas, late in the "
    "afternoon. A quiet empty sandy road running between low pastel houses with tin roofs "
    "and shuttered windows, bougainvillea in hot pink over a stone wall, casuarina pines and "
    "a lone coconut palm, and a glimpse of shallow turquoise water at the end of the road. "
    "Warm low afternoon light." + MOTION + NOBOAT + NOPEOPLE + NOBIRDS + FLAT + PANEL),

 'girl-whale-activity/the-whale-at-full-size-20261212-v2':
   ("A large black-and-white line drawing of a humpback whale, drawn at full size across "
    "several sheets of paper taped together and laid out flat on a plain wooden studio "
    "floor, seen from above and slightly to one side. The whale is drawn in clean even "
    "outline with no shading and no colour: a long humpback body with a rounded head, a "
    "pair of very long flippers each about a third of the body length, and a broad notched "
    "tail fluke. Around the edges of the paper: a roll of masking tape, a long wooden ruler, "
    "two soft pencils and a kneaded eraser. INTERIOR ONLY - this is a closed room seen from "
    "directly above the floor. NO WINDOW, NO DOORWAY, NO VIEW OUT, no landscape, no sea, no "
    "sky and no outdoors visible anywhere in the picture. Plain floorboards fill the frame "
    "around the paper. Even overhead daylight. No colour anywhere on the drawing itself."
    + NOBOAT + NOPEOPLE + NOBIRDS + FLAT),
}

if __name__ == '__main__':
    generate_all(JOBS, outdir=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                           '..', 'new64'))
