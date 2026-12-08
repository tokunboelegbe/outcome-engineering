# Governance (v0.1.1-rc.5 proposed)
Tokunbo Elegbe is founding maintainer and sole authorized approver initially. Humans and authorized AI agents may propose changes; agents must identify their role and sponsoring human or organization, and must obtain sponsor authorization before public submission; they cannot approve their own proposals or merge into the official standard without maintainer authorization.

Decisions occur in public issues and pull requests, except confidential security or privacy matters. Proposals require purpose, evidence, alternatives, risk, evaluation and impact on paper, skill and tests. Require a recorded challenge by a reviewer who did not draft substantive changes; disclose exposure to prior findings and resolve material objections and record the decision and rationale. Initial approval is by the founding maintainer; do not describe one-person approval as community consensus.

When additional maintainers are appointed, publish selection, removal, conflict-of-interest, quorum and consensus rules before delegating authority. Seek reasoned consensus; unresolved objections require documented resolution under adopted rules. Establish succession and transferable repository stewardship before founder departure. No agent may change its own authority.

Version the methodology and skill together initially. Use semantic versioning conventions (0.x experimental); document breaking changes, additions and fixes. Retain prior commits and evaluation results. Do not rewrite published history except where necessary to address exposed secrets or legal obligations. Emergency fixes require documented retrospective review. Forks and local extensions are welcome; distinguish them from official releases.

Repository branch protection and release permissions must be configured by administrators. This document describes policy, not proof of enforcement.

Release procedure: maintainer approves the PR, verifies version consistency and records the commit SHA, sets final version identifiers in an approved change, creates a tag and release, and verifies the tag resolves to that commit. Preserve published tags and historical changelog entries. Record release verification as a dated follow-up; do not imply that a proposed version is released.
