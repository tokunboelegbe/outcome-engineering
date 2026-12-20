# EXP-004 scorecard — link / pinned-SHA / cross-reference audit, baseline vs Outcome Engineering
Date: 2026-12-19 (PT). Target: tokunboelegbe/outcome-engineering @ 835b2f04cdd0a4938164e5d97757c89d4fe52439 + https://tokunboelegbe.com/outcomeengineering (+ /agent.txt).
Criteria frozen 1:40:38 PM PT before either run (criteria.md).

| Measure | Baseline (naive link check) | Outcome Engineering rc.5 run |
|---|---|---|
| Scope actually checked | Markdown links in repo .md files only (25 link checks) | C1-C10: 75 unique URLs incl. bare URLs, website agent.txt and JS bundle, commit/blob ids, SHA-256, pinned raw byte equality, tags/releases, prose refs, version statements |
| Confirmed real defects found | 0 | 1: website links to https://twitter.com/toaborr; X API says user "toaborr" not found |
| False positives reported | 0 | 1 raw flag (agent.txt:36 label/commit), caught and dismissed in Verify by reading the wrapped lines |
| Bot-blocked links left unresolved | 1 (429, not investigated) | 0 left unexplained: 3 DOIs confirmed to exist via DOI handle API; Cloudflare 403s recorded as indeterminate, not broken |
| Planted errors caught (challenge, 6 planted) | 3 / 6 | 6 / 6 |
| Wall-clock time | 6.9 s script; about 1 min incl. writing the quick script | about 3 min to first audit output (1:40:53 to about 1:43 PM PT); about 6 min incl. second-method checks and planted-error challenge |
| Acceptance criteria met | No: did not check the website, bare URLs, commits, hashes, tags | Yes: all of C1-C10 checked with evidence |

## Honest reading
- Both approaches: repo markdown links all work. Neither found a broken link inside the repo.
- Only OE caught: the broken X/Twitter link on the website (https://twitter.com/toaborr, account does not exist). It sits in the site-wide JS bundle (footer link, schema.org sameAs, twitter:site meta), which a markdown-link check never opens.
- Only OE checked: pinned commits, blob id, BODY.txt SHA-256, pinned raw files matching git, tags/releases. All passed, so on this repo that extra work added confidence but found no defect.
- Overhead: OE took several times longer than the baseline. On the real target the extra time bought 1 real defect plus verification that pins and hashes are correct.
- OE's own script produced 1 false positive (line-wrapped label). The Verify stage caught it; without that step OE would have reported a wrong defect.
- Limits (declared in criteria): one AI executor, one session, fixed order baseline then OE, not blinded, not randomized, one task, one run. The executor had read parts of the repo during setup, so the baseline may be contaminated. This is a single paired observation, not proof that OE is generally better. Anyone can rerun baseline/baseline_check.sh and oe/oe_audit.py.

## Real issues found (fix candidates)
1. Website (tokunboelegbe.com, shared bundle /assets/index-BY1UPhUy.js): https://twitter.com/toaborr does not exist on X. Also twitter:site meta "@toaborr" and JSON-LD sameAs. Should point to https://x.com/tokunboelegbe.
2. Indeterminate, worth a manual browser check by a human: https://blog.tokunboelegbe.com and https://tokunboelegbe.medium.com (Cloudflare 403 to automated checks).
3. Repo metadata still empty: homepage null, topics [] (checked 1:42 PM PT).
