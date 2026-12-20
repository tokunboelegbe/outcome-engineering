# EXP-004 baseline (naive pass) — conclusion
Run: 2026-12-19 1:40:42–1:40:49 PM PT. Script runtime 6.9 s (baseline_output.txt). Script: baseline_check.sh.

What it did: pulled every markdown link ](...) from the repo's .md files and checked it.
- 16 repo-relative links: all exist.
- 9 external markdown links: 8 returned HTTP 200; 1 (support.google.com Gemini guide) returned 429 (rate-limited) — not investigated further.
- Not checked: bare URLs (e.g. all of REFERENCES.md), LICENSE URLs, website agent.txt, website human page/JS bundle, commit SHAs, blob ids, published SHA-256, pinned raw-file byte equality, tags/releases, prose file references, version/status statements.

Baseline claim: "No broken links found." (true for what it checked, but it checked only markdown links in the repo.)
Confirmed real defects reported by baseline: 0.
