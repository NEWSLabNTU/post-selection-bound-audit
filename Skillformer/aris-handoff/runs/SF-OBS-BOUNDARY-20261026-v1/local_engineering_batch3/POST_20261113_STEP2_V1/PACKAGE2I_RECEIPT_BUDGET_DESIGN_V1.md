# Package 2i (2h Part B): the watchdog receipt budget, design V1 (2026-11-17)

中文摘要：
- **起因：** b2 的 watchdog 证明写完了 .pending，但没有在约 1 秒的期限内改名为 watchdog.json（可能的原因，见 E_B2/INCIDENT_E_B2_R1_UNRESOLVED_V1.md）。结果读回只能给 UNRESOLVED，靠 2h 恢复才收尾。下一批（Q1c）发射前必须修好。
- **改法（只改一处）：** 新的 supervisor v17i 里，写 watchdog 证明的期限从"现在 + 1 秒"改为"现在 + 120 秒"，仍以"hard − 0.5 秒"为上限。
  - 正常结束（NOT_NEEDED）时，证明在批次结束后立即写，离 hard 还有几个小时，所以实际得到 120 秒；
  - 接近 hard 的清理路径（CLEARED/UNVERIFIED）仍受 hard − 0.5 限制，行为不变；
  - 写入子进程超时仍被杀，返回失败，与现在相同。
- **为什么要新链：** supervisor 的文件名被 common、runner、accept、remote 按名字钉住，也在每批上传的 bundle 里。所以按 2f 的做法派生链 s2ei：supervisor v17i 是唯一的功能改动，其余模块只改名字；执行器从 v16g 派生，保留 sshd 修复。链 s2ef 保持冻结，b2 的记录继续由它核验。
- **不做（建议推迟）：** 远端读回在 watchdog.json 缺失时改读完整的 .pending。理由：这会改远端读回的判定，复审面大；有了 120 秒期限，正常路径不再依赖它；万一再发生，2h 的恢复方法可以照搬。若复审认为必须做，另开一轮。
- **测试（241）：**
  - 单元测试：在写入子进程里注入 2 秒延迟，v17 失败、v17i 成功；接近 hard 时期限仍被 hard − 0.5 截住；超时的写入子进程仍被杀；
  - 派生检查：除改名外，supervisor 只有这一处不同；
  - 重跑 2f 在 241 上的 detached 测试（p2frem / p2fgate），改用链 s2ei。

## 1. Facts
- Supervisor v17 lines 484-489:
  ```
  def write_watchdog(root, launch, identity, status, scans, signals, hard):
      proof = {..., "written_monotonic": time.monotonic()}
      return proc.bounded_receipt(root / "watchdog.json", proof, min(time.monotonic() + 1, hard - 0.5), ...)
  ```
- a4_detached_process_v3 bounded_receipt (301-327):
  - it forks a writer that runs atomic_file (pending "xb", write, fsync, os.replace);
  - the parent polls until deadline − 0.1;
  - if the writer has not finished by then, the parent SIGKILLs it (signal_bound) and returns False.
- The caller paths:
  - NOT_NEEDED is written from the cancel loop (lines 449-454) right after the batch ends, long before `term` (hard − 10 s), so hours of budget remain;
  - CLEARED/UNVERIFIED is written after the term/kill sweep (line 481), at most hard − 1.5 s, so less than 1 s remains either way.
- b2: the pending proof was complete (1,504 bytes, canonical, NOT_NEEDED), and watchdog.json was absent. The 1 s budget is the plausible cause; the exact failure point is not established (2h design V3 section 1).
- Readers:
  - remote v18f readback reads only watchdog.json;
  - accept v17f checks `origin <= written_monotonic < hard`, which is unchanged by this fix (the stamp is taken before the write).

## 2. Change
### 2.1 Supervisor v17i (the only functional change)
- New constant `RECEIPT_SECONDS = 120`. write_watchdog's deadline becomes `min(time.monotonic() + RECEIPT_SECONDS, hard - 0.5)`.
- Nothing else changes:
  - the proof document, its schema and the bounded writer;
  - the kill on timeout and the return value;
  - the cancel loop, the term/kill sweep, the supervise path and the state/result writers.
- **Why 120 s:**
  - the watchdog has nothing else to do at that point;
  - the shared 241 disk showed other-mainline processes in D state at b2's end, so fsync stalls of seconds to tens of seconds are plausible;
  - 120 s stays negligible against the batch budget.
- **The effect of a longer write on a concurrent readback is bounded:**
  - while the writer runs, the watchdog and its writer still carry the marker, so a readback in that window sees an active census;
  - it would report RUNNING_BY_READBACK or UNRESOLVED, as before the batch ended;
  - readbacks are run hours later in practice.

### 2.2 Chain s2ei (derived, as 2f derived s2ef)
- **Derivation:** P2I_BUILD_PARTS/derive_chain_s2ei.py, by asserted replacements from the frozen chain s2ef plus executor v16g.
- **Supervisor:** a4_detached_supervisor_v17i.py is v17 with the 2.1 edit and a header.
- **Name swaps, nothing else:**
  - common v26i: CHAIN_FILES, bundle files and the process-line patterns name supervisor v17i and the i files;
  - gate v26i, runner v26i, accept v17i (`import a4_detached_supervisor_v17i as sup`);
  - accept_evidence v2i, bindings v2i;
  - remote v18i: the import, and the launch command names the v17i file;
  - executor v16i, derived from v16g (keeps the sshd fix; records under EXECUTION_V16I).
- **Unchanged imports:** ledger v2 / v2f, step2_entries, prepare v2c, the stage files and a4_detached_process_v3.
- **Every replacement is asserted** by token counts in each file's code body, as in derive_chain_s2ef.
- **Chain s2ef stays frozen** and keeps serving b2's records: its plans pin it, and C7 is done.
- **New batches** (Q1c first) are bound with bindings v2i. Their bundle upload carries supervisor v17i; the launch, readbacks and evidence readbacks run through chain s2ei.

### 2.3 Not in this package (recommended deferral)
- A remote readback fallback to a complete .pending proof when watchdog.json is absent. It would change remote readback semantics and needs its own acceptance review.
- With the 120 s budget, the normal path no longer depends on it.
- If it ever recurs, the 2h method (look, then a local certification through the frozen acceptor) applies by analogy, under a new reviewed instance.

## 3. Tests
1. **241 unit test** (P2I/test_p2i_receipt_v1.py; real a4_detached_process_v3, real fork, pidfd and /proc), with an injected 2 s sleep in the writer child before fsync (test wrapper around atomic_file):
   - v17 write_watchdog returns False and leaves .pending, which reproduces b2's visible state;
   - v17i returns True and leaves watchdog.json byte-equal to the proof;
   - with hard − 0.5 near (hard = now + 1.5), v17i's deadline is hard − 0.5 and the delayed writer is killed (False, no watchdog.json);
   - a writer stalled beyond 120 s, simulated with RECEIPT_SECONDS patched to 3 and an injected 5 s sleep, is killed, and the call returns False.
2. **Derivation check** (local and 241):
   - the supervisor v17 → v17i diff is the header plus the one line and the constant;
   - every other file differs from its s2ef/v16g source only by the listed name tokens;
   - common v26i's chain_pins names the i files.
3. **241 detached suites:** the 2f server tests p2frem and p2fgate (and p2gprobe for the executor), rerun through chain s2ei by a run_server_tests_241p2i layer. The real remote launch with the test bundle and shim then exercises supervisor v17i's watchdog to NOT_NEEDED. The test asserts that watchdog.json exists and that no .pending remains.
4. **Local walk walk_s2ei_v1:** bindings v2i on a TEST batch (b9xx) through gate v26i init/open/close/record-result with an injected SSH reply, as W-2f.

## 4. Scope and approvals
- User decision "Yes, start Part B" (2026-11-17).
- Codex reviews the design and the code. The freeze needs the user's approval.
- The bundle upload and the first launch on chain s2ei go through the normal per-action reviews.
- No contract, hypothesis or amendment change. The Q1c batch itself is a separate step after the freeze.
