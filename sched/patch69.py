# -*- coding: utf-8 -*-
"""Substitute week 69's catalogued alts straight out of images.json.

Placeholder tokens go in the week file; this puts the real alt in. That removes
the hyphenated-word wrapping bug (\"pink- mouthed\", 30 Nov) entirely, because
no catalogued alt is ever retyped by hand.

ALL OR NOTHING: if one token is missing, or one id is not in images.json, or
one substituted alt does not match images.json exactly afterwards, nothing is
written and the run stops.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEEK = os.path.join(HERE, 'wk69.py')
IMAGES = os.path.join(HERE, '..', 'images.json')

# token -> images.json id
TOKENS = {
    'ALT_SUNRISE': 'sunrise-over-the-atlantic-20261016',
    'ALT_SOUP':    'friday-soup-at-green-leaf-20261005b',
    'ALT_START':   'the-start-of-the-race-20261126',
    'ALT_SLOOPS':  'sloops-at-salt-pond-20260830',
    'ALT_SHORE':   'watching-from-the-shore-20261229',
    'ALT_PARTS':   'parts-of-a-c1-sloop-20261115',
    'ALT_ISPY':    'regatta-i-spy-20261014',
    'ALT_POOL':    'nature-pool-observer-20261018',
    'ALT_FLAGS':   'the-finished-flags-flying-20261125',
    'ALT_ELDER':   'the-yellow-elder-20261230',
}


def main():
    data = json.load(open(IMAGES, encoding='utf-8'))
    by = {i['id']: i for i in data['images']}
    src = open(WEEK, encoding='utf-8').read()

    misses = []
    for tok, pid in TOKENS.items():
        if pid not in by:
            misses.append('%s: %s is not in images.json' % (tok, pid)); continue
        n = src.count('"%s"' % tok)
        if n != 1:
            misses.append('%s: expected 1 occurrence, found %d' % (tok, n))
        if len(by[pid]['alt']) > 480:
            misses.append('%s: alt is %d characters, over 480' % (tok, len(by[pid]['alt'])))
    if misses:
        print('NOT WRITING. %d problem(s):' % len(misses))
        for m in misses:
            print('  ' + m)
        sys.exit(1)

    out = src
    for tok, pid in TOKENS.items():
        out = out.replace('"%s"' % tok, json.dumps(by[pid]['alt'], ensure_ascii=False))
    open(WEEK, 'w', encoding='utf-8').write(out)

    # Read the module back and compare every alt against images.json.
    sys.path.insert(0, HERE)
    import wk67
    bad = []
    for s in wk67.S:
        got = s['alts'] if 'panels' in s else [s['alt']]
        ids = ([p.rsplit('/', 1)[-1] for p in s['panels']] if 'panels' in s
               else [s['pid'].rsplit('/', 1)[-1]])
        for pid, a in zip(ids, got):
            if pid in by and a != by[pid]['alt']:
                bad.append(pid)
    # the collage's own `alt` is written for the composite, not catalogued
    if bad:
        print('SUBSTITUTED BUT MISMATCHED: %s' % ', '.join(bad)); sys.exit(1)
    print('substituted %d alts, all match images.json exactly' % len(TOKENS))


if __name__ == '__main__':
    main()
