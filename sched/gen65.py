# -*- coding: utf-8 -*-
"""Week 65 artwork: Mon 14 - Wed 16 Dec 2026. Three new pictures.

Three of the four slots carry new work. Monday's collage is four catalogued
pictures on purpose: it is four of the five days of the trip in the book's own
order, and the reader's days are already illustrated - the post is about the
SEQUENCE, not about adding a picture to it.

NO PEOPLE and NO BOAT are forbidden outright wherever the scene invites them.
A postcard on a table and a lighthouse on a point are both scenes that pull in
a figure or a hull without being asked; on 9 December two coastal panels came
back with people nobody mentioned.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from characters import MOTION
from imagegen import FLAT, NOBIRDS, PANEL, generate_all

NOBOAT = ("\n\nABSOLUTELY NO BOAT anywhere in this picture, of any size, in any medium: "
          "no boat on the water, no boat in the distance, no boat pulled up on the sand, "
          "no boat painted, printed or drawn on anything, no sail, no mast, no rigging, "
          "no dinghy, no canoe, no outrigger, no jetty with a boat at it.")
NOPEOPLE = ("\n\nABSOLUTELY NO PEOPLE anywhere in this picture: no adults, no children, no "
            "figures in the distance, no silhouettes, nobody on the sand, nobody on the "
            "road, nobody in a doorway or a window, and no people drawn or printed on "
            "anything. The place is empty. No animals either - no dogs, no cats.")

JOBS = {
 # --- Tue 15, Regatta activity book, Activity Spotlight ---
 'regatta-activity/the-postcard-home-20261215':
   ("A blank postcard lying on a weathered wooden table outside, seen from almost directly "
    "above. The postcard is plain and completely blank on both sides - no picture, no "
    "writing, no stamp, no printed lines - a plain cream rectangle with slightly soft "
    "edges. Beside it a sharpened pencil, two small pale shells, a sprig of sea grape leaf "
    "and a tin mug. Warm late-afternoon Bahamian light falling across the boards, soft "
    "shadows." + NOPEOPLE + NOBOAT + NOBIRDS + FLAT),

 # --- Wed 16, ATB Upper, a Historic Places and Landmarks panel ---
 'atb-upper/the-lighthouse-on-the-point-20261216':
   ("A tall white-painted Bahamian lighthouse standing on a low rocky limestone point, with "
    "a red band near the top and a glazed lantern room with a railed gallery around it. A "
    "small whitewashed keeper's cottage with a red roof sits beside it behind a low stone "
    "wall, with sea grape and a leaning coconut palm. Below the point the sea runs from "
    "clear turquoise over sand to deep blue further out. Bright clear afternoon light."
    + MOTION + NOPEOPLE + NOBOAT + NOBIRDS + FLAT + PANEL),

 # --- Wed 16, The Girl and The Whale reader, Classroom & Library ---
 'girl-whale/the-words-to-know-desk-20261216':
   ("A school desk seen from above with an exercise book lying open on it, both pages "
    "completely blank - plain white paper with faint ruled lines and NOTHING written on "
    "them at all. Beside the book a sharpened pencil, a pink eraser, a small stack of two "
    "more closed exercise books and a glass of water. Plain pale wooden desktop, a woven "
    "mat under it, soft even daylight from one side. INTERIOR ONLY: no window, no doorway, "
    "no view out, no landscape, no sea and no sky anywhere in the picture."
    + NOPEOPLE + NOBOAT + NOBIRDS + FLAT),
}

if __name__ == '__main__':
    generate_all(JOBS, outdir=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                           '..', 'new65'))
