# Homelancer website

A static, mobile-first art-led website for https://homelancergame.com. No build step or framework. `index.html`, `site.css` and `site.js` are the homepage. GitHub Pages serves the repository's **main** branch, so merging or pushing homepage changes to main publishes them to the live domain. Keep review work on a separate branch until publication is authorized.

## Site v3 (December 2026 redesign, branch site-redesign-v3)

Pages: `index.html` (Home), `lore.html` (Universe & Lore), `factions.html` (Factions & Fleets) and `help/` (Community).
Play Game links straight to the browser game: https://houawanych-pixel.github.io/homelancer-digital/

The three pages are plain HTML built from one data file: edit `tools/site_data.py`, then run
`python3 tools/build_pages.py` from the repository root. Shared styles and script: `site.css`, `site.js` (menu and
artwork viewer; the pages work without it).

Content sources (nothing invented; spoilers and internal notes left out): the Master Bible, the Galaxy Atlas
(14 Dec 2026), the game's own faction / cast page and the game's fleet catalog.

Art reused, not generated:
- `assets/fleets/`: the owner's fleet lineup sheets from Drive (8 great factions, 23 enemy fleets), green screen keyed
  to the site background and the "Tripo ready" production note removed; `-720` copies for the grids.
  Script: tools/key_fleet_sheets.py. Sources: `HL_<Faction>_Fleet_Sheet.png` (Nov 27),
  `HL_UnityFleet_TopDown` / `HL_ImperiumFleet_TopDown` (Nov 9), `HL_Solrath_Fleet_Sheet.png` (Dec 1) and
  `HL_Fleet_Sheets_v4_ChatGPT/` (Dec 2), the versions the game's ships were built from.
- `assets/cast/`: the 84 pilot portraits moved from the game's factions page.
- `assets/factions/`: added the Voidborn, Nexus and Exiles banners and three capital-ship pieces from the game.

## Testing

`node --check site.js`, then serve the root (`python3 -m http.server 8088`) and run
`node tools/test_links.js http://localhost:8088` (every internal link, anchor, page error, mobile menu, artwork viewer).
`tools/test_redesign.js` targets the previous homepage layout and is superseded.

## Existing feedback system

`help/` is the community page; `worker/` contains its Cloudflare Worker/D1 implementation. This redesign does not change server configuration, admin authentication, data, or help-page functionality. Existing help/API tests remain `tools/test_help.js` and `tools/test_feedback_api.js`. The hidden developer dashboard is `help/admin.html`.
