# Oddments

A swipeable deck of short idea cards, with deep dives. It installs from Chrome as an app and works offline.

- `index.html`: the whole app, including the cards (list `C`) and deep dives (list `D`)
- `manifest.webmanifest`, `icon-192.png`, `icon-512.png`: name and icon for installing
- `sw.js`: offline support

## Hosting

Plain static files, hosted free on Cloudflare Pages. No Functions, databases or paid add-ons.

- Production branch: `main`
- Framework preset: None
- Build command: leave empty
- Build output directory: `/`

Saved cards stay in the browser on each device. Card ids must not change, or saved cards are lost.
