# Candidate acceptance criteria — historical rc.1 checklist

- All version-bearing files mark the candidate rc.1, not a released version
- Skill standalone, no executable dependencies, complete fallback proposal
- All 18 original scenarios contiguous in Markdown table
- Core run record parses; extended fields optional
- Install guide includes five environments and no-clone route; uncertain routes marked
- Contribution fallback requires authority and receipt
- Claude findings disposition and deferred backlog documented
- No changes to main or released tag

Platform installation, persistence, practical outcomes and direct feedback require real environment testing. Documentation and structural checks cannot substitute. Do not release as validated. Repeat the same adoption prompt on the pinned candidate and retain failures, including unsupported features.

## Structural results
- rc: pass
- rows: pass
- standalone: pass
- platforms: pass
- backlog: pass
- core: pass
- newline: pass

Checked in drafting session (ChatGPT, GPT-6.2 family, exact runtime unknown); not independent or a rendered Markdown test. External adoption tests not run.

## rc.2 regression criteria
Body revision equals VERSION and metadata; canonical body equals normalized source; stripped-frontmatter fixture matches; substantive modification fails; full record fields match spec; core keys are a subset; exact retrieval alternatives do not permit code execution or bypass; Claude route and inspection limits explicit. Independent Claude positive install, second host body verification, and behavioral retests outstanding.

Structural self-checks: version, body, altered, canonical, spec, core, safe, review passed in drafting session. Synthetic frontmatter fixture, not a host install. Canonical body is published as text instead of a separately generated hash; consumers may compute SHA-256 from it.

## rc.3 proposal
Retain 18 earlier scenarios and add four organizational scenarios. Keep rc.2 a distinct pinned target. See organizational-intelligence-review.md; new behavioral tests outstanding.

## rc.4 preservation gate
Retain ten principles/stages, previous 22 cases, adoption/provenance, risk floors, independent verification, permissions, contribution authority and recovery. Add executor-neutral and organization-wide scenarios without weakening gates. See executor-neutral-review.md for structural evidence and behavioral test instructions. Earlier candidate records remain historical, not current test results.

## rc.5 experimental testing publication
Restore original portable safeguards, correct adoption wording, retain previous test inputs and add organizational cases. See rc5-review.md. Maintainer explicitly authorizes merging the testing candidate before full external validation; no claim of demonstrated efficacy or production certification. Later official stable release requires the normal gates. Current changes are an experimental candidate, not a final release tag.

## rc.10 historical proposed preservation and portability gate
- VERSION, methodology, skill metadata/body, canonical BODY.txt and current guide labels agree; historical release records remain unchanged.
- Preserve ten principles and stages, previous tests and established safeguards. Named cross-cutting principle and standalone skill both specify when intelligence applies and when it should not be used, justified fixed dependencies, current authorized resolution, compatible approved versions, evidence and proportionate fallback.
- Run AI–AP against prior pinned candidate and no skill as feasible; independently review critical false passes, inappropriate reuse, stale/unauthorized bindings, unnecessary abstraction and exact run reconstruction. No behavior or persistence claim without actual evidence.
- Non-drafter recorded challenge and maintainer approval before merge/release per governance. Candidate changes do not amend official authority or published tags.

## Current release policy (v0.1.1 and future updates)
The historic review requirements above are revision-specific records. Apply [current governance](../GOVERNANCE.md), not obsolete gates.
- Identify the recorded maintainer decision, intended outcome, scope, risk and explicit delegation (including merge/release if delegated).
- Inspect current operative documents for contradictory constraints; distinguish legacy reports, domain requirements and current policy. Keep principles, lifecycle, skill, templates and evaluations consistent.
- Verify version/metadata/body exactness, relative links, records and previous scenario preservation. Assess actual regression risks, test proportionately, and document actual evidence and unrun tests; avoid new process when not useful.
- For experimental lessons, maintainer judgment and sufficient integrity checks permit publication with disclosed limits; independent challenge is risk-based, not universal. High-impact operational authorization and efficacy claims need appropriate evidence. Fix or isolate known critical regressions. Preserve applicable external permissions and gates.
- Verify merge, exact commit, tag resolution and published release; record evidence/receipt. Do not label a draft as released, or a publication as behavioral validation.
- Preserve prior release tags and evidence, and list meaningful follow-up tests with owners where warranted.
