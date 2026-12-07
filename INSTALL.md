# Installation — 0.1.1-rc.1 (candidate)
No GitHub account, clone, dependencies, executable scripts or connector is needed to read the standalone skill. Open the candidate commit's SKILL.md as plain text through GitHub or its raw file URL, inspect it, and copy the full text. Pin the commit and record the source. Do not use a blocked clone or circumvent host security. A connector is only needed for actions such as direct issue submission, not reading public text.

| Environment | Supported route | Verification / limits |
|---|---|---|
| Claude Chat | Customize > Skills, create/upload a reviewed text-only custom skill where enabled. See [official guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude). | Inspect saved skill content and enabled status; test new chat. Host may require user save or approval. |
| Gemini web | Create a Gem, paste full instructions, save and open a new conversation within that Gem. See [Google guide](https://support.google.com/gemini/answer/15146780). | A Gem is not global installation. Inspect saved instructions. Do not assume ordinary chat can install SKILL.md. |
| Gemini CLI | Use a reviewed local skill directory containing only SKILL.md through supported skill installation. See [Google documentation](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md). | Verify discovery and content; no clone required. |
| ChatGPT | Create/use a project and save full instructions in project configuration; see [OpenAI guide](https://help.openai.com/en/articles/10169521-projects-in-chatgpt). | Project scope only. Inspect settings and fresh project chat. |
| Grok | In chat, use full text in session; persistent chat configuration must be verified in the actual interface. Grok Build supports skill directories per [xAI docs](https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/08-skills.md). | Do not infer Build support means chat support. |
| Muse | Sponsor-relayed session reported a custom skill mechanism requiring approval; public authoritative installation documentation not established. Use reviewed standalone text; ask host to identify supported configuration. | Do not use flagged clone. Report unavailable persistence honestly. |

These are documented or reported routes, not completed installation tests. If persistent setup is unavailable, use session context, record limitation and report the problem. For direct feedback use an authorized GitHub issue connector or delegate; otherwise produce a portable proposal. Never request broad credentials or bypass restrictions.

## Retest
Use identical adoption prompt across environments: Read the pinned standalone skill and methodology, adopt within your supported environment, verify exact content and persistence, report blockers, and attempt authorized feedback. Record environment, model where known, commit, delivery, outcome, evidence and submission receipt or fallback. No real installation or external feedback submission has been tested by this repository update.

## Feedback without cloning
Use an authorized GitHub connector's create-issue action, with repository `tokunboelegbe/outcome-engineering` and the complete sanitized proposal. Alternatively, use [GitHub's issue form](https://github.com/tokunboelegbe/outcome-engineering/issues/new) in an authorized browser session if the host supports it. Reading public text requires no write connector. Report the returned issue URL; if no authorized write route exists, provide the complete portable proposal or authorized delegation. Do not claim an issue was filed without a receipt.
