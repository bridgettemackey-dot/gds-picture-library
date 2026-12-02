# -*- coding: utf-8 -*-
"""Regenerate the Junkanoo instruments picture.

v1 (the-junkanoo-drums-20261203) put a sailing boat on the horizon carrying a
mainsail AND a jib - the regatta-i-spy error again, in a picture that was never
meant to have a boat in it. It also gave the sea a mirror finish, and added a
queen conch nobody asked for, without the CONCH block pasted.

The fix is not to argue with the background: it is to remove the background.
No sea, no boat, no conch, no horizon. The instruments against a wall in shade.
"""
from imagegen import generate_all, NOBIRDS, FLAT

JOBS = {'atb-upper/the-junkanoo-drums-20261203-v2': (
    "Junkanoo instruments resting together in warm shade on a paved yard before "
    "a parade, nobody holding them. Two large cylindrical goatskin goombay drums "
    "stand upright, their bodies wrapped in bright crepe paper in pink, orange "
    "and turquoise, with a pale stretched hide head on top held by a rim and "
    "lacing cord. A smaller drum lies on its side beside them. Around them on "
    "the ground: four hand-held brass cowbells with simple curved handles, a "
    "pair of brass horns, and a whistle on a black cord. Loose strands of "
    "coloured crepe paper lie across the paving. "
    "\n\nTHE BACKGROUND IS A WALL AND NOTHING ELSE. Directly behind the drums, "
    "filling the whole width of the picture, is a flat pastel-yellow painted "
    "wall with one turquoise louvred shutter and a plain concrete sill. "
    "ABSOLUTELY NO SEA, NO WATER, NO HORIZON, NO SKY, NO BEACH and NO DISTANT "
    "VIEW of any kind - the wall blocks all of it. "
    "\n\nABSOLUTELY NO BOAT anywhere in this picture, of any size, in any "
    "medium: no boat on water, no boat in the distance, no boat painted or "
    "printed on anything, no sail, no mast. "
    "\n\nABSOLUTELY NO CONCH SHELL and no seashell of any kind anywhere. "
    "\n\nNO PEOPLE anywhere in the picture. Strong Bahamian afternoon sunlight "
    "falling across the yard from one side in clean hard-edged shadow."
    + NOBIRDS + FLAT)}

if __name__ == '__main__':
    generate_all(JOBS, outdir='/home/user/gds-picture-library/new62')
