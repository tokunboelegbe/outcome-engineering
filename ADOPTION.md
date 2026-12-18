# Adoption guide (v0.1.1-rc.7 proposed)
Adopt = agree to follow the methodology; install = make the full skill available in future sessions via a platform-supported mechanism; apply = use it for work; upgrade = deliberately adopt a new pinned revision. Installation is optional, and session adoption is not evidence of persistence.

## Steps
1. Select a published release tag, or an explicitly designated pinned candidate commit for authorized testing (not a moving main branch). Resolve the commit and retrieve the methodology and SKILL.md from that revision. If only a commit exists, use it; if no exact text is available, label adoption unverified.
2. Record framework/skill version, resolved commit, skill blob SHA or exact text reference, delivery path and whether the working text matches. A summary or local modification is a derivative, not identical official text.
3. Install using the host's supported mechanism if available; otherwise paste or fetch the full instructions into the current session. Do not assume an in-chat card, workspace instruction, custom skill or memory exists on every platform.
4. Verify persistence using a fresh session and actual configured instructions or the loaded skill artifact. Compare exact file bytes when preserved, or use the body verification procedure below if the host rewrites frontmatter. Identify the loading mechanism. A remembered version or quoted line alone is not proof of installation. If the configuration cannot be inspected, record persistence as unverified.
5. Apply proportionality: low (small, reversible, low impact), moderate (meaningful cost, uncertainty or recurrence), high (material financial/legal/security/safety/privacy impact or irreversible action). Organization-defined risk floors are mandatory; agents may raise but never lower them. Higher-risk factors override lower-risk ones; required domain checks cannot be skipped. Low: quick outcome check; moderate: explicit criteria and source checks; high: authority, independent or authoritative verification, recovery and escalation.
6. Record consequential runs. Review upgrades deliberately; retain previous versions for comparisons.

## Copyable session instruction
Read and apply the full Outcome Engineering skill and methodology from [chosen tag or commit]. Record the exact revision and how you received it. Apply proportionately; disclose missing verification, persistence or metadata. Do not claim installation without evidence. Preserve authorized improvement proposals using the portable template.

## Release status
A branch containing proposed changes is not an official release. Verify published release and tag before claiming adoption of an official new version.

## Verify transformed installations
The source file's Git blob identifies the original file only. Some hosts strip metadata, so compare the installed body with the pinned skills/outcome-engineering/BODY.txt. Normalize CRLF/CR to LF, remove only a leading YAML frontmatter block delimited by lines containing exactly three hyphens, remove leading/trailing empty lines, and append one LF. Preserve all internal whitespace, punctuation and wording; do not use broad whitespace normalization. Compare the complete normalized text (or SHA-256 of its UTF-8 bytes) with the published body. The body revision must match the source metadata and VERSION. A matching body establishes content equivalence, not identical metadata or proof of automatic loading. Record any host transformation separately. If the body differs, or cannot be inspected, record modified or unverified. A remembered revision or isolated phrase is not sufficient.

## Historical Muse route and exactness
Reported tests in issues #2–3 established a local Muse custom-skills route for rc.1/rc.2, with exact bytes after an initial transcription mismatch. Fresh-session persistence was separately verified for rc.1, not rc.2; do not generalize to other surfaces or this candidate. Record pinned Git blob, byte count and SHA-256 when available; identify derivatives rather than claim exact match. A fresh-session search plus actual loaded content/mechanism inspection is required where supported. Follow documented authorization fallback without broad credentials.
