"""Draw the alphabet on paper, pencil stars with pen letters, like in the videos.

sheet.png: A4 with both cases. sheet-wide.png: 16:9 with the capitals.
"""
import math
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter, map_coordinates
import build as b

# the small letter next to each star; any system copy of Comfortaa works
LABEL_FONT = subprocess.check_output(["fc-match", "-f", "%{file}", "Comfortaa"], text=True)
rng = np.random.default_rng(7)
SPEC = dict(b.LETTERS, p="a,b,c,d,e,a e,e>M:.25", q="a,b,c,d,e,a c,c>N:.25")  # as drawn by the author
CX = sum(b.P[k][0] for k in "abcde") / 5
CY = sum(b.P[k][1] for k in "abcde") / 5


def stroke(img, pts, width, wobble):
    """Hand-drawn polyline: slow drift sideways and slightly uneven pressure."""
    d = ImageDraw.Draw(img)
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        n = max(2, int(math.hypot(x2 - x1, y2 - y1) * 1.5))
        t = np.linspace(0, 1, n)
        amp = rng.normal(0, wobble, 2) * min(1, math.hypot(x2 - x1, y2 - y1) / 220)
        ph = rng.uniform(0, 6.28, 2)
        off = np.sin(math.pi * t) * (amp[0] + amp[1] * np.sin(5 * t + ph[0]))
        L = math.hypot(x2 - x1, y2 - y1) or 1
        nx, ny = -(y2 - y1) / L, (x2 - x1) / L
        r = width / 2 * (1 + .10 * np.sin(4 * t + ph[1]))
        for u, o, rr in zip(t, off, r):
            x, y = x1 + (x2 - x1) * u + nx * o, y1 + (y2 - y1) * u + ny * o
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=255)


def star(ch, cx, cy, z):
    k, rot = .365 * z * rng.uniform(.97, 1.03), math.radians(rng.normal(0, 1.6))
    def at(p):
        x, y = (p[0] - CX) * k, -(p[1] - CY) * k
        return cx + x * math.cos(rot) - y * math.sin(rot), cy + x * math.sin(rot) + y * math.cos(rot)
    for u, v in ("TM", "MR", "RL", "LN", "NT"):
        stroke(pencil, [at(b.P[u]), at(b.P[v])], 3.2 * z ** .5, 1.6 * z)
    for part in SPEC[ch].split():
        pts = [at(b.point(t)) for t in part.split(",")]
        if len(pts) == 1:
            x, y = pts[0]
            ImageDraw.Draw(pen).ellipse((x - 7 * z, y - 7 * z, x + 7 * z, y + 7 * z), fill=255)
        else:
            stroke(pen, pts, 9.5 * z, 1.3 * z)
    ImageDraw.Draw(label).text((cx - 95 * z + rng.normal(0, 4), cy - 118 * z + rng.normal(0, 4)), ch,
                               font=ImageFont.truetype(LABEL_FONT, round(50 * z)), fill=255, anchor="ms")


def smooth(sigma, scale):
    small = gaussian_filter(rng.normal(size=(H // 8 + 1, W // 8 + 1)), sigma / 8)
    small = small / small.std() * scale
    return np.asarray(Image.fromarray(small.astype("float32")).resize((W, H), Image.BICUBIC))


def render(name, size, places, z=1):
    global W, H, pencil, pen, label
    W, H = size
    pencil, pen, label = (Image.new("L", (W, H), 0) for _ in range(3))
    for ch, x, y in places:
        star(ch, x + rng.normal(0, 7), y + rng.normal(0, 7), z)

    yy, xx = np.mgrid[0:H, 0:W].astype("float32")
    dx, dy = smooth(60, 1.6), smooth(60, 1.6)
    warp = lambda im: map_coordinates(np.asarray(im, "float32") / 255, [yy + dy, xx + dx], order=1)
    grain = gaussian_filter(rng.normal(size=(H, W)), 1.1); grain /= grain.std()
    lead = np.clip(gaussian_filter(warp(pencil), .8) * (.42 + .16 * grain), 0, 1)
    marks = np.clip(gaussian_filter(warp(label), .9) * (.88 + .05 * grain), 0, 1)
    inkm = np.clip(gaussian_filter(warp(pen), .9) * (.95 + .02 * grain), 0, 1)

    light = 1.0 - .17 * (xx / W) ** 1.4 - .10 * (yy / H) ** 1.6
    fibre = gaussian_filter(rng.normal(size=(H, W)), 2.2); fibre /= fibre.std()
    paper = (light + smooth(140, .006) + .006 * grain + .006 * fibre)[..., None] * np.array([236, 234, 236.])
    for m, colour in ((lead, (95, 95, 100)), (marks, (38, 38, 46)), (inkm, (20, 19, 27))):
        paper = paper * (1 - m[..., None]) + np.array(colour) * m[..., None]
    paper += rng.normal(0, 1.6, (H, W, 1))
    Image.fromarray(np.clip(paper, 0, 255).astype("uint8")).save(b.IMAGES / name)


CAPS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
render("sheet.png", (2480, 3508),
       [(ch, 300 + i % 7 * 313, 330 + block * 1640 + i // 7 * 395)
        for block, case in enumerate((CAPS, CAPS.lower())) for i, ch in enumerate(case)])
render("sheet-wide.png", (3200, 1800),
       [(ch, 270 + i % 9 * 334, 385 + i // 9 * 520) for i, ch in enumerate(CAPS)], z=1.12)
