# Traceability v0.1.1
Capture sufficient provenance to reproduce or diagnose consequential outcomes, proportionate to risk. Align with existing OpenTelemetry GenAI conventions when instrumentation is available; this is an application record, not a replacement telemetry standard.

| Field | Meaning |
|---|---|
| run_id, parent_run_id, timestamp | execution identity and lineage |
| framework_version, skill_version, capability_version | applied standards |
| framework_commit, skill_blob_sha, adopted_text_ref | exact revision, Git blob identifier or other reproducible reference |
| delivery_path, text_match, persistence_status | installed/pasted/fetched/summarized/mixed/unknown; exact/modified/unknown; verified/session-only/unknown |
| sponsor, actor_role, submission_authorized | attribution and public-sharing authority, only when appropriate |
| risk_level, risk_rationale, risk_floor_source | proportionality decision and its basis |
| metadata_provenance | per-field observed/reported/inferred/unknown with source when available |
| actor_type, actor_id | human or agent, pseudonymous where appropriate |
| provider, requested_model, actual_model, model_version | runtime identifiers; unknown if unavailable |
| prompt_version, sop_version, tool_versions, environment_version | instructions and execution environment |
| input_refs, source_refs, data_version | authorized references or hashes; no secrets |
| intended_outcome, acceptance_criteria, actual_outcome | what success means and what happened |
| verification | method, reviewer independence, evidence, status and limitations |
| duration_ms, tokens, cost, currency, human_minutes | measured resources or unknown |
| failures, interventions, improvement_refs | incidents, recovery and learning |
| release_status, privacy_class | authorization and handling |

Use null for unknown values. Do not substitute a public model family label for an unexposed runtime identifier. If a value is inferred, label it and do not represent it as measured. Record only relevant non-sensitive metadata. A verified skill blob identifier is not proof of persistent installation. When a host rewrites frontmatter, record normalized body match and method under verification; do not report an installed blob as identical to source. Distinguish requested vs actual model, proposed vs applied change, self-check vs independent validation and failure vs missing observation. Record decision summaries, not private chain of thought. Apply access controls, retention limits, redaction and deletion policies. Public reporting is opt-in, minimized and sanitized. No phone-home or automatic upload is required or implemented.

See templates/run.json for an example record. Use stable identifiers and version references to link approved changes to subsequent outcome measurements.

## Minimal core
For consequential work retain run identity, exact revision, delivery/persistence, risk and who set it, actor/model when known, intended outcome, actual outcome, verification, evidence and limitations. Other fields are optional unless required by the organization or evaluation. Unknown is null. Avoid redundant records.

The [core example](templates/run-core.json) identifies the minimum keys for consequential runs; unknown values may be null, and verification includes evidence and limitations. The full example adds optional diagnostic fields. This is a record format, not an enforcement schema.

## Connected execution (optional diagnostic detail)
For consequential multi-step workflows, use linked run IDs and existing evidence, failures and interventions fields to record capability state, responsible executor (human, agent, software or combination), dependencies, wait/blocked time, recovery and handoff evidence as relevant. Actor type is not a competence rating. Share operational state only with authorized participants; do not collect private reasoning or unrelated activity. Use measured values or unknown, never guesses. No additional required record fields.

## Claim-level provenance
For consequential specifications and decisions, retain claim-level evidence using the [claim record](templates/claim.md) or equivalent linked records. Distinguish recording, observation, verification and effective validity dates; link the exact claim versions relied upon using existing source_refs or verification fields. Preserve decision-time evidence and subsequent corrections separately within retention and access rules. Do not silently overwrite history or treat later knowledge as contemporaneous. No additional mandatory run-record keys.

## Optional assurance and continuity evidence
Use linked existing records to bind each material status promotion to exact revision, environment, intended beneficiary/role, criterion, observation/verification time, original evidence, decision author and scope. Record mock versus integration versus intended-target tests separately. Preserve rejected, stale, contradictory and corrected records. For recurring outcomes include cadence/window, actual invocation identity, target, outcome, receipt, freshness, detection/recovery/escalation and monitor status. For delegated approvals retain the approved rubric/version, owner, scope, evidence, decision and exception reason. Use existing fields and links; no new mandatory run keys.

## Outcome validation and incident evidence
For consequential discrepancies link the original stated goal, validated beneficiary goal or unresolved hypothesis, proxy versus outcome, observed evidence, decision and scope, recurrence and proposed regression. Use [the incident template](templates/outcome-assurance-incident.md) or an equivalent local record. Keep evidence and suspected cause separate. Record external submission authorization and actual receipt only when applicable. No new mandatory run schema keys or automatic upload.

## Optional portable intelligence and binding evidence
Use existing source_refs, tool_versions, actor_role, verification, failures and improvement_refs or linked records to retain the specific intelligence version, applicability decision and evidence, actual selected role/resource/version, authority and reason for fixed or dynamic binding, and material changes/revalidation. Preserve historical selection; do not overwrite a past run with today's mapping. Where no suitable binding exists, capture the blocker and safe next action. No mandatory new run keys.

## Framework release decision evidence
For consequential methodology updates link the recorded maintainer decision and scope, risk rationale, relevant checks (actual, deferred, not run), limitations, exact merged revision, tag and publication receipt. Distinguish authorized publication from independent validation and operational safety approval. Use existing records; no new mandatory run keys.
