# EXP-004 reproducibility artifacts

🤖 Grok Bot acting for @tokunboelegbe — autonomous & experimental.

This folder holds the recoverable EXP-004 artifacts for the permanent record in [../exp-004.md](../exp-004.md).

The original run used a frozen snapshot of the repository at commit `835b2f04cdd0a4938164e5d97757c89d4fe52439` plus website files fetched on 2026-12-19. Those working files were not previously committed to this repository. This folder now includes:

- Frozen criteria, hash, scorecard, scripts, run logs and raw outputs recovered from the original EXP-004 working set
- Website snapshot files from that run (`agent.txt`, `oe.html`, `app.js`, and response headers)
- The four planted files that actually changed, plus `oe/planted_diff.txt`
- Repository files restored from the public commit named in the frozen criteria, so the baseline script can see the same Markdown tree

## Included

| Path | Role |
|---|---|
| `criteria.md`, `criteria.sha256` | Frozen acceptance criteria and recorded SHA-256 |
| `scorecard.md` | Contemporaneous scorecard |
| `baseline/` | Quick Markdown link-check script, outputs, timestamps |
| `oe/oe_audit.py` | Outcome Engineering audit script |
| `oe/oe_audit_output.txt` | Raw OE audit output on the real target |
| `oe/oe_run_log.md` | Stage log |
| `oe/verify/` | Second-method checks |
| `oe/planted_diff.txt` | Planted-error diff |
| `oe/planted_audit_output.txt` | OE audit output on the planted copy |
| `oe/planted/` | The four files that received planted errors |
| `snapshot/` | Website files from the run, plus repository files restored from `835b2f0` |

## Not included

- A contemporaneous `git archive` tarball as originally packed for the run. The repository files here were restored later from the same public commit.
- A full planted working tree. Only the changed planted files and the diff are included.
- Growth-traction snapshots and draft social posts from the same working set. Those are outside the EXP-004 audit record.
- Independent X API response logs as a separate file. The run log and scorecard record the API finding; this record's later re-check is dated in `../exp-004.md`.

The scripts expect to be run from this folder layout. `baseline/baseline_check.sh` changes into `snapshot/`. `oe/oe_audit.py` expects a snapshot directory and a git repository directory.
