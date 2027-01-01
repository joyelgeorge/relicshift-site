# relicshift.com

The RelicShift website. `site/` is exactly what is served on relicshift.com, from Firebase Hosting
(project `joyelgeorge-hub`, hosting site `relicshift`). Deploy from a computer signed in to the Firebase CLI:
`firebase deploy --only hosting` in this folder. Nothing deploys automatically.

## Pages
- `/` home: a scroll-driven 3D film, one glass device per product (WebGL, three.js), with a calm fallback for reduced motion and older devices
- `/products/` all products, each led by a moving preview of its interface
- one page per product, with its plans (Pro is sold through Gumroad; a Free plan where a free version can be installed)
- `/guides/` GST guides, one page per Markdown file in `src/guides/` (copied from the marketing articles)
- `/privacy/` website privacy, plus `/privacy/headerglass.html` and `/privacy/tabsure.html` for the Edge extensions (hand-written, kept as they are)

## Rebuilding `site/`
1. Bundle the 3D module (three.js, MIT; licence in `site/assets/three-LICENSE.txt`):
   `npm i three@0.188.0 esbuild` then
   `npx esbuild src/stage.js --bundle --format=esm --minify --target=es2020 --legal-comments=eof --outfile=site/assets/stage.js`
2. `python3 -I src/tools/relief.py` (needs Pillow and NumPy) draws `site/assets/relic-1.jpg`, the old web behind the frosted glass.
3. `python3 -m pip install markdown`, then `python3 -I src/build_live.py` writes the HTML, CSS and JS into `site/`.
   Optional visit counting: `python3 -I src/build_live.py --analytics=TOKEN` adds the Cloudflare Web Analytics beacon
   (cookie-free) with that site token, and the privacy page then describes it.

Text and prices live in `src/products_data.py` and `src/pages_data.py`.
