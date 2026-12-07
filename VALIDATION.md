# Expansion 15 validation

- Expansion 10 baseline verified against its manifest (382 hashed files); recovered index and catalog Git blob SHAs matched live repository.
- All 180 baseline article objects retained unchanged.
- 60 new article records across five batches; 240 unique IDs, normalized titles and exact normalized bodies.
- All 480 referenced WebPs decoded and dimensions checked; 120 newly added WebPs have distinct SHA-256 hashes.
- All related article references resolve.
- Existing application and mini speed reader unchanged.
- Independent factual, editorial, cultural and image review remains pending.
- Existing inline application scripts and replacement catalog.js passed Node.js syntax checks. JS catalog payload exactly matches catalog.json.
- Interactive browser smoke test blocked by environment navigation policy; live deployment and Chromebook testing not performed.
