# -*- coding: utf-8 -*-
"""Week 62 artwork: Thu 3 - Sun 6 December 2026. Six new pictures.

Two collage days (Sat 5, Sun 6), so four of the six are PANELS and carry the
PANEL note. Each picture is wrapped in its own try by imagegen (rule 8).
"""
from imagegen import generate_all, PANEL, NOBIRDS, FLAT
from characters import MOTION, CHILDREN

JOBS = {}

# --- slot 134, Thu 3 Dec, Behind the Scenes, Going To The Regatta ------------
# Sunday in the book is worship at Beulah Baptist Church, Simms. Not illustrated
# before. Exterior, empty, so no invented congregation.
JOBS['regatta/beulah-baptist-simms-20261203'] = (
    "A small white-painted Bahamian island church standing alone on a quiet "
    "settlement road on a Sunday morning. A simple rectangular building with a "
    "steep pitched roof, a modest square bell tower over the entrance, tall "
    "narrow arched windows down the side wall with louvred shutters open, and a "
    "short flight of concrete steps up to a pair of wooden doors standing open "
    "onto darkness inside. Low stone wall along the road, coarse grass and sandy "
    "verge, a casuarina and two coconut palms to one side, scrub and low bush "
    "behind. Bright clear late-morning light, strong shadows, deep blue sky with "
    "a few high soft clouds. NOBODY in the picture at all - no people anywhere, "
    "no figures in the doorway, no one on the road. No cars."
    + NOBIRDS + FLAT)

# --- slot 137, Sat 5 Dec, Activity Spotlight: Girl & Whale activity book -----
# Two NEW panels; the other two are catalogued (listen-like-anna, coral-reef-i-spy).
JOBS['girl-whale-activity/annas-island-route-20261203'] = (
    "A child's own hand-drawn route map lying on a pale wooden desk, seen "
    "straight down from above. On a sheet of cream paper a simple island shape "
    "is drawn in wax crayon with a wobbly child's line and filled in soft green, "
    "edged with a band of pale yellow sand and surrounded by flat crayon "
    "turquoise sea. Three places are marked on it with small simple crayon "
    "symbols: a little square house with a triangle roof, a short jetty of "
    "brown lines sticking out into the water, and a patch of orange and pink "
    "coral with a small fish beside it. A dotted crayon line loops from the "
    "house to the jetty, out to the coral patch, and back round to the house "
    "again, drawn with arrowheads along it. The paper is slightly creased and "
    "the crayon is uneven and pressed hard in places, obviously a child's work. "
    "Around the sheet: a jar of coloured pencils, three loose wax crayons, a "
    "soft eraser and a small shell. Warm daylight from one side."
    + PANEL + FLAT)

JOBS['girl-whale-activity/legend-and-reality-cards-20261203'] = (
    "A sorting activity laid out on a pale wooden desk, seen straight down from "
    "above: two separate groups of small hand-cut cream paper cards, each card "
    "carrying one simple hand-drawn picture in coloured pencil and NO words at "
    "all. The group on the left holds four ordinary real sea creatures - a grey "
    "humpback whale, a green sea turtle, a small striped fish, a starfish. The "
    "group on the right holds four story things - a whale with glowing purple "
    "fins, a bright comet with a tail, a sky full of stars, a small closed "
    "leather-bound book. The two groups are clearly separated by a gap, each "
    "card slightly overlapping the next. Scissors, a jar of coloured pencils "
    "and a few paper offcuts lie around the edges. Warm daylight from one side."
    + PANEL + FLAT)

# --- slot 138, Sat 5 Dec, Bahamian Culture: ATB Upper ------------------------
# 1 Dec used the headdress on its stand. This is the MUSIC side of the section.
JOBS['atb-upper/the-junkanoo-drums-20261203'] = (
    "Junkanoo instruments resting together in warm shade before a parade, "
    "nobody holding them. Two large cylindrical goatskin goombay drums stand "
    "upright, their bodies wrapped in bright crepe paper in pink, orange and "
    "turquoise, with a pale stretched hide head on top held by a rim and cord. "
    "A smaller drum lies on its side beside them. Around them on the ground: "
    "four hand-held brass cowbells with simple curved handles, a pair of brass "
    "horns, and a whistle on a cord. Loose strands of coloured crepe paper on "
    "the ground. Behind, a pastel-painted wall in soft yellow with a shuttered "
    "window, and strong Bahamian afternoon sunlight falling across everything "
    "in clean hard-edged shadow. NO people anywhere in the picture."
    + NOBIRDS + FLAT)

# --- slot 139, Sun 6 Dec, Classroom & Library: ATB Lower ---------------------
# Two NEW panels; the other two are catalogued (the-crayon-tin, display wall).
JOBS['atb-lower/the-table-set-out-20261203'] = (
    "A low primary-classroom table seen from above in early morning light, set "
    "out ready before a lesson and with NOBODY there. Six cream sheets of paper "
    "are laid round the table, each printed with a clean black line drawing "
    "waiting to be coloured - a conch shell, a flamingo, a pineapple, a "
    "lighthouse, a sailing boat and a hibiscus flower - all pure outline with "
    "no colour in them yet. Beside each sheet a small tin or jar of crayons and "
    "a couple of loose crayons. In the middle of the table a larger jar of "
    "coloured pencils and a stack of spare paper. The table top is pale wood, "
    "slightly scuffed. Clean low sunlight comes in from a window to one side, "
    "throwing long soft shadows off the jars."
    + PANEL + FLAT)

JOBS['atb-lower/the-colouring-lesson-20261203'] = (
    "Four Bahamian primary-school children sitting close together round a low "
    "classroom table, heads down, colouring. Each has a cream sheet in front of "
    "them with a black line drawing part filled in with crayon - one is working "
    "on a flamingo, one on a conch shell, one on a pineapple, one on a sailing "
    "boat - and each is holding a crayon to the paper and actually using it. "
    "One child is reaching across for a colour from the jar in the middle. "
    "Crayons, a jar of coloured pencils and a few shavings on the table. A "
    "shuttered classroom window behind them with bright daylight coming "
    "through, a low shelf of books along the wall. Seen from slightly above and "
    "to one side so all four children and their sheets are visible."
    + CHILDREN + PANEL + FLAT)

if __name__ == '__main__':
    generate_all(JOBS, outdir='/home/user/gds-picture-library/new62')
