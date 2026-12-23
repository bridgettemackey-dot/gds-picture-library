# -*- coding: utf-8 -*-
"""Week 68 artwork: Thu 24 - Sun 27 Dec 2026. Three new pictures.

Boxing Day's culture slot needs no new art at all: the Boxing Day Junkanoo
parade is a REAL PAGE of All Things Bahamian Upper (p86 / Lower p63), already
catalogued as gds/atb-upper/page-junkanoo-rush-rgb-20260915. Junkanoo was
rested through December so that day could have it, and the post says plainly
that it is a page out of the book rather than something drawn for social.

So the new work goes to the three slots that had nothing to show:

1. THE COMET. The Girl and The Whale's legend is that the Cosmic Theseus
   Finback took a comet strike to save every creature in the sea. BOOK-CONTEXT
   lists "the comet striking Cosmic" as a scene not yet used in any post, and
   the activity book's the-comet-strikes-cosmic-20261003 is a LINE-ART
   COLOURING PAGE - this is the reader's full-colour version, a different
   picture of the same moment. FINBACK says she "carries the scar of a comet
   strike"; this is the strike itself, so the scar is explicitly cancelled.

2. THE EXPLORE MORE DESK. Upper's EXPLORE MORE! pages of three written-response
   questions are the thing that actually separates Upper from Lower, and we
   have never drawn them. Ruled lines are not lettering, so a blank answer page
   survives NOTEXT - and blank is the honest picture, because the child writes
   the answer.

3. THE PROOF PAGES. Behind the Scenes. Printed proofs with a red pencil on
   them. Drawn as OUR worktable, and the caption says so - it is an
   illustration of the step, not a photograph of a day that happened.

NOSEA here is the INTERIOR variant carried over from week 67: both the desk and
the worktable are indoors and have no business owning a sea view. On 16
December three fruit pictures opened out into a coastal vista nobody asked for.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from characters import FINBACK, MOTION
from imagegen import FLAT, NOBIRDS, NOTEXT, generate_all

NOPEOPLE = ("\n\nABSOLUTELY NO PEOPLE anywhere in this picture: no adults, no children, no "
            "figures in the distance, no silhouettes, no hands reaching into the frame, and "
            "no people drawn or printed on anything. The room is empty. No animals either.")
NOBOAT = ("\n\nABSOLUTELY NO BOAT anywhere in this picture, of any size, in any medium: not "
          "on water, not in the distance, not pulled up on sand, and not painted, printed or "
          "drawn on anything inside the picture. No sail, no mast, no rigging.")
NOSEA = ("\n\nINTERIOR ONLY. NO window onto a landscape, NO doorway, NO view out, and "
         "absolutely NO sea, NO ocean, NO water, NO beach, NO sand, NO horizon and NO palm "
         "trees anywhere in the picture. The room is the whole of it.")

JOBS = {
 # --- Thu 24, The Girl and The Whale, Promo/CTA: the legend at the centre ---
 'girl-whale/the-comet-strikes-cosmic-20261224':
   ("The moment from the book's legend: far out over the open night ocean, the Cosmic "
    "Theseus Finback rises and turns her great body upward to meet a comet that is coming "
    "down out of the stars. The comet is a single brilliant white-gold head with a long "
    "streaming tail, low in the sky and close now, lighting the water beneath it. The whale "
    "is seen side-on and almost fills the width of the picture, her back arching clear of "
    "the surface and her enormous glowing purple pectoral fin lifted between the comet and "
    "the sea below. Deep blue-black night water, a dark starry sky, and the sea lit from "
    "above in a long pale path. This is a moment of deliberate sacrifice, not a disaster: "
    "it is awe-struck and beautiful, not frightening - no fire, no explosion, no smoke, no "
    "wreckage, no blood, no injury shown.\n\n"
    "SHE HAS NO SCAR IN THIS PICTURE. The comet has not struck her yet. Her body and fins "
    "are unmarked. Ignore any instruction below to give her the scar of a comet strike.\n\n"
    "THERE IS NO GIRL AND NO BOAT IN THIS PICTURE - the whale and the comet are the whole "
    "of it. Because there is no person to measure her against, make her read as enormous "
    "against the sea itself: her body spans most of the frame.\n"
    + FINBACK + MOTION + NOBIRDS + NOTEXT + FLAT),

 # --- Sat 26, All Things Bahamian Upper, Classroom & Library: EXPLORE MORE ---
 'atb-upper/the-explore-more-desk-20261226':
   ("A school desk seen from just above and slightly to one side, in warm daylight from a "
    "window out of frame. On the left half, a large colouring book lies open, its page "
    "carrying a clean black line drawing of a Bahamian scene - a thatched silver palm, a "
    "low pastel house, a shell - about a third coloured in so far, in bright flat crayon, "
    "the rest still white. On the right half, a plain ruled exercise book lies open at a "
    "completely blank double page: faint grey horizontal ruled lines and nothing written on "
    "them at all, no words, no letters, no marks. A yellow pencil lies across the corner of "
    "the exercise book, and a handful of coloured pencils and a small sharpener sit between "
    "the two books. Plain pale wooden desktop, a soft shadow under each book. Quiet, "
    "unhurried, nobody there.\n\n"
    "THE RULED LINES ARE THE ONLY LINES ON THAT PAGE. It is waiting to be written on. Do "
    "not add handwriting, printing, letters, numbers, a heading or a title anywhere."
    + NOSEA + NOPEOPLE + NOBOAT + NOBIRDS + NOTEXT + FLAT),

 # --- Sun 27, All Things Bahamian Lower, Behind the Scenes: proofing ---
 'atb-lower/the-proof-pages-20261227':
   ("A publisher's worktable from directly above, in warm lamplight. A loose stack of "
    "printed proof pages is spread across it, slightly fanned so four or five sheets show. "
    "Each sheet carries a simple black line drawing of a Bahamian subject - a coconut palm, "
    "a conch shell, a pastel house with a shingled roof, a basket of fruit - printed in "
    "outline only, uncoloured, with a wide clean margin all round and no words anywhere on "
    "any sheet. A sharpened red pencil lies diagonally across the top sheet, with two short "
    "red tick marks already made in its margin. A bulldog clip holds one corner of the "
    "stack, and a plain white enamel mug of coffee stands at the edge of the table. Worn "
    "pale wood, soft shadows, early morning light. Nobody in the picture.\n\n"
    "THE PROOF SHEETS CARRY PICTURES ONLY. No captions, no page numbers, no headings, no "
    "handwriting, no printed words of any kind. The two red marks are plain ticks, not "
    "letters."
    + NOSEA + NOPEOPLE + NOBOAT + NOBIRDS + NOTEXT + FLAT),
}

if __name__ == '__main__':
    generate_all(JOBS, outdir=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                           '..', 'new68'))
