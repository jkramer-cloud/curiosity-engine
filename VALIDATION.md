# Expansions 21–25 — validation

## Baseline and files

- Read-only GitHub blob hashes verified for live `index.html`, `data/catalog.json`, `data/catalog.js`, `data/manifest.json`, and `rebuild_catalog.py`; all matched the recovered Phase 12/300-article baseline.
- All 300 original article records retained unchanged and all prior batches and artwork checked against the Phase 12 manifest.
- Five source staging archives passed ZIP integrity tests.
- 360 unique IDs, normalized titles, and normalized article bodies; 60 newly added records, 14,844 words; 20 new career profiles.
- All 720 WebP files decoded with expected dimensions, unique paths and unique SHA-256 hashes; 120 newly added assets.
- All 180 new related-article references resolve and are not self-references.
- Existing rebuild script completed successfully; regenerated catalog JSON and JS from all 30 batches. Node syntax checks passed for catalog JS and inline scripts.

## Offline Chromium integration checks

- PASS: All 80 career profiles have valid interest associations, including 20 new profiles
- PASS: Forward-compatible mapping accepts valid codes and rejects malformed codes
- PASS: New career metadata contributes to matching score and explanation
- PASS: Career Explorer displays all 80 profiles with pagination
- PASS: New career searchable and expandable career details present
- PASS: Mini speed reader available on new content, 400 WPM cap preserved
- PASS: New article rating, bookmark and read mark included in full-profile snapshot
- PASS: Personalized career suggestions still diverse, unique and exclude military profiles
- PASS: Interest dashboard remains available
- PASS: New article search cache and related-discovery lookup work
- PASS: No uncaught JavaScript page errors during test

The browser harness used the real expanded catalog inlined in the HTML and simulated localStorage. These are 11 targeted checks for this update; the prior 100 Phase 12 checks were not all rerun. Live deployment, real browser persistence and actual Chromebook performance remain untested. Editorial, factual, occupational credential, cultural and artwork reviews remain pending. Existing `rebuild_catalog.py` 1000-article cap retained. No GitHub writes performed.
