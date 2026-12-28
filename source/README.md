# How this profile is made

- `hero.py` draws `assets/hero.svg` and `assets/hero-mobile.svg` (needs a folder with the four cut-out photos).
- `buttons.py` draws the link buttons.
- `film/` is the Remotion project behind `assets/projects.webp`. Put the project pictures and fonts in `film/public`.
- `live.py` draws the GitHub card. `.github/workflows/live.yml` runs it on a schedule and publishes to the `live` branch.
