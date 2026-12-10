# -*- coding: utf-8 -*-
"""Substitute the catalogued alts into wk64.py straight out of images.json.

A catalogued panel MUST reuse its images.json alt verbatim: verify.py compares
them. Retyping one by hand is how "pink- mouthed" got published on 30 November,
so nothing here is typed - the token is replaced with the stored string.

All or nothing: every miss is collected and the file is left untouched if there
is one.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEEK = os.path.join(HERE, 'wk64.py')

TOKENS = {
    'ALT_BLUEHOLE': 'deans-blue-hole-20261014',
    'ALT_SONG':     'anna-follows-the-song-20261108',
    'ALT_HOOKER':   'mr-hooker-tells-the-legend-20260925',
    'ALT_DANCE':    'the-dance-at-sunset-20261115',
    'ALT_STARDUST': 'turning-into-stardust-20261029',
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
            misses.append('%s: token not present in wk64.py' % token); continue
        alt = items[pid]['alt']
        if len(alt) > 480:
            misses.append('%s: stored alt is %d characters, over 480' % (token, len(alt)))
    if misses:
        print('NOT WRITING. %d problem(s):' % len(misses))
        for m in misses:
            print('  ' + m)
        sys.exit(1)
    for token, pid in TOKENS.items():
        src = src.replace("'%s'" % token, json.dumps(items[pid]['alt'], ensure_ascii=False))
    open(WEEK, 'w').write(src)
    print('substituted %d catalogued alts' % len(TOKENS))

    # Read it back: parse, import, and compare every panel alt against images.json.
    sys.path.insert(0, HERE)
    import wk64
    bad = 0
    for s in wk64.S:
        for p, a in zip(s.get('panels') or [], s.get('alts') or []):
            pid = p.split('/')[-1]
            if pid in items and items[pid]['alt'] != a:
                print('  MISMATCH %s' % pid); bad += 1
            if len(a) > 480:
                print('  OVER 480 (%d) %s' % (len(a), pid)); bad += 1
    print('panel alts checked against images.json: %s' % ('FAILED' if bad else 'all match'))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
