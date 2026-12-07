# Curiosity Engine — Expansion 15 editorial review build

240 illustrated article drafts (180 preserved + 60 added); 480 WebP images. All articles remain pending final editorial approval. AI-generated art is conceptual and not documentary photography. Do not deploy to students or the public until editorial, factual, cultural and artwork reviews are complete. The review label is not access control.

## Repository layout

- `index.html`: existing standalone discovery interface, Back to PlayForge navigation, optional mini speed reader (100–400 WPM), full reader link, bookmarks and Curiosity Passport. Unchanged from Expansion 10.
- `data/catalog.js`: full browser-ready 240-article catalog.
- `data/catalog.json`: equivalent machine-readable catalog.
- `data/batches/`: five Founders batches and 15 weekly batches.
- `assets/heroes/` and `assets/thumbnails/`: 240 WebPs in each folder.
- `data/manifest.json`: file hashes and article/asset totals.
- `rebuild_catalog.py`: existing maintenance utility; not needed for this update.

## Update from Expansion 10

1. In `jkramer-cloud/curiosity-engine`, upload the 60 new images from `assets/heroes/` into the existing `assets/heroes/` folder.
2. Upload the 60 new images from `assets/thumbnails/` into the existing `assets/thumbnails/` folder.
3. Upload `weekly-011.json` through `weekly-015.json` to `data/batches/`.
4. Replace `catalog.js`, `catalog.json` and `manifest.json` inside `data/`.
5. Replace `README.md` and `VALIDATION.md` at the repository root.

Keep every existing file not included in this update. No manual edits, script execution, index replacement or main PlayForge repository update are required. The existing interface already supports the new catalog and the speed reader. All 60 added articles are searchable; the existing New this week filter displays the latest release round (Expansion 15, 12 articles). The first four new batches are available in All articles and subject shelves.

The combined update contains 130 files (60 heroes + 60 thumbnails + 5 batches + 3 catalog/manifest files + 2 docs). The separate uploads stay below the 100-file browser limit.

## Testing

After upload, refresh Curiosity Engine and verify the displayed total of 240, open an Expansion 15 article, check its illustration, and open Speed read. The existing local progress is preserved because original article IDs and application storage keys are unchanged. Back up Passport progress before any deployment changes. Final review is still necessary; no approval or publication is implied by this package.
