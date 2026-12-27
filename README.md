# Oddments

A swipeable deck of short idea cards, with deep dives. It installs from Chrome as an app and works offline.

- `docs/index.html`: the whole app, including the cards (list `C`) and deep dives (list `D`)
- `docs/manifest.webmanifest`, `icon-192.png`, `icon-512.png`: name and icon for installing
- `docs/sw.js`: offline support

## Hosting

Static files only, on free plans. Do not add a server script, database or paid add-on.

- GitHub Pages: deploy from branch `main`, folder `/docs`
- Cloudflare: `wrangler.jsonc` serves the same `docs` folder

Saved cards stay in the browser on each device. Card ids must not change, or saved cards are lost.
