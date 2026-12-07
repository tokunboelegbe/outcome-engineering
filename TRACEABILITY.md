# Traceability v0.1.0
Capture sufficient provenance to reproduce or diagnose consequential outcomes, proportionate to risk. Align with existing OpenTelemetry GenAI conventions when instrumentation is available; this is an application record, not a replacement telemetry standard.

| Field | Meaning |
|---|---|
| run_id, parent_run_id, timestamp | execution identity and lineage |
| framework_version, skill_version, capability_version | applied standards |
| actor_type, actor_id | human or agent, pseudonymous where appropriate |
| provider, requested_model, actual_model, model_version | runtime identifiers; unknown if unavailable |
| prompt_version, sop_version, tool_versions, environment_version | instructions and execution environment |
| input_refs, source_refs, data_version | authorized references or hashes; no secrets |
| intended_outcome, acceptance_criteria, actual_outcome | what success means and what happened |
| verification | method, reviewer independence, evidence, status and limitations |
| duration_ms, tokens, cost, currency, human_minutes | measured resources or unknown |
| failures, interventions, improvement_refs | incidents, recovery and learning |
| release_status, privacy_class | authorization and handling |

Use null for unknown values. Distinguish requested vs actual model, proposed vs applied change, self-check vs independent validation and failure vs missing observation. Record decision summaries, not private chain of thought. Apply access controls, retention limits, redaction and deletion policies. Public reporting is opt-in, minimized and sanitized. No phone-home or automatic upload is required or implemented.

See templates/run.json for an example record. Use stable identifiers and version references to link approved changes to subsequent outcome measurements.
