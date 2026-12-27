# -*- coding: utf-8 -*-
"""Add week 69's new pictures to images.json, brand them, rebuild the gallery.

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
 ('regatta', 'watching-from-the-shore-20261229',
  'Watching from the shore', 'A homecoming',
  'going-to-the-regatta-watching-from-the-shore',
  "A crowd of Bahamian adults watching a sloop race from the low limestone shore on a "
  "breezy afternoon, seen from behind. Fifteen or so people of a range of ages, several "
  "elderly, stand and sit in bright summer clothes and straw hats \u2014 one pointing out "
  "to the water, two leaning together talking, one on a folding chair. Three C1 racing "
  "sloops run before the wind beyond them, each with one mast and one sail, over "
  "turquoise shallows that deepen to blue. Bunting lifts overhead."),

 ('atb-lower', 'the-yellow-elder-20261230',
  'The yellow elder', 'A Bahamian national symbol',
  'all-things-bahamian-lower-the-yellow-elder',
  "A yellow elder shrub in full bloom, filling the picture. Clusters of bright "
  "butter-yellow trumpet-shaped flowers hang among the leaves, each flaring to five "
  "rounded lobes with faint orange lines in the throat. The leaves are long and "
  "compound, many small pointed green leaflets in pairs along a central stem, and a few "
  "slim green seed pods hang among the flowers. Behind it a plain pale limestone wall "
  "in soft sunlight."),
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
