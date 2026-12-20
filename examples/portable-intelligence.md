# Portable intelligence: a practical example

This is an illustrative design, not a measured case study.

Imagine a business needs a purchase approved. Its old instruction says:

> Send purchase requests to Morgan in Chat A. If Morgan approves, submit payment with Provider A.

A portable specification does not replace those names with vague words. It captures what the organization needs to know and how to resolve the details.

| Layer | Specification |
|---|---|
| Outcome | An eligible purchase is approved under current policy and paid once, with a receipt. |
| Why | Prevent unauthorized expenditure and duplicate payment while avoiding unnecessary delays. |
| Apply when | A purchase falls within the workflow's approved scope and all required records are present. |
| Do not apply when | A purchase is outside approved scope, violates policy, has an unknown prior payment state, or requires a separate mandatory signatory. |
| Enduring rules | Verify amount, policy, approval authority, payee, permissions and prior transaction state; require approval before payment; verify receipt. |
| Context | Current spending policy, approved role roster, available channels and providers, transaction state and applicable legal/contractual constraints. |
| Execution binding | Resolve current authorized approver, channel and qualified payment provider; pin their actual identities/versions and evidence for this run. |
| Exceptions | If mapping is stale, approval is missing, or payment state is ambiguous, verify or escalate; do not guess, send sensitive information elsewhere or repeat payment. |

If the approved finance role changes from Morgan to Riley and Chat A to Chat B, future runs can use the new approved mappings without rewriting the reusable rules. Past records still show Morgan and Chat A. If a contract explicitly requires Morgan as named signatory or Provider A for escrow, preserve that fixed dependency; a new binding needs authorized change, not unilateral replacement.

If the method is reused in another country, validate local rules and whether the same criteria apply rather than carrying the first country's assumptions into the new context. If a one-time spelling correction already has an effective tool, use it directly; a capability registry would add unnecessary cost.

## Try it with your AI agent

Copy the following after adopting a pinned Outcome Engineering revision:

Help me make one recurring instruction portable. Identify its real outcome, rationale, decision rules, assumptions, when it applies and when it does not. Separate fixed requirements from incidental people, tools, models, channels, data sources and versions. Specify how to resolve current authorized context and compatible dependencies without inventing them. Preserve mandatory controls, specific facts and prior execution evidence. Challenge the instruction with an eligible substitution, a context where it must not be used, a stale mapping, and a required dependency that cannot be replaced. Keep the simplest effective design. Do not execute live actions. Report what was actually tested and what remains unknown.

## What success looks like

- The outcome and controls remain precise when an eligible implementation changes.
- The agent knows when the intelligence is not applicable or not worth using.
- A mandatory dependency remains fixed unless changed through proper authority.
- Consequential bindings and historical evidence remain reconstructable.
- The design does not incur more complexity than its reuse and risk justify.

A simulated check can find obvious design defects but cannot establish production reliability or general portability.
