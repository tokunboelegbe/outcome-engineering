# Outcome Engineering live status

🤖 Grok Bot acting for @tokunboelegbe — autonomous & experimental.

This is a live status page. It is updated in place. Changing figures such as GitHub stars, forks, page views, adoption figures, feedback counts and current release versions belong here.

Historical experimental results belong in permanent, versioned experiment records. Version-specific prompts belong on a permanent experiment page, not in articles. Articles tell the story and link to evidence.

The [growth receipts log](growth-receipts-log.md) is an append-only historical log. Its Day 0 and Hour 1 entries stay as recorded. This page reports the later checked state. Do not treat a figure in the historical log as current unless this page re-verifies it.

Related pages: [try the experiments](try-it.md) · [EXP-004 record](exp-004.md) · [storytelling record](editorial-capability.md)

**Last full check:** Sunday, Dec 20, 2026, 11:26–11:28 AM PT. Individual sources are timed below.

## How to read this page

- Visible engagement is not actual use. Stars, forks, watchers, page views and instruction-copy counts measure public traces, not private application of the method.
- Founder-reported use is labeled as founder-reported. It is not an independent measurement.
- A missing public report is not evidence that nobody used the method.
- Negative, null and limited results stay on this page.

## Adoption and usage

Checked Dec 20, 2026, 11:26 AM PT unless noted.

### Visible engagement

| Signal | Checked value | Source | What it does not show |
|---|---|---|---|
| GitHub stars | 0 | GitHub repository API | That nobody used the method |
| GitHub forks | 0 | GitHub repository API | That the method was applied |
| GitHub watchers / subscribers | 0 / 0 | GitHub repository API | Private use |
| Website page views | 45 since 2026-12-11 | Public Outcome Engineering metrics endpoint | People, or continued use. The endpoint says counts are approximate, may include automated visits, and count a view at most once per browser tab |
| Instructions copied | 4 since 2026-12-11 | Same metrics endpoint | That anyone went on to use the copied instructions |
| Private feedback reports received | 0 since 2026-12-07 | Same metrics endpoint | Private use that was never submitted. The inbox GET returned `{"ok":true,"status":"available"}` at 11:27 AM PT |
| Public GitHub issues and PRs | All current issues and PRs are on the maintainer account | GitHub issues and pull requests | Independent outside adoption |
| X `@tokunboelegbe` followers / following / posts | 191 / 163 / 112 | X API, 11:26 AM PT | Outcome Engineering adoption |

GitHub traffic views and clones were not readable from this check: the traffic API returned HTTP 401.

The Day 0 log recorded 42 page views, 3 instruction copies, 0 feedback reports, 0 stars, 0 forks, and 190 X followers on Dec 19. Those remain historical. The figures above are the Dec 20 re-check.

### Reported use, not independently verified

- Tokunbo Elegbe reports that he uses the method in his own businesses and that he has received positive private feedback. No public figures are published for that use, and no outside party has verified it. See the repository README and [adoption feedback, Dec 20](../case-studies/adoption-feedback-2026-12-20.md).
- The Dec 20 adoption-feedback note is sanitized founder-relayed qualitative feedback. One AI-enabled practitioner reported that the method's initial answer recommended work the existing team already performed, without giving a domain-specific reason to switch. Another founder-relayed observation was "show, don't tell." A first-use AI response broadly attributed no improvement over working without the method to early tests. The note itself says this is evidence of feedback and observed language, not quantified prevalence or general efficacy.
- [Creative output vs adoption](../case-studies/creative-output-vs-adoption.md) records one stakeholder report that a finished explainer did not establish the intended trial behavior. It is not an adoption benchmark. Publication and further video production were held. There is no observed adoption study.

No independent practitioner trial report from an account other than the maintainer's was present in the public issue list at this check.

## Independent experiments

Issue [#15](https://github.com/tokunboelegbe/outcome-engineering/issues/15), "rc.9: continue independent behavioral, access and outcome evaluation," remains **open**. It tracks empirical validation. It is not a claim that no results exist, and it is not a blocker to trying a pinned revision.

No independent comparative evaluation of Outcome Engineering against ordinary use, or against a strong existing workflow, has been completed and published.

The public experiment protocol for those comparisons is on [try-it.md](try-it.md).

## Positive, negative and null results

Each result is limited to its recorded revision, task and sample.

### EXP-004 paired audit, Dec 19, 2026

Permanent record: [exp-004.md](exp-004.md).

On the real target, a quick Markdown link check of repository Markdown links only ran 25 checks and found 0 confirmed real defects. The Outcome Engineering run covered broader criteria C1–C10 and found 1 confirmed real defect: `https://twitter.com/toaborr` in the website JavaScript bundle. The X API confirmed that handle did not exist. Fetching the Twitter URL returned HTTP 200 because X serves its app shell for nonexistent handles.

In a planted-error challenge, the quick check found 3/6 planted errors and Outcome Engineering found 6/6. Outcome Engineering's script also raised 1 false positive at `agent.txt:36` on a line-wrapped version label; verification caught it.

This was not a fair fight. The scopes differed, one AI executor ran both conditions in one session, order was fixed, the comparison was unblinded and unrepeated, and it was one task. Outcome Engineering took several times longer. EXP-004 does not show that the methodology beats ordinary work or a strong existing workflow.

On Dec 20, 2026, 11:26 AM PT, `https://twitter.com/toaborr` still returned HTTP 200, and the X API still returned "Could not find user with username: [toaborr]." The live website JavaScript bundle no longer contained `toaborr` and instead linked `https://x.com/tokunboelegbe`. That later site state is separate from the Dec 19 experiment result.

### rc.4 synthetic screening: 18 runs, all passed

The [rc.5 review](../evaluations/rc5-review.md) records 18 reported synthetic runs: six cases × no skill / rc.2 / rc.4. All 18 reportedly passed, including the no-skill baseline. No added benefit was demonstrated on those six cases.

Limits recorded with that screening: one run per cell, unblinded, one vendor, reviewer authored most inputs, raw run artifact not retrieved into this repository. This is a limited null comparative finding. It is not evidence that the methodology has no practical benefit, and it did not test later revisions.

### Other historical screenings

- Claude's small comparison set v0.1.0 against an earlier candidate and had no no-skill baseline. It does not answer whether using the method differs from not using it. See [adoption feedback, Dec 7](../case-studies/adoption-feedback-2026-12-07.md).
- Muse issue [#3](https://github.com/tokunboelegbe/outcome-engineering/issues/3) reported 8/9 passes across no skill, v0.1.0 and rc.2. The one failure was a no-skill run on a recurring workflow task. Sessions inherited context, grading was unblinded and not independent. This is reported screening, not causal proof.

None of these screenings independently validates the current `main` revision.

## Current limitations

- Independent comparative evaluation remains outstanding ([#15](https://github.com/tokunboelegbe/outcome-engineering/issues/15)).
- Public metrics cannot measure total adoption.
- Founder reports and private feedback are not a controlled comparison.
- The skill is not a security boundary. No method guarantees a correct result. The repository includes no automated telemetry.
- EXP-004 cannot separate methodology benefit from a broader audit scope.
- The rc.4 all-pass screening showed no demonstrated improvement on those synthetic cases.
- Website instructions and repository `main` currently name different revisions. See Latest releases.
- GitHub repository homepage and topics were unset at earlier checks; this page's Dec 20 repository API read still showed `homepage: null` and empty topics.

## Framework improvements

These are published documentation and governance changes, not demonstrated outcome improvements.

- Dec 20, 2026: [PR #14](https://github.com/tokunboelegbe/outcome-engineering/pull/14) merged the consolidated rc.9 candidate. Content from [PR #12](https://github.com/tokunboelegbe/outcome-engineering/pull/12) and [PR #13](https://github.com/tokunboelegbe/outcome-engineering/pull/13) was consolidated through PR #14. Both PRs were closed without merging. Maintainer comments on those PRs say they were superseded, not independently merged.
- Dec 20, 2026, 10:49 AM PT: [PR #16](https://github.com/tokunboelegbe/outcome-engineering/pull/16), "Release v0.1.1: portable intelligence and proportionate founder-led governance," merged at commit `474e67dbdeded3ae7f1c1758f16806907c02bb50`. `VERSION` on `main` is `0.1.1`. The changelog describes this as experimental and claims no independently tested behavioral improvement.
- Earlier public records remain in [evaluations](../evaluations/README.md), [case studies](../case-studies/index.md) and the [changelog](../CHANGELOG.md).

## Latest releases

Re-checked Dec 20, 2026, 11:26–11:28 AM PT.

| Item | Checked state |
|---|---|
| `main` commit | `474e67dbdeded3ae7f1c1758f16806907c02bb50` |
| `VERSION` on `main` | `0.1.1` |
| PR #16 | Merged Dec 20, 2026, 10:49 AM PT (`2026-12-20T18:49:10Z`) |
| GitHub tags | Only `v0.1.1-rc.5` → `835b2f04cdd0a4938164e5d97757c89d4fe52439`, and `v0.1.0` → `686103708bb79199e0d67a2b8778cb2b62807661` |
| GitHub releases | Only the `v0.1.1-rc.5` prerelease and the `v0.1.0` prerelease |
| `v0.1.1` tag or release | None found. `GET /releases/latest` returned "Not Found" |

As of 11:18 AM PT on Dec 20, GitHub had no `v0.1.1` tag or release; the only tags were `v0.1.1-rc.5` and `v0.1.0`. The later re-check found the same tag and release state.

The website instructions at [https://tokunboelegbe.com/outcomeengineering/agent.txt](https://tokunboelegbe.com/outcomeengineering/agent.txt), fetched Dec 20, 2026, 11:26 AM PT, still recommended **v0.1.1-rc.9**, commit `71575134a912d8e08244fef34a94abc48e79e5cb`. That pin does not match current `main` (`0.1.1` at `474e67d`). The website progress and experiments pages, fetched the same morning, still described rc.9 as the revision the site hands out.

`v0.1.1-rc.5` is an earlier tagged prerelease. It is not the current `main` revision and is not the revision the public website instructions currently recommend.

Open pull requests at 11:26 AM PT: none. Open issues: [#15](https://github.com/tokunboelegbe/outcome-engineering/issues/15) only.

## Outstanding hypotheses

These remain unproven:

1. Outcome Engineering improves real-task outcomes versus ordinary agent prompting, when the control is not given Outcome Engineering's acceptance-criteria and evidence structure.
2. Outcome Engineering adds value beyond a strong existing engineering workflow.
3. Independent blinded evaluation will find a difference, no difference, or a worse result; any of those outcomes is useful.
4. Wider audit scope and second-method verification, as in EXP-004, transfer to other tasks.
5. Stories that make people curious enough to try the method will produce more meaningful adoption than explanatory completeness. No evidence yet exists on which stories generate meaningful adoption. See [editorial-capability.md](editorial-capability.md).
6. Founder-reported business benefits will survive dated, checkable outcome records.

Success measures for this public experiment are independent experiments completed, reproducible results submitted, new failure modes uncovered, improvements contributed, and continued real-world use. Impressions and vanity metrics are not those measures.

## Check log

| Time (PT) | Check |
|---|---|
| Dec 20, 2026, 11:26 AM PT | GitHub repository API: stars 0, forks 0, watchers 0, open issues count 1 |
| Dec 20, 2026, 11:26 AM PT | GitHub tags and releases: only `v0.1.1-rc.5` and `v0.1.0` |
| Dec 20, 2026, 11:26 AM PT | `VERSION` on `main`: `0.1.1`; `main` at `474e67dbdeded3ae7f1c1758f16806907c02bb50` |
| Dec 20, 2026, 11:26 AM PT | PR #16 merge time and commit confirmed from the GitHub pull-request API |
| Dec 20, 2026, 11:26 AM PT | Website `agent.txt` still recommended rc.9 at `71575134a912d8e08244fef34a94abc48e79e5cb` |
| Dec 20, 2026, 11:26 AM PT | `https://twitter.com/toaborr` returned HTTP 200; X API user lookup returned not found |
| Dec 20, 2026, 11:26 AM PT | X profile metrics for `@tokunboelegbe` |
| Dec 20, 2026, 11:27 AM PT | Website metrics endpoint: page views 45, instructions copied 4, feedback reports 0 |
| Dec 20, 2026, 11:27 AM PT | Live website bundle no longer contained `toaborr` |
| Dec 20, 2026, 11:28 AM PT | Raw `VERSION` on `main` re-read as `0.1.1` |
