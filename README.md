<p align="center">
  <img src="assets/icon.png" alt="Star Stroke" width="104">
</p>

<h1 align="center">Star Stroke</h1>

<p align="center">
  <strong>A font where every letter is drawn from the lines of one star.</strong>
</p>

<p align="center">
  <a href="README.es.md">Español</a>
</p>

<p align="center">
  <img src="images/sheet-wide.png" alt="The capital letters drawn in pen over pencil stars" width="100%">
</p>

## What is Star Stroke?

The letters are by the Japanese calligrapher Takumi Tohgu, who draws them by hand in two videos, [capitals](https://youtu.be/1h_yybPIuJs) and [lowercase](https://youtu.be/IOY1i3CpmA0). This project turns them into a font you can install and type with. The numbers, accents and punctuation are additions that are not in the videos.

## How it works

A star is five straight lines. Each letter follows some of them and skips the rest. In the font the letters are stretched to the same height so they work in a line of text, and the tails of p and q are longer than in the video.

The numbers follow the star too, except for the base of the 8. Accents and most punctuation are plain strokes.

## What you can do today

- **Write in English and Spanish** with 93 characters: capitals, lowercase, numbers, accents and basic punctuation. There are no brackets or currency signs yet.
- **Install one file**, [`fonts/StarStroke.ttf`](fonts/StarStroke.ttf).
- **Change a letter** in [`scripts/build.py`](scripts/build.py), where each one is a short list of points on the star.

<p align="center">
  <img src="images/preview.png" alt="All the characters and three sentences in Spanish" width="100%">
</p>

## Run it locally

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/build.py        # the font
.venv/bin/python scripts/build_site.py   # the page, in site/index.html
```

## License

There is no license yet. The letter shapes are Takumi Tohgu's, so choosing one depends on his permission. `site/assets/InternVariable.woff2` is a separate font based on Inter, under the SIL Open Font License 1.1.
