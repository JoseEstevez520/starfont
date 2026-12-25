"""Build site/index.html. Letter data comes from build.py."""
import json
import shutil
from PIL import Image
import build as b

OUT = b.HERE / "site"
A = OUT / "assets"
shutil.copy(b.TTF, A)
Image.open(b.IMAGES / "sheet-wide.png").resize((2000, 1125)).save(A / "sheet.webp", quality=86)
Image.open(b.IMAGES / "poster.png").resize((1200, 1500)).save(A / "poster.webp", quality=88)

SPEC = dict(b.LETTERS, p="a,b,c,d,e,a e,e>M:.25", q="a,b,c,d,e,a c,c>N:.25")
xy = lambda p: (round(p[0], 1), round(b.HEIGHT - p[1], 1))
DATA = json.dumps({
    "star": [xy(b.P[k]) for k in "TMRLN"],
    "letters": {ch: [[xy(b.point(t)) for t in part.split(",")] for part in spec.split()]
                for ch, spec in SPEC.items()}})

CSS = """
@font-face { font-family: "Star Stroke"; src: url(assets/StarStroke.ttf); }
@font-face { font-family: Intern; font-weight: 100 900; src: url(assets/InternVariable.woff2); }
:root { color-scheme: light dark; --bg: light-dark(#f7f6f3, #191919); --fg: light-dark(#37352f, #e3e2de);
  --second: light-dark(#55534e, #b9b8b4); --muted: light-dark(#787774, #9b9a97); --line: light-dark(#d8d7d2, #3b3b3b); }
* { box-sizing: border-box; margin: 0; }
body { background: var(--bg); color: var(--fg); font: 16px/1.6 Intern, system-ui, sans-serif; }
main { width: min(672px, 100% - 40px); margin: 0 auto; padding: 88px 0 96px; }
.star { font-family: "Star Stroke"; font-weight: 400; }
p { color: var(--second); }
a { color: var(--fg); text-decoration: none; } a:hover { color: var(--muted); }
.actions { display: flex; align-items: center; gap: 24px; }
.button { background: var(--fg); color: var(--bg); padding: 9px 18px; border-radius: 8px; font-weight: 500; }
.button:hover { color: var(--bg); opacity: .85; }
img { display: block; width: 100%; height: auto; border-radius: 12px; }
[contenteditable] { outline: none; overflow-wrap: anywhere; caret-color: var(--muted); }
:focus-visible { outline: 2px solid var(--muted); outline-offset: 4px; border-radius: 6px; }
[contenteditable]:focus-visible { outline: none; }
"""
ACTIONS = """<div class="actions"><a class="button" href="assets/StarStroke.ttf" download>Download font</a>
<a href="https://github.com/JoseEstevez520/star-font">GitHub</a></div>"""
IDEA = "A font where every letter is drawn from the lines of one star."
CREDIT = """<p>The letters are by Takumi Tohgu, from his videos on <a href="https://youtu.be/1h_yybPIuJs">capitals</a>
and <a href="https://youtu.be/IOY1i3CpmA0">lowercase</a>. I turned them into a font and added numbers, accents and punctuation.</p>"""


def page(n, css, body):
    (OUT / f"{n}.html").write_text(f"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Star Stroke</title>
<meta name="description" content="{IDEA}">
<link rel="icon" href="icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/icon-180.png">
<meta property="og:title" content="Star Stroke">
<meta property="og:description" content="{IDEA}">
<meta property="og:image" content="https://starfont.joseestevez.dev/assets/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<style>{CSS}{css}</style>
{body}
</html>
""")


caps = [c for c in b.LETTERS if c.isupper()]
low = [c for c in b.LETTERS if c.islower()]
digits = [c for c in b.LETTERS if c.isdigit()]
signs = [c for c in b.CHARS if c in b.SIGNS or c in "?¿¡"]
GROUPS = [("Capitals", caps), ("Lowercase", low), ("Numbers", digits),
          ("Accents", list(b.ACCENTED)), ("Punctuation", signs)]
assert sum(len(g) for _, g in GROUPS) == len(b.CHARS)


def cell(ch):
    if ch in b.LETTERS:
        return f'<button data-ch="{ch}">{ch}</button>'
    return f"<span>{ch}</span>"


CHARS = "\n".join(f'<h3>{name}</h3>\n<div class="chars star">{"".join(map(cell, group))}</div>' for name, group in GROUPS)

page("index", """
h1 { font-size: 92px; line-height: 1.1; margin-bottom: 20px; }
h2 { font-size: 22px; font-weight: 600; line-height: 1.3; margin: 80px 0 12px; }
h3 { font-size: 16px; font-weight: 400; color: var(--muted); margin: 28px 0 4px; }
p + p { margin-top: 14px; }
.actions { margin: 28px 0 72px; }
.try { font-size: 60px; line-height: 1.25; margin-bottom: 8px; }
img { margin-bottom: 24px; }
.poster { margin: 80px 0 0; }
svg { display: block; width: min(100%, 340px); margin: 40px auto; overflow: visible; fill: none; stroke-linecap: round; stroke-linejoin: round; }
#guide { stroke: var(--line); stroke-width: 5; }
#pen path { stroke: var(--fg); stroke-width: 30; }
.chars { display: grid; grid-template-columns: repeat(13, 1fr); font-size: 36px; line-height: 1.5; }
.chars > * { text-align: left; }
.chars button { font: inherit; color: inherit; background: none; border: 0; padding: 0; cursor: pointer; }
.chars button:hover { color: var(--muted); }
@media (max-width: 560px) { h1 { font-size: 60px; } .try { font-size: 42px; } .chars { grid-template-columns: repeat(8, 1fr); } }
""", f"""<main>
<h1 class="star">Star Stroke</h1>
<p>{IDEA}</p>
{ACTIONS}
<img src="assets/sheet.webp" width="2000" height="1125" alt="The capital letters drawn in pen over pencil stars">
{CREDIT}

<h2>Try it</h2>
<div class="star try" contenteditable="plaintext-only" spellcheck="false" role="textbox" aria-label="Try the font">Type something here</div>

<h2>How it works</h2>
<p>A star is five straight lines. Each letter follows some of them and skips the rest.</p>
<svg viewBox="-20 -20 800 760" role="img" aria-label="A letter drawn on a star"><path id="guide"/><g id="pen"></g></svg>
<p>In the font they are all stretched to the same height, so you can write with them.</p>

<h2>All {len(b.CHARS)} characters</h2>
<p>Click a letter or a number to see it on the star.</p>
{CHARS}
<img class="poster" src="assets/poster.webp" width="1200" height="1500" alt="A stargazing poster set in Star Stroke">
</main>
<script>
const {{ star, letters }} = {DATA};
const $ = s => document.querySelector(s), still = matchMedia("(prefers-reduced-motion: reduce)");
const d = pts => "M" + pts.map(p => p.join(" ")).join("L") + (pts.length === 1 ? "h.1" : "");
$("#guide").setAttribute("d", d(star) + "Z");
function draw(ch) {{
  $("#pen").replaceChildren();
  $("svg").setAttribute("aria-label", ch + " drawn on a star");
  let delay = 0;
  for (const part of letters[ch]) {{
    const p = document.createElementNS("http://www.w3.org/2000/svg", "path");
    p.setAttribute("d", d(part)); $("#pen").append(p);
    if (still.matches) continue;
    const len = p.getTotalLength(), time = 120 + len * .35;
    p.style.strokeDasharray = `${{len}} ${{len + 60}}`;
    p.animate([{{ strokeDashoffset: len, opacity: 0 }}, {{ opacity: 1, offset: .02 }}, {{ strokeDashoffset: 0, opacity: 1 }}],
      {{ duration: time, delay, fill: "backwards", easing: "cubic-bezier(.4,0,.2,1)" }});
    delay += time;
  }}
}}
for (const k of document.querySelectorAll("[data-ch]")) k.onclick = () => {{
  $("svg").scrollIntoView({{ block: "center", behavior: still.matches ? "auto" : "smooth" }});
  draw(k.dataset.ch);
}};
draw("A");
</script>""")
