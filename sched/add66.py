# -*- coding: utf-8 -*-
"""Add week 66's new pictures to images.json, brand them, rebuild the gallery.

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
 ('atb-lower', 'a-mango-on-the-tree-20261217',
  'A mango on the tree', 'Fruits of The Bahamas',
  'all-things-bahamian-lower-a-mango-on-the-tree',
  "A single ripe mango hanging from its branch, close up and filling most of the frame. "
  "The fruit is a smooth rounded oval blushed red and orange over yellow and green and "
  "flecked with tiny pale dots, hanging from a short green stalk among long glossy "
  "dark-green mango leaves. Behind it a soft out-of-focus wall of green garden leaves in "
  "warm daylight. No sea and no sky are visible."),

 ('atb-lower', 'a-soursop-on-the-branch-20261217',
  'A soursop on the branch', 'Fruits of The Bahamas',
  'all-things-bahamian-lower-a-soursop-on-the-branch',
  "A single soursop hanging from its branch, close up and filling most of the frame. The "
  "fruit is large and heart-shaped, green with a leathery skin covered all over in short "
  "soft curved spines, hanging from a thin woody stalk among broad glossy dark-green "
  "leaves. Behind it a soft out-of-focus wall of green garden leaves in warm daylight. No "
  "sea and no sky are visible."),

 ('atb-lower', 'a-sugar-apple-on-the-branch-20261217',
  'A sugar apple on the branch', 'Fruits of The Bahamas',
  'all-things-bahamian-lower-a-sugar-apple-on-the-branch',
  "A single sugar apple hanging from a thick brown branch, close up and filling most of "
  "the frame. The fruit is round and pale blue-green, its skin made of many rounded "
  "knobbly segments packed tightly together and edged with paler lines, with pointed green "
  "leaves around it. Behind it a soft out-of-focus wall of green garden leaves in warm "
  "daylight. No sea and no sky are visible."),

 ('regatta-activity', 'the-blank-mainsail-20261217',
  'A mainsail left blank', 'Decorate the C1 mainsail',
  'going-to-the-regatta-activity-the-blank-mainsail',
  "A Bahamian C1 racing sloop at rest in shallow water near the shore, seen from the side. "
  "One mast set well forward carries a single enormous triangular mainsail of plain "
  "undecorated cream canvas, with the boom running well past the stern and no second sail "
  "of any kind. The open wooden hull is varnished above a white and blue waterline, with a "
  "pry board angled out over the side. Clear turquoise water ripples and moves over pale "
  "sand, a low green shore behind."),

 ('girl-whale', 'a-book-shaped-parcel-20261219',
  'A parcel the shape of a book', 'A book to give',
  'the-girl-and-the-whale-a-book-shaped-parcel',
  "A book-shaped parcel wrapped in plain brown paper and tied with string in a simple bow, "
  "lying on a pale wooden table seen from directly above. A sprig of green leaves is "
  "tucked under the string. Scissors with wooden handles and a loose coil of the same "
  "string lie beside it, with monstera leaves, a red hibiscus and white frangipani at the "
  "corners. Soft even daylight; the parcel carries no label and no writing."),

 ('regatta', 'the-stage-at-the-regatta-grounds-20261220',
  'The stage, before the evening', 'Music on the grounds',
  'going-to-the-regatta-the-stage-at-the-regatta-grounds',
  "An empty open-air stage on grass at a regatta ground in the early evening, with nobody "
  "there. A bare raised wooden platform under a plain white canopy, stage lights on a "
  "frame above it and a tall loudspeaker either side. Strings of small bulbs and rows of "
  "triangular bunting run between poles across the grass. Behind, the sun sits low over "
  "turquoise water that ripples and moves under a broken path of light."),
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
