# -*- coding: utf-8 -*-
"""Generate app icons for 胎动记 (PWA + Apple touch icon)."""
import os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "icons")
os.makedirs(OUT, exist_ok=True)

BG = (11, 15, 20, 255)
ACCENT = (242, 184, 162, 255)
SOFT = (242, 184, 162, 70)


def icon(size):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, size - 1, size - 1), radius=size * 0.22, fill=BG)
    cx, cy = size * 0.5, size * 0.5
    # ripple rings (a little kick)
    for r, w, col in ((0.42, 0.035, SOFT), (0.30, 0.04, (242, 184, 162, 140))):
        rr = size * r
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=col, width=max(2, int(size * w)))
    # core
    rr = size * 0.17
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=ACCENT)
    # tiny highlight to suggest a foot / heel
    hx, hy, hr = cx + size * 0.06, cy - size * 0.06, size * 0.045
    d.ellipse((hx - hr, hy - hr, hx + hr, hy + hr), fill=(255, 235, 226, 255))
    return img


for s in (180, 192, 512):
    name = "apple-touch-icon.png" if s == 180 else f"icon-{s}.png"
    icon(s).save(os.path.join(OUT, name), optimize=True)
    print("wrote", name)
