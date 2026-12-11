# Incident: b2 readback r1 READBACK_PASS but UNRESOLVED (watchdog proof absent), 2026-11-17

中文摘要：
- **训练本身：** 6 次运行全部正常结束：
  - 每次退出码都是 0，状态为 CHILD_EXIT0，各自的 training/completion.json 都已读回；
  - batch_result 为 ALL_RUNS_ENDED，state.json 为 COMPLETE，result.json 为 BATCH_TERMINAL；
  - 服务器上已没有任何带我们标记的进程。
- **问题：** 远端读回只有在 watchdog.json 存在、证明 watchdog 正常收尾时，才会给出 COMPLETE。这次读回时 watchdog.json 不存在：
  - 不是因为文件超过 64 KiB 上限，超限会报错，而这次回复里没有错误；
  - watchdog 进程也已经不在了。
- **结果：**
  - 读回 r1 记为 READBACK_PASS，但结果是 UNRESOLVED；
  - 门没有做对账，b2 的占用仍是 LAUNCHED，账本里 6 行仍是"发射待定"；
  - 后续所有动作（C7 证据读回、下一批）都会被这个占用挡住。
- **还剩：** 读回槽 r2、r3；运行授权到 2026-11-20T04:25:22Z。
- **需要用户决定：** 下一步怎么查（见第 3 节）。

## 1. Facts (records)
| item | record | value |
|---|---|---|
| r1 executor | E_B2/r1g_executor_console.txt (v16g, review CODEX_REVIEW_ATTEMPT49, probe e2r1g_p2, VPN e2r1g_v, clock e2r1g_c) | READBACK_PASS, runner 1 call, close 1 |
| r1 remote reply | CHAIN_S2EF/A4_ACTIONS/a4_s2e_b99548f5_b2_r1/ATTEMPT1/stdout.bin | outcome UNRESOLVED; watchdog None; state status COMPLETE (seq 3, child_exit 0); terminal task status BATCH_TERMINAL; census matches [] unknown 0 |
| batch result | RETURNED/batch/batch_result.json | ALL_RUNS_ENDED, finished 2026-11-17T13:19:41Z; six runs CHILD_EXIT0, exit 0, one admission each |
| run durations (UTC) | batch_result | 1001 o 04:33-12:33 (8.0 h); 1001 r 12:33-20:31 (8.0 h); 1002 o 20:31-01:13 (4.7 h); 1002 r 01:13-04:08 (2.9 h); 1003 o 04:08-09:17 (5.2 h); 1003 r 09:17-13:19 (4.0 h) |
| per-run evidence | run_evidence | each run: training/completion.json, child_a1 stdout/stderr, gpu_checks_a1 startup/post_load |
| policy after | execution_policy.json | b2 LAUNCHED / LAUNCHED, terminal_by_readback null; b2_r1 READBACK_PASS, readback_result outcome UNRESOLVED |
| ledger | LEDGER_S2/b99548f5/q1_* | t3 register_launch (b2), pending; no stage1 |

## 2. Code path
- remote v18f readback(), lines 371-466: watchdog.json is read with document(META_CAP). A missing file gives None; a file over the cap raises, and r1 did not raise.
- The outcome becomes state["status"] only when:
  - the watchdog schema matches, and
  - either the status is NOT_NEEDED with a terminal, or the status is CLEARED with a terminal.
  
  Otherwise it stays UNRESOLVED. The batch branch has no other path to COMPLETE.
- supervisor v17 watchdog(), lines 411-481: every normal exit calls write_watchdog → proc.bounded_receipt(root/watchdog.json). A watchdog that is gone without that file ended abnormally (an exception in bounded_receipt or in a scan, or an external termination). That cannot be decided from the r1 reply.
- remote launch() redirects the watchdog's stdout and stderr to <root>/watchdog.stdout and <root>/watchdog.stderr. Those files would show a traceback. They are outside the readback allowlist, so r1 did not return them.

## 3. Options (need the user's decision)
- **A, recommended:** one read-only look at our own task root, a4_s2e_b99548f5_b2:
  - the file listing (names, sizes, mtimes);
  - watchdog.stdout and watchdog.stderr;
  - whether watchdog.json exists.
  
  It reads only our own files, with no write and no signal, as a one-off command recorded like the probe. With the cause known, we design the fix: either a reviewed recovery that certifies the batch from its terminal evidence and a clear census (analogous to 2f's non-start proof), or a remote readback fix.
- **B:** use r2 now. If watchdog.json truly is absent, r2 returns the same UNRESOLVED and spends a slot without new information. Not recommended.
- **C:** go straight to a design package (2h) for a stage-1 certification without the watchdog proof. Riskier without knowing the cause.

Nothing was deleted or signalled; no other process was touched.

## 4. Findings of option A (user: "Yes, option A"; read-only, records TASKROOT_LOOK_b2l1 and TASKROOT_LOOK2_b2l2)
- The task root has no watchdog.json, but it has **watchdog.json.pending** (1,504 bytes, 2026-11-17 21:20:55 Taipei, SHA-256 77154ed84d25d9c66faedd4b9d7f1cd4906f96f64d8ff55f26cbbd77f826817e). watchdog.stdout and watchdog.stderr are empty.
- The pending proof is complete canonical JSON:
  - schema skillformer_a4_detached_watchdog_v2, status **NOT_NEEDED**;
  - entry, marker and plan of b2; written_at 13:20:55Z;
  - two cancel scans.
- **Root cause:** supervisor v17 write_watchdog gives proc.bounded_receipt a deadline of min(now + 1 s, hard - 0.5 s). The forked writer wrote and fsynced the pending file, but the fsync/rename did not finish within about 1 s; the shared disk was under load, with other-mainline processes in D state. The parent then failed the receipt and the watchdog exited 2 without a traceback. The batch itself completed: state COMPLETE, result BATCH_TERMINAL, six runs exit 0, and no marker process remained at r1.
- **Consequence for the chain:** remote readback reads only watchdog.json, so every readback of b2 returns UNRESOLVED (r2 and r3 would too). The run plans pin remote v18f in their chain, so a new remote cannot be used for b2's readbacks without new plans.

## 5. Correction (CODEX_REVIEW_ATTEMPT50 NB4)
- Section 4's root-cause line overstates: the 1-second receipt deadline is a plausible cause. The writer child suppresses its exceptions, so an interruption during fsync or another caught writer error would leave the same visible pending file. Only the completeness of the pending proof is established.

## 6. Resolution (package 2h, 2026-11-17)
- 第 2h 包的恢复工具已在真实记录上运行完成（2026-11-17 约 22:58 台北时间）：
  - 第一次运行时，探测连到了 243，工具在写入前拒绝；
  - 第二次用 241 的探测 e2h_171457 运行，退出码 0，从 S0 走完 23 步。
- b2 的占用已释放；第一阶段认定为 COMPLETE（本地恢复认定），批次状态 ALL_RUNS_ENDED，6 行账本都记为 stage1 COMPLETE。
- r1 读回时的原始结果 UNRESOLVED 原样保留在 readback_result_as_returned。
- 记录：
  - 恢复文件 E_B2/RECOVERY_R1/（恢复记录 639a378c…）；
  - 运行前后检查 E_B2/RECOVERY_R1_PRECHECK/（含 POSTCHECK.json）；
  - 策略 SHA 从 5a671f6e 变为 97cf1db8，只有 b2 和 b2_r1 两个条目改变。
- 接下来：
  - C7 证据读回，每个都要单独的逐动作复审和委托批准；
  - Part B（supervisor 写证明的期限）在下一批发射前单独设计。
