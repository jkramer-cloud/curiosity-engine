# Curiosity Engine — Expansion 03 editorial release candidate

**Status: 96 illustrated development articles, all pending final editorial and image approval. Do not deploy this build to students or a public Pages site until review is complete.** A private GitHub repository can be used for staging; GitHub Pages visibility depends on account/repository settings. The private-review label is not access control.

## Repository layout

- `index.html`: standalone discovery app, with visible Back to PlayForge navigation.
- `data/catalog.js`: browser-loadable article catalog, no fetch required for local testing.
- `data/catalog.json`: equivalent machine-readable catalog, including educational ad teasers.
- `data/batches/`: five preserved Founders batches plus weekly-001.json through weekly-003.json.
- `assets/heroes/` and `assets/thumbnails/`: 192 individual WebP assets.
- `data/manifest.json`: counts and SHA-256 hashes.
- `rebuild_catalog.py`: local validation utility; future weekly updates can be delivered as complete replacement catalog files plus new batches/assets so manual editing is not necessary.

## Local testing / staging

Extract the ZIP. Open index.html, or run `python -m http.server 8000` in the extracted folder and visit http://localhost:8000. Review each article's sources, factual claims, artwork and editorial flags. The artwork is AI-generated, not documentary photography. The folktale image needs a higher-resolution replacement; sign-language art is conceptual. Prior source gaps remain flagged. There are no user accounts or network-based progress tracking; browser storage is origin-specific. Export/import the Passport JSON to move between devices or previews.

## Later deployment (only after approval)

Proposed repository: `curiosity-engine` under `jkramer-cloud`. Proposed GitHub Pages URL: `https://jkramer-cloud.github.io/curiosity-engine/`. You control creation, uploads and publication. Phase 6 has not approved any article or published anything. Do not turn on Pages for student access until a reviewed release package is prepared.

## Weekly growth

The Founders IDs and original rounds remain stable. New weekly batches must use a new release_round (6, 7, …), unique IDs and new asset paths. Do not remove or overwrite previous approved work. Run the validator to check duplicate IDs/titles/exact bodies, required metadata, image headers and the 1,000-article cap. The utility does not establish factual accuracy, editorial approval or semantic uniqueness. Weekly releases should include source and image review; approved content only in the student release. Educational ads are deferred; `ad_teaser` and `?article=ID` support eventual deep linking.

## Expansion 01 — 2026-12-05

12 illustrated development drafts added (release round 6). All 60 original records and 120 original image assets are unchanged. No change to the app or main PlayForge repository is necessary. New material remains pending editorial approval; image panels are generated conceptual illustrations.

## Expansion 02 — 2026-12-05

12 new illustrated development drafts (release round 7), 84 total. This cumulative update includes Expansions 01 and 02 for a repository still on the 60-article Founders baseline. No main PlayForge update is required. Upload new artwork first, batches next, then the catalog and manifest files. All original content and prior expansion files remain unchanged. Review flags remain in force. The Mars artwork is conceptual and needs replacement before student release.

## Expansion 03 — 2026-12-05

12 illustrated development drafts (release round 8), 96 total. The combined Expansions 01–03 update contains 80 files for a repository on the original 60-article Founders baseline. Upload to curiosity-engine only: assets/heroes (36 files), assets/thumbnails (36), data/batches (3), data/catalog.json, data/catalog.js, data/manifest.json (3), then README.md and VALIDATION.md (2). Upload images and batch files before replacing catalogs; no homepage or index.html change. No article is approved for student publication.
