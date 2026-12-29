#!/usr/bin/env python3
"""Draws old-web page layouts carved into limestone (the 'relic' behind the site). Output: JPEGs in ../../site/assets."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1600, 1100
F = '/usr/share/fonts/truetype/liberation/'
def font(name, size): return ImageFont.truetype(F + name, size)
SERB, SER, SANS, SANSB, MONO = 'LiberationSerif-Bold.ttf', 'LiberationSerif-Regular.ttf', 'LiberationSans-Regular.ttf', 'LiberationSans-Bold.ttf', 'LiberationMono-Regular.ttf'

def page_home(d):
    d.rectangle([60, 50, W - 60, H - 50], outline=255, width=6)
    d.rectangle([100, 90, W - 100, 250], outline=255, width=5)
    d.text((W // 2, 170), 'WELCOME TO MY HOME PAGE', font=font(SERB, 74), fill=255, anchor='mm')
    x = 100
    for t in ['Home', 'About Me', 'Links', 'Photos', 'Guestbook', 'Contact']:
        w = 215; d.rectangle([x, 280, x + w, 340], outline=255, width=4)
        d.text((x + w / 2, 310), t, font=font(SANSB, 28), fill=255, anchor='mm'); x += w + 14
    d.rectangle([100, 370, 400, H - 170], outline=255, width=4)
    for i, t in enumerate(['» News', '» Downloads', '» My Webring', '» Cool Sites', '» Awards', '» Sign In', '» FAQ']):
        d.text((130, 410 + i * 62), t, font=font(SER, 32), fill=255)
    d.rectangle([430, 370, 1140, 560], outline=255, width=4)
    for k in range(-200, 760, 46): d.line([430 + max(0, k), 560 - max(0, -k) * 0 if k >= 0 else 560 + k, min(1140, 430 + k + 190), 370 if k + 190 <= 710 else 370 + (k + 190 - 710)], fill=255, width=10)
    d.rectangle([520, 425, 1050, 505], fill=0)
    d.text((785, 465), 'UNDER CONSTRUCTION', font=font(SERB, 48), fill=255, anchor='mm')
    for r in range(5):
        for c in range(3):
            x0, y0 = 430 + c * 237, 590 + r * 62
            d.rectangle([x0, y0, x0 + 237, y0 + 62], outline=255, width=3)
            d.line([x0 + 20, y0 + 31, x0 + 150 - (r * 13 + c * 21) % 70, y0 + 31], fill=255, width=6)
    d.rectangle([1170, 370, 1500, 600], outline=255, width=4); d.line([1170, 370, 1500, 600], fill=255, width=3); d.line([1500, 370, 1170, 600], fill=255, width=3)
    d.text((1335, 650), 'You are visitor', font=font(SER, 30), fill=255, anchor='mm')
    for i, ch in enumerate('001234'):
        d.rectangle([1200 + i * 46, 680, 1240 + i * 46, 740], outline=255, width=3)
        d.text((1220 + i * 46, 711), ch, font=font(MONO, 34), fill=255, anchor='mm')
    d.text((1335, 800), 'Sign my guestbook!', font=font(SERB, 30), fill=255, anchor='mm')
    d.text((W // 2, H - 110), 'Best viewed at 800 x 600  ·  Last updated 1999', font=font(SER, 30), fill=255, anchor='mm')

def page_portal(d):
    d.rectangle([60, 50, W - 60, H - 50], outline=255, width=6)
    d.text((120, 110), 'MegaPortal', font=font(SERB, 80), fill=255)
    d.rectangle([620, 120, 1250, 190], outline=255, width=5); d.rectangle([1270, 120, 1480, 190], outline=255, width=5)
    d.text((1375, 155), 'Search', font=font(SANSB, 34), fill=255, anchor='mm')
    d.rectangle([100, 230, W - 100, 330], outline=255, width=4)
    d.text((W // 2, 280), '>>>  CLICK HERE  <<<  You may have already won!', font=font(SANSB, 40), fill=255, anchor='mm')
    cats = ['Arts', 'Business', 'Computers', 'Games', 'Health', 'Home', 'News', 'Recreation', 'Reference', 'Science', 'Shopping', 'Sports']
    for i, t in enumerate(cats):
        c, r = i % 3, i // 3
        x0, y0 = 120 + c * 470, 380 + r * 150
        d.text((x0, y0), t, font=font(SERB, 40), fill=255)
        d.line([x0, y0 + 48, x0 + 34 * len(t) * 0.62, y0 + 48], fill=255, width=4)
        d.text((x0, y0 + 64), 'Links, Lists, More...', font=font(SER, 28), fill=255)
    d.rectangle([100, H - 200, W - 100, H - 130], outline=255, width=4)
    d.text((W // 2, H - 165), 'Make us your home page  |  Add your site  |  Webmaster tools', font=font(SER, 30), fill=255, anchor='mm')

def carve(draw_fn, seed, path):
    rng = np.random.default_rng(seed)
    h = Image.new('L', (W, H), 0); draw_fn(ImageDraw.Draw(h))
    h = np.asarray(h.filter(ImageFilter.GaussianBlur(1.6)), dtype=np.float32) / 255.0
    sh = 3
    up = np.roll(np.roll(h, sh, 0), sh, 1); dn = np.roll(np.roll(h, -sh, 0), -sh, 1)
    light = (dn - up)                       # carved into the stone: lit lower-right inner edge
    base = np.array([233, 228, 218], np.float32)
    mott = Image.fromarray((rng.random((H // 40, W // 40)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
    mott = (np.asarray(mott, np.float32) / 255.0 - 0.5) * 10
    grain = rng.normal(0, 2.2, (H, W)).astype(np.float32)
    shade = light * 34 - h * 7 + mott + grain
    img = np.clip(base[None, None, :] + shade[:, :, None] * np.array([1.0, 0.98, 0.95])[None, None, :], 0, 255).astype(np.uint8)
    Image.fromarray(img).resize((1400, 962), Image.LANCZOS).save(path, 'JPEG', quality=74, optimize=True, progressive=True)

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    for out in ('site',):
        d = os.path.join(here, '..', '..', out, 'assets'); os.makedirs(d, exist_ok=True)
        carve(page_home, 7, os.path.join(d, 'relic-1.jpg'))
    print('ok')
