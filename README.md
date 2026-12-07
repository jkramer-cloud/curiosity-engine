# Curiosity Engine — Expansions 21–25 update only

This cumulative update adds 60 articles, 60 original illustrations (120 WebP files), and 20 career profiles to the 300-article Phase 12 personalization baseline. Total: 360 articles, 720 WebPs, 80 structured career profiles.

## Manual GitHub upload

Extract this archive. In https://github.com/jkramer-cloud/curiosity-engine upload the following groups in order, keeping all other files:

1. `assets/heroes/`: 60 new WebPs.
2. `assets/thumbnails/`: 60 new WebPs.
3. `data/batches/`: five weekly JSON files (021–025).
4. `data/`: replace `catalog.json`, `catalog.js`, `manifest.json`.
5. Repository root: replace `index.html`, `README.md`, `VALIDATION.md`.

Each group is under 100 files. No other repository needs updating. Keep `rebuild_catalog.py` and all existing artwork and batches. No script execution or manual code changes are required. GitHub was read only; no commits were created.

## Personalization compatibility

All twelve phases are retained. The existing 60 career associations are unchanged. A validated metadata fallback now reads `career_details.interest_areas` for new profiles, so future career articles can use the same metadata without a manual map edit. Interest associations are informal exploration cues, not aptitude or eligibility judgments. Military profiles remain browsable and are excluded from targeted career suggestions. The original 1000-article rebuild cap remains unchanged; revisit catalog architecture before reaching that limit. New this week retains the existing latest-release-round behavior (12 articles from Expansion 25); all 60 new articles are searchable.

## Review status

Editorial review build; all articles remain pending independent factual/editorial review and applicable occupational, cultural, and artwork review. No earnings estimates added. Conceptual AI illustrations are not documentary or safety-training references. Local profile data and backups remain unencrypted, with no automatic sync. Actual Chromebook performance, live-site loading, and real-session storage persistence remain untested. See VALIDATION.md.
