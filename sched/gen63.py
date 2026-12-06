# -*- coding: utf-8 -*-
"""Week 63 artwork: Mon 7 - Wed 9 December 2026. Four new panels.

Two collage days, so all four carry the PANEL note.

The sail count was the worst fault of the 3 Dec run - four jibs in pictures
nobody thought of as boat pictures. None of these four wants a boat, so all
four forbid one outright (the reliable move), and the two sea pictures also
forbid birds, which MOTION keeps inviting.
"""
from imagegen import generate_all, PANEL, NOBIRDS, FLAT
from characters import MOTION

NOBOAT = ("\n\nABSOLUTELY NO BOAT anywhere in this picture, of any size, in any medium: "
          "no boat on the water, no boat in the distance, no boat on the horizon, no boat "
          "painted or printed on anything, no sail, no mast, no hull.")

JOBS = {}

# --- Mon 7 Dec, slot 140, Book World: Going To The Regatta ------------------
# The book's Sunday is worship at Beulah Baptist, Simms, then dinner: peas and
# rice, baked chicken, fried fish, plantains, potato salad. Then: dessert was
# planned, nobody had room. The church went out on 3 Dec; these are the rest.
JOBS['regatta/the-sunday-dinner-20261207'] = (
    "A Bahamian Sunday dinner laid out on a table, seen from above and slightly "
    "to one side, with NOBODY in the picture. On a worn wooden table covered "
    "with a faded checked cloth: a deep bowl of pigeon peas and rice, brown-"
    "flecked and steaming; a platter of baked chicken pieces, golden and dark at "
    "the edges; a dish of whole fried fish, crisp and golden; a plate of fried "
    "plantain slices, deep yellow going brown at the rim; and a white bowl of "
    "potato salad. Stacked plates, forks, a jug of water with cut lime, and a "
    "folded cloth. Warm midday light coming in from a window to one side, the "
    "colours full and the food looking hot. NO PEOPLE and no hands anywhere."
    + NOBOAT + PANEL + FLAT)

JOBS['regatta/the-dessert-nobody-touched-20261207'] = (
    "A dessert left untouched at the end of a Bahamian Sunday dinner, with "
    "NOBODY in the picture. On a side table against a pale painted wall, a plain "
    "round sponge cake sits whole and uncut on a white stand under a domed wire "
    "mesh food cover, with a clean serving knife and a short stack of small "
    "dessert plates beside it, none of them used. In the near background the "
    "dinner table is pushed back with empty plates stacked on it. Late afternoon "
    "light, long and low, coming in from one side. NO PEOPLE and no hands "
    "anywhere. Nothing has been cut and nothing has been served."
    + NOBOAT + PANEL + FLAT)

# --- Wed 9 Dec, slot 143, Promo/CTA: All Things Bahamian Upper --------------
# Four of the book's seven sections, in the book's own order. These two are
# section 2 (Our Beautiful Islands) and section 3 (Historic Places and
# Landmarks); the flag and the queen conch are catalogued.
JOBS['atb-upper/a-cay-from-the-shallows-20261207'] = (
    "A small low Bahamian cay seen from out in the shallows on a bright clear "
    "day: a long curve of pale sand, a line of casuarinas and sea grape behind "
    "it, low scrub and a few coconut palms, and a shelf of dark weathered "
    "limestone at one end of the beach. The water in the foreground is clear "
    "turquoise shading to deeper blue, the pale rippled sand bottom visible "
    "through it. Wide empty sky."
    + MOTION + NOBOAT + NOBIRDS + PANEL + FLAT)

JOBS['atb-upper/the-lighthouse-on-the-point-20261207'] = (
    "A Bahamian lighthouse standing on a rocky point, seen from the land side "
    "and slightly below so it rises against the sky. A tall round tapering "
    "tower, white with two broad red horizontal bands, a black-railed gallery "
    "near the top and a glazed lantern room above it, with a small white "
    "keeper's cottage with a red roof at its foot and a low stone wall around "
    "them. Dark weathered limestone rock and low salt-burned scrub in the "
    "foreground, clear turquoise sea beyond on both sides. Bright afternoon "
    "light. NO PEOPLE anywhere."
    + MOTION + NOBOAT + NOBIRDS + PANEL + FLAT)

if __name__ == '__main__':
    generate_all(JOBS, outdir='/home/user/gds-picture-library/new63')
