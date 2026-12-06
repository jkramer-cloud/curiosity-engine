# Curiosity Engine — Expansion 10 editorial release candidate

**Status: 180 illustrated development articles, all pending final editorial and image approval. Do not deploy this build to students or a public Pages site until review is complete.** A private GitHub repository can be used for staging; GitHub Pages visibility depends on account/repository settings. The private-review label is not access control.

## Repository layout

- `index.html`: standalone discovery app, with visible Back to PlayForge navigation.
- `data/catalog.js`: browser-loadable article catalog, no fetch required for local testing.
- `data/catalog.json`: equivalent machine-readable catalog, including educational ad teasers.
- `data/batches/`: five preserved Founders batches plus weekly-001.json through weekly-010.json.
- `assets/heroes/` and `assets/thumbnails/`: 360 individual WebP assets.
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

## Expansion 04 — 2026-12-05

12 illustrated development drafts (release round 9), 108 total. This begins the next upload cycle, Expansions 04–10. Stage new files locally until the seven-expansion cumulative handoff; the Expansion 04 incremental ZIP assumes Expansions 01–03 are already installed. Upload hero and thumbnail files separately (84 each after seven rounds), batch JSON files next, and updated catalog files last. All previous articles and artwork remain intact. No application or main PlayForge changes. Final review remains pending; mechanism and historical illustrations are conceptual.

## Expansion 05 — 2026-12-05

12 illustrated development drafts (release round 10), 120 total. This is the second round of the Expansions 04–10 upload cycle. The cumulative 04–05 staging ZIP assumes the 96-article baseline; no upload is required until Expansion 10. Preserve all earlier assets and batches. Upload images in separate hero and thumbnail groups (maximum 90 files each), batches next, and updated catalog/manifest last. The mini speed reader (100–400 WPM, default 200) and copy/standalone reader integration remain deferred to Expansion 10; no application code changes in this round. All new material is pending final review.

## Expansion 06 — 2026-12-05

12 new illustrated development drafts (release round 11), 132 total. The combined Expansions 04–06 staging ZIP contains 80 files and assumes the 96-article baseline. No upload is needed until Expansion 10; the seven-expansion handoff will be grouped under 90 files per upload. Upload hero and thumbnail assets before batches and catalog/manifest replacements. All earlier records and images preserved. Speed reader (100–400 WPM, default 200) and application changes deferred to Expansion 10. Final editorial and artwork review remains pending.

## Expansion 07 — 2026-12-05

12 new illustrated development drafts (release round 12), 144 total. Combined Expansions 04–07 staging ZIP assumes the 96-article baseline. It contains 105 files across separate destination folders: 48 heroes, 48 thumbnails, four batches, three catalog/manifest files and two documentation files. No upload needed until Expansion 10. Use separate upload groups of at most 90 files, artwork before batch and catalog files. Speed reader (100–400 WPM, default 200) remains deferred to Expansion 10. Final editorial and artwork review pending.

## Expansion 08 — 2026-12-05

12 new illustrated development drafts (release round 13), 156 total. Cumulative Expansions 04–08 assumes the 96-article baseline. Contains 130 files: 60 heroes, 60 thumbnails, five batches, three catalog/manifest files and two documentation files. No upload needed until Expansion 10. Upload each destination folder separately (at most 90 files per group), images and batches before catalog replacements. Mini speed reader remains deferred to Expansion 10 (100–400 WPM, default 200). All records remain subject to final editorial and artwork review. Comet artwork requires correction before student release.

## Expansion 09 — 2026-12-05

12 new illustrated development drafts (release round 14), 168 total. Cumulative Expansions 04–09 assumes the 96-article baseline. Contains 155 files: 72 heroes, 72 thumbnails, six batches, three catalog/manifest files and two documentation files. No upload needed until Expansion 10. Use separate groups of no more than 90 files; artwork and batches before catalog replacement. All existing records and artwork preserved. The speed reader remains deferred to Expansion 10 (100–400 WPM, default 200). Final independent editorial and illustration review pending.

## Expansion 10 — 2026-12-05

12 new illustrated development drafts (release round 15); 180 total, 360 WebP images. The cumulative Expansions 04–10 update assumes the 96-article baseline (Founders plus Expansions 01–03). It has 181 files in the existing repository layout; do not select all files at once in the GitHub browser uploader. Extract and upload each destination group separately:

1. `assets/heroes/`: 84 new files.
2. `assets/thumbnails/`: 84 new files.
3. `data/batches/`: seven new JSON files (`weekly-004.json` through `weekly-010.json`).
4. Root: updated `index.html`, `README.md` and `VALIDATION.md` (three files).
5. `data/`: replace `catalog.json`, `catalog.js`, and `manifest.json` (three files) last, after all new assets and batches exist.

Keep prior files. Do not delete folders or re-upload unchanged artwork. No changes to the main PlayForge repository or the A.S.C.E.N.D.A.N.T. repository are needed. If your repository is not yet at 96 articles, apply Expansions 01–03 first.

### Optional mini speed reader

Every article now includes Speed read, Copy article and Open full speed reader. The built-in reader starts at 200 WPM on first use, with a hard range of 100–400 WPM (25 WPM steps). Preferences are stored locally with the original storage namespace. It displays one word at a time, with a fixed focus letter, punctuation and paragraph pauses, play/pause, five-word skip/rewind, restart, progress, expanded modal and keyboard controls. Space toggles play/pause when focus is not on another control; arrow keys skip five words except while adjusting the speed slider; Escape returns to the article. Leaving the tab pauses playback. Nothing is automatically marked as read.

Copy article copies the title and two body paragraphs; if clipboard permission fails, a selected text field enables manual copying. The full-reader link opens A.S.C.E.N.D.A.N.T. Reader in a new tab. Its current source accepts pasted text in Your Reading Text; paste there manually. Automatic transfer is not implemented and that separate repository was not modified. The optional reader is practice, not evidence of comprehension. No extra speed achievements, grades, accounts or telemetry.

### Review status

All 180 articles are development drafts with editorial approval pending. Core new explanations were screened against retrieved source excerpts; this is not a full independent claim audit. Technical and historical illustrations are conceptual. Exoplanet scale, ISBN artwork, modern gyro sensor details and anamorphic geometry have extra review holds. Preserve all existing holds. Local browser fixture testing used inline assets and simulated storage; hosted GitHub Pages, real clipboard and Chromebook persistence remain untested.
