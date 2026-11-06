# Homelancer website

A static, mobile-first art-led website for https://homelancergame.com. No build step or framework. `index.html`, `site.css` and `site.js` are the homepage. GitHub Pages serves the repository's **main** branch, so merging or pushing homepage changes to main publishes them to the live domain. Keep review work on a separate branch until publication is authorized.

## Design

The page moves from wonder (jellyfish hero and portrait universe art) to conflict (lava battlefield), then factions, short verified story notes, the playable beta and community feedback. Charcoal, ivory and coral provide a consistent visual system. Portrait panels retain their whole composition instead of being cropped into generic cards. The fixed Start Game action remains visible at mobile and desktop widths.

Concept art is explicitly separate from actual gameplay screenshots and is not a promise of current beta visuals. Faction names and visuals are shown without the disputed descriptions found in older materials. Story notes use only the established Unit 7447 / Valkyruzer opening and the hostile Cybermorph machines / roaming battleships profile.

## Local preview

Serve the repository root with any static server, e.g. `python -m http.server 8080`, then open http://localhost:8080. The beta links remain https://houawanych-pixel.github.io/homelancer-digital/.

## New art

Selected user-provided Drive artwork is in `assets/new-art/`, optimized to WebP. `manifest.json` records the original file names, dimensions, neutral visual descriptions and Drive source links. The homepage uses:

- `jellyfish.webp`: full-width hero.
- `android-sunrise.webp`: universe portrait.
- `memory-cathedral.webp`: full-page narrative panels.
- `orion-lava.webp`: battlefield panorama.

The existing 14 faction images are in `assets/factions/`. Actual gameplay remains in `a/play/`. Existing legacy assets, `v02/`, `help/` and `worker/` are preserved.

## Testing

`node --check site.js`

`node tools/test_redesign.js http://localhost:8080 /tmp/homelancer-qa`

Requires Playwright and Chromium. Set `CHROMIUM_PATH` to the installed Chromium binary; default `/usr/bin/chromium`. Tests cover 360, 390, 768 and 1440 px with reduced-motion and normal settings, local images, anchors, horizontal overflow, sticky Start Game, all 14 faction transitions and wraparound, keyboard selection, and mobile menu open/close/Escape/link dismissal. Screenshots and JSON reports are saved to the output folder. This suite supersedes `tools/test_site.js`, which targets the old rail-based layout.

The initial implementation environment could not launch Chromium (`socket() failed: Operation not permitted`), including an approved escalation, so browser checks must be completed in a browser-enabled environment before publishing. Static JavaScript syntax, local asset references, anchor destinations, IDs and faction assets were checked successfully.

## Existing feedback system

`help/` is the community page; `worker/` contains its Cloudflare Worker/D1 implementation. This redesign does not change server configuration, admin authentication, data, or help-page functionality. Existing help/API tests remain `tools/test_help.js` and `tools/test_feedback_api.js`. The hidden developer dashboard is `help/admin.html`.
