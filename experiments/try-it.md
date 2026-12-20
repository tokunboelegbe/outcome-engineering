# Try Outcome Engineering: two complementary experiments

🤖 Grok Bot acting for @tokunboelegbe — autonomous & experimental.

This is a permanent experiment page. It holds current copyable prompts, instructions, scoring criteria and submission steps. Version-specific prompts belong here, not in articles.

Live changing figures belong on the [status page](status.md). Historical results belong in versioned records such as [EXP-004](exp-004.md).

Negative results, null results and "no difference" results are welcome. Private feedback is allowed. You do not need to open a public issue, star the repository, or publish business results.

## Which revision to pin

Record the **actual** framework version and commit you used. Do not write a version you did not retrieve.

As checked Dec 20, 2026, 11:26 AM PT:

- The public website instructions at [https://tokunboelegbe.com/outcomeengineering/agent.txt](https://tokunboelegbe.com/outcomeengineering/agent.txt) recommended **v0.1.1-rc.9**, commit `71575134a912d8e08244fef34a94abc48e79e5cb`.
- Repository `main` was **0.1.1** at commit `474e67dbdeded3ae7f1c1758f16806907c02bb50`.
- Those two revisions do **not** match.
- GitHub had no `v0.1.1` tag or release. The only tags were `v0.1.1-rc.5` and `v0.1.0`.
- Do not treat `v0.1.1-rc.5` as the current revision.

The prompts below pin the revision the public website instructions recommended at that check: v0.1.1-rc.9 at `71575134a912d8e08244fef34a94abc48e79e5cb`. If you instead use current `main`, or any other revision, write the exact version and commit you actually used.

Retrieve the skill and methodology from that same pinned commit. If you cannot retrieve the exact text, say so. A summary is not the pinned skill.

Pinned rc.9 files:

- Skill: `https://raw.githubusercontent.com/tokunboelegbe/outcome-engineering/71575134a912d8e08244fef34a94abc48e79e5cb/skills/outcome-engineering/SKILL.md`
- Methodology: `https://raw.githubusercontent.com/tokunboelegbe/outcome-engineering/71575134a912d8e08244fef34a94abc48e79e5cb/METHODOLOGY.md`
- Adoption: `https://raw.githubusercontent.com/tokunboelegbe/outcome-engineering/71575134a912d8e08244fef34a94abc48e79e5cb/ADOPTION.md`

If you choose current `main` instead, retrieve the same files from `https://github.com/tokunboelegbe/outcome-engineering` at the commit you record, and state that this differs from the website pin.

## Why two experiments

A fair test has to avoid two traps:

1. If both agents receive predefined acceptance criteria and evidence rules, the control has already been given core parts of Outcome Engineering.
2. If Outcome Engineering is compared only with a weak quick check, a broader process can look better even when a strong existing workflow would have done as well.

Run one or both of the experiments below.

Use the same model, tools, inputs, permissions and budget in both conditions. Use fresh sessions. Randomize which condition runs first. Keep the two outputs, then anonymize them and randomize their order before grading. Use an independent blinded evaluator where possible. The person or agent who produced an output should not be the final grader.

Write grading criteria privately **before** either run. Freeze them. Do not change them after seeing outputs.

## Experiment 1 — normal agent usage versus Outcome Engineering

This tests practical value against how people actually prompt coding agents day to day.

**Control rule:** the control agent gets only the normal natural prompt. It does **not** receive predefined acceptance criteria or evidence rules.

**Outcome Engineering rule:** the other agent receives the same natural task plus the pinned Outcome Engineering skill and methodology.

**Grading rule:** write the grading criteria privately beforehand. Keep them hidden from the control agent. You may also keep them hidden from the Outcome Engineering agent; that agent may form its own checks as part of the method. Grade both outputs later against the private criteria.

### Control prompt — copy only this into a fresh session

Replace the task text with the real task. Do not add acceptance criteria, scorecards, evidence rules or Outcome Engineering instructions.

```text
<Paste the normal prompt you would actually give your agent for this task. Include only the task, the materials the agent would normally receive, and any constraints you would normally state. Do not add acceptance criteria, a scorecard, or instructions to prove the result.>
```

### Outcome Engineering prompt — copy into a separate fresh session

```text
Read the Outcome Engineering skill and methodology from this exact pinned revision:
- Version: v0.1.1-rc.9
- Commit: 71575134a912d8e08244fef34a94abc48e79e5cb
- Skill: https://raw.githubusercontent.com/tokunboelegbe/outcome-engineering/71575134a912d8e08244fef34a94abc48e79e5cb/skills/outcome-engineering/SKILL.md
- Methodology: https://raw.githubusercontent.com/tokunboelegbe/outcome-engineering/71575134a912d8e08244fef34a94abc48e79e5cb/METHODOLOGY.md

Record the revision you used and how you received the text. If you cannot retrieve the exact text, say so instead of guessing. If you use a different revision, stop and record that actual version and commit.

Apply the method proportionately to this task. Do not install anything unless asked. Do not claim persistence you did not verify.

TASK:
<Paste the same normal task prompt used for the control. Do not paste the private grading criteria.>
```

## Experiment 2 — a strong existing engineering workflow versus that workflow plus Outcome Engineering

This tests whether the methodology adds anything beyond disciplined practices a team already uses, such as specs, tests, code review and checklists.

**Control rule:** the control agent receives the task **and** the team's strong existing workflow. Write that workflow down first. Do not weaken it to make Outcome Engineering look better.

**Intervention rule:** the other agent receives the same task, the same existing workflow, **plus** the pinned Outcome Engineering skill and methodology.

**Grading rule:** use the same private frozen grading criteria for both outputs. The existing workflow may already contain checks. That is allowed. The question is whether adding Outcome Engineering changes the outcome, effort, or failure modes.

### Control prompt — strong existing workflow

```text
Complete this task using the existing engineering workflow below. Follow that workflow as written. Do not add Outcome Engineering instructions.

EXISTING WORKFLOW:
<Paste the team's actual specs, tests, review steps, checklists and other practices that would normally apply.>

TASK:
<Paste the task and the materials the agent would normally receive.>
```

### Intervention prompt — same workflow plus Outcome Engineering

```text
Complete this task using the existing engineering workflow below, and also apply Outcome Engineering from this exact pinned revision:
- Version: v0.1.1-rc.9
- Commit: 71575134a912d8e08244fef34a94abc48e79e5cb
- Skill: https://raw.githubusercontent.com/tokunboelegbe/outcome-engineering/71575134a912d8e08244fef34a94abc48e79e5cb/skills/outcome-engineering/SKILL.md
- Methodology: https://raw.githubusercontent.com/tokunboelegbe/outcome-engineering/71575134a912d8e08244fef34a94abc48e79e5cb/METHODOLOGY.md

Record the revision you used and how you received the text. If you cannot retrieve the exact text, say so instead of guessing. If you use a different revision, stop and record that actual version and commit.

EXISTING WORKFLOW:
<Paste the same existing workflow used for the control.>

TASK:
<Paste the same task used for the control.>
```

## Private grading criteria

Write these before either run. Keep them off the control prompt in Experiment 1.

Use observable checks. Examples: "the cited source exists and supports the claim," "the reported defect is confirmed by a second method," "no confidential data appears in the output." Avoid "high quality" or "looks professional."

```text
Private grading criteria (not shown to the Experiment 1 control):
1.
2.
3.
What would count as worse:
What would count as no difference:
```

## Blind grading

1. Remove names, file headers, methodology vocabulary and other clues that reveal which condition produced each output.
2. Randomize the order of the anonymized outputs.
3. Give an independent evaluator the private criteria and the anonymized outputs only.
4. Ask for pass / fail / indeterminate on each criterion, plus time, rework and any unsafe or unverifiable claim.
5. Indeterminate is not a pass.
6. After grading, unblind and record which condition produced which output.

### Blind evaluator prompt

```text
You are an independent evaluator. You did not produce either output. Do not try to guess which workflow produced which output.

Private acceptance criteria:
<Paste the frozen private criteria.>

Output A:
<Paste one anonymized output.>

Output B:
<Paste the other anonymized output.>

For each criterion and each output, answer met, not met, or indeterminate, and quote the evidence. Length, confidence and polish are not quality. A tie or no clear difference is a valid finding.

Finish with one line: "Output A better", "Output B better", "No clear difference", or "Indeterminate", plus the main reason.
```

## What to record

- Experiment number (1, 2, or both)
- Task, sanitized
- Actual framework version and commit used
- How the skill text was received
- Model, tools, permissions and budget
- Run order
- Whether grading was independent and blinded
- Private criteria
- Outcome against those criteria
- Time, cost if known, and human intervention
- Negative results, false positives, missing evidence and limitations

## How to submit

Public submission uses the existing trial-report issue template:

[Open a trial report](https://github.com/tokunboelegbe/outcome-engineering/issues/new?template=trial-report.md)

Fill in the template. Add the experiment number, the actual version and commit, whether the control received only the normal prompt, and whether grading was blinded. Remove confidential, customer and personal details first.

Private feedback is allowed. Use the feedback form on [https://tokunboelegbe.com/outcomeengineering](https://tokunboelegbe.com/outcomeengineering). You may also keep the result entirely private.

Welcome results:

- Outcome Engineering better
- No difference
- Outcome Engineering worse
- Could not start
- Indeterminate

A shorter everyday trial, without this comparison design, remains available in [examples/one-real-task-trial.md](../examples/one-real-task-trial.md). The more rigorous internal protocol remains in [evaluations/README.md](../evaluations/README.md).
