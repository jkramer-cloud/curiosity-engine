# Text-first update validation

- PASS: 360 legacy plus 320 new = 680
- PASS: All legacy fixture records retained exactly
- PASS: 80 mock career profiles preserved
- PASS: Eight families mapped to Practical Knowledge
- PASS: Correct review banner
- PASS: Individual image tried before fallback
- PASS: Missing artwork rewrites to category hero
- PASS: Fallback alt text updated
- PASS: Three paragraphs displayed
- PASS: Draft-specific review notice
- PASS: Cached failed path uses thumbnail fallback
- PASS: No uncaught JS errors in simulated fixture
- PASS: Already merged catalog does not duplicate articles

Chromium inlined fixture used 360 synthetic legacy records, actual new 320 articles, mocked XMLHttpRequest and simulated image errors. Hosted/network loading could not be tested (administrator blocked loopback navigation); no full app or Chromebook test. Repository read-only inspection verified 360 records, 80 career profiles, no pk- IDs, and all 16 fallback asset paths in the existing manifest. Catalog blob SHA: 67e2ec57f513904b8dd97901b2c7160f512ffc86. No actual GitHub writes. All articles remain unapproved drafts.
