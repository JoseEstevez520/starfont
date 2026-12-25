"""Build fonts/StarStroke.ttf: every letter is a set of segments of one five-pointed star.

Letterforms recreated from Takumi Tohgu's videos:
https://youtu.be/1h_yybPIuJs (capitals) and https://youtu.be/IOY1i3CpmA0 (lowercase).
"""
import math
from pathlib import Path

from fontTools.agl import UV2AGL
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from PIL import Image, ImageDraw, ImageFont
from shapely.geometry import LineString, Point
from shapely.geometry.polygon import orient
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent.parent
IMAGES = HERE / "images"
NAME = "Star Stroke"
TTF = HERE / "fonts/StarStroke.ttf"
UPM, HEIGHT, STROKE, BEARING, TILT = 1000, 720, 38, 45, 7


def star():
    """Outer tips T L R M(bottom left) N(bottom right), inner crossings a b c d e."""
    tips = {k: (math.cos(math.radians(g + TILT)), math.sin(math.radians(g + TILT)))
            for k, g in dict(T=90, L=162, M=234, N=306, R=18).items()}

    def cross(p, q, r, s):
        (x1, y1), (x2, y2), (x3, y3), (x4, y4) = (tips[i] for i in (p, q, r, s))
        t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / (
            (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4))
        return x1 + t * (x2 - x1), y1 + t * (y2 - y1)

    pts = dict(tips, a=cross(*"TMLR"), b=cross(*"TNLR"), c=cross(*"TNRM"),
               d=cross(*"LNRM"), e=cross(*"LNTM"))
    low = min(y for _, y in pts.values())
    left = min(x for x, _ in pts.values())
    k = HEIGHT / (max(y for _, y in pts.values()) - low)
    return {n: ((x - left) * k, (y - low) * k) for n, (x, y) in pts.items()}


P = star()

# Strokes are space separated, points comma separated.
# "d>N:.4" is the point 40% of the way from d to N; negative values extend backwards.
LETTERS = {
    "A": "M,T,N a,b",
    "B": "M,T,b a,R,M",
    "C": "b,a,e,d,c",
    "D": "M,T,c,M",
    "E": "b,T,M,M>d:.92 e,e>d:.68",
    "F": "b,a,M e,d",
    "G": "T>b:.65,T,M,d,d>e:.45",
    "H": "a>T:.4,e>M:.5 b>T:.4,c>N:.5 a,b",
    "I": "a>b:-.35,a>b:.35 a,e e>d:-.35,e>d:.35",
    "J": "b>a:.5,b>a:-.5 b,c,d,e",
    "K": "T,e>M:.5 a,b e,d",
    "L": "T,M,d>c:.4",
    "M": "M,e,d,c,N",
    "N": "M,e,N,c",
    "O": "a,b,c,d,e,a",
    "P": "M,a,b,c,d,e",
    "Q": "a,b,c,d,e,a d,d>N:.25",
    "R": "M,a,b,c,d e,d>N:.42",
    "S": "b,T,e,d,M,M>e:.5",
    "T": "L,R a,M",
    "U": "a,e,d,c,b",
    "V": "e,M,d",
    "W": "e,M,d,N,c",
    "X": "M,c e,N",
    "Y": "a,e,d c,M,M>e:.43",
    "Z": "a,R,d,N",
    "a": "a,b,c,d,e,a b>T:.15,c>N:.2",
    "b": "a,b,c,d,e,a T>a:.2,e",
    "c": "b,a,e,d,c",
    "d": "a,b,c,d,e,a T>b:.1,b",
    "e": "a,b,T,e,d",
    "f": "T>b:.55,T,e a>b:-.5,a>b:.5",
    "g": "b,a,T,c,d,e",
    "h": "T,e a,b,c",
    "i": "T T>a:.35,a>e:.35",
    "j": "T T>c:.2,c,d",
    "k": "T,e>M:.3 a,b e,d",
    "l": "T,e",
    "m": "e>a:.35,M e,d,c,N",
    "n": "a>T:.3,e a,b,c",
    "o": "a,b,c,d,e,a",
    "p": "a,b,c,d,e,a e,e>M:.75",  # tail lengthened: too short to read as p in text
    "q": "a,b,c,d,e,a c,c>N:.95",  # same
    "r": "a>T:.3,e>M:.1 a,b",
    "s": "b,a,e,d,M,M>e:.45",
    "t": "T>a:.35,e a>b:-.5,a>b:.5",
    "u": "a,e,d,c,b",
    "v": "e,d,c",
    "w": "e,M,d,N,c",
    "x": "M,c e,N",
    "y": "e,d c,M",
    "z": "b,R,d,N",
    # Digits are not in the videos: own design on the same star.
    "0": "a,b,c,d,e,a",
    "1": "T>a:.8,T,N",
    "2": "a,b,c,d,N",
    "3": "a,R,c,N,d",
    "4": "b>R:.45,a,T,N",
    "5": "b>R:.5,a,e,d,M",
    "6": "T>b:.55,T,e a,b,c,d,e,a",
    "7": "a,R,M",
    "8": "a,b,c,d,e,a d,M,N,d",  # M-N is not a star line: without it the 8 reads as an A
    "9": "a,b,c,d,e,a c,N,N>d:.5",
}
ACCENTED = {"á": "a´", "é": "e´", "í": "i´", "ó": "o´", "ú": "u´", "ü": "u¨", "ñ": "n~"}
ACCENTED |= {k.upper(): v.upper() for k, v in ACCENTED.items()}
MARKS = {  # centred on x=0, sitting on y=0
    "´": [[(-45, 0), (55, 95)]],
    "¨": [[(-75, 30)], [(75, 30)]],
    "~": [[(-120, 10), (-45, 75), (40, 15), (120, 80)]],
}
DOT = 9  # centre height of a dot resting on the baseline
COMMA = [(30, 15), (-15, -110)]
SIGNS = {
    ".": [[(0, DOT)]],
    ",": [COMMA],
    ":": [[(0, DOT)], [(45, 380)]],
    ";": [COMMA, [(65, 380)]],
    "!": [[(95, HEIGHT), (30, 210)], [(0, DOT)]],
    "-": [[(0, 235), (240, 265)]],
    "'": [[(30, HEIGHT), (0, 540)]],
    '"': [[(30, HEIGHT), (0, 540)], [(150, HEIGHT), (120, 540)]],
    "‘": [[(0, HEIGHT), (45, 590)]],
    "’": [[(45, HEIGHT), (0, 590)]],
    "“": [[(0, HEIGHT), (45, 590)], [(120, HEIGHT), (165, 590)]],
    "”": [[(45, HEIGHT), (0, 590)], [(165, HEIGHT), (120, 590)]],
    "«": [[(130, 420), (0, 250), (110, 90)], [(290, 420), (160, 250), (270, 90)]],
    "»": [[(20, 420), (130, 250), (0, 90)], [(180, 420), (290, 250), (160, 90)]],
}

# Vertical zone (bottom, top) and maximum width each letter is fitted to.
XH, DESC = 480, -190


def zone(ch):
    if ch.isdigit():
        return 0, HEIGHT, {"0": 350, "1": 230}.get(ch, 400)
    if ch.isupper():
        return 0, HEIGHT, 600 if ch in "MWNTXZ" else 480
    bottom = DESC if ch in "gjpqy" else 0
    top = HEIGHT if ch in "bdfhkl" else 650 if ch in "ijt" else XH
    return bottom, top, 470 if ch in "mwx" else 300 if ch in "frtj" else 370


def point(token):
    if ">" not in token:
        return P[token]
    start, rest = token.split(">")
    end, t = rest.split(":")
    (x1, y1), (x2, y2) = P[start], P[end]
    return x1 + (x2 - x1) * float(t), y1 + (y2 - y1) * float(t)


def fitted(spec, bottom, top, limit):
    lines = [[point(t) for t in s.split(",")] for s in spec.split()]
    xs, ys = zip(*(p for line in lines for p in line))
    ky = (top - bottom) / (max(ys) - min(ys))
    kx = min(ky, limit / (max(xs) - min(xs)))
    return [[((x - min(xs)) * kx, (y - min(ys)) * ky + bottom) for x, y in line] for line in lines]


def flipped(lines):
    """Opening ¿ and ¡: turned half a circle and lowered like in Spanish type."""
    return [[(-x, HEIGHT + DESC - y) for x, y in line] for line in lines]


def strokes(ch):
    if ch in LETTERS:
        return fitted(LETTERS[ch], *zone(ch))
    if ch == "?":
        hook = fitted("a,b,c,d", 210, HEIGHT, 330)
        return hook + [[(hook[0][-1][0] - 15, DOT)]]
    if ch in "¿¡":
        return flipped(strokes({"¿": "?", "¡": "!"}[ch]))
    if ch in SIGNS:
        return SIGNS[ch]
    base, mark = ACCENTED[ch]
    lines = strokes(base)
    if base == "i":
        lines = lines[1:]  # the accent replaces the dot
        cx = lines[0][0][0] + 15
    else:
        xs = [x for line in lines for x, _ in line]
        cx = (min(xs) + max(xs)) / 2 + 15
    y0 = max(y for line in lines for _, y in line) + 85
    return lines + [[(x + cx, y + y0) for x, y in line] for line in MARKS[mark]]


CHARS = [*LETTERS, *ACCENTED, *SIGNS, "?", "¿", "¡"]


def ink(line):
    if len(line) == 1:  # dot of i and j
        return Point(line[0]).buffer(STROKE * .75)
    return LineString(line).buffer(STROKE / 2, quad_segs=8, join_style="round")


def outline(letter):
    shape = unary_union([ink(s) for s in strokes(letter)])
    pen = TTGlyphPen(None)
    x0, _, x1, _ = shape.bounds
    dx = BEARING - x0
    for poly in getattr(shape, "geoms", [shape]):
        poly = orient(poly, sign=-1)  # TrueType: clockwise outside, counter inside
        for ring in (poly.exterior, *poly.interiors):
            pts = [(round(x + dx), round(y)) for x, y in ring.coords[:-1]]
            pts = [p for i, p in enumerate(pts) if p != pts[i - 1]]
            pen.moveTo(pts[0])
            for p in pts[1:]:
                pen.lineTo(p)
            pen.closePath()
    return pen.glyph(), round(x1 - x0 + 2 * BEARING)


def build():
    glyphs, widths = {}, {}
    names = {ch: UV2AGL[ord(ch)] for ch in CHARS}
    for ch, name in names.items():
        glyphs[name], widths[name] = outline(ch)
    box = TTGlyphPen(None)
    for ring in ([(50, 0), (50, 700), (450, 700), (450, 0)],
                 [(90, 40), (410, 40), (410, 660), (90, 660)]):
        box.moveTo(ring[0])
        for p in ring[1:]:
            box.lineTo(p)
        box.closePath()
    glyphs[".notdef"], widths[".notdef"] = box.glyph(), 500
    glyphs["space"], widths["space"] = TTGlyphPen(None).glyph(), 320

    fb = FontBuilder(UPM, isTTF=True)
    fb.setupGlyphOrder([".notdef", "space", *names.values()])
    cmap = {32: "space", 160: "space"}
    cmap |= {ord(ch): name for ch, name in names.items()}
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyphs)
    glyf = fb.font["glyf"]
    fb.setupHorizontalMetrics({g: (w, getattr(glyf[g], "xMin", 0)) for g, w in widths.items()})
    fb.setupHorizontalHeader(ascent=950, descent=-250)
    fb.setupNameTable(dict(
        familyName=NAME, styleName="Regular", uniqueFontIdentifier="StarStroke-1.0",
        fullName=NAME, psName="StarStroke-Regular", version="Version 1.000",
        description="Recreated from Takumi Tohgu's star font videos, youtu.be/1h_yybPIuJs and youtu.be/IOY1i3CpmA0. Personal use."))
    fb.setupOS2(sTypoAscender=950, sTypoDescender=-250, usWinAscent=950, usWinDescent=250,
                sCapHeight=HEIGHT, sxHeight=XH)
    fb.setupPost()
    fb.save(TTF)


def preview():
    img = Image.new("RGB", (1800, 1680), "white")
    draw = ImageDraw.Draw(img)
    lines = [("ABCDEFGHIJKLMNÑOPQRSTUVWXYZ", 82), ("abcdefghijklmnñopqrstuvwxyz", 100),
             ("0123456789", 150), ("ÁÉÍÓÚÜÑ áéíóúüñ", 130), (". , : ; ¿? ¡! - ' \" ‘’ “” «»", 120),
             ("¿Qué harás mañana?", 150), ("¡Feliz Navidad, 25-12-2026!", 120),
             ("El pingüino comió «jamón» a las 18:30.", 88)]
    y = 0
    for text, px in lines:
        y += 205
        draw.text((60, y), text, font=ImageFont.truetype(str(TTF), px), fill="#111", anchor="ls")
    img.save(IMAGES / "preview.png")


if __name__ == "__main__":
    build()
    preview()
