# -*- coding: utf-8 -*-
"""Shared image generation. Import this instead of writing a fresh gen script.

WHY THIS EXISTS. Two faults that every weekly gen script repeated:

1. RESOLUTION. Every picture from Aug to Nov 2026 was generated at 1024x1536 and
   then delivered at 1080 wide on the branded card - an UPSCALE on all 127. The
   API takes 2048x3072; downsampling from that is visibly sharper wherever there
   is fine texture (straw weave, crepe fringe, line art, sand). Measured 1 Dec
   2026. It costs about ten seconds a picture. `quality` was never passed at all.

2. SETTING. The Girl and The Whale is set in HAWAII; everything else is Bahamian.
   Six of its pictures had picked up Bahamian props. Passing a slug here means
   the right HAWAII/BAHAMAS block is pasted every time, by the code, rather than
   remembered by whoever writes the week.

    from imagegen import generate
    generate('regatta-activity', 'the-tide-pool-at-low-water-20261130',
             "A clear natural rock pool ..." + MOTION)

Each picture is wrapped in its own try (rule 8): one refusal must not take the
week's artwork with it.
"""
import base64, json, os, time, traceback, urllib.error, urllib.request

from characters import SETTING

MODEL = 'gpt-image-2.5-sunburst'          # 'flare' returns HTTP 500 on every attempt
SIZE = '2048x3072'                        # NOT 1024x1536 - see note 1 above
QUALITY = 'high'
RETRIES = 5        # a 429 is a wait, not a refusal - unless it is OutOfCredit
BACKOFF = 20       # seconds, doubling: 20, 40, 80, 160
PACE = 10          # seconds between pictures in a batch

NOTEXT = (" Absolutely no text, no letters, no words, no numbers, no signage, no labels, no "
          "inscriptions and no writing of any kind anywhere in the picture.")
PANEL = ("\n\nThis picture may be shown small as one panel of four, so keep the composition "
         "simple and readable at a quarter size.")
NOBIRDS = ("\n\nTHE SKY IS EMPTY. Absolutely NO birds anywhere - none flying, none perched, "
           "none in the distance, not even small specks.")
FLAT = ("\n\nSTYLE: clean flat children's-picture-book illustration with simple shapes and "
        "clear colour. NOT photographic, NOT a photo-real still life, no camera "
        "depth-of-field blur.")

# Bridge, 1 Dec 2026: "yes, compose for the 4:5 instagram crop."
# We generate 2:3 because Pinterest wants a tall pin and Facebook takes anything,
# but INSTAGRAM CROPS 2:3 TO 4:5 and throws away about a sixth of the height.
# Tested that day on four catalogued pictures with both g_auto and g_center: the
# gravity barely matters, and NEITHER saves a picture whose subject sits in the top
# or bottom sixth. the-tide-pool-at-low-water-20261130 lost the open sea and its
# breaking swell under both - so the Instagram version shows no sea at all while its
# alt describes one. The fix is composition, not the transform, so it goes in the
# prompt and is pasted into every picture.
SAFE45 = ("\n\nCOMPOSE FOR A 4:5 CROP. This picture is 2:3, but it will also be shown "
          "cropped to 4:5 - the middle four fifths of its height, with the TOP EIGHTH AND "
          "BOTTOM EIGHTH CUT AWAY. Everything the picture is about must sit inside that "
          "middle band: the subject, the horizon, any sea, and every countable thing. "
          "Treat the top and bottom eighth as margin that may vanish - sky, foreground "
          "rock, a table edge. Do NOT put the horizon, a face, or anything a caption "
          "mentions in the top or bottom eighth.")


class OutOfCredit(RuntimeError):
    """The account is empty. Retrying cannot help, so the batch stops at once."""


def generate(slug, name, prompt, outdir='.', notext=True):
    """Generate one picture. Returns the path written, or None if it failed.

    slug   - the book's Cloudinary slug; selects the HAWAII or BAHAMAS block.
    name   - the picture id, e.g. 'the-tide-pool-at-low-water-20261130'.
    prompt - everything else, including any character blocks you have pasted.
    """
    if slug not in SETTING:
        raise KeyError('no setting block for slug %r - add one to characters.py' % slug)
    full = prompt + (NOTEXT if notext else '') + SAFE45 + SETTING[slug]
    path = os.path.join(outdir, name + '.png')
    # 6 Dec 2026: a whole batch of four came back HTTP 429 in seconds. The
    # per-picture try did its job - nothing else was taken down - but nothing
    # generated either, because there was no backoff anywhere. A 429 is a wait,
    # not a refusal, so it is retried; a 400 (moderation) is a refusal and is not.
    for attempt in range(1, RETRIES + 1):
        try:
            req = urllib.request.Request(
                'https://api.openai.com/v1/images/generations',
                data=json.dumps({'model': MODEL, 'prompt': full, 'size': SIZE,
                                 'quality': QUALITY, 'n': 1}).encode(),
                headers={'Authorization': 'Bearer ' + os.environ['OPENAI_API_KEY'],
                         'Content-Type': 'application/json'})
            t = time.time()
            d = json.load(urllib.request.urlopen(req, timeout=900))
            open(path, 'wb').write(base64.b64decode(d['data'][0]['b64_json']))
            print('ok   %-46s %s  %.0fs%s' % (name, SIZE, time.time() - t,
                  '  (attempt %d)' % attempt if attempt > 1 else ''), flush=True)
            return path
        except urllib.error.HTTPError as e:
            # A 429 is usually throttling, but it is ALSO what an empty account
            # returns. 6 Dec 2026: four pictures burned five minutes of backoff
            # each against `credit_balance_exhausted`, which no amount of waiting
            # fixes. Read the body, and stop the whole batch when it is money.
            body = ''
            try:
                body = e.read().decode('utf-8', 'replace')
            except Exception:
                pass
            if 'insufficient_quota' in body or 'credit_balance_exhausted' in body:
                raise OutOfCredit(
                    'the image API account has no credits left. Top it up at '
                    'platform.openai.com/settings/organization/billing/ . '
                    'Nothing was generated.')
            if e.code in (429, 500, 502, 503, 504) and attempt < RETRIES:
                wait = BACKOFF * (2 ** (attempt - 1))
                print('     %-46s HTTP %s, waiting %ds (attempt %d of %d)'
                      % (name, e.code, wait, attempt, RETRIES), flush=True)
                time.sleep(wait)
                continue
            print('FAIL ' + name, flush=True)
            traceback.print_exc()
            return None
        except Exception:
            print('FAIL ' + name, flush=True)
            traceback.print_exc()
            return None


def generate_all(jobs, outdir='.'):
    """jobs: {'slug/name': prompt, ...}. Each in its own try, paced apart."""
    done = []
    for n, (key, prompt) in enumerate(jobs.items()):
        if n:
            time.sleep(PACE)   # do not fire a batch at the API all at once
        slug, name = key.split('/', 1)
        try:
            p = generate(slug, name, prompt, outdir)
        except OutOfCredit as e:
            print('\nSTOPPING: %s' % e, flush=True)
            print('generated %d of %d before stopping' % (len(done), len(jobs)), flush=True)
            return done
        if p:
            done.append(p)
    print('done: %d of %d' % (len(done), len(jobs)))
    return done
