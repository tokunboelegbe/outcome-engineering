# Outcome Engineering: An Open Methodology for Building AI-Native Organizations
Tokunbo Elegbe — founding author and maintainer
Version 0.1.1-rc.6 (proposed) | December 2026 | Experimental

## Abstract
AI adoption alone does not make an organization effective. Outcome Engineering proposes a shared operating methodology for humans and AI agents: understand objectives, discover existing knowledge, plan, execute, verify, turn valuable recurring work into reusable capabilities, challenge those capabilities, deploy safely and improve from production evidence. The goal is repeatable outcomes, not maximum automation. The synthesis draws on quality management, organizational learning, software engineering, empirical AI research and practitioner experience. Its combined effectiveness has not yet been established.

## Problem and scope
A completed task can fail its purpose. Agents and people may lack context, reinvent procedures, accept plausible answers, repeat errors or lose useful knowledge in private conversations. Software should be an execution environment for both humans and agents, not merely a user interface. The framework applies to individual work, capability design and production operations; depth scales with risk, recurrence, uncertainty and cost. It does not replace domain law, professional standards or existing effective procedures.

## Ten principles
1. Purpose before work: understand the beneficiary, intended use and acceptance criteria.
2. Discovery before invention: seek existing procedures, tools and the best available authority.
3. Planning before execution: choose methods, resources, evidence and failure handling.
4. Evidence before reliance and acceptance: establish support for consequential claims and verify outcomes rather than activity, confidence or agreement.
5. Capability over repetition: retain proven methods when reuse is worthwhile.
6. Governance before autonomy: enforce permissions and deterministic rules in software; allow judgment within boundaries.
7. Testing before production: challenge both executors and reviewers.
8. Traceability before diagnosis: identify the versions, evidence and actions that produced results.
9. Learning beyond correction: address root causes and validate improvements.
10. Simplicity before complexity: stop when further effort has insufficient value.

## Lifecycle
| Stage | Action and exit condition |
|---|---|
| Understand | Identify why the work exists, intended use, beneficiary, outcome and constraints. Resolve consequential uncertainty. |
| Discover | Locate approved methods, existing capabilities, sources and qualified experts. Establish authority and evidence limitations. |
| Plan | Specify approach, acceptance criteria, risks, permission boundaries, verification, resources and recovery. Scale detail to risk. |
| Execute | Perform authorized work, manually when useful for discovery. Capture material decisions and results. |
| Verify | Check against acceptance criteria and authoritative evidence. For consequential work, use independent execution or checks as appropriate. Escalate unresolved discrepancies; label unverified results. |
| Evaluate | Assess recurrence, value, risk, variability, maintenance cost and alternatives. Decide whether to reuse, improve, systemize or stop. |
| Systemize | Encode proven knowledge in the simplest suitable guide, SOP, skill, automation or software. Define stable rules, variable inputs and ownership. |
| Challenge | Test in isolated environments with synthetic or authorized data, edge cases, known errors, correlated failures and permission violations. Record results and unresolved risks. |
| Deploy | Obtain authorization, set release gates, monitor and establish rollback or recovery. Start with limited exposure where warranted. |
| Improve | Compare production outcomes with targets and baseline; investigate causes, test changes, approve and version improvements; monitor recurrence. |

Stages may repeat or overlap. Everyday work may stop after verification and a brief recurrence decision. High-risk one-off work can still warrant rigorous testing. Existing capabilities should be reused rather than rebuilt. A first successful execution is a starting point, not proof of universal reliability. Choose rigor by consequences, reversibility, uncertainty and recurrence; see ADOPTION.md for decision guidance. If a preferred method or resource is unavailable, preserve the intended outcome through an authorized alternative or stop and escalate. Do not bypass controls.

## Shared execution environment
Give authorized humans and agents access to relevant objectives, knowledge, tools, state, procedures and feedback. Maintain organizational memory with ownership, source, freshness, version and approval status; avoid indiscriminate access. Use deterministic code for exact rules, permissions, validation and irreversible action gates; use intelligence for interpretation and judgment. An agent may propose improvements but cannot unilaterally change policy or expand its own permissions.

A capability specifies purpose, outcome, inputs, authority, executor competence, method, tools, constraints, acceptance checks, recovery, ownership, metrics and learning. See the template. Certify a capability in its specific operating conditions rather than assuming a model is reliable everywhere.

## Organizational understanding and composable capabilities
Maintain a permission-controlled, evidence-backed understanding of customers, objectives, operations and capabilities. Preserve useful verified outcomes and lessons with sources, freshness, uncertainty and ownership. Distinguish observations from predictions; challenge stale or conflicting information against appropriate authority. Avoid indiscriminate collection or treating inferred knowledge as authoritative.

Where useful, design capabilities with explicit inputs, outputs, dependencies, versions, permissions and failure behavior. Reuse compatible capabilities; verify the combined outcome, not merely individual results. Preserve a named accountable owner, action-level authority and recovery paths. Composition never expands permissions.

When an intended outcome cannot be achieved, distinguish missing knowledge, authority, competency, unreliable execution, missing capability and other causes. Prioritize corrections or additions by actual demand, impact, risk, recurrence and cost.

These are experimental extensions informed by Dorsey and Botha's account of Block. They do not require a central world-model platform, automated profiling or eliminating management roles.

## Organization-wide operating design
Outcome Engineering applies to the organization, not only individual tasks. Start with customer and organizational outcomes, map the capabilities and dependencies that produce them, establish a baseline, and incrementally improve the shared operating system. Preserve strategic human accountability and applicable legal and professional duties.

Design connected capabilities that exchange inputs, state, results and evidence through governed interfaces or shared records. Routine authorized work should progress without avoidable manual or agent-to-agent coordination. Separate the capability contract from its executor: qualified humans, AI agents, deterministic software or combinations may execute and verify it within their tested competence and authority. No executor category is inherently superior. Replacement requires demonstrated competence, authorization and equivalent or better outcome assurance; legally reserved roles cannot be substituted.

Any dependency can become a bottleneck: a person, agent, tool, service, data source or approval gate. Make consequential workflow state, ownership, dependencies, waiting, failures and evidence visible to authorized participants regardless of executor. Provide timeouts, safe retry/idempotency where applicable, fallback or escalation and recovery. Never silently skip a required check. Remove unnecessary intervention only when evidence supports it; retain mandatory controls. Autonomous progression is bounded by risk, permissions and verified readiness, not an objective that overrides quality.

Select executors and combinations using matched evidence of relevance, judgment, quality, reliability, throughput, total cost, waiting time and risk. Human taste, contextual judgment and AI processing capacity are hypotheses to evaluate for each setting, not fixed rankings. Define the beneficiary's quality criteria, select relevant authoritative and sufficiently fresh data, minimize unnecessary inputs, and test whether the resulting decisions meet the intended need. More data or faster processing is not inherently better. For subjective work, use representative beneficiary feedback or qualified judgment and record disagreement and uncertainty.

Adopt incrementally: map a valuable recurring outcome, measure current performance, define capability contracts and ownership, pilot alternative execution and verification arrangements, challenge failures and regressions, then expand only when evidence justifies it. Preserve learning and visibility across the organization without indiscriminate surveillance. The existing ten-stage lifecycle governs this process; no additional mandatory maturity model is required.

## Evidence provenance and temporal integrity
For consequential claims in specifications, decisions and shared knowledge, identify evidence status and source, when recorded, observed and verified, and applicable validity when known. Distinguish reported, inferred, assumed, hypothetical and unknown claims from verified ones. Recheck material stale or conflicting claims before reliance. Preserve prior versions and what was knowable at decision time; never backdate later evidence.

A consequential claim is one whose error could materially change a requirement, decision, risk or outcome. Mark its evidence status in the specification or through a linked claim record; distinguish requirements and decisions from factual assertions. A source reference must actually support the claim. Record the verification method, limitations and scope; verified does not mean permanently true. Record the source publication or effective date separately where relevant. Use actual timestamps with timezone or explicit date precision; unknown is null, not the ingestion date. A validity period describes applicability, not when the organization learned of it. Set revalidation triggers or review dates according to volatility, risk and intended use; a missing expiry is not proof of indefinite validity.

Keep the original claim version, evidence reference and decision-time snapshot when correcting or superseding knowledge, subject to authorized retention, privacy and deletion requirements. Record when a correction was learned and when it applies; later evidence may establish earlier facts but must not be represented as available to the original decision-maker. Evaluate historical decisions against evidence available then, and current decisions against evidence relevant now. Preserve conflicting evidence and unresolved uncertainty. Use existing records where possible; no mandatory database architecture or citation for every sentence. See [claim record](templates/claim.md).

## Outcome assurance
Select the strongest available source of truth for the claim: authoritative records, actual test results, direct observation, intended beneficiaries or qualified experts. For regulation research, governing texts and the responsible officials are complementary sources; distinguish informal guidance from binding authority. A source quote must support the claim, not merely exist. Prove absence where feasible; otherwise label uncertainty. Independent checks should not see each other's initial conclusions where practical; diversity of providers alone cannot guarantee independence. Agreement is a signal, not proof. Resolve disagreements using evidence and authorized escalation. Use stricter checks for high-consequence actions. Measure the contribution of human oversight instead of assuming it adds value; preserve accountability and required review.

## Continuous assurance and learning
Use release gates, post-release monitoring, meaningful-change revalidation, source freshness checks and reversible execution where feasible. Deliberately seeded test errors must be controlled, labeled in the test system and excluded from customer-facing data. Evaluate the checkers as well as the executors. When a mistake is found, investigate similar cases, underlying assumptions, instructions, data, model, tools and workflow. A proposed fix is not learning completed: implement with approval, test against a baseline, record the version and monitor production effects. Maintain a queue with owners and closure criteria.

## Traceability and economics
Record consequential executions using the traceability specification. Capture actual model identifiers where exposed, instructions, tool and data versions, outcomes, evidence, checks, cost and interventions. Unknown is not a guess. Record the exact adopted revision, delivery method and persistence status; a version label alone is insufficient. Separate observed metadata from reported or inferred metadata. Preserve decision summaries and evidence, not private reasoning or indiscriminate surveillance. Measure quality, time and full cost per correct outcome, recurring failures, escaped errors and human effort. Use opt-in sanitized reporting only.

## Intellectual foundations
Toyota's production system informs built-in quality and continuous improvement; Argyris informs double-loop learning; independent software reliability and automation-bias research inform verification. Anthropic and OpenAI provide practical agent patterns and evaluation guidance. YC practitioners describe shared organizational knowledge, reusable skills and feedback loops. NIST informs risk management; Agent Skills and OpenTelemetry offer existing interoperability foundations. See REFERENCES.md for attribution. Practitioner reports are not controlled evidence; empirical findings do not establish this combined methodology.

## Evaluation and limitations
Compare against existing practice on matched tasks, with independent ground truth, repeated runs, version records, cost and error severity. Report failures as well as successes. Correlated errors, inaccessible authority, ambiguous goals, maintenance burdens and changing conditions limit reliability. Aim for correctness without promising perfection. See evaluations/README.md. No independent comparative evaluation has yet been completed for this release.

## Governance
This methodology is experimental and open to evidence-based revision. The founding maintainer approves official changes; human and AI contributors may propose them. Changes to the paper, skill and tests should remain aligned and versioned. Governance should evolve toward transparent consensus and succession. See GOVERNANCE.md.

## Quality by design and evidence-led prioritization
Define acceptance criteria, baseline and tests during planning, before building. Record test conditions and failures. Preserve potential improvements in an existing backlog; distinguish hypotheses from observations, prioritize according to evidence, expected value, cost and risk, and revisit when new evidence arrives. Avoid building speculative infrastructure. Organization-defined action risk floors cannot be lowered by an executor.
