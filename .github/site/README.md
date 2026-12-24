# Kudsha Studios site (kudshastudios.com)
- All text (Hebrew, English, Spanish) is in `content.py`; style in `site.css`; behaviour in `site.js`.
- Build: `python3 .github/site/build.py` writes index.html and one page per brand (`/torah/ /films/ /heroes/ /bricks/ /games/`).
- Film: `video/app-film-he.mp4` (app film, Hebrew). The film section is hidden in English and Spanish until those versions exist. The old `trailer-*.mp4` files are no longer used.
- Fonts are self-hosted in `assets/fonts` (Frank Ruhl Libre, Heebo, Cinzel; OFL). Colours and type follow BRAND_GUIDE_v2.
- `PREVIEW=<dir> python3 .github/site/build.py` writes a relative-path copy for review.
- kudshaheroes.com, kudshabricks.com, kudshagames.com forward (GoDaddy) to the matching page here; give each its own site later by pointing its DNS to a new repo.
