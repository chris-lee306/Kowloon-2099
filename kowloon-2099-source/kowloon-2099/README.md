# KOWLOON 2099 / V1.0 - Kowloon street edition

Publish the `site/` folder on any static host. `site/index.html` is one self-contained file.

Edit in `src/`, then run `python3 src/build.py`:
- `app.js`: project, journey and terminal content is at the top. Add real photos in each project's `photos` list
  (put the image files in `site/photos/`); they replace the illustration in that project's room.
- `index.src.html`: the street itself. `style.css`: 1u = 1% of the screen height.
- Embedded fonts are subsets. New Chinese characters fall back to a system font until re-subset.

Direct links: `#work/mimic`, `#work/oxbots`, `#work/ewb`, `#work/emg`, `#work/jalibi`, `#work/lander`, `#express` (quick view), `#academics`, `#aecom`.
Old section links still work.

No external requests until a visitor clicks a link. Sound is off by default, except the tram bell and piano, which
play when pressed. Search engines are asked not to index the site (robots tag and `_headers`); this is not authentication.
Album artwork belongs to its rights holders; confirm permission before public display.
Fonts: Anton, Noto Sans HK, LXGW WenKai TC, DotGothic16 (SIL OFL, licences in `src/fonts`).
