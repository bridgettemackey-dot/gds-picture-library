#!/usr/bin/env python3
"""Rebuild the baked-in gallery in index.html from images.json.

images.json is the single source of truth. Run this after adding pictures to it,
or the new ones are INVISIBLE: index.html carries the cards, and the runtime
fetch only adds Cloudinary assets that are NOT already in the manifest - so an
entry in images.json without a matching card suppresses its own card.

    python3 build_gallery.py            # rewrite the grid in index.html
    python3 build_gallery.py --check    # report only, change nothing
"""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, 'images.json'), encoding='utf-8'))
CLOUD, imgs = d['cloud'], d['images']
BASE = 'https://res.cloudinary.com/%s/image/upload/' % CLOUD

# Bridge, 26 Dec 2026: the download link is JPEG, except for two book pages.
#
# Cloudinary read 19.2 GB bandwidth against a 25-credit month that day, and its
# Delivery Reports put 19.51 GB of 19.66 GB on IMAGES (video was 153 MB). The
# average image request was 911 KB, so full-size downloads were the bill.
#
# All 157 branded masters were measured by HEAD request, raw against two options:
#     raw      424.4 MB
#     q_auto   374.3 MB   12% saved   <- nearly worthless, and on 4 of a first
#                                        sample of 10 it made the file BIGGER
#     f_jpg     55.5 MB   87% saved
# f_jpg,q_auto:good was the smaller choice on 155 of the 157.
#
# The two it loses on are the only true LINE-ART book pages, and they are also
# the two where JPEG ringing round a black line would show worst, since a child
# colours them in. They keep PNG on both counts. Everything else is a painted
# illustration that JPEG carries fine.
#
# Checked before shipping: the QR code still decodes from the JPEG copy on 10 of
# 10 sampled assets (cv2.QRCodeDetector, each returning its right book URL), and
# Cloudinary names the download from the format - junkanoo.jpg for f_jpg,
# junkanoo.png for q_auto - so no file arrives with the wrong extension.
#
# Do not add w_ here: the master is only 1536 wide, so w_1600 upscales and came
# back LARGER than the un-resized JPEG.
PNG_DOWNLOAD = {                      # line art a child colours in: stays PNG
    'map-of-the-bahamas-20260915',    # png  63 KB vs jpg 121 KB
    'page-junkanoo-rush-rgb-20260915',# png 265 KB vs jpg 280 KB
}

seen, cards, dropped = set(), [], []
for i in imgs:
    if i['branded'] in seen:              # one card per picture, ever
        dropped.append(i['id']); continue
    seen.add(i['branded'])
    h = round(520 * i['h'] / i['w'])
    cards.append(
        '<article class="card" data-slug="%s">'
        '<div class="frame"><img src="%sc_fit,w_520,f_auto,q_auto/%s.png" alt="%s" '
        'width="520" height="%d" loading="lazy"></div>'
        '<p class="cap">%s</p><p class="bk">%s</p>'
        '<div class="acts"><a class="dl" href="%sfl_attachment:%s,%s/%s.png">Download</a>'
        '<a class="buy2" href="%s" rel="noopener">Buy the book</a></div></article>'
        % (i['slug'], BASE, i['branded'], html.escape(i['alt'], quote=True), h,
           html.escape(i['caption']), html.escape(i['book']),
           BASE, i['file'],
           'q_auto' if i['id'] in PNG_DOWNLOAD else 'f_jpg,q_auto:good',
           i['branded'], i['amazon']))

path = os.path.join(HERE, 'index.html')
page = open(path, encoding='utf-8').read()
m = re.search(r'(<div class="grid" id="grid">)(.*?)(\n</div>)', page, re.S)
if not m:
    sys.exit('could not find the grid in index.html - not touching it')
before = m.group(2).count('<article class="card"')
new = m.group(1) + '\n' + '\n'.join(cards) + m.group(3)

print('manifest entries : %d' % len(imgs))
print('cards written    : %d' % len(cards))
print('duplicates skipped: %s' % (', '.join(dropped) if dropped else 'none'))
print('cards before     : %d' % before)
if '--check' in sys.argv:
    print('\n--check: index.html not modified')
    sys.exit(0)
open(path, 'w', encoding='utf-8').write(page[:m.start()] + new + page[m.end():])
print('\nrewrote the grid in index.html')
