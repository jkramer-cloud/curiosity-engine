# Expansion 20 validation

- Live Expansion 15 catalog, manifest, and HTML matched recovered baseline by Git blob SHA.
- All baseline manifest hashes verified.
- All 240 existing article records preserved; 60 new profiles; 300 unique IDs, normalized titles and exact normalized bodies.
- All 600 WebPs decoded and dimensions verified; all 120 new images have unique SHA-256 hashes.
- All related article IDs resolve.
- Independent factual, editorial, credential and illustration review remains pending.
- Node syntax checks passed for browser catalog and inline JavaScript.
- Offline Chromium test (inline catalog, no external navigation) passed: 60 Career Explorer cards, occupation search, expandable career details, correct hero path, mini reader 400 WPM limit and playback; no JavaScript page errors.
- Full navigation and network/image loading in the deployed site not tested: environment blocked navigation. All local image bytes independently decoded.
