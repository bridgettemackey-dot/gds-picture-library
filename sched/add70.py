# -*- coding: utf-8 -*-
"""Add week 70's new pictures to images.json, brand them, rebuild the gallery.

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
 ('atb-lower', 'the-library-reading-corner-20261231',
  'The library reading corner', 'Classroom and library',
  'all-things-bahamian-lower-the-library-reading-corner',
  "The children's corner of a small Bahamian public library on a quiet late afternoon, "
  "with nobody in the room. Low open shelves hold picture books face out in bright solid "
  "colours with blank covers. A round woven rug and four small painted chairs stand around "
  "a low table, and a tall louvred window throws long bars of warm light across the tiled "
  "floor. A ceiling fan turns above, a potted palm stands in one corner, and a framed "
  "print of a yellow hibiscus hangs on the end wall."),

 ('atb-lower', 'the-straw-plaiter-20270103',
  'The straw plaiter', 'Bahamian craft',
  'all-things-bahamian-lower-the-straw-plaiter',
  "A grandmother at her stall in a Bahamian straw market, mid-morning, working a long "
  "plait of pale straw through her hands. She wears a bright printed dress and a straw hat "
  "and looks down at the work with a half smile. The stall is hung with finished straw "
  "work \u2014 baskets, wide-brimmed hats, woven bags and mats \u2014 in shades from cream "
  "to honey brown, some banded with bright colour. Two children stand watching her hands, "
  "one up on tiptoe."),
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
