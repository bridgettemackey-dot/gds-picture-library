# -*- coding: utf-8 -*-
"""A corrected classroom display wall for the week-62 ATB Lower collage.

`classroom-display-wall-20261023-v2` is catalogued and published, and the
child's crayon sailing boat pinned on it carries a mainsail AND a jib. It is
the second published picture found with that error (the first is
design-a-regatta-flag-20261014d, which Bridge has said to leave). Rule 6 allows
correcting our own work, but not mid-run on a published asset, so the old one
stays where it is and is kept out of this collage; this is a fresh picture.
"""
from imagegen import generate_all, PANEL, FLAT

# v1 pasted SLOOP and the sail count and STILL came back with a jib on the crayon
# boat - the third time in this run. The wall does not need a boat, so it loses one.
NOBOAT = ("\n\nABSOLUTELY NO BOAT anywhere in this picture: not pinned on the board, "
          "not drawn in crayon on any sheet, not on the shelf, not in the background. "
          "No sail, no mast, no hull of any kind.")

JOBS = {'atb-lower/the-finished-work-on-the-wall-20261203-v2': (
    "A primary classroom noticeboard covered with children's finished colouring "
    "work, seen straight on. About twelve cream sheets are pinned up in rows "
    "with coloured pins, each one a child's coloured-in drawing of a Bahamian "
    "subject, all in bright uneven wax crayon and coloured pencil with the "
    "colour running outside the lines in places: a queen conch shell with a "
    "broad flared pink lip, a flamingo standing in shallow water, a pineapple, "
    "a striped reef fish, a green turtle, a hibiscus flower, a lighthouse, a "
    "palm tree, a Junkanoo headdress, a beach, the flag of The Bahamas, and an "
    "orange starfish on pale sand. Every sheet is obviously a different child's "
    "hand - different pressure, different colour choices, none of them neat. "
    "Below the board a low shelf holds a jar of crayons, a stack of paper and a "
    "small potted plant. Plain pale classroom wall, even daylight."
    + NOBOAT + PANEL + FLAT)}

if __name__ == '__main__':
    generate_all(JOBS, outdir='/home/user/gds-picture-library/new62')
