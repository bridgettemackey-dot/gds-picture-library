# -*- coding: utf-8 -*-
"""Add week 68's new pictures to images.json, brand them, rebuild the gallery.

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
 ('girl-whale', 'the-comet-strikes-cosmic-20261224',
  'The comet strikes Cosmic', 'The legend in the book',
  'the-girl-and-the-whale-the-comet-strikes-cosmic',
  "The whale of the book\u2019s legend rises from a dark night ocean and turns her body "
  "upward to meet a comet falling out of the stars. She is an enormous humpback, deep "
  "blue-black, and her long pectoral fins glow a cosmic purple scattered with starlight. "
  "The comet is a single brilliant white-gold head with a long streaming tail, low and "
  "close, laying a pale path of light across the moving water below. A quiet, awe-struck "
  "moment: nobody is there to see it."),

 ('atb-upper', 'the-explore-more-desk-20261226',
  'The EXPLORE MORE desk', 'Classroom and library',
  'all-things-bahamian-upper-the-explore-more-desk',
  "A school desk seen from above in warm daylight, with nobody there. A colouring book "
  "lies open on the left at a line drawing of a pastel Bahamian house with a palm, sea "
  "grape and a queen conch shell, part of it already filled in with bright crayon and the "
  "rest still white. On the right a ruled exercise book lies open at a completely blank "
  "double page with a yellow pencil across it. Coloured pencils and a sharpener sit "
  "between them."),

 ('atb-lower', 'the-proof-pages-20261227',
  'The proof pages', 'Behind the scenes',
  'all-things-bahamian-lower-the-proof-pages',
  "A publisher\u2019s worktable seen from above under a brass lamp, with nobody there. "
  "Printed proof sheets are fanned across the worn pale wood, each carrying a single black "
  "line drawing with a wide clean margin \u2014 a queen conch shell, a pastel house with a "
  "shingled roof, a basket of fruit, a hibiscus. A sharpened red pencil lies across the top "
  "sheet with two red ticks in its margin, a bulldog clip holds one corner, and a white "
  "enamel mug stands at the edge."),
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
