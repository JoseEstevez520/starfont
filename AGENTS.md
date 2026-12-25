# AGENTS.md

A font whose letters are segments of one five-pointed star.

## What's here

- `scripts/`: `build.py` (letters and font), `sheet.py` and `poster.py` (images), `icon.py` (icon).
- `fonts/`: the built font.
- `images/`, `assets/`: generated pictures and the icon.

The page lives in its own repo, `star-font-web`.

## Working here

- Install: `python -m venv .venv && .venv/bin/pip install -r requirements.txt`
- Build all, in this order: `build.py`, `sheet.py`, `poster.py`, `icon.py`, each with `.venv/bin/python scripts/<name>`.
- `sheet.py` needs `fc-match` and the Comfortaa font on the system.

## Rules

- Edit `scripts/`, not the font or the images: they are overwritten on build.
- Keep the credit to Takumi Tohgu and the links to both videos in the READMEs. The letters are his.
- Everything is in English except `README.es.md`. Edit both READMEs in the same commit.
- Conventional Commits. No co-author or AI attribution lines.
- Personal notes go in `LOCAL.md` (gitignored).
