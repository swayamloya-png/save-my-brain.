"""Render a save my brain. blog cover (1200x630) matching the existing template.
usage: cover.py out.jpg photo.jpg "label" "title" [focus_x 0-1] [focus_y 0-1]
"""
import sys
from PIL import Image, ImageDraw, ImageFont

import os
# Fonts: npm pack @ibm/plex-serif @ibm/plex-sans, extract, and point SMB_FONTS at package/fonts/complete/woff/
F = os.environ.get('SMB_FONTS', 'fonts/package/fonts/complete/woff/')
BG = (253, 248, 245)
NAVY = (37, 30, 76)
LABEL = (106, 98, 140)
BAR = (196, 190, 240)
MUTED = (104, 98, 128)

out, photo, label, title = sys.argv[1:5]
fx = float(sys.argv[5]) if len(sys.argv) > 5 else 0.5
fy = float(sys.argv[6]) if len(sys.argv) > 6 else 0.4
reviewed = (sys.argv[7] == '1') if len(sys.argv) > 7 else True

W, H, P = 1200, 630, 600
im = Image.new('RGB', (W, H), BG)

# right half: photo, cover-cropped around the focus point
ph = Image.open(photo).convert('RGB')
scale = max(P / ph.width, H / ph.height)
ph = ph.resize((round(ph.width * scale), round(ph.height * scale)), Image.LANCZOS)
cx = min(max(int(ph.width * fx - P / 2), 0), ph.width - P)
cy = min(max(int(ph.height * fy - H / 2), 0), ph.height - H)
im.paste(ph.crop((cx, cy, cx + P, cy + H)), (P, 0))

d = ImageDraw.Draw(im)
f_label = ImageFont.truetype(F + 'IBMPlexSans-Medium.woff', 20)
f_brand = ImageFont.truetype(F + 'IBMPlexSerif-Bold.woff', 24)
f_rev = ImageFont.truetype(F + 'IBMPlexSans-Regular.woff', 17)

# category label + underline bar
x = 64
for ch in label:
    d.text((x, 62), ch, font=f_label, fill=LABEL)
    x += d.textlength(ch, font=f_label) + 0.6
d.rectangle((64, 97, 125, 100), fill=BAR)

# title: largest size (54 down to 40) that fits in 5 lines within 480 px
def wrap(text, font, width):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines

for size in range(54, 38, -2):
    f_title = ImageFont.truetype(F + 'IBMPlexSerif-Medium.woff', size)
    lines = wrap(title, f_title, 470)
    if len(lines) <= 5:
        break
lh = int(size * 1.17)
block = lh * len(lines)
top = 150 + max(0, (360 - block) // 2) - 26
for i, ln in enumerate(lines):
    d.text((64, top + i * lh), ln, font=f_title, fill=NAVY)

d.text((64, 528), 'save my brain.', font=f_brand, fill=NAVY)
if reviewed:
    d.text((64, 563), 'reviewed by Dr. Annie Jain', font=f_rev, fill=MUTED)
im.save(out, quality=88)
print(out, size, len(lines))
