# -*- coding: utf-8 -*-
"""Third round on the two ATB Lower classroom panels.

v2 fixed every boat that is drawn on paper - both sheet sloops came back with
one mast, one mainsail and the boom past the stern, correct. Two faults left:

  the-table-set-out    the line-drawn CONCH is not a queen conch. It came back
                       as a tapering whelk with a long siphonal canal and no
                       flared lip. CONCH was never pasted because the picture
                       was not thought of as a conch picture.
  the-colouring-lesson the MODEL BOAT on the shelf carries a jib - sail cloth
                       both forward and aft of the mast. The sheet sloop in the
                       same picture is correct; the ornament is not.

Fix: paste the shell half of CONCH, as an EMPTY shell for a line drawing, and
take the model boat out of both rooms rather than roll the dice on it again.
"""
from imagegen import generate_all, PANEL, FLAT
from characters import SLOOP, CHILDREN

COUNT = ("\n\nCOUNT THE SAILS ON EVERY BOAT IN THIS PICTURE: EXACTLY ONE EACH. That "
         "includes a boat DRAWN ON A SHEET OF PAPER inside the picture. One mast, one "
         "sail. If you have drawn a second sail forward of the mast, DELETE IT.")

NOMODEL = ("\n\nABSOLUTELY NO MODEL BOAT, TOY BOAT or boat ornament anywhere in the "
           "room - not on a shelf, not on a windowsill, not on a cupboard. The only "
           "boat in this picture is the one drawn on paper.")

NOVIEW = ("\n\nTHE WINDOW SHOWS NO SEA. Any window has its louvred shutters CLOSED, or "
          "shows only bright sky and green leaves close up. NO sea, NO horizon, NO "
          "beach and NO boat on water through any window.")

SHELL = ("\n\nTHE CONCH LINE DRAWING MUST BE A REAL QUEEN CONCH SHELL, EMPTY, with no "
         "animal in it. Draw the shell as an outline from a real photograph: heavy, "
         "solid and SQUAT, reading as a chunky near-TRIANGLE. A short conical spire at "
         "the back with a row of BLUNT KNOB-LIKE SPINES along its shoulder; the front "
         "end drawn out into a narrow pointed spout; and a BROAD, ROUNDED FLARED LIP "
         "sweeping out wide along one whole side, which is the feature that makes it a "
         "queen conch. NOT a long narrow spiral, NOT a whelk, NOT a tulip shell, NOT a "
         "smooth tapering cone with a long thin canal. Wide at the lip, tapering to the "
         "spire.")

JOBS = {}

JOBS['atb-lower/the-table-set-out-20261203-v3'] = (
    "A low round primary-classroom table seen from above in early morning light, "
    "set out ready before a lesson and with NOBODY there - no children, no "
    "adults. Six cream sheets of paper are laid round the table, each printed "
    "with a clean black line drawing waiting to be coloured, all pure outline "
    "with no colour in them yet: a queen conch shell, a flamingo, a pineapple, "
    "a lighthouse, a hibiscus flower, and a single-sailed Bahamian sloop. "
    "Beside each sheet a small tin or jar of crayons and a couple of loose "
    "crayons. In the middle of the table a larger jar of coloured pencils and a "
    "stack of spare paper. Pale scuffed wooden table top, small painted wooden "
    "chairs round it. Clean low sunlight from one side throwing long soft "
    "shadows."
    + SHELL + SLOOP + COUNT + NOMODEL + NOVIEW + PANEL + FLAT)

JOBS['atb-lower/the-colouring-lesson-20261203-v3'] = (
    "Four Bahamian primary-school children sitting close together round a low "
    "round classroom table, heads down, colouring. Each has a cream sheet in "
    "front of them with a black line drawing part filled in with crayon - one "
    "is working on a flamingo, one on a pineapple, one on a hibiscus flower, "
    "one on a single-sailed Bahamian sloop - and each is holding a crayon to "
    "the paper and actually using it. One child is reaching across for a colour "
    "from the jar in the middle. Crayons, a jar of coloured pencils and a few "
    "shavings on the table. A low shelf of books along the wall behind them, "
    "and bright daylight. Seen from slightly above and to one side so all four "
    "children and their sheets are visible."
    + CHILDREN + SLOOP + COUNT + NOMODEL + NOVIEW + PANEL + FLAT)

if __name__ == '__main__':
    generate_all(JOBS, outdir='/home/user/gds-picture-library/new62')
