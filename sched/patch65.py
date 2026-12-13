# -*- coding: utf-8 -*-
"""Substitute every panel alt into wk65.py straight out of images.json.

A panel alt MUST match images.json exactly - verify.py compares them, and
retyping one is how "pink- mouthed" got published on 30 November. Nothing here
is typed: the token is replaced with the stored string, and the file is then
imported and every panel alt compared back against images.json.

All or nothing: every miss is collected and the file is left untouched if there
is one.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEEK = os.path.join(HERE, 'wk65.py')

TOKENS = {
    'ALT_DRIVE':     'the-drive-south-20261113',
    'ALT_COCONUT':   'green-leaf-coconut-20261026',
    'ALT_BATH':      'the-nature-bath-before-breakfast-20261202',
    'ALT_CHURCH':    'beulah-baptist-simms-20261203',
    'ALT_POSTCARD':  'the-postcard-home-20261215',
    'ALT_COMPASS':   'the-compass-on-the-rock-20261106',
    'ALT_MEAL':      'plan-an-island-meal-20261022',
    'ALT_BOOKMARKS': 'regatta-bookmarks-20261125',
    'ALT_LIGHTHOUSE':'the-lighthouse-on-the-point-20261216',
    'ALT_WORDS':     'the-words-to-know-desk-20261216',
}

# The two collage alts are mine to write - a collage is not in images.json.
# Pinterest reads these.
COLLAGE = {
 'COLLAGE_ALT_150':
  "Four pictures of a Long Island trip: a quiet two-lane coast road running south with one "
  "car on it; a table outside a small restaurant with a bowl of soup, a plate of bread and "
  "a green coconut opened at the top; a clear natural rock pool held in pale limestone just "
  "back from a moving sea; and a small white island church with a bell tower and open doors "
  "beside a sandy road.",
 'COLLAGE_ALT_151':
  "Four pictures from an activity book: a blank cream postcard and a pencil on a weathered "
  "table above turquoise water; an open brass compass lying on pale limestone at the shore; "
  "a Bahamian family meal on a wooden table with fried fish, peas and rice, chicken, "
  "plantains and an opened coconut; and four hand-decorated paper bookmarks with twine "
  "tassels, one of them painted with a sloop under a single sail.",
}


def main():
    items = {i['id']: i for i in
             json.load(open(os.path.join(HERE, '..', 'images.json')))['images']}
    src = open(WEEK).read()
    misses = []
    for token, pid in TOKENS.items():
        if pid not in items:
            misses.append('%s: no such image %s' % (token, pid)); continue
        if ("'%s'" % token) not in src:
            misses.append('%s: token not present in wk65.py' % token); continue
        if len(items[pid]['alt']) > 480:
            misses.append('%s: stored alt is %d characters, over 480'
                          % (token, len(items[pid]['alt'])))
    for token, alt in COLLAGE.items():
        if ("'%s'" % token) not in src:
            misses.append('%s: token not present in wk65.py' % token)
        if len(alt) > 480:
            misses.append('%s: %d characters, over 480' % (token, len(alt)))
    if misses:
        print('NOT WRITING. %d problem(s):' % len(misses))
        for m in misses:
            print('  ' + m)
        sys.exit(1)
    for token, pid in TOKENS.items():
        src = src.replace("'%s'" % token, json.dumps(items[pid]['alt'], ensure_ascii=False))
    for token, alt in COLLAGE.items():
        src = src.replace("'%s'" % token, json.dumps(alt, ensure_ascii=False))
    open(WEEK, 'w').write(src)
    print('substituted %d panel alts and %d collage alts' % (len(TOKENS), len(COLLAGE)))

    sys.path.insert(0, HERE)
    import wk65
    bad = 0
    for s in wk65.S:
        for p, a in zip(s.get('panels') or [], s.get('alts') or []):
            pid = p.split('/')[-1]
            if pid in items and items[pid]['alt'] != a:
                print('  MISMATCH %s' % pid); bad += 1
            if len(a) > 480:
                print('  OVER 480 (%d) %s' % (len(a), pid)); bad += 1
        if s.get('pid'):
            pid = s['pid'].split('/')[-1]
            if pid in items and items[pid]['alt'] != s['alt']:
                print('  MISMATCH hero %s' % pid); bad += 1
    print('alts checked against images.json: %s' % ('FAILED' if bad else 'all match'))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
