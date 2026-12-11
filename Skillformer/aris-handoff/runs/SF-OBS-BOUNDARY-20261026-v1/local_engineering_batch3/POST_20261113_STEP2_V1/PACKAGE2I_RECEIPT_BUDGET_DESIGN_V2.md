# Package 2i (2h Part B): the watchdog receipt budget, design V2 (2026-11-17)

中文摘要：
- **V1 的复审结果：** BLOCK（CODEX_REVIEW_ATTEMPT56，GPT-6），一个阻断项：新链漏了 finish_proven_withdraw_v1。它是链 s2ef 已有的依赖，被收在 CHAIN_FILES 里；发射被拒并带有证明时，若门在写完策略、撤回账本行之前停下，要靠它补完。它把 CHAIN_S2EF、common v26f 和 runner v26f 写死了，所以会拒绝 s2ei 的计划。V2 的改法：
  - 派生 finish_proven_withdraw_v1i（P2I/），只把链名换成 s2ei，加入 s2ei 的 CHAIN_FILES，并写明恢复命令；s2ef 的原版不动；
  - 按"修一处、推广到同类"，逐个检查了 CHAIN_FILES 里所有不在链目录中的文件：只有这个 finisher 在代码里引用了链专属的模块，其余只在说明文字或数据字段名里提到（见第 2.3 节的表）；
  - 加回归测试：s2ei 的发射带证明被拒，门在写完策略、撤回了部分账本行之后停下；新 finisher 重新核验、只补完剩下的行；第二次运行不写任何东西。
- **非阻断意见的处理：**
  - 第 2 条：更正时间说法。NOT_NEEDED 可以在 term 之前的任何时刻写，不一定离 hard 还有几个小时；清理路径在 sweep 一次就清空时，可能在约 hard − 5 秒时写，新期限会让它从约 1 秒变成最多约 4.5 秒。测试补上这个"提早清空"的情形。
  - 第 3 条：超时测试要核对写入子进程的身份、信号确实发出（SENT）、子进程最终退出并被回收。延迟注入在 .pending 写入并 fsync 之后、改名之前，以重现 b2 的状态。睡眠的子进程不能证明处于不可中断 I/O 的进程会被立刻终止，这一点写明。
  - 第 4 条：措辞改为"降低再发生的风险"，不说"不再需要恢复"。万一再发生就停下报告；b2 专用的恢复工具不能原样用于别的批次。
  - 第 1、5 条：维持。

## 0. Round-1 table (CODEX_REVIEW_ATTEMPT56, BLOCK)
| item | V2 answer | section |
|---|---|---|
| B1 finisher missing from s2ei | finish_proven_withdraw_v1i derived (name swaps only), in s2ei CHAIN_FILES, recovery command documented; s2ef finisher unchanged | 2.2, 2.3 |
| B1 regression | copied-state test: proof-bearing refused s2ei launch interrupted after the policy commit and after partial withdrawal; the finisher re-verifies, withdraws only the rest, idempotent | 3 item 5 |
| generalization (author) | every CHAIN_FILES member outside the chain folder checked for chain-specific code references | 2.3 |
| NB2 timing claims | corrected; early-cleared post-kill case added to the tests | 1, 2.1, 3 item 1 |
| NB3 timeout test strength | writer identity, signal status SENT, exit and reaping asserted; delay after write+fsync, before os.replace; D-state limitation stated | 3 item 1 |
| NB4 wording | "reduced recurrence risk"; stop and report on recurrence; b2 tool not reused unchanged | 2.4 |

## 1. Facts (V1, corrected)
- Supervisor v17 write_watchdog (484-489): deadline `min(time.monotonic() + 1, hard - 0.5)` for proc.bounded_receipt.
- bounded_receipt (process v3 301-327):
  - it forks a writer running atomic_file (pending "xb", write, fsync, os.replace);
  - the parent polls until deadline − 0.1;
  - if the writer is not done by then, the parent calls signal_bound(SIGKILL) without asserting its status, polls until the deadline, waits with WNOHANG and returns False.
- **Caller timing (corrected, NB2):**
  - NOT_NEEDED is written from the cancel loop (449-454) whenever the batch has ended and a cancel scan is clear, at any time before term (hard − 10 s). For a batch that ends normally this is usually long before hard, but not necessarily.
  - CLEARED/UNVERIFIED is written after the term/kill phase (481). proc.sweep (process v3 267-283) returns at once when a census is clear, so write_watchdog can be reached near kill = hard − 5 s, and as late as hard − 1.5 s.
  - The cap hard − 0.5 therefore leaves about 1 s to about 4.5 s on that path.
- b2: a complete canonical pending proof (NOT_NEEDED) and no watchdog.json. The 1 s budget is the plausible cause; the exact failure point is not established.
- Readers:
  - remote v18f readback reads only watchdog.json;
  - accept v17f checks `origin <= written_monotonic < hard`, with the stamp taken before the write (unchanged).

## 2. Change
### 2.1 Supervisor v17i (the only functional change)
- `RECEIPT_SECONDS = 120`; write_watchdog's deadline is `min(time.monotonic() + RECEIPT_SECONDS, hard - 0.5)`.
- The effect differs by path:
  - **NOT_NEEDED written well before hard:** up to 120 s for the writer instead of 1 s;
  - **post-kill path:** the receipt time grows from at most about 1 s to at most about 4.5 s (early-cleared sweep). The hard bound and the term/kill schedule are unchanged.
- Everything else is unchanged: the proof document and schema, the kill on timeout, the return value, the cancel loop, the sweep, and the supervise path with its state/result writers.
- **During a delayed write:**
  - the watchdog and its writer carry the marker, so a concurrent readback sees an active census;
  - such a readback gives RUNNING_BY_READBACK or UNRESOLVED and never a premature terminal acceptance, so the existing conservative readback behavior is kept.

### 2.2 Chain s2ei (derived from frozen s2ef, as 2f derived s2ef)
- **Derivation:** P2I_BUILD_PARTS/derive_chain_s2ei.py, by asserted replacements with token counts per file body.
- **Supervisor:** a4_detached_supervisor_v17i.py = v17 + the 2.1 edit + a header.
- **Name swaps only (v26f/v17f/v2f/v18f/v16g → the i names):**
  - common v26i:
    - CHAIN_FILES, bundle files and process-line patterns name supervisor v17i and the i files;
    - CHAIN_FILES names finish_proven_withdraw_v1i.py in P2I instead of the f finisher;
    - P2I is added to the import path;
  - gate v26i, runner v26i, accept v17i (`import a4_detached_supervisor_v17i as sup`);
  - accept_evidence v2i, bindings v2i;
  - remote v18i: the import, and the launch command names the v17i file;
  - executor v16i from v16g: keeps the sshd fix and records under EXECUTION_V16I.
- **finish_proven_withdraw_v1i (B1),** derived from P2F/finish_proven_withdraw_v1.py:
  - the path insert CHAIN_S2EF → CHAIN_S2EI;
  - the common v26f → v26i and runner v26f → v26i imports;
  - the docstring names;
  - record-root resolution through common v26i record_path, which gives CHAIN_S2EI/A4_ACTIONS for the live policy.
  - Recovery command: `python -I -B P2I/finish_proven_withdraw_v1i.py <bindings with LAUNCH_FINAL.json> [--policy P --ledger-root L]`, used only after a gate v26i stop reported between the launch-result policy commit and the end of its proven_withdraw ledger step.
  - The frozen P2F finisher is unchanged and keeps serving s2ef.
- **Unchanged (imported as is):** attempt_ledger_v2 / v2f, step2_entries_v1, prepare_step2_v2c, make_e_plan_v1, edet_*, q_lock_registry_v1, lock_q_grid_v3, a4_remote_stage_v20, a4_detached_process_v3.
- **Chain s2ef stays frozen** for b2's records. New batches (Q1c first) are bound with bindings v2i and run through chain s2ei, with a new bundle upload carrying v17i.

### 2.3 Sweep of chain dependencies outside the chain folder (generalization)
Every CHAIN_FILES member outside CHAIN_S2EF was searched for chain-specific references in code (CHAIN_S2*, common/gate/runner/accept/remote/supervisor/executor/bindings module names):
| file | finding | action |
|---|---|---|
| P2F/finish_proven_withdraw_v1.py | code: CHAIN_S2EF path (32), common v26f (33), runner v26f (80) | derive v1i (2.2) |
| P2B/attempt_ledger_v2.py | docstring only (accept v16 / accept_evidence_v1 named as event sources) | none |
| P2F/attempt_ledger_v2f.py | docstring (43); line 117 is a proof field name "remote_v18_sha256" of the nonstart record, data only | none |
| step2_entries_v1.py | docstring only | none |
| P2E/prepare_step2_v2c.py, P2B/make_e_plan_v1.py, edet_triple_state_v1.py, edet_report_v3.py, q_lock_registry_v1.py, lock_q_grid_v3.py, a4_remote_stage_v20.py | none | none |

The derivation script re-runs this search on the derived chain and fails if any CHAIN_FILES member outside CHAIN_S2EI still names an s2ef module in code.

Two chain-s2ef-specific tools are not chain dependencies, are not carried, and stay bound to their own chains and instances:
- P2F/recover_nonstart_v1.py (b1 / s2ec legacy);
- P2H/recover_watchdog_pending_v1.py (b2 only).

### 2.4 Not in this package (recommended deferral)
- The remote readback fallback to a complete .pending proof is deferred. A longer budget reduces the recurrence risk; it does not guarantee publication of watchdog.json.
- If publication fails again:
  - stop and report;
  - a new reviewed instance of the 2h method (look, then local certification through the frozen acceptor) may be considered;
  - the b2-specific tool is not reused unchanged.

## 3. Tests
1. **241 unit test P2I/test_p2i_receipt_v1.py** (real a4_detached_process_v3, real fork, pidfd and /proc; the test process carries the marker environment, so the real signal path applies). The writer delay is injected after the pending bytes are written, flushed and fsynced and before os.replace: a test wrapper replaces proc.atomic_file in the forked child and records the writer pid. Cases:
   - (a) delay 2 s, deadline far from hard: v17 returns False and leaves a complete .pending equal to the proof (b2's visible state); v17i returns True, watchdog.json equals the proof, and no .pending remains;
   - (b) early-cleared post-kill path (hard = now + 5, delay 2 s): v17 returns False; v17i's deadline is about now + 4.5 and it returns True;
   - (c) very near hard (hard = now + 1.5, delay 2 s): v17i's deadline is hard − 0.5 and it returns False;
   - (d) stall beyond the budget (RECEIPT_SECONDS patched to 3, delay 10 s): returns False.

   For every False case, assert:
   - the recorded writer pid's identity (ppid = test process) before the kill;
   - the signal_bound status SENT, recorded by a wrapper around the real function;
   - that the writer exited and was reaped: no /proc/<pid> entry for it with the recorded starttime after a short bounded wait;
   - no watchdog.json, and a complete .pending.

   A sleeping child does not prove immediate termination of a process blocked in uninterruptible I/O; the test states this limitation.
2. **Derivation check (local and 241):**
   - supervisor v17 → v17i differs by the header, the constant and the one line;
   - every other derived file differs from its source only by the listed name tokens, including the finisher;
   - common v26i's chain_pins names the i files and finish_proven_withdraw_v1i;
   - the 2.3 search finds no s2ef module named in code.
3. **241 detached suites:** the 2f server tests p2frem and p2fgate (and p2gprobe for the executor), rerun through chain s2ei by a run_server_tests_241p2i layer. The real remote launch with the test bundle and shim then runs supervisor v17i's watchdog to NOT_NEEDED; the test asserts that watchdog.json exists and that no .pending remains.
4. **Local walk walk_s2ei_v1:** bindings v2i on a TEST batch (b9xx) through gate v26i init/open/close/record-result with an injected SSH reply, as W-2f.
5. **B1 regression (in walk_s2ei_v1, copied state):**
   - an s2ei launch whose injected reply is LAUNCH_REFUSED with the never-started proof;
   - gate v26i record-result commits the policy, and its proven_withdraw ledger step stops after partial withdrawal (a TEST row lock, as W-2f L3; and a second case stopping before any row);
   - finish_proven_withdraw_v1i re-verifies the s2ei evidence, withdraws only the remaining rows, and a second run writes nothing;
   - the frozen s2ef finisher refuses the s2ei plan (chain manifest), which documents why the derivation is needed.

## 4. Scope and approvals (unchanged)
- User decision "Yes, start Part B" (2026-11-17).
- Codex design and code reviews; the freeze needs the user's approval.
- The bundle upload and the first s2ei launch go through the normal per-action reviews.
- No contract, hypothesis or amendment change.
