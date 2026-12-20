# EXP-004 Outcome Engineering run (v0.1.1-rc.5 @ 835b2f0) — stage log
Started 1:40:53 PM PT.

1. **Understand** — Purpose: produce public, reproducible evidence about whether OE changes audit quality vs a quick check. Success = every criterion C1–C10 checked with recorded evidence, findings confirmed by a second method. Risk: low (read-only public data).
2. **Discover** — Inventoried reference types before checking: markdown links, bare URLs, LICENSE URLs, website agent.txt pinned raw URLs, human page static HTML + JS bundle links, 40-hex commit ids, 40-hex blob ids, 64-hex SHA-256, prose file mentions, tag/release statements. Found the human page is a JS app, so its links live in app.js, not the HTML.
3. **Plan** — Criteria frozen at 1:40:38 PM PT (criteria.md, sha256 recorded) before the baseline ran. Plan: automated audit script (oe_audit.py), second-method confirmation (curl with browser UA, DOI handle API, git, GitHub API, X API), planted-error challenge.
4. **Execute** — oe_audit.py: 75 unique URLs checked; 16 relative links; 0 anchors present; all commit/blob ids resolved; 19 pinned raw URLs from agent.txt + bundle lists byte-identical to git; BODY.txt SHA-256 matches and BODY.txt equals normalized SKILL.md; 0 missing prose references. Raw output: oe_audit_output.txt (9 raw findings).
5. **Verify (separate checks)** — oe/verify/second_method_http.txt and github_and_site_checks.txt.
   - 3 DOI 403s: DOI handle API says all 3 DOIs exist (responseCode 1) -> not broken (bot blocking).
   - blog.tokunboelegbe.com, tokunboelegbe.medium.com: Cloudflare "Attention Required" 403 -> INDETERMINATE, not counted as broken.
   - lovable.dev 403 -> indeterminate; support.google.com 429 -> indeterminate (baseline run earlier got 200 for it).
   - lovable.cloud root 404 -> backend base URL constant, not a clickable link -> not a defect.
   - twitter.com/toaborr: HTTP 200 (X serves its app shell for any handle), but X API lookup: "Could not find user with usernames: [toaborr]" -> CONFIRMED broken link. Appears in site footer link, JSON-LD sameAs, and twitter:site meta of the shared site bundle.
   - C4 raw flag on agent.txt:36 -> FALSE POSITIVE: the label wraps across lines ("v0.1.1-rc.2 commit" / "4916781...; v0.1.1-rc.4 commit").
6. **Evaluate** — 1 confirmed real defect (broken X link on the website). Everything else checked passed or is indeterminate due to bot blocking. Repo links, pins and hashes are clean.
7. **Challenge (planted errors)** — Copied snapshot to oe/planted and planted 6 errors (oe/planted_diff.txt): 2 missing relative links, 1 external 404, 1 nonexistent commit in repo doc, 1 nonexistent commit in agent.txt, 1 altered BODY.txt SHA-256. OE audit caught 6/6 (planted_audit_output.txt). The same baseline script on the planted copy caught 3/6 (the 2 missing relative links and the 404); it missed both bad commits and the bad hash (baseline/baseline_on_planted_output.txt).
