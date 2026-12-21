# IDEXA360

A responsive static site with Azure Functions for campaign redirects and contact delivery. [View the GitHub Pages preview](https://robertjackson-engage.github.io/idexa360-preview/). Only the built site is published from gh-pages. See [REVIEW.md](REVIEW.md) for catalog sources and items to confirm before launch.

## Production

See [LAUNCH.md](LAUNCH.md) for the Azure build, redirect map, measurement, WordPress mail dependency, verification, cutover and rollback. The design preview and the indexable release are separate builds.

## Run

From this folder with Python 3.10 or newer, run

```sh
python3 build.py
python3 verify.py
python3 -m http.server 8608 --bind 127.0.0.1 --directory dist
```

Open [the preview](http://127.0.0.1:8608/). The generated dist directory is replaced during builds. Edit catalog.py for listings, package labels and prices. Edit care.py for treatment education, headlines and medical sources. Edit build.py for the menu, visit copy and layouts. CSS and interaction behavior are in assets. No server credentials, API keys or remote build dependencies are needed.

For a single-file review copy, run `python3 portable.py IDEXA360-Preview.html` after building. It contains all generated pages and assets. External links still require internet access.

## Design and validation

The site uses the current IDEXA360 mark and hiking image, original generated lifestyle photography, self-hosted DM Sans with its OFL license and inline SVG icons. All photography is illustrative. The design uses white backgrounds, deep green typography, a pale green process section and lime calls to action.

The dependency-free checks validate local links and anchors, category membership, listed prices, page structure, preview indexing and permitted outgoing hosts. The local browser pass covered mobile and desktop layouts, menu and keyboard dismissal, category filters, search and its empty state, detail pages, and FAQ toggles.
