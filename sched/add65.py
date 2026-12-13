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
 'girl-whale': dict(book='The Girl and The Whale',
   group='The Girl and The Whale', asin='B0HCB7V9C9',
   prefix='the-girl-and-the-whale', bands=['Ages 6–12', 'Grades 1–6']),
}

# (slug, id, caption, third band, file, alt)
NEW = [
 ('regatta-activity', 'the-postcard-home-20261215',
  'The postcard, waiting', 'Write and send',
  'going-to-the-regatta-activity-the-postcard-home',
  "A blank cream postcard lying on a weathered blue-painted wooden table outdoors, seen "
  "from above, with nothing printed or written on it. A sharpened yellow pencil lies "
  "beside it, a large pink-mouthed queen conch shell and two small shells to one side, a "
  "sprig of sea grape leaves and an enamel mug with a blue rim. Beyond the table, pale "
  "sand, a low green shore and clear turquoise water where a low swell moves over the "
  "shallows."),

 ('atb-upper', 'the-lighthouse-on-the-point-20261216',
  'A lighthouse on the point', 'Historic places and landmarks',
  'all-things-bahamian-upper-the-lighthouse-on-the-point',
  "A tall white Bahamian lighthouse with a red band near the top and a glazed lantern room "
  "inside a railed gallery, standing on a low limestone point. A small whitewashed "
  "keeper's cottage with a red roof sits beside it behind a dry stone wall, with sea grape "
  "and a leaning coconut palm. Below the point the sea runs from clear turquoise over sand "
  "to deep blue, with a low swell rolling in and small waves breaking white along the "
  "rock."),

 ('girl-whale', 'the-words-to-know-desk-20261216',
  'A desk and a blank page', 'Words to know',
  'the-girl-and-the-whale-the-words-to-know-desk',
  "A school desk seen from above with an exercise book open on it, both pages blank and "
  "faintly ruled with nothing written on them. A sharpened pencil and a pink eraser lie to "
  "one side, two closed exercise books in blue and green and a glass of water to the "
  "other, and a leafy plant stands at the edge of the desk. A wooden chair with a blue "
  "back is drawn up to it on a woven mat. Warm, even daylight indoors."),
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
