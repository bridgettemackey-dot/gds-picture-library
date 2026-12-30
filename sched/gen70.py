# -*- coding: utf-8 -*-
"""Week 70 artwork: Thu 31 Dec 2026 - Sun 3 Jan 2027. TWO new pictures only.

THIS WEEK IS BUILT TO social-dashboard/image-style-guide.md, which CLAUDE.md
makes binding on anything that makes images or schedules posts. That guide
overrides this Routine's older brief in three ways:

  - NO FOUR-PANEL COLLAGES. The brief asked for two collage days; the guide
    forbids them outright (a panel is ~540px, thumbnail size). Six single
    images instead.
  - NO IMAGE MAY RUN AGAIN WITHIN 60 DAYS. 164 distinct images went out in the
    last 60 days against a library of 159, so only 33 were free at all.
  - MASTERS MUST BE AT LEAST 1600 PX ON THE SHORT SIDE. Of those 33, only FIVE
    pass, because every picture this pipeline has ever uploaded was downsampled
    to 1536x2304 - 64px under the rule. Those five are real book material:
    two covers, two real pages and a title page.

So four of the six slots use real book material, which the guide asks for
anyway (at least two in five), and only two new pictures are needed.

NEITHER NEW PICTURE IS A DESK SCENE OR A SEA BACKDROP. The guide caps those at
one in six and one in three of a batch of new images, and with a batch of two
that means none of either. Both are interiors or street scenes, and the words
the guide says to avoid in prompts - turquoise sea, low swell, a line of foam,
sea grape, seen from low down, nobody there - are deliberately absent.

These upload at 1700x2550, NOT the old 1536x2304.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from imagegen import FLAT, NOBIRDS, NOTEXT, generate_all

NOSEA = ("\n\nNO SEA, NO OCEAN, NO BEACH, NO SAND, NO HORIZON OVER WATER and NO view out to "
         "water anywhere in this picture, not through a window and not in a picture hanging "
         "on a wall. The setting is inland and enclosed.")
NODESK = ("\n\nTHIS IS NOT A DESK PICTURE. No desk, no drawing board, no sheet of paper being "
          "worked on, no jar of pencils as the subject, no sketching and no inking.")

JOBS = {
 # --- Thu 31, All Things Bahamian Lower, Classroom & Library ---
 'atb-lower/the-library-reading-corner-20261231':
   ("The children's corner of a small Bahamian public library on a quiet afternoon, seen as "
    "a wide establishing shot of the room. Low open shelving in pale wood runs along two "
    "walls, packed with upright picture books whose covers face outward in bright solid "
    "colours with no lettering of any kind. In the middle a round woven rug and four small "
    "painted chairs stand empty around a low table. A tall louvred window in the side wall "
    "is half shuttered against the afternoon, throwing long bars of warm light across the "
    "rug and the tiled floor; the window shows only the louvres and a slice of pale sky. A "
    "ceiling fan turns slowly overhead. A potted palm stands in one corner and a framed "
    "print of a yellow flower hangs on the end wall. Warm, still, unhurried, nobody in the "
    "room. Late afternoon."
    + NOSEA + NODESK + NOBIRDS + NOTEXT + FLAT),

 # --- Sun 3, All Things Bahamian Lower, Activity Spotlight: real Bahamian craft ---
 'atb-lower/the-straw-plaiter-20270103':
   ("A grandmother sitting at her stall in a Bahamian straw market, mid-morning, working a "
    "long plait of pale straw through her hands. She is an older Bahamian woman in a bright "
    "printed dress and a straw hat, her hands caught mid-movement, looking down at the work "
    "with a half smile. Around and above her the stall is hung with finished straw work - "
    "baskets, wide-brimmed hats, woven bags and mats - in every shade from cream to honey "
    "brown, some banded with bright woven colour. Two children stand at the front of the "
    "stall watching her hands, one up on tiptoe. The stall is roofed and shaded, with "
    "sunlight falling in bright patches on the ground outside and other stalls crowding "
    "close behind. Close in, a medium shot: her hands and the plait are the subject."
    + NOSEA + NODESK + NOBIRDS + NOTEXT + FLAT),
}

if __name__ == '__main__':
    generate_all(JOBS, outdir=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                           '..', 'new70'))
