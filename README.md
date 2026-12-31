# Oddments

A swipeable deck of short idea cards, with deep dives. It installs from Chrome as an app and works offline.
Live at https://oddments.ryancodner.com, served free by GitHub Pages from `main`, folder `/docs`. A push to `main` goes live.

- `docs/index.html`: the app
- `docs/cards.json`: every card and deep dive
- `docs/sw.js`, `docs/manifest.webmanifest`, icons: installing and offline use
- `tools/add_cards.py`: adds new cards and checks the file

## Rules

- Never change or reuse a card id, and never remove a card: saved and seen cards rely on ids.
- Static files only. Nothing that could cost money.
- The repo and app are public. No personal details in cards, code or commits.
- Leave `docs/CNAME` alone.

## Adding cards

Write a list to a file outside the repo, then run `python3 tools/add_cards.py new.json`. It fills in `id` and `added`, and saves nothing if anything is wrong.

```json
[{"topic": "dino", "title": "Short and surprising", "body": "Two to four plain sentences.", "tip": "One line: a twist, or something to try.",
  "src": ["Site name", "https://..."],
  "deep": {"s": [["Heading", "Paragraph"]], "l": [["Site: page title", "https://..."]]}}]
```

Topics: `astro` astronomy, `elec` electronics, `psych` psychology, `demon` demonology, `myth` mythology, `ocean`, `sound`, `myst` unsolved mysteries, `anc` ancient history, `belief` religion and spirituality, `phys` physics, `ozh` Australian history, `ozp` Australian politics, `dino` dinosaurs, `tech` technology, `ai` AI, `wild` surprise topics, `dil` dilemmas.

`wild` is for fields outside the other topics, so readers meet things they never thought to look up: food science, words, maps, insects, weather, colour, knots, sport, architecture, plants, games and so on. Each one also needs `"label"`, the name of its field (24 characters at most), which shows on the card. Keep choosing new fields.

`dil` cards give the reader a choice. They also need `"choices": [["Short label", "The case for it"], ["Other label", "The case for it"]]`, and the app shows both cases once the reader picks. Mix everyday situations with famous thought experiments. The body sets the scene and ends on the choice. Make each side as strong as its best defenders would, at similar length, and never say which is right. The tip adds what a study found or a philosopher argued, with its `src`. Limits: body 215, label 30, case 150. Avoid self-harm, abuse, current party politics and anything graphic.

Skip business as a subject for now.

- `src` is required, and must be a page that was actually found and supports the card. Prefer museums, universities, agencies, journals and good news outlets.
- `deep` is optional: 3 or 4 sections of 30 to 60 words, 2 or 3 sources.
- Limits: title 55 characters, body 265, tip 130. Plain text, no HTML.
- Voice: friendly, plain Australian English, for a curious adult. Own words, never copied from the source.
- Say so when something is debated or uncertain. No clickbait.
- Australian politics: how things work and what happened, taking no side. Religion and Aboriginal culture: respectful, and nothing that isn't meant for outsiders.
- Demonology is folklore and history, not rituals.
- Check existing titles and bodies first, so no fact repeats.
