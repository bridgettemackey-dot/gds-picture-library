#!/usr/bin/env python3
"""Check a week's schedule BEFORE it is queued. Passing does not guarantee that
Instagram will publish, but failing guarantees a loss.

    python3 sched/verify.py sched/wk47.py

Handles both slot shapes: a single picture, and a COLLAGE DAY where Facebook and
Instagram carry a carousel of panels and Pinterest carries one composited collage.
On a collage day every panel is checked the same way a single picture would be,
plus: all panels from the same book, one alt per panel, and the collage image
itself reachable.
"""
import importlib.util, io, json, os, sys, urllib.request
from PIL import Image

# Anything retired in images.json must never be referenced by a schedule again. A
# corrected picture keeps its old public_id alive on Cloudinary (overwrite is
# disabled), so a stale path still fetches 200 and every URL check passes - which is
# exactly how the Glass Window error came back in a rebuilt collage on 12 Oct 2026,
# four days after it was fixed. Only the manifest knows a path is dead.
_RETIRED = set(json.load(io.open(os.path.join(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))), 'images.json'), encoding='utf-8'))['retired'])

# The six Girl and The Whale pictures found on 1 Dec 2026 carrying Bahamian props.
# Bridge: "no need to fix hawaii images, just keep a note moving forward." They are
# left exactly as published. This list exists so a future run recognises them rather
# than treating one as a fresh mistake - and so nobody edits an alt to get past the
# check. Nothing is ever ADDED to this list: a new picture with this fault gets
# regenerated, not excused.
_HAWAII_LEGACY = {
    'book-of-legends-on-the-reef-20261001',      # conch
    'designing-the-finback-20261010',            # conch
    'choosing-the-pages-20261104',               # conch
    'create-your-own-island-legend-20261124',    # conch, cay
    'the-whale-far-offshore-20261127',           # cay
    'the-worn-down-pencils-20261129',            # conch
}

spec = importlib.util.spec_from_file_location('wk', sys.argv[1])
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
bad = 0



def _paths_and_alts(s):
    """(cloudinary path, alt) for every picture a slot actually publishes."""
    if s.get('panels'):
        return list(zip(s['panels'], s.get('alts') or []))
    if s.get('pid'):
        return [(s['pid'], s['alt'])]
    return []


# --save-ig DIR writes the picture Instagram will ACTUALLY show - the 4:5 crop,
# not the 2:3 original - so a run can look at them before queueing. Added 1 Dec
# 2026, after the 4:5 crop was found to have removed the open sea from
# the-tide-pool-at-low-water-20261130 while its alt still described a breaking
# swell. verify cannot judge that; only looking can. So verify saves the files
# and the weekly routine says to open them.
SAVE_IG = None
for _i, _a in enumerate(sys.argv):
    if _a == '--save-ig' and _i + 1 < len(sys.argv):
        SAVE_IG = sys.argv[_i + 1]
        os.makedirs(SAVE_IG, exist_ok=True)


def check_image(std_url, ig_url, label, problems):
    try:
        # HEAD: the check only needs the status and type, not the picture's bytes.
        r = urllib.request.urlopen(urllib.request.Request(std_url, method='HEAD'), timeout=90)
        if r.status != 200 or not r.headers['content-type'].startswith('image/'):
            problems.append('%s std %s %s' % (label, r.status, r.headers['content-type']))
    except Exception as e:
        problems.append('%s std fetch failed: %s' % (label, e))
    if not ig_url:
        return None
    try:
        _raw = urllib.request.urlopen(ig_url, timeout=90).read()
        im = Image.open(io.BytesIO(_raw))
        if SAVE_IG:
            _n = ig_url.rsplit('/', 1)[-1].split('?')[0]
            open(os.path.join(SAVE_IG, _n), 'wb').write(_raw)
        if im.mode != 'RGB':
            problems.append('%s IG mode %s' % (label, im.mode))
        ratio = im.size[0] / im.size[1]
        if not 0.8 <= ratio <= 1.91:
            problems.append('%s IG ratio %.3f' % (label, ratio))
        return ratio
    except Exception as e:
        problems.append('%s IG fetch failed: %s' % (label, e))
        return None


for s in m.S:
    problems = []
    panels = s.get('panels')
    if panels:
        alts = s.get('alts') or []
        pad = s.get('pad_panels') or [False] * len(panels)
        if len(alts) != len(panels):
            problems.append('%d panels but %d alts' % (len(panels), len(alts)))
        if len({p.split('/')[1] for p in panels}) != 1:
            problems.append('panels span more than one book')
        if not s.get('collage'):
            problems.append('collage day with no composited collage for Pinterest')
        for i, p in enumerate(panels):
            check_image(m.STD(p), (m.IGP if pad[i] else m.IGC)(p), 'panel%d' % (i + 1), problems)
            if p in _RETIRED:
                problems.append('panel%d points at a RETIRED path: %s' % (i + 1, p))
        for i, a in enumerate(alts):
            # post.py truncates at 480 before Buffer ever sees it, so 480 is the real
            # limit, not 500. create-your-own-island-legend-20261124 went out at 483 on
            # 24 Nov and lost its last three characters silently.
            if len(a) > 480:
                problems.append('panel%d alt %d chars, truncated at 480' % (i + 1, len(a)))
        if s.get('collage'):
            check_image(m.STD(s['collage']), None, 'collage', problems)
        shown = 'COLLAGE x%d' % len(panels)
    else:
        check_image(m.STD(s['pid']), (m.IGP if s['pad'] else m.IGC)(s['pid']), 'img', problems)
        if s['pid'] in _RETIRED:
            problems.append('hero points at a RETIRED path: %s' % s['pid'])
        shown = s['pid'].rsplit('/', 1)[-1]
    if len(s['alt']) > 480:
        problems.append('alt %d chars, truncated at 480' % len(s['alt']))
    for k in ('fb', 'ig', 'pin'):
        if m.GDSI not in s[k]:
            problems.append('no GDS-Images line in ' + k)
    # Pinterest rejects a pin description over 500 characters, and it rejects it at
    # QUEUE time, not at publish time - so on 4 Nov 2026 three pins failed in the middle
    # of a run that had already passed verify, leaving the week part-queued. The limit
    # counts the whole description: body, the GDS-Images line and the Amazon links.
    if len(s['pin']) > 500:
        problems.append('pin description %d chars, Pinterest rejects over 500' % len(s['pin']))
    # Pinterest caps the title too. 100 is the documented limit; flag anything close.
    if len(s['pin_t']) > 100:
        problems.append('pin title %d chars' % len(s['pin_t']))
    # A picture of Anna must say so in the alt, in the book's own terms. This does
    # not prove the render is right - only looking at it does - but it catches the
    # run that generated her without ever thinking about how she looks, which is
    # exactly what happened on 4 Oct 2026.
    blob = (s['alt'] + ' ' + ' '.join(s.get('alts') or []) + ' '
            + s['fb'] + ' ' + s['ig'] + ' ' + s['pin']).lower()
    # A slot may name Anna in a caption without depicting her - "Listen Like Anna"
    # is an activity title, not a picture of her. That case sets anna_absent=True,
    # which is a DELIBERATE assertion that no picture here shows her. The check
    # cannot be bypassed by accident, only by someone saying so in the schedule.
    if 'anna' in blob and not s.get('anna_absent'):
        a = (s['alt'] + ' ' + ' '.join(s.get('alts') or [])).lower()
        if 'anna' not in a:
            problems.append("captions name Anna but no alt describes her "
                            "(set anna_absent=True only if no picture here shows her)")
        if 'chocolate-brown' not in a:
            problems.append("Anna's alt must say chocolate-brown skin (see sched/characters.py)")
        if 'black hair' not in a:
            problems.append("Anna's alt must say long black hair (see sched/characters.py)")

    # SETTING SEPARATION. Bridge, 1 Dec 2026: The Girl and The Whale is set in
    # HAWAII and must not be mixed with the Bahamian books. An audit that day
    # found six of its pictures carrying Bahamian props, the queen conch in five
    # of them - and the conch is a Bahamian national symbol. Memory did not hold
    # this, so it lives here. See HAWAII/BAHAMAS in characters.py.
    _BAH_PROPS = ('conch', 'casuarina', 'sea grape', 'seagrape', 'junkanoo',
                  'straw market', 'ironshore', 'sloop', ' cay', ' cays')
    for p_, a_ in _paths_and_alts(s):
        if p_.split('/')[1] in ('girl-whale', 'girl-whale-activity'):
            hits = sorted({w.strip() for w in _BAH_PROPS if w in a_.lower()})
            if not hits:
                continue
            iid = p_.rsplit('/', 1)[-1]
            if iid in _HAWAII_LEGACY:
                # Bridge, 1 Dec 2026: "no need to fix hawaii images, just keep a
                # note moving forward." So these six are NOT corrected. They stay
                # published and stay in the library. What they must not do is go
                # out again in a NEW post, because that republishes the error.
                problems.append(
                    '%s is one of the six KNOWN pre-1-Dec Hawaii pictures carrying a '
                    'Bahamian prop (%s). Bridge decided these are not to be corrected, '
                    'so pick a different picture rather than reusing this one. DO NOT '
                    'EDIT ITS ALT TO SILENCE THIS - the alt is accurate, the picture is '
                    'the problem, and a wrong alt is worse than a wrong prop.'
                    % (iid, ', '.join(hits)))
            else:
                problems.append('%s is a HAWAII book but its alt has Bahamian props: %s '
                                '(paste HAWAII from characters.py and regenerate)'
                                % (iid, ', '.join(hits)))
    print('%s %-42s %s' % (s['day'], shown, 'OK' if not problems else 'PROBLEMS: ' + '; '.join(problems)))
    bad += len(problems)

n_collage = sum(1 for s in m.S if s.get('panels'))
days = sorted({s['day'] for s in m.S})
collage_days = sorted({s['day'] for s in m.S if s.get('panels')})
print('\nslots: %d over %d days | collage slots: %d on %d days (%s)'
      % (len(m.S), len(days), n_collage, len(collage_days), ', '.join(collage_days) or 'none'))
print('problems: %d' % bad)
sys.exit(1 if bad else 0)
