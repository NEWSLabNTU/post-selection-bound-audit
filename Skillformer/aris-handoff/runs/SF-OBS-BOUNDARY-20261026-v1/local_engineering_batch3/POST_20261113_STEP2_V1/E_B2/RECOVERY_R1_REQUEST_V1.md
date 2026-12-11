# Request: real run of recover_watchdog_pending_v1 on b2 (package 2h, 2026-11-17)

中文摘要：
- **要做的事：** 用已冻结的恢复工具，在真实的策略、账本和 entries 上认定 b2 的第一阶段。
  - 写入：恢复文件、第一阶段 entry、账本 6 行 stage1、r1 条目（原始结果原样保留）；
  - 最后一步释放 b2 的占用。
- **依据：**
  - 用户决定 "Yes, start 2h"；
  - 设计复审 PASS（ATTEMPT52），代码复审 PASS（ATTEMPT53）；
  - 已冻结（P2H_FROZEN_SHAS_20261117.txt，用户原话 "Approve freeze"）。
- **副本上的试跑：** walk h2f4 的 case A，从真实状态的副本出发走到完成，结果与门自己的参考逐字节相同。
- **这个动作的性质：**
  - 只改本地的权威记录，不连接服务器；
  - 唯一的服务器接触是运行前那份只读探测；
  - 真实策略或账本在复审之后有任何变化，就不运行，停下报告。
- **独占规程：** 从开始到完成，不批准、不安排、不执行 r2、r3、C7 或任何其他 b2 动作；现在没有任何定时任务。

## 1. Action
Local, on the live policy aris-handoff/config/execution_policy.json, the live ledger LEDGER_S2 and the live entries root ENTRIES_S2. The tool makes no SSH call.

Command (working directory POST_20261113_STEP2_V1; the probe label is the fresh one made right before):
```
python -X utf8 -I -B P2H/recover_watchdog_pending_v1.py --probe-dir ../POST_20261108_STABILIZED_DEPLOY_V1/SERVER_PROBES/<fresh label>
```
No other flag. With the live policy, the tool forces every live root and the pinned look record and decision. It refuses a copy root. --stop-after is not used.

## 2. Frozen inputs and live state at request time
- **Tool:** P2H/recover_watchdog_pending_v1.py 29c5a5c1fd5775a82bafc25c3523cf31f5a682aca91b81eca53de3abc7bbfb6c. Frozen list P2H_FROZEN_SHAS_20261117.txt; code review ATTEMPT53 plus the NB5 cleanup in P2H_CR1_CLEANUP_V1.md / P2H_CR1_DIFF_V1.txt.
- **Frozen modules it calls (chain s2ef, frozen in P2F_FROZEN_SHAS_20261116.txt):**
  - common v26f, runner v26f, accept v17f;
  - step2_entries_v1, attempt_ledger_v2 (v2f for reading);
  - writer tools/update_execution_policy_gate_v8.py (pinned by common's GATE_WRITER_SHA).
- **Plans:** b2 E_B2/bindings/LAUNCH_FINAL.json 34cf3d8e…e588; r1 READBACK_R1_FINAL.json 5d7061ae…f086.
- **r1 record:** CHAIN_S2EF/A4_ACTIONS/a4_s2e_b99548f5_b2_r1/ATTEMPT1 (SUMMARY 19683682…, stdout a46660dd…).
- **Look record:** E_B2/TASKROOT_LOOK2_b2l2 (LOOK.json 26948fd6…, stdout b088558c…); look tool 895763af….
- **Live policy SHA:** 5a671f6ee6caa9af38aa7f48212f1cffb631faa741b1111ea9989baa9a334297.
- **Ledger:** the b99548f5 ledger folder's files (sorted sha256sum, hashed) give 0aef1f8a3d63c9e3ff0543a9350c2645745e6caadde2b6e495549fbb3442297d.
- **Live state S0:**
  - b2 LAUNCHED/LAUNCHED with no terminal; r1 READBACK_PASS UNRESOLVED with no recovery key;
  - the only b2-series entries are b2, b2_bundle and b2_r1;
  - the only approvals in E_B2/bindings are LAUNCH, READBACK1 and UPLOAD_BUNDLE;
  - EXECUTION_V16F and A4_ACTIONS hold only the three allowed names;
  - no policy writer pending file;
  - E_B2/RECOVERY_R1 and ENTRIES_S2/a4_s2e_b99548f5_b2_r1 do not exist;
  - no scheduled job (CronList: none).

## 3. Dry run (copies; CHAIN_S2EF/test-evidence/h2f4/WALK_RESULT.json, case A)
- Copies were made of the live policy, LEDGER_S2 and the real records.
- S0 → DONE in 23 steps (R1-R8, E1-E7, L1-L6, P1, P2).
- The entries are as in design 2.4:
  - r1: readback_result COMPLETE (O's evidence_sha256), readback_result_as_returned = O, watchdog_pending_recovery;
  - b2: RELEASED, terminal_by_readback with recovered_by.
- The entry files and ledger equal the gate's own ledger_step reference byte for byte.
- C7 admission passes; the rerun on DONE writes a RUN record only.
- Cases B-G cover every intermediate state, interference and the refusals (116 invocations).

## 4. Run procedure
1. **Exclusivity (operator rule, design 2.4a):** no r2/r3/C7/other b2 action from step 2 until DONE or a reported stop. CronList must still be empty.
2. **VPN and probe:**
   - VPN check (bare rasdial; reconnect once with `rasdial NEWSLAB442` only if disconnected);
   - a fresh read-only probe `readonly_server_probe_v2.py e2h_<DDHHMM>`;
   - its INSPECTION.json: the probe outcome COMPLETED/exit 0, and no line naming a4_s2e_b99548f5_b2 or its marker → CLEAR, otherwise stop.
3. **Re-check before running:** the live policy SHA and the ledger hash must equal section 2, and E_B2/RECOVERY_R1 and the r1 entry folder must be absent. If anything differs, stop and report without running.
4. **Precheck record:** E_B2/RECOVERY_R1_PRECHECK/ holds policy_before.json (a byte copy) and PRECHECK.json (the SHAs above and the probe label).
5. **Run the command once,** within 30 minutes of the probe.
6. **Post-check** (E_B2/RECOVERY_R1_PRECHECK/POSTCHECK.json):
   - exit 0, state_found S0, 23 steps;
   - r1 and b2 entries as in the dry run, except for the live record pin;
   - no other policy entry changed;
   - six rows with stage1 by r1 and the stage-1 SHA;
   - the stage-1 entry present;
   - every pin resolves.
7. **On a refusal (exit 2) or any other stop:** no retry. Report the state. Resume only by user decision, with a new probe; the tool's state check then classifies the partial state or refuses.

## 5. After (not covered by this request)
- C7 evidence readbacks for b2: bindings v2f `evidence`, each with its own per-action review and delegated approval.
- Part B gets its own design round before the next batch launch.
