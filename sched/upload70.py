# -*- coding: utf-8 -*-
"""Downsample, upload and verify week 70's new pictures.

2048x3072 PNGs run 8-11MB and Cloudinary refuses anything over 10MB, so each is
reduced to 1700x2550 with LANCZOS first. NOT 1536x2304, which every earlier
upload used: image-style-guide.md requires a master of at least 1600 px on the
short side and check_queue.py enforces it, so 1536 was 64px under the rule.

The served file is checked by sha256 against the local one. A mismatch on the
FIRST fetch is usually CDN propagation, so it retries three times before
calling it a failure.
"""
import hashlib, json, os, subprocess, sys, time, urllib.request

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
RAW = os.path.join(ROOT, 'new70')
SMALL = os.path.join(RAW, 'small')
CN = os.environ['CLOUDINARY_CLOUD_NAME']

PICTURES = [
    ('atb-lower', 'the-library-reading-corner-20261231'),
    ('atb-lower', 'the-straw-plaiter-20270103'),
]


def shrink(name):
    os.makedirs(SMALL, exist_ok=True)
    src, dst = os.path.join(RAW, name + '.png'), os.path.join(SMALL, name + '.png')
    if not os.path.exists(dst):
        im = Image.open(src).convert('RGB')
        im.resize((1700, 2550), Image.LANCZOS).save(dst)
    return dst


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


def upload(path, pid):
    r = subprocess.run(['curl', '-sS', '-X', 'POST',
                        'https://api.cloudinary.com/v1_1/%s/image/upload' % CN,
                        '-F', 'file=@' + path,
                        '-F', 'upload_preset=' + os.environ['CLOUDINARY_UPLOAD_PRESET'],
                        '-F', 'public_id=' + pid], capture_output=True, text=True)
    d = json.loads(r.stdout)
    if 'error' in d:
        raise SystemExit('Cloudinary refused %s: %s' % (pid, d['error'].get('message')))
    return d['secure_url']


def verify(url, path, tries=4):
    want = sha(path)
    for n in range(tries):
        got = urllib.request.urlopen(url, timeout=180).read()
        if hashlib.sha256(got).hexdigest() == want:
            return True
        print('   sha mismatch on fetch %d (%d bytes served) - CDN propagation?'
              % (n + 1, len(got)), flush=True)
        time.sleep(8)
    return False


def main():
    bad = []
    for slug, name in PICTURES:
        raw = os.path.join(RAW, name + '.png')
        if not os.path.exists(raw):
            print('MISSING %s' % name); bad.append(name); continue
        small = shrink(name)
        mb = os.path.getsize(small) / 1e6
        pid = 'gds/%s/%s' % (slug, name)
        url = upload(small, pid)
        ok = verify(url, small)
        print('%-42s %5.1fMB  %s  %s' % (name, mb, 'verified' if ok else 'MISMATCH', url),
              flush=True)
        if not ok:
            bad.append(name)
    print('\n%d uploaded, %d problems' % (len(PICTURES) - len(bad), len(bad)))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
