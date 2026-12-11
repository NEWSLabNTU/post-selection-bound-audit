# SkillFormer ResearchStudio experiment scope

This project uses the project-local ARIS skills in `.agents/skills/`. The installed ARIS source is pinned at commit `18bceb3c71c638bef58096274e1c9a6d323dbc0a`; automatic upstream updates are disabled.

Before research work, read:

- `aris-handoff/idea-stage/docs/research_contract.md`
- `aris-handoff/refine-logs/EXPERIMENT_PLAN.md`
- `aris-handoff/refine-logs/EXPERIMENT_TRACKER.md`
- `aris-handoff/config/preregistration.json`
- `aris-handoff/config/execution_policy.json`
- `aris-handoff/audit/ARIS_SECURITY_AUDIT.zh.md`

The contract is `SF-OBS-BOUNDARY-20261026-v1`. The scientific question is already selected. Enter through `experiment-bridge` with the supplied plan and `BASE_REPO=false`. Do not run idea discovery or the full `research-pipeline`. Do not automatically add experiments, change confirmatory hypotheses, rewrite the contract, or start paper writing. Put substantive proposals in `AMENDMENT_REQUEST.md`; only an explicit user decision creates a new contract version. Preserve negative results.

Initial ARIS policy is `AUTO_DEPLOY=false`, `SANITY_FIRST=true`, `CODE_REVIEW=true`, and `MAX_PARALLEL_RUNS=1`. Treat these as workflow guidance and enforce the current authorization in `execution_policy.json` before every process. Installation itself does not authorize training.

The local mini engineering pilot is limited to the authorization recorded in `execution_policy.json`. Formal S1-S9 work remains locked until the data roles, protocol parameters, compute budget, and formal-test unlock are recorded. The laboratory RTX 5090 and full nuPlan resource statement does not supply an SSH endpoint, data path, GPU count, or compute budget.

The 2026-10-26 local P0 capture is verified at `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/preflight/`, but the overall P0 gate is `PRECONDITION_BLOCKED`. Treat the 100 historical panel parents as excluded from D0/V0/A/B and the 17 engineering-pilot parents as excluded from unseen B. The deserialized pilot cache is not unseen B. Filename-derived mini parent names are inventory candidates, not formal metadata identities.

Use the existing WSL source at `/home/thsxw/real-Skillformer-master/real-Skillformer-master`. It has user changes. Do not reset, replace, commit, or push it. Do not use `git add -A`. Use unique output directories and preserve the historical parent-log exclusions and pilot exposure ledger.

The project-local `experiment-queue` patch closes and tests audit findings F01/F02: failed jobs block dependents, and completion requires exit status 0 plus an authenticated attempt/config record and a validated new final artifact. The 2026-10-26 engineering self-test passed. Production use remains disabled until project-specific manifests and validators, data roles, protocol parameters, compute budget, and formal-test unlock are recorded. Enforce real time and compute limits; do not mistake the queue self-test for research evidence.

No automatic Git push, GPU rental, paid external model API, W&B upload, Feishu notification, instance destruction, or upstream update is authorized. Keep credentials out of project files and logs. Reviewer scores do not unlock the final test split, revise the contract, or prove venue acceptance. Record reviewer identity and whether review is same-family provisional or known cross-family.

When an ARIS helper is needed in WSL, resolve `repo_root` from `.aris/installed-skills-codex.txt`. The Windows source mirror is `.aris/vendor/aris`.
