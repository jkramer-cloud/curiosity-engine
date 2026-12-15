# Curiosity Engine: Everyday Curiosity

**Articles 321–520 · 200 short reads · Editorial review, text only**

These are curiosity articles, not worksheets. The old life-skills roadmap is a separate idea for optional activities later. This release has five new subjects under **Everyday Curiosity**: Everyday Food and Materials, Weird Tech and Clever Machines, Hidden Systems We Use, Mysteries Close to Home, and Human Senses and Everyday Physics.

## Review first

Open `REVIEW/Read-the-200-articles.html` in a browser. It works offline for reading and searching; cited source links require internet. Each title opens a short article with a source and a note about what it supports. The 10 JSON batches in `REVIEW/batches/` are for editing or review, not upload.

## Install the text update after review

1. Extract this ZIP. Back up your repository’s current `data/catalog.js` or check that it matches the source revision listed in `REVIEW/build-checks.json`.
2. From the Curiosity Engine **repository root**, upload the `data` folder that is inside `UPLOAD`. Commit the replacement `data/catalog.js` at the existing path. If you're already inside the `data` folder on GitHub, upload **only** `catalog.js` instead. Don't upload a ZIP, `UPLOAD`, or `REVIEW` folder to the repo.
3. Keep `data/catalog.json`, `index.html`, and all artwork you already uploaded. This replacement preserves both existing article sets and IDs. If `catalog.js` has changed since the source revision, merge rather than overwrite.
4. After publishing the revision yourself, refresh Curiosity Engine and open **Everyday Curiosity**. The standalone site should have 880 articles (360 original + 320 earlier practical articles + 200 new). The PlayForge home page may read a separate catalog and is not changed by this package.

## Artwork is a separate update

No article-specific WebPs are included. The new stories use existing category art until their images are added. `REVIEW/artwork-manifest.json` holds the exact filenames and locations for the next pass: `practical-321-400` (80), `practical-401-480` (80), and `practical-481-520` (40), all under `assets/article-art/`. Use one 1280×720 WebP per article for both card and reading view. Nothing needs to be removed from the preceding illustration folders.

## Review status

The build checks exact new IDs, titles, source fields, filenames, and existing-article preservation. Similar titles and explanations were flagged for editorial review against both existing sets and against the new batch. A source is linked for each story's main mechanism or context; this is not a claim-by-claim independent review or approval for publication. No repository files have been pushed or published.
