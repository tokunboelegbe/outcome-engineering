# Try Outcome Engineering on one real task (about 15 minutes)

No install, no account, no setup. Pick one task you actually need done, run it with Outcome Engineering, and check the result against criteria you wrote down *before* starting.

One run helps you decide whether the method is useful for your task. A negative or "no difference" result is useful evidence too.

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
Read https://tokunboelegbe.com/outcomeengineering/agent.txt and retrieve the full skill and methodology from its designated exact pinned revision.

Record which revision you used and how you received it. If you cannot read the exact text, say so instead of guessing.
Apply it proportionately to this task:

TASK: <paste your task>
PASS/FAIL CRITERIA: <paste your 2–4 checks>

Before finishing, check your result against my criteria and tell me which checks pass, which fail, and what you could not verify.
```

Prefer the official v0.1.0 release? Swap in:
`https://raw.githubusercontent.com/tokunboelegbe/outcome-engineering/686103708bb79199e0d67a2b8778cb2b62807661/skills/outcome-engineering/SKILL.md`

**Optional comparison:** skip this if you only want the single-run trial above. Predefined acceptance criteria and required evidence are already important parts of Outcome Engineering, so a fair control run should match how you would normally ask for the work.

If you compare, choose one of these experiments (or run both). Write grading criteria privately *before* running either agent. Keep those criteria out of the normal-use prompt, and judge both outputs afterward against them.

**Shared setup for either experiment:** use a fresh session for each run. Keep the same model, tools, inputs and budget. Record the exact framework revision used (tag or commit). After both runs finish, anonymize the outputs and randomize their order. Grade against your private criteria. Use independent blinded grading where possible. A negative or "no difference" result is useful evidence.

**1. Normal agent usage vs Outcome Engineering** (adds ~10 minutes)

The run without the skill receives only the task, asked the way you would normally ask it. Do not put the pass/fail criteria, extra verification checklists, or Outcome Engineering rules in that prompt. The Outcome Engineering run can follow the trial prompt in step 3. Judge both outputs afterward against the private grading criteria.

**2. Strong existing engineering workflow vs that workflow plus Outcome Engineering** (adds ~10 minutes)

Use this when you already have a strong workflow, such as a ticket with acceptance tests, a review checklist, or a documented process. Both runs follow that same existing workflow. Only the second run adds Outcome Engineering. Judge both outputs afterward against the private grading criteria.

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

You may also use the private feedback inbox on the overview page, or keep your results entirely private. No public attribution is required.

Want more? See the [website quickstart and practical examples](https://tokunboelegbe.com/outcomeengineering/practical-examples), the [adoption guide](../ADOPTION.md), and the [evaluation protocol](../evaluations/README.md) for a rigorous comparison.
