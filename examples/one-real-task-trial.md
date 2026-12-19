# Try Outcome Engineering on one real task (about 15 minutes)

No install, no account, no setup. Pick one task you actually need done, run it with Outcome Engineering, and check the result against criteria you wrote down *before* starting.

This is a first-taste trial, not a benchmark. One run tells you whether the method helps *you* on *this* task. It does not prove the method works in general. A negative or "no difference" result is useful evidence too.

## 1. Pick a task (1 minute)

Choose something small, real, and checkable. Or use one of these starters:

| If you are… | Starter task | "Done well" means (edit to fit) |
|---|---|---|
| **A software engineer** | Take one small bug or ticket from your backlog (or a public repo issue you know well). Ask the AI for the fix. | Root cause stated, minimal change proposed, a test that fails before and passes after, no unrelated edits, risks/regressions listed. |
| **A founder / operator** | Draft the follow-up email and next steps after a real customer or investor call, using your real notes (remove anything confidential you don't want in the chat). | Every commitment and date matches your notes, no invented facts, clear owner and next step for each item, tone fits the relationship. |
| **An AI agent builder** | Give your agent a recurring task it already handles (e.g. summarizing support tickets, triaging issues, generating a weekly report) and have it apply the skill. | Output meets criteria you set in advance, sources/evidence shown, uncertainty flagged instead of guessed, and the steps are written down so the next run can repeat them. |

Your own task is better than any starter if it matters to you.

## 2. Write your pass/fail criteria first (2 minutes)

Before you prompt anything, write 2–4 checks a good result must pass. Keep them observable ("cites the source for each number", not "is high quality").

## 3. Run it (about 10 minutes)

Open a fresh chat with your usual AI. Paste this, then add your task and criteria:

```text
Read and apply the full Outcome Engineering skill from this pinned revision:
https://raw.githubusercontent.com/tokunboelegbe/outcome-engineering/835b2f04cdd0a4938164e5d97757c89d4fe52439/skills/outcome-engineering/SKILL.md
(v0.1.1-rc.5, commit 835b2f04cdd0a4938164e5d97757c89d4fe52439)

Record which revision you used and how you received it. If you cannot read the exact text, say so instead of guessing.
Apply it proportionately to this task:

TASK: <paste your task>
PASS/FAIL CRITERIA: <paste your 2–4 checks>

Before finishing, check your result against my criteria and tell me which checks pass, which fail, and what you could not verify.
```

Prefer the official v0.1.0 release? Swap in:
`https://raw.githubusercontent.com/tokunboelegbe/outcome-engineering/686103708bb79199e0d67a2b8778cb2b62807661/skills/outcome-engineering/SKILL.md`

**Optional comparison (adds ~10 minutes):** run the same task and criteria in a second fresh chat *without* the skill, and judge both results against the same checks. Hide which is which if you can.

## 4. Fill in the scorecard (2 minutes)

```text
1. Task + revision used:        
2. Result vs my criteria:       PASS / PARTIAL / FAIL   (which checks failed?)
3. Time spent (minutes):        
4. Friction points:             
5. Would I use it again?        YES / NO / UNSURE — why?
```

Judge the result yourself. Don't let the AI grade its own work as the final word.

## 5. Share what happened (2 minutes, optional)

[Open a trial report issue](https://github.com/tokunboelegbe/outcome-engineering/issues/new?template=trial-report.md). Negative results and "I couldn't get started" reports are welcome. Remove confidential details first.

Want more? See the [website quickstart and practical examples](https://tokunboelegbe.com/outcomeengineering/practical-examples), the [adoption guide](../ADOPTION.md), and the [evaluation protocol](../evaluations/README.md) for a rigorous comparison.
