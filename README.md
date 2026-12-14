# Curiosity Engine — Practical Knowledge text-first update

## Install in the existing Curiosity Engine repository

Target: https://github.com/jkramer-cloud/curiosity-engine (not the PlayForge homepage repository).

1. Extract the downloaded ZIP. Open `UPLOAD`.
2. In the existing Curiosity Engine repository root, choose Add file → Upload files. Drag the `data` folder and `rebuild_catalog.py` from `UPLOAD` into the upload area. Verify that the paths begin `data/` (not `UPLOAD/data/`). Commit to the repository's usual publishing branch after editorial review.
3. **Keep the existing `data/catalog.json`, `data/manifest.json`, `index.html`, all previous `data/batches/` records and all existing artwork. Do not delete or replace any of them.** This update replaces `data/catalog.js` and `rebuild_catalog.py` only; the other files are additions. GitHub does not require running a script for this update.
4. When the site has deployed, hard refresh Curiosity Engine. Expected standalone count: 680 drafts (360 existing + 320 Practical Knowledge); select the Practical Knowledge interest and the eight subject families. Test opening one older article, a career profile, and a new article. A temporary existing topic image should appear for new articles without their own art.

## How it works and limitations

The live source catalog was inspected read-only. It currently contains 360 records and 80 career profiles. Its full raw bytes could not be transferred into the working container, so the replacement classic `data/catalog.js` loads the existing same-origin `data/catalog.json` synchronously, then merges all 320 embedded new records without replacing the old JSON file. The standalone app receives the combined list before its existing code initializes. A failed legacy load shows an explicit error; it does not silently show only the new collection. Duplicate IDs and normalized titles are guarded. The 320 article bodies, titles, IDs, and planned artwork filenames are unchanged from Batch 9; the adapter maps the eight categories to selectable subject families, and preserves the original family as `collection_family`. Existing topic images are temporary, not custom art for the new articles. Upload individual WebP files at the exact paths in `data/practical-knowledge-manifest.json`; reload the standalone app to see them. There are no new WebP assets in this package. The 26 provisional illustrations are held separately in the recovery checkpoint.

The existing static `data/catalog.json` and `data/manifest.json` still describe the legacy catalog after this manual upload. Thus external consumers (including the PlayForge homepage Curiosity blade) that read `catalog.json` will not yet list the new articles. The included replacement maintenance builder supports text-first batches and can generate a consolidated static catalog on a future maintenance pass, but is not needed to install this standalone update. The 1,000-article cap is retained. No scripts need to be run for this upload.

The 320 records are development drafts, not independently fact-checked or approved for student publication. Existing review holds are preserved. Sources are identified as research leads. Review before public deployment: preview labels are not access controls. No repository writes or deployment were performed by ChatGPT. The local Chromium fixture used mocked network/data for the original 360 and simulated image errors; live same-origin loading, full app regression, and Chromebook testing remain unverified. See the validation report.
