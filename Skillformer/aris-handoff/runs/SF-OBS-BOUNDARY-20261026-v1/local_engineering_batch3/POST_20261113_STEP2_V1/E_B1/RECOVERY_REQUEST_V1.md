# Request: real run of recover_nonstart_v1 on b1 (package 2f, 2026-11-16)

中文摘要：
- **要做的事：** 用已冻结的恢复工具，在真实的策略和账本上恢复 b1：
  - 把 b1 的占用改为"已证明未启动"；
  - 撤回 Q1 的 6 条待定发射。
- **依据：** 用户决定"Yes, proceed with 2f"（AMENDMENT_REQUEST.md 2026-11-16 一节）；代码复审 PASS（CODEX_REVIEW_ATTEMPT43）；已冻结（P2F_FROZEN_SHAS_20261116.txt）。
- **副本上的试跑结果：** 与设计 3.3 完全一致（f2dry1）。
- **这个动作的性质：**
  - 只改本地的权威记录，不连接服务器，探测记录只作为输入；
  - 运行前要有一份新的只读探测（不超过 30 分钟，CLEAR）；
  - 真实策略和账本在复审之后有任何变化，就停下。
- **需要 Codex 复审：** 本请求、试跑结果和命令。

## 1. Action
Local, on the live policy aris-handoff/config/execution_policy.json and the live ledger LEDGER_S2. No SSH by the tool.

Command (working directory POST_20261113_STEP2_V1; the probe label is the fresh one made right before):
```
python -I -B P2F/recover_nonstart_v1.py E_B1/bindings --out E_B1/RECOVERY --decision ../../../../AMENDMENT_REQUEST.md --probe-dir ../POST_20261108_STABILIZED_DEPLOY_V1/SERVER_PROBES/<fresh label>
```
No --policy and no --ledger-root: the tool then uses the live policy and the project ledger (it refuses a ledger root with the live policy).

## 2. Frozen inputs
- Tool P2F/recover_nonstart_v1.py a4cbd8b1647564069b0d75208f1fbfe404a5635cc951c829dc8f2587b9dc0475 (frozen list P2F_FROZEN_SHAS_20261116.txt). It imports chain s2ec (b1's chain, frozen P2E_FROZEN_SHAS_20261116.txt) for verification and the policy writer, and common v26f / ledger v2f (frozen 2f) for the withdrawal.
- b1 launch plan E_B1/bindings/LAUNCH_FINAL.json 5b4fa5c55679ff004a1e8acec120a298dc0f41c1132b32f83fedab30320a0e97; r1 plan READBACK_R1_FINAL.json 5ac95a93….
- Records CHAIN_S2EC/A4_ACTIONS/a4_s2e_b99548f5_b1/ATTEMPT1 (SUMMARY d7353e13…, stdout aca1b4eb…) and _r1/ATTEMPT1 (SUMMARY 072ffad2…).
- Live policy SHA at request time: 6bd08161f299cf4f1ca5e756a828db79fb0888fd81807e04bf8e01f1f147afcb. Q1 ledger files of plan b99548f5 (sorted sha256sum, hashed): 3a2e8e6e4de1575c7c81be3b9b323b1fcc1c00d42be680b8c9e2ebf1184d2071.
- E_B1/RECOVERY: created empty for this run.

## 3. Dry run (copies; CHAIN_S2EC/test-evidence/f2dry1/DRYRUN_RESULT.json)
- Real probe e1rec_d1 (2026-11-16T04:17:34Z, CLEAR; no command line names b1 or its root) as input.
- exit 0, state E0, steps [policy_released], 6 rows withdrawn (q1_o/r_f_1e3_1001..1003), none already done.
- Entry after: status LAUNCH_UNKNOWN (kept), remote_occupancy RELEASED_NEVER_STARTED, nonstart_recovery {record, resume null}; result_summary_sha256 and task_marker unchanged.
- Rows after: no pending launch; last transition launch_withdrawn with action_record_sha256 = the record's SHA.
- Record: remote error "step-2 batch control names differ", r1 UNRESOLVED / task_root_absent, remote v18 a0f8f234…, rows s2_k1_<row>, tool SHA, user decision section.

## 4. Run procedure
1. VPN check (rasdial), then a fresh read-only probe and its INSPECTION.json (CLEAR; no line naming a4_s2e_b99548f5_b1 or its task root).
2. Re-check that the live policy SHA and the Q1 ledger hash equal section 2. If either differs, stop and report (no run).
3. Run the command once.
4. Post-check:
   - the b1 entry exactly as in the dry run, except the record path, which is now E_B1/RECOVERY/NONSTART_RECOVERY.json;
   - the 6 rows withdrawn by that record;
   - the r1 entry unchanged;
   - no other policy entry changed.
   
   Per carry-forward NB5, read nonstart_recovery.resume from the policy, not from the CLI summary.
5. Any refusal or partial state: stop and report; resume only along design 3.4 (R1-R3) after reporting.

## 5. After
A new Q1 batch b2 through chain s2ef (new entry, new expiry), with its own Codex per-action review before any server action.
