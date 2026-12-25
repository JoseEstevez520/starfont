"""Draw poster.png: Star Stroke in use, a stargazing night poster."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from build import IMAGES, TTF

S, W, H = 2, 1600, 2000
INK, SKY = "#f4ead2", "#1f2a6b"
rng = np.random.default_rng(12)
img = Image.new("RGB", (W * S, H * S), SKY)
d = ImageDraw.Draw(img)


def line(x1, y1, x2, y2, w):
    d.line([(x1 * S, y1 * S), (x2 * S, y2 * S)], fill=INK, width=round(w * S))
    for x, y in ((x1, y1), (x2, y2)):
        d.ellipse(((x - w / 2) * S, (y - w / 2) * S, (x + w / 2) * S, (y + w / 2) * S), fill=INK)


def text(s, x, y, px):
    d.text((x * S, y * S), s, font=ImageFont.truetype(str(TTF), px * S), fill=INK, anchor="ls")


# meteors leave one point of the sky, as the Perseids do
rx, ry = 1330, 170
for ang, r, length in ((100, 330, 210), (122, 250, 330), (141, 520, 260), (158, 330, 420), (171, 820, 230), (84, 300, 260)):
    c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    line(rx + c * r, ry + s * r, rx + c * (r + length), ry + s * (r + length), 7)
for _ in range(70):
    x, y, r = rng.uniform(60, W - 60), rng.uniform(60, 860), rng.choice([2, 2, 3, 4.5])
    d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=INK)
text("Look", 80, 1290, 640)
text("up", 80, 1660, 640)
text("Perseids", 860, 1500, 150)
text("12 August", 860, 1660, 150)
text("Lights off. Bring a blanket.", 95, 1900, 98)
img.resize((W, H), Image.LANCZOS).save(IMAGES / "poster.png")
