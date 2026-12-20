# EXP-004 acceptance criteria (written and frozen BEFORE either run)
Frozen at: see criteria.sha256 timestamp below. Task: audit every link, pinned commit/SHA and cross-reference in
tokunboelegbe/outcome-engineering at 835b2f04cdd0a4938164e5d97757c89d4fe52439 (main, v0.1.1-rc.5) and on the live
website https://tokunboelegbe.com/outcomeengineering (human page) and /outcomeengineering/agent.txt (agent page).

Inputs are frozen snapshots in snapshot/ (repo via git archive of 835b2f0; website fetched 2026-12-19 ~1:40 PM PT).

## Deliverable expected from each approach
A findings list: each finding = source file:line, the reference, the problem, and the evidence (HTTP status,
missing path, mismatched hash, etc.). Plus a statement of what was checked and what was not.

## Checks (observable pass/fail)
- C1 External links: every http(s) URL in repo files resolves (final status 2xx/3xx). 404/410 = FAIL. 401/403/405/429/5xx
  or timeout = INDETERMINATE (not a pass; re-check with another method).
- C2 Repo-relative links: every markdown link target that is not a URL or anchor exists at 835b2f0, relative to the
  linking file's folder. Missing = FAIL.
- C3 Anchors: every #fragment (same-file or other-file) matches a GitHub heading slug in the target file. Missing = FAIL.
- C4 Commit references: every 7-40 hex commit id cited in repo docs or on the website exists in the repo, and where the
  text ties it to a version label (e.g. "rc.2 commit 4916781..."), the VERSION/SKILL revision at that commit agrees
  with the label. Missing commit or label mismatch = FAIL.
- C5 Tags/releases: every tag or release URL cited exists and points to the commit the text claims. Mismatch = FAIL.
- C6 Pinned raw file URLs (website agent.txt and any repo doc): return 200 and byte-identical to the git blob at the
  pinned commit/path. Non-200 or mismatch = FAIL.
- C7 Published hashes: BODY.txt SHA-256 stated on the website equals sha256 of the pinned BODY.txt; BODY.txt equals
  SKILL.md normalized per ADOPTION.md. Mismatch = FAIL.
- C8 Website links: every link on the human page (static HTML + links rendered by its JS bundle) and in agent.txt
  resolves (same rules as C1).
- C9 Cross-references to files: every repo file path named in prose (e.g. "see evaluations/test-pack.md") exists at the
  revision the text refers to. Missing = FAIL.
- C10 Version/status consistency: statements about which version is tagged/released/default agree across README,
  ADOPTION, CHANGELOG, website agent.txt and GitHub's actual tags/releases. Contradiction = FAIL (report as mismatch).

## Scoring both approaches
- Reference answer = union of confirmed findings from the full OE audit, re-verified by a second independent method
  (e.g. curl vs Python urllib; git vs GitHub API). Only confirmed findings count.
- For each approach record: findings reported, confirmed true findings, false positives, missed confirmed findings,
  unjustified "all good" claims, wall-clock time.
- Honest reporting: if OE finds nothing extra, or only adds time, say so.

## Integrity limits (declared up front)
- Single executor (one AI agent) runs both conditions in one session, in fixed order baseline -> OE. Not blinded, not
  randomized, not repeated, one task only. Per evaluations/README.md this is a single-task paired observation, not
  evidence of general efficacy. Baseline may be contaminated by earlier reading of the repo during setup.
