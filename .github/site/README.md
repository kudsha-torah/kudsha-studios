# Kudsha Studios site (kudshastudios.com)
- All text (Hebrew, English, Spanish) is in `content.py`; style in `site.css`; behaviour in `site.js`.
- Build: `python3 .github/site/build.py` writes index.html and one page per brand (`/torah/ /films/ /heroes/ /bricks/ /games/`).
- Trailer: `video/trailer-{he,en,es}.mp4` (web encodes of the approved trailer). The page plays the one for the chosen language.
- kudshaheroes.com, kudshabricks.com, kudshagames.com forward (GoDaddy) to the matching page here; give each its own site later by pointing its DNS to a new repo.
