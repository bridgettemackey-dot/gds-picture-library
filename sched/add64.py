# -*- coding: utf-8 -*-
"""Add week 64's new pictures to images.json, brand them, rebuild the gallery.

THE ASSERTION STAYS. On 3 December all six new alts came in over 480 characters
(486 to 635) and this check caught every one before anything was written. 480,
not 500: post.py sends alt[:480] and verify.py enforces 480 on heroes and on
every panel alt.
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
IMAGES = os.path.join(ROOT, 'images.json')

BOOKS = {
 'regatta-activity': dict(book='Going To The Regatta Coloring and Activity Book',
   group='Going To The Regatta', asin='B0HH8PVQZ9',
   prefix='going-to-the-regatta-activity', bands=['Ages 6–12', 'Grades 1–6']),
 'regatta': dict(book='Going To The Regatta: Nicholas’ Long Island Family Adventure',
   group='Going To The Regatta', asin='B0HGKNTNDD',
   prefix='going-to-the-regatta', bands=['Ages 5–15', 'Family reader']),
 'atb-lower': dict(book='All Things Bahamian: Lower Elementary',
   group='All Things Bahamian', asin='B0HBNFLDQP',
   prefix='all-things-bahamian-lower', bands=['Ages 5–9', 'Grades 1–3']),
 'atb-upper': dict(book='All Things Bahamian: Upper Elementary',
   group='All Things Bahamian', asin='B0HC1PJ4DS',
   prefix='all-things-bahamian-upper', bands=['Ages 9–12', 'Grades 4–6']),
 'girl-whale-activity': dict(book='The Girl and The Whale Coloring and Activity Book',
   group='The Girl and The Whale', asin='B0HG8NKYV2',
   prefix='the-girl-and-the-whale-activity', bands=['Ages 6–12', 'Grades 1–6']),
}

# (slug, id, caption, third band, file, alt)
NEW = [
 ('regatta-activity', 'stella-maris-coast-20261210',
  'The coast at Stella Maris', 'Long Island route',
  'going-to-the-regatta-activity-stella-maris-coast',
  "A quiet stretch of coast at Stella Maris in the north of Long Island. A low grey "
  "limestone shelf topped with sea grape and leaning casuarina pines drops to a narrow "
  "curve of pale sand. The sea runs from clear green over the shallows to deep blue "
  "further out, with a low swell rolling in and small waves tipping over and running up "
  "the sand in a thin lace of foam. Early morning light, long shadows across the beach."),

 ('regatta-activity', 'salt-pond-shore-20261210-v2',
  'The shore at Salt Pond', 'Long Island route',
  'going-to-the-regatta-activity-salt-pond-shore',
  "The shore at Salt Pond in the middle of Long Island on a bright day. A wide shallow bay "
  "curves away, the water banded from almost white over the sand through pale turquoise to "
  "deeper blue. Coconut palms and sea grape line the low green shoreline, with small pastel "
  "houses in pink, mint and yellow set back under the trees. A low swell rolls in and small "
  "waves run up the pale sand in a lace of foam. Nobody is about."),

 ('regatta-activity', 'deadmans-cay-20261210-v2',
  "A lane at Deadman's Cay", 'Long Island route',
  'going-to-the-regatta-activity-deadmans-cay',
  "A quiet empty sandy lane at Deadman's Cay in the south of Long Island, late in the "
  "afternoon. Low pastel houses with white tin roofs and shuttered windows stand on either "
  "side, hot pink bougainvillea spilling over a dry stone wall, casuarina pines and a tall "
  "coconut palm above. At the end of the lane the turquoise shallows show between the "
  "houses, with small waves running in."),

 ('regatta', 'sunday-dinner-20261211',
  'Sunday dinner', 'Long Island',
  'going-to-the-regatta-sunday-dinner',
  "A Bahamian Sunday dinner laid out on a yellow hibiscus-print cloth, with nobody at the "
  "table yet. A white bowl of peas and rice, a dish of baked chicken, a platter of fried "
  "fish with lime wedges, a plate of golden fried plantain rounds and a bowl of potato "
  "salad, with serving spoons, stacked plates, glasses and a jug of water. A queen conch "
  "shell and a straw basket on the sideboard behind, and green garden leaves through a "
  "louvred window."),

 ('atb-lower', 'the-classroom-library-corner-20261211',
  'The reading corner', 'Classroom',
  'all-things-bahamian-lower-the-classroom-library-corner',
  "The reading corner of a Bahamian primary classroom. A low wooden shelf holds children's "
  "books standing face out in bright plain colours, with a tin of coloured pencils, a conch "
  "shell and a stack of thin large-format books on top. A round straw mat, two small wooden "
  "chairs and a leaf-print floor cushion sit in front of it, and a louvred window looks out "
  "on a sea grape tree and a flowering garden."),

 ('girl-whale-activity', 'the-whale-at-full-size-20261212-v2',
  'The whale drawn at full size', 'Behind the scenes',
  'the-girl-and-the-whale-activity-the-whale-at-full-size',
  "A large line drawing of a humpback whale in plain black outline, taped across several "
  "sheets of paper and laid out flat on a wooden studio floor, seen from above. The whale "
  "has a rounded head with a row of small bumps, long grooves running back along its "
  "throat, a pair of very long flippers and a broad notched tail fluke, with no shading and "
  "no colour anywhere on it. A roll of masking tape, a long wooden ruler, two sharpened "
  "pencils and an eraser lie on the boards around it."),

 ('atb-upper', 'a-small-cay-from-the-water-20261213',
  'A small cay', 'Our beautiful islands',
  'all-things-bahamian-upper-a-small-cay-from-the-water',
  "A small uninhabited Bahamian cay seen across the shallows. Low grey limestone along the "
  "near side, a stand of wind-leaned casuarina pines and a few palmettos on top, and a long "
  "pale sand spit curving away from the far end. The water runs in bands from almost white "
  "over the sand bar through pale turquoise to deep blue, moving all the way in with a low "
  "swell and small waves breaking along the spit in a thin lace of foam."),
]


def main():
    assert NEW, 'nothing to add - fill in NEW first'
    bad = [(i, len(a)) for _, i, _, _, _, a in NEW if len(a) > 480]
    if bad:
        print('NOT WRITING. alt over 480 characters:')
        for i, n in bad:
            print('  %-46s %d' % (i, n))
        sys.exit(1)
    data = json.load(open(IMAGES))
    have = {i['id'] for i in data['images']}
    for slug, pid, caption, band3, fname, alt in NEW:
        if pid in have:
            print('already present: %s' % pid); continue
        b = BOOKS[slug]
        data['images'].append(dict(
            id=pid, slug=slug, caption=caption,
            file=fname,
            bands=b['bands'] + [band3], book=b['book'], group=b['group'],
            asin=b['asin'], amazon='https://www.amazon.com/dp/' + b['asin'],
            clean='gds/%s/%s' % (slug, pid),
            branded='gds-share/%s/%s-bhm' % (slug, pid),
            alt=alt, w=1080, h=1964))
        print('added %s' % pid)
    json.dump(data, open(IMAGES, 'w'), ensure_ascii=False, indent=2)
    open(IMAGES, 'a').write('\n')
    print('images.json now holds %d' % len(data['images']))


if __name__ == '__main__':
    main()
