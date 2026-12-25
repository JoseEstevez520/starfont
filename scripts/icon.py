"""Draw the icon, an A on its star, as SVG and PNG, and the favicon."""
from PIL import Image, ImageDraw
import build as b

SKY, INK, GUIDE = "#1f2a6b", "#f4ead2", "#5a65a8"
SIZE = 512
xs, ys = zip(*b.P.values())
K = SIZE * .74 / max(max(xs) - min(xs), max(ys) - min(ys))
OX, OY = (SIZE - (max(xs) + min(xs)) * K) / 2, (SIZE + (max(ys) + min(ys)) * K) / 2
at = lambda p: (OX + p[0] * K, OY - p[1] * K)
STROKES = [([b.P[k] for k in "TMRLNT"], 26, GUIDE)]
STROKES += [([b.point(t) for t in part.split(",")], 84, INK) for part in b.LETTERS["A"].split()]


def svg():
    paths = "".join(
        f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in map(at, pts))}" stroke="{c}" stroke-width="{w * K:.1f}"/>'
        for pts, w, c in STROKES)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SIZE} {SIZE}"><rect width="{SIZE}" height="{SIZE}" '
            f'rx="112" fill="{SKY}"/><g fill="none" stroke-linecap="round" stroke-linejoin="round">{paths}</g></svg>\n')


def png(size, radius):
    s = 4
    img = Image.new("RGBA", (SIZE * s, SIZE * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, SIZE * s - 1, SIZE * s - 1), radius * s, fill=SKY)
    for pts, w, c in STROKES:
        pts, r = [tuple(v * s for v in at(p)) for p in pts], w * K * s / 2
        d.line(pts, fill=c, width=round(2 * r), joint="curve")
        for x, y in pts:
            d.ellipse((x - r, y - r, x + r, y + r), fill=c)
    return img.resize((size, size), Image.LANCZOS)


(b.HERE / "assets/icon.svg").write_text(svg())
png(512, 112).save(b.HERE / "assets/icon.png")

# In a browser tab the A is lost, so the favicon is the star alone, larger and thicker.
W = 76
k = SIZE * .87 / (max(max(xs) - min(xs), max(ys) - min(ys)) + W)
x0, y0 = (SIZE - (max(xs) + min(xs)) * k) / 2, (SIZE + (max(ys) + min(ys)) * k) / 2
star = "L".join(f"{x0 + b.P[c][0] * k:.1f} {y0 - b.P[c][1] * k:.1f}" for c in "TMRLN")
(b.HERE / "assets/favicon.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SIZE} {SIZE}"><rect width="{SIZE}" height="{SIZE}" rx="102" '
    f'fill="{SKY}"/><path d="M{star}Z" fill="none" stroke="#fff6dc" stroke-width="{W * k:.1f}" stroke-linejoin="round"/></svg>\n')
