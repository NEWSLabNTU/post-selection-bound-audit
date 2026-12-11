# Package 2h: certify b2 stage 1 from the pending watchdog proof; fix the watchdog receipt budget, design V1 (2026-11-17)

中文摘要：
- **起因：** 见 E_B2/INCIDENT_E_B2_R1_UNRESOLVED_V1.md 第 4 节。
  - b2 正常完成：状态 COMPLETE，结果 BATCH_TERMINAL，6 次运行退出码都是 0，也都有 completion.json。
  - watchdog 的证明在批次结束时已写好，状态为 NOT_NEEDED，内容完整、规范。但最后改名为 watchdog.json 这一步超过了 1 秒期限，所以文件一直停在 watchdog.json.pending。
  - 远端读回只认 watchdog.json，因此 b2 怎么读回都是"未定"，占用和账本一直卡住。
  - 用户决定开始 2h（"Yes, start 2h"）。
- **第一部分（本次实现）：** 本地恢复工具 recover_watchdog_pending_v1。
  - 输入：
    - r1 真实带回的回复；
    - 只读查看取回的 pending 证明，用服务器上的 SHA-256 核对；
    - 一份新的只读探测，证明没有残留进程。
  - 做法：在 r1 的回复里，只把 watchdog 字段换成这份证明，结果按远端自己的规则定为 COMPLETE；其他检查全部交给冻结的 accept_readback（v17f），不新写判定逻辑。
  - 写入（与门的对账写法相同）：
    - b2 的占用释放，并写入 terminal_by_readback；
    - r1 条目记下认定后的结果，原样保留读回时的 UNRESOLVED；
    - 写第一阶段汇总和 6 份 completion；
    - 账本里 6 行各记一条 stage1。
  - 写入只经过审核过的写入器和账本。全程不连服务器；探测只作输入。
- **第二部分（下一批发射前再单独设计、复审）：** 把 watchdog 写证明的期限从 1 秒放宽，做成新的 supervisor 版本和对应的新执行链；并考虑让远端读回在 watchdog.json 缺失时，也能读这种完整的 pending 证明，作为第二道保险。

## 1. Facts
- r1 (executor v16g, CODEX_REVIEW_ATTEMPT49): READBACK_PASS, readback_result outcome UNRESOLVED. The wire is CHAIN_S2EF/A4_ACTIONS/a4_s2e_b99548f5_b2_r1/ATTEMPT1/stdout.bin, pinned by its SUMMARY. It contains:
  - watchdog None; state status COMPLETE; terminal (result.json) task status BATCH_TERMINAL; census matches [], unknown 0;
  - run_evidence for all six runs, with training/completion.json.
- remote v18f readback() (lines 451-466): with a watchdog of schema v2, status NOT_NEEDED and a terminal, the outcome is state["status"]; without a watchdog it stays UNRESOLVED.
- Option A looks (E_B2/TASKROOT_LOOK_b2l1, TASKROOT_LOOK2_b2l2; tools E_B2/taskroot_look_v1.py, v2):
  - the task root has watchdog.json.pending, 1,504 bytes, server sha256sum 77154ed84d25d9c66faedd4b9d7f1cd4906f96f64d8ff55f26cbbd77f826817e;
  - its content is canonical JSON: schema skillformer_a4_detached_watchdog_v2, status NOT_NEEDED, b2's entry, marker and plan, two cancel scans, written 13:20:55Z;
  - there is no watchdog.json.
- Root cause: supervisor v17 write_watchdog → proc.bounded_receipt(deadline = min(now + 1, hard - 0.5)). The forked writer wrote and fsynced the pending file; atomic_file's rename did not happen within the budget. Afterwards the watchdog exits 2 without a traceback.
- accept v17f accept_readback(value, target, plan, ssh_exit) (lines 450-485) and detached_terminal (363-431) check everything about a terminal batch readback, given a wire value whose watchdog field holds the proof:
  - the watchdog binding to the target, and its written_monotonic within the launch budget;
  - status NOT_NEEDED/CLEARED, with the last scan's census clear except the watchdog itself;
  - the launch receipt binding;
  - the state and terminal SHAs, and that state.watchdog is the same instance;
  - the supervisor cleanup clearance;
  - the task envelope and monotonic interval;
  - the batch terminal envelope and the batch file SHAs;
  - accept_runs per-run classes and completion receipts.
- Gate v26f reconcile writes:
  - b2 entry: remote_occupancy RELEASED and terminal_by_readback {readback_entry, summary_sha256, **verified};
  - ENTRIES_S2/<r1>/ stage-1 summary (accept.stage1_summary) and completions (accept.stage1_completions);
  - ledger stage1 per row.
  
  C7 admission (common evidence_target / check_evidence_admission) needs b2 RELEASED with terminal outcome COMPLETE, and the r1 entry READBACK_PASS with readback_result outcome COMPLETE.

## 2. Part A: recover_watchdog_pending_v1 (P2H/, local, one-off for b2, generic in its checks)
### 2.1 Inputs
- E_B2/bindings: LAUNCH_FINAL.json and READBACK_R1_FINAL.json, pinned by the policy entries;
- the live policy with its before-SHA;
- the r1 record folder (SUMMARY, stdout.bin);
- the look record TASKROOT_LOOK2_b2l2: LOOK.json (completed, exit 0, tool SHA), stdout with the sha256sum line and the content;
- a fresh read-only probe record (≤30 min, CLEAR) with no b2 marker process and no command line naming b2's task root;
- the user decision citation (AMENDMENT_REQUEST.md).

### 2.2 Checks (nothing written before all pass)
1. **Policy states.**
   - b2 entry: status LAUNCHED, remote_occupancy LAUNCHED, terminal_by_readback None, completed_action task-launch, locked;
   - r1 entry: READBACK_PASS, readback_result outcome UNRESOLVED, locked;
   - no r2/r3 entries.
2. **r1 record:** chain s2ef runner.record_result(r1 record, r1 plan, pin, summary, target_plan=b2 plan, marker=b2 marker) reproduces the r1 entry's readback_result exactly.
3. **Wire facts:**
   - wire["watchdog"] is None;
   - state.status COMPLETE, and terminal present with its SHA equal to state.result_sha256;
   - census clear (no matches, unknown 0, unreadable 0);
   - the wire identity matches r1.
4. **Pending proof bytes.**
   - The bytes are taken from the look stdout between the ===CONTENT marker and the newline that echo appended; they must re-serialize canonically.
   - The bytes must equal the server's sha256sum.
   - The look record must be COMPLETED, exit 0, read-only, for b2's root, from a pinned tool.
5. **Augmented wire:** value' = wire with watchdog = pending doc and outcome = state.status ("COMPLETE"), the same rule remote v18f applies (watchdog NOT_NEEDED and terminal present). Nothing else changes.
6. **Frozen acceptor:**
   - accept v17f accept_readback(value', target, b2 plan, 0) passes and returns (verified, data) with verified.outcome COMPLETE;
   - every run class comes from accept_runs;
   - batch files equal the terminal's pins.
7. **Fresh probe:** no b2 marker or b2 root in any command line.
8. **Ledger:** six rows pending for b2 (attempt s2_k1, entry b2), no stage1 yet. On resume, already recorded with this recovery's stage-1 SHA.

### 2.3 Writes (in this order; each write-once or through the reviewed writers)
1. E_B2/RECOVERY_R1/:
   - WATCHDOG_PENDING.json: the pending bytes, whose SHA must equal the server SHA;
   - RETURNED/<run>/completion.json: from accept_runs' saved data;
   - WATCHDOG_PENDING_RECOVERY.json (canonical): the pins of every input, augmented-wire SHA, verified-result SHA, tool SHA, user decision.
2. ENTRIES_S2/a4_s2e_b99548f5_b2_r1/: the stage-1 summary from accept.stage1_summary(verified, b2 plan, r1), and the completions from accept.stage1_completions(E_B2/RECOVERY_R1, verified). Same layout as a reconcile.
3. Policy via writer v8, configured as the gate configures it, one call per entry:
   - (a) r1 entry, mode recover-watchdog-pending: readback_result = dict(verified, evidence_sha256 = r1's recorded evidence_sha256), plus readback_result_as_returned (the original UNRESOLVED result) and watchdog_pending_recovery (pin of the recovery record);
   - (b) b2 entry, same mode: remote_occupancy RELEASED, terminal_by_readback = {readback_entry: r1, summary_sha256: r1 SUMMARY SHA, **verified, recovered_by: recovery pin}.
4. Ledger (frozen attempt_ledger_v2 API): stage1(row, s2_k1_<row>, {status: class, readback_entry: r1, summary_sha256: stage-1 SHA}, r1, stage-1 SHA) for each row, as the gate's ledger_step does.

### 2.4 Resume and stops
The tool records every step in the recovery record and skips any step already done with identical bytes or pins. A leftover writer pending or audit file with an unchanged policy, or any foreign state, stops it for a report.

### 2.5 Tests (241 CPU)
- On copies of the real r1 record, wire and look record, with a policy and ledger copy:
  - accepted; the outputs equal what a gate reconcile of a COMPLETE r1 would write (same stage-1 summary bytes as reconcile_equivalent computed through the gate's own ledger_step);
  - C7 admission (common evidence_target, check_evidence_admission) then passes for a C7 plan on the copy.
- Refusals:
  - pending bytes edited (SHA differs);
  - a non-canonical pending proof;
  - a pending proof for another marker or plan;
  - status other than NOT_NEEDED/CLEARED;
  - written_monotonic outside the budget;
  - an r1 record or wire edited;
  - state not COMPLETE;
  - census not clear;
  - a probe showing a b2 process;
  - a policy entry in another state;
  - ledger rows not pending.
- Resume after each write step.

## 3. Part B: the receipt budget (separate design round before the next batch launch)
- supervisor v17 → v17h: write_watchdog's bounded_receipt deadline from now + 1 s to now + 60 s, still bounded by hard - 0.5. This is a new chain version, because the supervisor is in each batch's bundle and in the chain pins.
- Defense in depth, to decide in that round: remote readback accepts a complete canonical watchdog.json.pending as the proof when watchdog.json is absent and the census is clear. The same checks as above apply, done remotely and read-only.
- Not part of Part A's implementation or approval.

## 4. Scope and approvals
- User decision 2026-11-17: "Yes, start 2h". Codex design and code reviews; the freeze with the user's approval; the real run of the tool with a Codex per-action review.
- No contract, hypothesis or amendment change. No server write. The run classes are the frozen acceptor's.
