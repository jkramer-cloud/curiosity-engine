# Curiosity Engine — Phase 6 editorial release candidate

**Status: 60 illustrated development articles, all pending final editorial and image approval. Do not deploy this build to students or a public Pages site until review is complete.** A private GitHub repository can be used for staging; GitHub Pages visibility depends on account/repository settings. The private-review label is not access control.

## Repository layout

- `index.html`: standalone discovery app, with visible Back to PlayForge navigation.
- `data/catalog.js`: browser-loadable article catalog, no fetch required for local testing.
- `data/catalog.json`: equivalent machine-readable catalog, including educational ad teasers.
- `data/batches/`: five preserved Founders batches.
- `assets/heroes/` and `assets/thumbnails/`: 120 individual WebP assets.
- `data/manifest.json`: counts and SHA-256 hashes.
- `rebuild_catalog.py`: local validation utility; future weekly updates can be delivered as complete replacement catalog files plus new batches/assets so manual editing is not necessary.

## Local testing / staging

Extract the ZIP. Open index.html, or run `python -m http.server 8000` in the extracted folder and visit http://localhost:8000. Review each article's sources, factual claims, artwork and editorial flags. The artwork is AI-generated, not documentary photography. The folktale image needs a higher-resolution replacement; sign-language art is conceptual. Prior source gaps remain flagged. There are no user accounts or network-based progress tracking; browser storage is origin-specific. Export/import the Passport JSON to move between devices or previews.

## Later deployment (only after approval)

Proposed repository: `curiosity-engine` under `jkramer-cloud`. Proposed GitHub Pages URL: `https://jkramer-cloud.github.io/curiosity-engine/`. You control creation, uploads and publication. Phase 6 has not approved any article or published anything. Do not turn on Pages for student access until a reviewed release package is prepared.

## Weekly growth

The Founders IDs and original rounds remain stable. New weekly batches must use a new release_round (6, 7, …), unique IDs and new asset paths. Do not remove or overwrite previous approved work. Run the validator to check duplicate IDs/titles/exact bodies, required metadata, image headers and the 1,000-article cap. The utility does not establish factual accuracy, editorial approval or semantic uniqueness. Weekly releases should include source and image review; approved content only in the student release. Educational ads are deferred; `ad_teaser` and `?article=ID` support eventual deep linking.
