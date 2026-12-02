# -*- coding: utf-8 -*-
"""Regenerate both ATB Lower classroom panels.

v1 of each drew every sailing boat with a mainsail AND a jib - on the sheet the
child is colouring, and again through the classroom window. Same error as
regatta-i-spy and the Junkanoo v1. SLOOP was not pasted because neither picture
was thought of as "a boat picture"; the runbook says paste it for EVERY boat in
any medium at any size, and that is what was missed.

Both also put a queen conch on the shelf without the CONCH block.

Fixes: paste SLOOP, state the count, shut the window on the sea, and remove the
conch rather than try to draw one correctly in the background of a classroom.
"""
from imagegen import generate_all, PANEL, FLAT
from characters import SLOOP, CHILDREN

COUNT = ("\n\nCOUNT THE SAILS ON EVERY BOAT IN THIS PICTURE: EXACTLY ONE EACH. This "
         "includes a boat DRAWN ON A SHEET OF PAPER inside the picture, a toy boat on a "
         "shelf, and a boat seen through a window. One mast. One sail. If you have drawn "
         "a second sail forward of the mast, DELETE IT.")

NOVIEW = ("\n\nTHE WINDOW SHOWS NO SEA. Any window in this picture has its louvred "
          "shutters CLOSED, or shows only bright sky and green leaves close up. "
          "ABSOLUTELY NO sea, NO horizon, NO beach and NO boat on water through any "
          "window.")

NOCONCH = ("\n\nABSOLUTELY NO CONCH SHELL anywhere in this picture - not on a shelf, not "
           "on the table, not in the background. No large spiral or pink-mouthed shell "
           "of any kind.")

JOBS = {}

JOBS['atb-lower/the-table-set-out-20261203-v2'] = (
    "A low round primary-classroom table seen from above in early morning light, "
    "set out ready before a lesson and with NOBODY there - no children, no "
    "adults. Six cream sheets of paper are laid round the table, each printed "
    "with a clean black line drawing waiting to be coloured, all pure outline "
    "with no colour in them yet: a conch shell, a flamingo, a pineapple, a "
    "lighthouse, a hibiscus flower, and a single-sailed Bahamian sloop. Beside "
    "each sheet a small tin or jar of crayons and a couple of loose crayons. In "
    "the middle of the table a larger jar of coloured pencils and a stack of "
    "spare paper. Pale scuffed wooden table top, small painted wooden chairs "
    "round it. Clean low sunlight from one side throwing long soft shadows."
    + SLOOP + COUNT + NOVIEW + NOCONCH + PANEL + FLAT)

JOBS['atb-lower/the-colouring-lesson-20261203-v2'] = (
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
    + CHILDREN + SLOOP + COUNT + NOVIEW + NOCONCH + PANEL + FLAT)

if __name__ == '__main__':
    generate_all(JOBS, outdir='/home/user/gds-picture-library/new62')
