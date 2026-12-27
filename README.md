# Oddments

A swipeable deck of short idea cards, with deep dives. It installs from Chrome as an app and works offline.

- `public/index.html`: the whole app, including the cards (list `C`) and deep dives (list `D`)
- `public/manifest.webmanifest`, `icon-192.png`, `icon-512.png`: name and icon for installing
- `public/sw.js`: offline support

## Hosting

Static files on Cloudflare's Free plan. There is no Worker script, database or paid add-on, and none should be added.

- Project name: `oddments` (must match `name` in `wrangler.jsonc`)
- Production branch: `main`
- Build command: leave empty
- Deploy command: `npx wrangler deploy`

Saved cards stay in the browser on each device. Card ids must not change, or saved cards are lost.
