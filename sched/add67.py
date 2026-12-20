# -*- coding: utf-8 -*-
"""Add week 67's new pictures to images.json, brand them, rebuild the gallery.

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
 'girl-whale': dict(book='The Girl and The Whale',
   group='The Girl and The Whale', asin='B0HCB7V9C9',
   prefix='the-girl-and-the-whale', bands=['Ages 6–12', 'Grades 1–6']),
}

# (slug, id, caption, third band, file, alt)
NEW = [
 ('regatta-activity', 'cape-santa-maria-20261221',
  'Cape Santa Maria', 'A stop on the route',
  'going-to-the-regatta-activity-cape-santa-maria',
  "A long curving beach of fine pale sand running away into the distance, backed by low "
  "green sea grape and a line of leaning casuarina pines. The sea runs in clear bands from "
  "almost white over the sand through pale turquoise to deep blue further out, with a low "
  "swell rolling in and small waves tipping over and running up the sand in a lace of foam. "
  "Bright morning light, and nobody there."),

 ('regatta-activity', 'simms-20261221',
  'Simms', 'A stop on the route',
  'going-to-the-regatta-activity-simms',
  "A small inland farm plot behind a dry stone wall, with nobody there. Banana plants with "
  "broad green leaves stand at one side, low bushes and neat rows of dark turned earth fill "
  "the middle, and a weathered wooden gate stands open in the wall. Hot pink bougainvillea "
  "flowers against the stone, with casuarina pines and low green scrub behind under a plain "
  "blue sky. No sea is in sight."),

 ('regatta-activity', 'south-end-20261221',
  'South End', 'A stop on the route',
  'going-to-the-regatta-activity-south-end',
  "The end of a narrow tarmac road running out over low rocky ground to a rugged dark "
  "limestone shore, with nobody there. Salt-bitten scrub and sea grape grow low either "
  "side, bent by the wind. Beyond the rock the open ocean runs turquoise into deep blue, "
  "with a swell rolling through it, whitecaps across the surface and water bursting white "
  "against the ironshore. Two low wooded cays sit far off on the horizon."),

 ('atb-lower', 'the-reading-shelf-20261221',
  'The reading shelf', 'Classroom and library',
  'all-things-bahamian-lower-the-reading-shelf',
  "A low wooden classroom bookshelf with nobody there, its two shelves filled with upright "
  "books in plain solid colours with blank spines. A woven basket of coloured pencils and "
  "crayons stands on top beside a potted plant, a rolled woven mat leans at one end, and a "
  "woven rug lies on the tiled floor. On the pale wall above hang a woven straw star and a "
  "framed print of a turquoise cottage with bougainvillea, a palm and the sea behind it."),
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
