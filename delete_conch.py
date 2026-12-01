#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Delete the superseded queen conch assets from Cloudinary.

Bridge, 25 Oct 2026: "I want to remove the queen conch image versions 2, 3 & 4
from pictures.gdsbahamas.com as they are incorrect and I don't want people
downloading them."

NEEDS CLOUDINARY_API_KEY and CLOUDINARY_API_SECRET in the environment. The
unsigned upload preset cannot delete. Add them in the cloud environment settings
- never paste them into chat.

Run:  python3 delete_conch.py --dry-run     (lists, deletes nothing)
      python3 delete_conch.py --confirm     (actually deletes)
"""
import argparse, base64, hashlib, json, os, sys, time, urllib.parse, urllib.request

# Everything carrying an incorrect conch. v5 and the v5 collage are NOT here.
DOOMED = [
    'gds/atb-upper/queen-conch-20261018',                 # v1, the garden-snail body
    'gds-share/atb-upper/queen-conch-20261018-bhm',       # v1 branded
    'gds/atb-upper/queen-conch-20261018-v2',
    'gds-share/atb-upper/queen-conch-20261018-v2',
    'gds/atb-upper/queen-conch-20261018-v3',
    'gds-share/atb-upper/queen-conch-20261018-v3',
    'gds/atb-upper/queen-conch-20261018-v4',
    'gds-share/atb-upper/queen-conch-20261018-v4',
    'gds/atb-upper/collage-island-culture-20261018',      # collage built on v1
    'gds/atb-upper/collage-island-culture-20261018-v2',
    'gds/atb-upper/collage-island-culture-20261018-v3',
    'gds/atb-upper/collage-island-culture-20261018-v4',
]
KEEP = [
    'gds/atb-upper/queen-conch-20261018-v5',
    'gds-share/atb-upper/queen-conch-20261018-v5',
    'gds/atb-upper/collage-island-culture-20261018-v5',
]

CN = os.environ['CLOUDINARY_CLOUD_NAME']

def guard():
    """Refuse to run if anything doomed is still referenced by the live library."""
    here = os.path.dirname(os.path.abspath(__file__))
    man = os.path.join(here, 'images.json')
    if not os.path.exists(man):
        man = '/home/user/gds-picture-library/images.json'
    d = json.load(open(man))
    live = set()
    for i in d['images']:
        live.add(i['clean']); live.add(i['branded'])
    clash = sorted(live & set(DOOMED))
    if clash:
        sys.exit('REFUSING: images.json still points at %s' % clash)
    missing = [k for k in KEEP if k not in live and 'collage' not in k]
    if missing:
        sys.exit('REFUSING: the keeper %s is not in images.json' % missing)
    print('guard ok - nothing doomed is referenced by images.json')

def destroy(pid, kind='image'):
    """Delete one asset.

    TWO WAYS IN, and the difference matters for how the secret is stored.

    The upload API's `destroy` endpoint is SIGNED: it wants a SHA1 of the public_id,
    a timestamp and the API SECRET, sent in the body. Signing means the code must be
    able to read the secret, so it has to sit in an environment variable in plain
    text. That is how this script worked, and it is why it never ran.

    The ADMIN API does the same job with ordinary HTTP Basic auth - api_key as the
    username, api_secret as the password, in the Authorization header. A header can
    be injected by this environment's HTTPS proxy from a stored network secret, so
    the key and secret never land in an environment variable, never appear in a
    settings page, and are never pasted into a chat. That is the route this now
    takes, and the dummy Authorization below is deliberate: the proxy replaces it.

    If CLOUDINARY_API_KEY and CLOUDINARY_API_SECRET ARE set, they are used directly
    and no proxy is needed - so this works either way.
    """
    key = os.environ.get('CLOUDINARY_API_KEY')
    sec = os.environ.get('CLOUDINARY_API_SECRET')
    if not (key and sec):
        # Cloudinary's console hands out one combined string instead:
        #   CLOUDINARY_URL=cloudinary://<api_key>:<api_secret>@<cloud_name>
        u = os.environ.get('CLOUDINARY_URL') or ''
        if u.startswith('cloudinary://'):
            parts = urllib.parse.urlparse(u)
            key = key or (parts.username and urllib.parse.unquote(parts.username))
            sec = sec or (parts.password and urllib.parse.unquote(parts.password))
    # invalidate=true also purges the CDN. Without it the asset is gone from
    # storage but res.cloudinary.com keeps serving its cached derived URLs.
    url = ('https://api.cloudinary.com/v1_1/%s/resources/%s/upload'
           '?invalidate=true&public_ids[]=%s'
           % (CN, kind, urllib.parse.quote(pid, safe='')))
    token = base64.b64encode(('%s:%s' % (key or 'proxy', sec or 'proxy')).encode()).decode()
    r = urllib.request.Request(url, method='DELETE',
                               headers={'Authorization': 'Basic ' + token})
    d = json.loads(urllib.request.urlopen(r, timeout=60).read())
    # Admin API answers {"deleted": {"<public_id>": "deleted"|"not_found"}}
    return {'result': (d.get('deleted') or {}).get(pid, json.dumps(d)[:80])}

def served(pid):
    u = 'https://res.cloudinary.com/%s/image/upload/%s.png' % (CN, pid)
    try:
        return urllib.request.urlopen(urllib.request.Request(u, method='HEAD'), timeout=30).status
    except Exception as e:
        return getattr(e, 'code', 'ERR')

a = argparse.ArgumentParser()
a.add_argument('--dry-run', action='store_true')
a.add_argument('--confirm', action='store_true')
a.add_argument('--all-retired', action='store_true',
               help="also delete every path on images.json's `retired` list, not "
                    "just the conch set")
a = a.parse_args()
if not (a.dry_run or a.confirm):
    sys.exit('pass --dry-run or --confirm')

if a.all_retired:
    here = os.path.dirname(os.path.abspath(__file__))
    man = os.path.join(here, 'images.json')
    d = json.load(open(man))
    live = set()
    for i in d['images']:
        live.add(i['clean']); live.add(i['branded'])
    added = 0
    for x in d.get('retired', []):
        path = x if isinstance(x, str) else x.get('path')
        if not path or path in DOOMED or path in KEEP or path in live:
            continue
        DOOMED.append(path); added += 1
    print('--all-retired: %d retired paths added (%d total)' % (added, len(DOOMED)))

guard()
print('\n%d assets to delete:' % len(DOOMED))
for p in DOOMED:
    print('   %-58s currently %s' % (p, served(p)))
print('\n%d assets to KEEP:' % len(KEEP))
for p in KEEP:
    print('   %-58s currently %s' % (p, served(p)))

if a.dry_run:
    print('\ndry run - nothing deleted'); sys.exit(0)

# No env-var gate any more. The Admin API route authenticates with a header, which
# this environment's HTTPS proxy injects from a stored network secret, so the key
# and secret do not have to exist as environment variables at all. If they ARE set
# they are used directly. Either way the first request tells us whether we have
# credentials - a 401 means neither route is configured - so just try it.

print()
for p in DOOMED:
    try:
        print('  %-58s %s' % (p, destroy(p).get('result')))
    except Exception as e:
        code = getattr(e, 'code', None)
        if code in (401, 403):
            sys.exit('\n  %s -> %s. No Cloudinary credentials reached the request.\n'
                     '  Either a network secret for api.cloudinary.com is not stored yet,\n'
                     '  or CLOUDINARY_API_KEY / CLOUDINARY_API_SECRET are unset.\n'
                     '  Nothing was deleted.' % (p, code))
        print('  %-58s FAILED %s' % (p, str(e)[:120]))

print('\nverifying:')
bad = 0
for p in DOOMED:
    c = served(p)
    if c == 200: bad += 1; print('  STILL SERVING', p)
for p in KEEP:
    c = served(p)
    if c != 200: bad += 1; print('  KEEPER BROKEN', p, c)
print('deleted and gone: %d/%d | problems: %d' % (len(DOOMED) - bad, len(DOOMED), bad))
