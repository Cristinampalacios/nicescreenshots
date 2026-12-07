# NiCE solution screenshot library (for demo videos)

2036 assets from **public** NiCE sources (captured 2026-12-07). Open `index.html` for a searchable contact sheet; `catalog.csv` / `catalog.json` list every file with category, page, kind, size, source URL and caption.

## Layout
`assets/<category>/<page>/` holds, per nice.com page:
- `00-hero-1920x1080.png` - above-the-fold hero (video-ready 16:9)
- `01-fullpage.png` - full-page scroll capture (pan/scroll shots)
- `sections/` - each content block (and each tab state) at page width
- `site-images/` - product/UI/graphic images hosted on the page, original resolution

`assets/11-cognigy-product-ui/` - real Cognigy platform UI screenshots from docs.cognigy.com (agent designer, simulator, insights, live agent...), with alt-text captions in `manifest.json`.

## Categories
- `01-platform-cxone-mpower` - 230 assets
- `02-ai-agents-and-agentic-ai` - 264 assets
- `03-copilot-and-agent-assist` - 101 assets
- `04-workforce-engagement-and-quality` - 273 assets
- `05-analytics-and-voice-of-customer` - 92 assets
- `06-routing-voice-and-digital` - 162 assets
- `07-integrations-and-developer` - 103 assets
- `08-solutions-by-outcome` - 202 assets
- `09-industries` - 221 assets
- `10-proof-and-company` - 137 assets
- `11-cognigy-product-ui` - 251 assets

Kinds: {'hero': 120, 'fullpage': 122, 'section': 766, 'site-image': 777, 'cognigy-ui': 251}

## Notes
- Source: public nice.com + docs.cognigy.com only. Internal-only decks (Highspot/SharePoint) were not used; they are marked Internal Use Only.
- Marketing-site captures include NiCE's site header and sometimes a promo banner; crop for video, or use `site-images/` and Cognigy UI for clean product visuals.
- Not captured: developer.niceincontact.com (blocked in the capture environment); live CXone Agent/Supervisor workspace UI (needs demo recordings, not public pages).
- NiCE-owned imagery: use for internal/sales demos; confirm with marketing before external publication.
