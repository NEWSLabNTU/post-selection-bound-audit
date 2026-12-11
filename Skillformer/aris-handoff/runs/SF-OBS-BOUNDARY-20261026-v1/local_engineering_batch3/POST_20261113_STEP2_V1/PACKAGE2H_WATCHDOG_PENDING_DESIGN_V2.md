# Package 2h: certify b2 stage 1 from the pending watchdog proof, design V2 (2026-11-17)

中文摘要：
- **V1 的复审结果：** BLOCK（CODEX_REVIEW_ATTEMPT50，GPT-6），一个阻断项：没有定义中途停下后的各种状态和续做方法；恢复记录在被策略钉住之后还会被改写。V2 的改法：
  - **写入顺序：** 先写一份只写一次、此后不再改动的恢复记录；再写第一阶段文件；再逐行写账本；然后改 r1 条目；最后才释放 b2 的占用。
    - 释放占用是最后一步，所以中途停下时，b2 仍挡住所有其他动作，部分完成的状态不可能被当作放行。
  - **状态集合：** 明确列出起始状态、每一个允许的中间状态和完成状态。续做时重新核验 r1 原始回复与保存下来的原始结果，重新计算认定结果，并要求已写入的每一处都与预期逐字节相同。其他任何状态一律停下报告。
  - **进度：** 不写进恢复记录，由已审计的写入推断。每次运行的新探测另写一份只写一次的运行记录。
- **非阻断意见的处理：**
  - 第 2 条：查看结果的认证明确为：LOOK.json 的 stdout 摘要、精确命令与根目录、钉住的工具 SHA；r1 记录按门的做法，用已知的发射确认 SHA 复核；
  - 第 3 条：新探测只作命令行检查；进程标记不存在的证据，来自 r1 已经认证过的普查；
  - 第 4 条：根因措辞改为"可能的原因"；
  - 第 1、5 条：照办，认定结果写明是"本地恢复认定"，不是服务器原始回复。

## 0. Round-1 table (CODEX_REVIEW_ATTEMPT50, BLOCK)
| item | V2 answer | section |
|---|---|---|
| B1 partial commits and resume | ordered writes with release last; exact state set S0, P1..P4, DONE; resume re-verification; foreign states refuse | 2.4, 2.5 |
| B1 stable recovery record | the record is written once, before any other write, from inputs only (no progress); per-run probe evidence goes to separate write-once RUN_<n>.json | 2.3 |
| B1 no permission from partial states | b2 stays LAUNCHED until the final write; conflict and C7 admission therefore refuse every other action until DONE | 2.4 |
| B1 tests | interruption after the record, the stage-1 files, each ledger row and the r1 write; a completed rerun is a no-op; references resolve after completion | 2.7 |
| NB1 wording | "local recovery certification" throughout; the original stdout, SUMMARY and returned result are kept | 2.4 |
| NB2 evidence authentication | look record: LOOK.json digests, exact argv, root, tool SHA; r1 record_result with b2's acknowledged launch SHA | 2.2 |
| NB3 probe wording | fresh probe = command-line check only; marker absence = r1's authenticated census | 2.2 |
| NB4 root cause | "plausible cause"; the exact I/O failure point is not established | 1 |

## 1. Facts (V1 section 1, with one correction)
The b2 batch completed. r1 returned an UNRESOLVED readback without a watchdog proof. The task root holds a complete canonical watchdog.json.pending (status NOT_NEEDED, b2 identity, SHA-256 77154ed8…) and no watchdog.json.

**Plausible cause:** the watchdog's receipt writer had a deadline of about 1 s (min(now + 1, hard - 0.5)) and did not complete the rename within it. The child suppresses its own exceptions, so an interruption during fsync or another caught writer error would leave the same visible state. The exact failure point is not established; only the completeness of the pending proof is.

## 2. Part A: recover_watchdog_pending_v1 (P2H/, local; no server writes)
### 2.1 Inputs
- the b2 launch plan and the r1 plan (E_B2/bindings; pinned by the policy entries);
- the live policy;
- the r1 record folder (SUMMARY.json, stdout.bin, stderr.bin);
- the look folder E_B2/TASKROOT_LOOK2_b2l2 (LOOK.json, stdout.txt, stderr.txt) and its tool E_B2/taskroot_look_v2.py (SHA pinned in the tool);
- a fresh read-only probe folder (≤30 min, CLEAR inspection);
- the recovery folder E_B2/RECOVERY_R1/;
- --ledger-root and --entries-root (live by default; copies in tests).

### 2.2 Evidence authentication (all before any write)
- **r1 record:** chain s2ef runner.record_result(r1 record, r1 plan, r1 pin, SUMMARY, target_plan = b2 plan, marker = b2 entry's task_marker, launch_sha = b2 entry's launch_result.launch_sha256), exactly as gate reconcile and record-result call it. It must reproduce the original returned result: the r1 entry's readback_result in S0, or its readback_result_as_returned in later states. The wire is then the bytes of stdout.bin (pinned by the SUMMARY).
- **Look record:**
  - LOOK.json: outcome COMPLETED, exit 0, read_only, one connection, no retry;
  - tool_sha256 = SHA(taskroot_look_v2.py) = the pinned SHA;
  - argv = the tool's transport.ssh_argv(the tool's REMOTE), recomputed by importing the pinned tool;
  - the REMOTE names exactly b2's task root;
  - stdout_sha256 = SHA(stdout.txt).
  
  Then parse stdout.txt:
  - the sha256sum line names exactly <b2 root>/watchdog.json.pending;
  - the bytes between "===CONTENT\n" and the echo's newline, plus the file's own final newline, form the pending bytes; their SHA must equal the sha256sum value, and they must be canonical JSON;
  - "===WDJSON\nABSENT".
- **Wire facts:**
  - watchdog None; state COMPLETE; terminal present with SHA = state.result_sha256;
  - census: no matches, unknown 0, unreadable 0. This is r1's authenticated marker census, re-validated by the acceptor.
- **Fresh probe (supplementary, command lines only):** COMPLETED, exit 0, CLEAR inspection; no command line names b2's task root, its bundle root or its marker. It does not prove the absence of marker-carrying processes; r1's census does.

### 2.3 The recovery record (written once, immutable)
E_B2/RECOVERY_R1/WATCHDOG_PENDING_RECOVERY.json is written with open("xb") before any other write. It is a deterministic function of the inputs:
- pins of: r1 SUMMARY, stdout.bin, the r1 plan, the b2 plan, LOOK.json, the look stdout, the look tool;
- the pending bytes' SHA and their copy E_B2/RECOVERY_R1/WATCHDOG_PENDING.json (written once just before);
- the augmented-wire SHA; the recovered verified result and its SHA; the run completions' SHAs;
- the tool's own SHA;
- the user decision, as section title and quoted words.

It carries no timestamp and no progress field. On resume it must be byte-identical to a fresh recomputation.

Per invocation, E_B2/RECOVERY_R1/RUN_<n>.json (write-once, n = 1, 2, …) records:
- the fresh probe label and its inspection SHA;
- the state found;
- the steps written.

### 2.4 Writes, in this order (release last)
1. **R:** WATCHDOG_PENDING.json, RETURNED/<run>/completion.json (accept_runs' saved bytes), then WATCHDOG_PENDING_RECOVERY.json.
2. **E:** ENTRIES_S2/a4_s2e_b99548f5_b2_r1/: the stage-1 summary (accept.stage1_summary(verified, b2 plan, r1)) and the completions (accept.stage1_completions(E_B2/RECOVERY_R1, verified)). These are step2_entries_v1 write-once files, as in reconcile.
3. **L1..L6:** ledger stage1 for each row in spec order (frozen attempt_ledger_v2), {status: class, readback_entry: r1, summary_sha256: stage-1 SHA}, action record = stage-1 SHA, as gate ledger_step.
4. **P1:** the r1 entry via writer v8 (configured as the gate), mode recover-watchdog-pending. It writes:
   - readback_result = dict(verified, evidence_sha256 = the returned result's evidence_sha256);
   - readback_result_as_returned = the original result;
   - watchdog_pending_recovery = {record pin, "kind": "local recovery certification"}.
5. **P2 (final):** the b2 entry, same mode:
   - remote_occupancy RELEASED;
   - terminal_by_readback = {readback_entry: r1, summary_sha256: r1 SUMMARY SHA, **verified, "recovered_by": record pin}.

The "local recovery certification" wording marks the result as derived here, not as the server's reply.

Until P2, b2 is LAUNCHED:
- common conflict refuses every other launch or readback;
- evidence_target refuses C7 without RELEASED/COMPLETE.

So no partial state grants permission to any other action.

### 2.5 State set and resume
Let X be the recomputed expected values (record bytes, entry files, ledger transitions, policy entries).
| state | condition | next step |
|---|---|---|
| S0 | no recovery folder files; no stage-1 entry; six rows pending for b2; r1 entry = original; b2 = LAUNCHED, no terminal | R |
| P-R | recovery files present and equal to X; the rest as S0 | E |
| P-E | + stage-1 entry files equal X | L1 |
| P-Lk | + rows 1..k recorded with exactly X's stage1 transition, rows k+1..6 pending | L(k+1) |
| P-P1 | + all six rows recorded; r1 entry = X's P1 entry | P2 |
| DONE | + b2 entry = X's P2 entry | nothing; report done |

Any other combination stops the tool for a report. That includes:
- a writer pending or audit file with the policy unchanged;
- a row with another stage1;
- r1 changed but rows missing;
- b2 released with r1 original;
- any file differing from X.

Every invocation re-runs 2.2 in full against the preserved original result, recomputes X, and only then checks the state.

### 2.6 C7 afterwards
DONE is exactly what a gate reconcile of a COMPLETE r1 leaves (plus the recovery keys). C7 admission (evidence_target, check_evidence_admission) is unchanged, and the C7 plan is generated by bindings evidence as usual. COMPLETE here is the stage-1 terminal certification only; it decides no C7 engineering gate and no Q decision.

### 2.7 Tests (241 CPU; copies of the real r1 record, wire, look folder and tool, and a policy and ledger copy)
- **Accepted:**
  - DONE equals a reconcile reference: the gate's ledger_step("stage1", …) run on a second copy with the same verified result, compared byte for byte on the entry files and ledger transitions;
  - C7 admission passes for a C7 plan generated on the copy;
  - every pin in the policy entries resolves.
- **Interruption** (the tool stopped after each of R, E, L1..L6 and P1): the next invocation completes, and a run on DONE writes nothing new (a RUN record only).
- **Refusals:**
  - pending bytes edited;
  - the look stdout edited (digest mismatch);
  - LOOK.json argv or root differing;
  - the look tool SHA differing;
  - a non-canonical pending proof;
  - a proof for another marker or plan;
  - status other than NOT_NEEDED/CLEARED;
  - written_monotonic outside the budget;
  - r1 SUMMARY or stdout edited;
  - a different launch acknowledgement SHA;
  - state not COMPLETE; census not clear;
  - a probe naming b2;
  - foreign states per 2.5: a row with another stage1, b2 released with r1 original, a leftover writer pending file, a changed stage-1 file, a changed recovery record.

## 3. Part B (unchanged from V1): a separate design round before the next batch launch; not approved here.

## 4. Scope and approvals (unchanged)
User decision "Yes, start 2h". Codex design and code reviews. Freeze and the real run each need the user's approval, and the run also needs a Codex per-action review. No server write; no contract or amendment change.
