# the four birthday pictures on the kitchen wall: only him and a cake, year after year. Nobody else, no clown, no guest
from PIL import Image, ImageDraw
import math
INK = '#2a2148'
def one(n, bg, floor, age, k, sh, mood):
    Q = 4; W = 512 * Q; im = Image.new('RGB', (W, W), bg); d = ImageDraw.Draw(im); u = lambda *a: tuple(int(x * 512 * Q) for x in a); lw = 7 * Q
    d.rectangle(u(0, .80, 1, 1), fill=floor)
    for i in range(7): x = -.02 + i * .17; d.polygon(u(x, .07, x + .15, .07, x + .075, .19), fill=('#d9452f', '#3f74b5', '#f2b93a')[i % 3], outline=INK)
    cx, r = .5, .15 * k; cy = .80 - .13 * k - r * 1.35
    d.rounded_rectangle(u(cx - .12 * k, cy + r * .7, cx + .12 * k, .95), 60 * Q, fill=sh, outline=INK, width=lw)
    for a, b in ((-.5, -1), (0, 0), (.5, 1)):
        P = [(cx + a * r * .5 + b * r * .35 * t, cy - r * .9 - r * .75 * math.sin(t * 1.9)) for t in [i / 12 for i in range(13)]]; d.line([u(*p) for p in P], fill=INK, width=int(11 * Q), joint='curve')
    d.ellipse(u(cx - r, cy - r, cx + r, cy + r), fill='#fffaf4', outline=INK, width=lw)
    for q in (-1, 1): d.ellipse(u(cx + q * r * .40 - r * .13, cy - r * .12, cx + q * r * .40 + r * .13, cy + r * .24), fill=INK); d.ellipse(u(cx + q * r * .62 - r * .13, cy + r * .28, cx + q * r * .62 + r * .13, cy + r * .44), fill='#f7c4c0')
    b = u(cx - r * .3, cy + r * .28, cx + r * .3, cy + r * .66); d.arc(b, 20, 160, fill=INK, width=lw) if mood else d.line(u(cx - r * .2, cy + r * .52, cx + r * .2, cy + r * .52), fill=INK, width=lw)
    d.rectangle(u(0, .90, 1, 1), fill='#a9703c'); d.line(u(0, .90, 1, .90), fill=INK, width=lw); w = .20
    d.rounded_rectangle(u(cx - w, .74, cx + w, .91), 20 * Q, fill='#f6b7c4', outline=INK, width=lw); d.rounded_rectangle(u(cx - w, .74, cx + w, .795), 20 * Q, fill='#fffaf0', outline=INK, width=lw)
    for i in range(age): x = cx - w * .8 + w * 1.6 * (i + .5) / age; d.rectangle(u(x - .007, .67, x + .007, .74), fill='#3f74b5'); d.ellipse(u(x - .012, .635, x + .012, .675), fill='#f2a02a')
    im.resize((512, 512), Image.LANCZOS).save(__file__.replace('birthdays.py', f'birthday{n}.png'))
for i, a in enumerate((('#9fd0e8', '#7fb5d0', 1, .78, '#f2b93a', 1), ('#f5c6a0', '#dca57c', 4, .92, '#3f74b5', 1), ('#cfe6a8', '#a9c980', 9, 1.06, '#4b8467', 1), ('#f0b0b8', '#d98f9a', 15, 1.2, '#2b2a33', 0))): one(i, *a)
