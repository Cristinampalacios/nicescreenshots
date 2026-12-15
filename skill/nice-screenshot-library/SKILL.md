---
name: nice-screenshot-library
description: Use when someone needs screenshots, storyboards or footage for a NiCE / NiCE CXone / NiCE Cognigy demo video, deck or one-pager. Finds ready-made screenshots (hero shots, page sections, product imagery, Cognigy UI) in the nice-screenshot-library git repo and lays them out as a shot list.
---
# NiCE screenshot library

A repo of ~2,000 screenshots from public nice.com and docs.cognigy.com (captured 2026-12-07), built for demo videos.

## Get the repo
If it is not already in the session, attach it with add_repo (owner/repo recorded in README), or `git clone` it. Large files are Git LFS: run `git lfs pull` (optionally `--include="assets/03-*"` for one category).

## Find shots
`python3 scripts/find_shots.py <keywords> [--kind hero|section|site-image|cognigy-ui|fullpage] [--category 03] [--limit 25]`
or read `catalog.csv` / `catalog.json` (path, category, page, kind, width, height, source URL, caption). `index.html` is a visual contact sheet.

Categories: 01 platform, 02 AI agents/agentic AI, 03 Copilot & agent assist, 04 workforce engagement & quality, 05 analytics & VoC, 06 routing/voice/digital, 07 integrations, 08 solutions by outcome, 09 industries, 10 proof & company, 11 Cognigy product UI.

## Pick the right file
- Opener / title card: kind `hero` (1920x1080).
- Scroll/pan shot: kind `fullpage`.
- One feature: kind `section` (tab states included).
- Clean product visuals without site header: `site-image` and `cognigy-ui`.

## Output
Give a shot list: order, file path, on-screen duration, suggested motion (zoom/pan/highlight), voiceover line. Open key images (Read) before choosing to confirm they show what the caption claims. Crop NiCE site header/promo banner on website captures.

## Rules
- Public-source material only; internal decks are not in the library. Confirm with marketing before external publication.
- No live CXone Agent Workspace/Supervisor UI in the library; say so and offer a Concept view or ask for a demo recording (see nice-screen-library skill).
- Use current names: NiCE CXone, NiCE Cognigy, Copilot for Agents.
