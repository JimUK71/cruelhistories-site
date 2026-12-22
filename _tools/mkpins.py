"""Cruel Histories Pinterest pin maker (1000x1500).
Rebuilt 22 Dec 2026 after a workspace reset; lives in the site repo (_tools/ is not
published by GitHub Pages) so it survives resets.

Usage: python3 mkpins.py pins.json OUTDIR
pins.json = [{"img": "/path/s04.jpg", "cx": 0.47, "out": "pin_ep07_1.jpg",
              "title": [["THE FLOOR", 0], ["GAVE WAY…", 0], ["INTO THE TOILET", 1]],
              "hook": "One or two sentences."}, ...]
title lines: [text, red?]. cx = horizontal centre of the crop (0–1).
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CIN = os.path.join(HERE, 'fonts', 'cinzel-latin-900-normal.ttf')
GAR = os.path.join(HERE, 'fonts', 'eb-garamond-latin-500-normal.ttf')
CREAM = (236, 222, 190); RED = (200, 20, 20)
W, H = 1000, 1500


def fit(draw, text, font_path, max_w, start):
    size = start
    while size > 30:
        f = ImageFont.truetype(font_path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 4
    return ImageFont.truetype(font_path, size)


def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if draw.textlength(t, font=font) <= max_w:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def outlined(draw, xy, text, font, fill, stroke=6):
    draw.text(xy, text, font=font, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))


def make(p, outdir):
    im = Image.open(p['img']).convert('RGB')
    iw, ih = im.size
    s = H / ih; nw = int(iw * s)
    im = im.resize((nw, H), Image.LANCZOS)
    left = int(min(max(p['cx'] * nw - W / 2, 0), nw - W))
    pin = im.crop((left, 0, left + W, H))
    grad = Image.new('L', (1, H))
    for y in range(H):
        if y < 560: a = int(235 * (1 - y / 560) ** 1.2)
        elif y > 1080: a = int(245 * ((y - 1080) / 420) ** 1.1)
        else: a = 0
        grad.putpixel((0, y), a)
    shade = Image.new('RGB', (W, H), (10, 6, 5))
    pin = Image.composite(shade, pin, grad.resize((W, H)))
    d = ImageDraw.Draw(pin)
    y = 70
    size = 118 if len(p['title']) <= 2 else 104
    for txt, red in p['title']:
        f = fit(d, txt, CIN, W - 120, size)
        tw = d.textlength(txt, font=f)
        outlined(d, ((W - tw) / 2, y), txt, f, RED if red else CREAM, 7)
        y += int(f.size * 1.08)
    hf = ImageFont.truetype(GAR, 46)
    lines = wrap(d, p['hook'], hf, W - 140)
    hy = 1500 - 230 - len(lines) * 58
    for ln in lines:
        tw = d.textlength(ln, font=hf)
        outlined(d, ((W - tw) / 2, hy), ln, hf, CREAM, 3)
        hy += 58
    ff = ImageFont.truetype(CIN, 40)
    t1 = 'WATCH & READ THE FULL STORY'
    tw = d.textlength(t1, font=ff); outlined(d, ((W - tw) / 2, 1500 - 150), t1, ff, RED, 3)
    gf = ImageFont.truetype(CIN, 34)
    t2 = 'CRUEL HISTORIES  ·  cruelhistories.com'
    tw = d.textlength(t2, font=gf); outlined(d, ((W - tw) / 2, 1500 - 90), t2, gf, CREAM, 2)
    out = os.path.join(outdir, p['out'])
    pin.save(out, quality=88)
    return out


if __name__ == '__main__':
    pins = json.load(open(sys.argv[1]))
    outdir = sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    for p in pins:
        print(make(p, outdir))
