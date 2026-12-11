# Self-check: rerun chain design v4

> 中文摘要：v4 送审前的自查。逐项核对第 3 轮的 6 项阻断和补充 v5.1 的两句措辞，新增对抗性用例 74–98，并修订若干旧用例。v2、v3 自查中其余用例仍然适用。

Author: Claude Opus 5.5, 2026-11-10. Design-level check of `RERUN_CHAIN_DESIGN_V4.md`. The cases of `SELF_CHECK_RERUN_DESIGN_V2.md` and `SELF_CHECK_RERUN_DESIGN_V3.md` still apply, except where §3 below revises them.

## 1. Round-3 items

| Item | Closed by (design v4) |
|---|---|
| 1 Monotonic child guard; real threshold at re-acceptance | §6 steps 3–5: stamp, supervised deadline and authorization deadline passed as monotonic values; the child checks `0 ≤ elapsed ≤ 60` and both remainders ≥ T + 600 before data or GPU. §4.2: `required_s = T + 660`, and the recorded remainders must be ≥ T + 660. |
| 2 Exit 5 on the last admission | §6: exit 5 counts toward `max_admissions`; the last-admission exit 5 gives `NOT_STARTED_SPAWN_LATE`. §4.3: its evidence and class (四) under the current text. Tests: five exit-5 refusals, and mixed sequences through acceptance. |
| 3 Linkage | §4.3: scheduler status compared across the three records; supervisor class checked by its own mapping table; zero-admission path; route (二) requires a complete `diagnostics.jsonl` and accepts an agreeing `failure` row. |
| 4 Reservations; `LAUNCH_TERMINAL` | §3.2: run-wide rules at init, open and runner; superseded lower indexes refused; `LAUNCH_TERMINAL` → `LAUNCH_ACTIVE`, occupancy retained. |
| 5 Readback init/open; transport proof | §5.2: separate init and open conditions; runner `failure_phase`, only `transport` eligible; tests for a real transport error, an invalid envelope and a write failure. |
| 6 Waiters | §5.3: the job-or-waiter flag is true whenever any other-mainline process is present; per-job coverage by a reply or by the user's listed confirmation; the quiet question names waiters. |
| §9 sentences | Amendment §9 now gives proof A (no SSH contact) and proof B (verified pre-spawn refusal) separately, and compares T_cap + 600 s with the interval. |

## 2. New adversarial cases

| # | Case | Expected result | Rule |
|---|---|---|---|
| 74 | Wall clock stepped back 120 s between the stamp and the child's start; the child really starts 90 s late | the monotonic elapsed time is 90 s, so exit 5 | §6 step 5 |
| 75 | The child starts 30 s late, but the authorization deadline now leaves T + 590 s | exit 5 (remainder below T + 600) | §6 step 5 |
| 76 | Recorded remainders T + 610 at `started_at_utc` | (四): below the T + 660 threshold that was applied | §4.2 |
| 77 | Recorded `required_s` = T + 600 | (四) | §4.2 |
| 78 | Recorded UTC and monotonic remainders differ by 5 s | (四): they must agree within 1 s | §4.2 |
| 79 | Five admissions, all exit 5 | `NOT_STARTED_SPAWN_LATE` → (四); accept v15 accepts the evidence with no GPU observation | §4.3, §6 |
| 80 | Admissions 3, 5, 3, 5, 3 | `NOT_STARTED_GPU` → (三) | §4.3 |
| 81 | Admissions 5, 5, then a guard refusal | `NOT_STARTED_DEADLINE` → (三) | §4.3 |
| 82 | Exit-5 admission whose stdout line shows elapsed 12 s and both remainders ≥ T + 600 | not a verified late-spawn refusal → (四) | §4.3 |
| 83 | Exit-5 admission that left a `gpu_checks_a<m>` directory | (四) | §4.3 |
| 84 | Original batch: scheduler `CHILD_EXIT0`, supervisor class `COMPLETE` | consistent; proceeds to the completion checks | §4.3 table |
| 85 | Original batch: scheduler `CHILD_FAILED`, class `UNKNOWN` | consistent; classified on the explicit checks | §4.3 table |
| 86 | Scheduler status `CHILD_FAILED` in `batch_state` but `CHILD_EXIT0` in the terminal's scheduler record | (四) | §4.3 |
| 87 | `NOT_STARTED_DEADLINE` with no admissions and no run directory | (三) directly (zero-admission path) | §4.3 |
| 88 | Route (二): `diagnostics.jsonl` holds only a `failure` row (budget error, phase `step0_evaluation`) that agrees with the failure record | route (二) allowed, provided the other conditions hold | §4.3 |
| 89 | Route (二): the `failure` row's phase disagrees with the failure record | (四) | §4.3 |
| 90 | Route (二): `diagnostics.jsonl` absent | route (二) unavailable for the original batch → (四) | §4.3 |
| 91 | `_k1` locked, then `_k2` created after proof A for `_k1`; later someone opens `_k1` | refused at open (superseded); runner v24 also refuses | §3.2 |
| 92 | `_k2` launched (`LAUNCH_ACTIVE`); a new `_k3` init | refused (rule 1) | §3.2 |
| 93 | Launch acknowledgement `LAUNCH_TERMINAL` | occupancy stays `LAUNCH_UNKNOWN`; readback r1 required; no classification from the acknowledgement | §3.2 |
| 94 | Init of `_r2` while `_r1` is absent | refused | §5.2 |
| 95 | Open of `_r2`: the entry exists `LOCKED_NOT_STARTED`, `_r3` absent, and `_r1` closed with `RUNNING_BY_READBACK` | allowed | §5.2 |
| 96 | `_r1` is `READBACK_FAILED` with `failure_phase = validation` (receipt mismatch) | `_r2` not eligible → `REPORT_USER` | §5.2 |
| 97 | Probe shows `task_CL108_queue/wait.py` of the other mainline, not in `===APPS` | the job-or-waiter flag is true; CL108 is uncovered; refused unless the approval lists CL108 and the user confirmed it, or a CL108 reply record exists | §5.3 |
| 98 | The approval listed CL107 and CL98; the execution probe also shows CL110 | refused; a new approval is needed | §5.3 |

## 3. Revisions to earlier cases

| Earlier # | Revision |
|---|---|
| v2 35, v3 47 | Margin now compared as T_cap + 600 s against [S + I − 300, S + I]. Case 47 (T_cap = S + I − 700, so T_cap + 600 = S + I − 100, inside the interval) stays `MARGIN_UNPROVED`. Case 48 (T_cap = S + I − 950, so T_cap + 600 = S + I − 350, below the interval) stays certified. |
| v3 44 | Late spawn is now measured on the monotonic clock (case 74). |
| v3 58, 60 | Renamed states: `RESERVED_NO_SSH` (proof A) and `REFUSED_BEFORE_SPAWN` (proof B). |
| v3 59 | `UNKNOWN_NO_RETRY` launch is `LAUNCH_ACTIVE` (unchanged); `LAUNCH_TERMINAL` added (case 93). |
| v3 70 | The CL98 production entry and an rsync without GPU memory now need coverage too: the user's listed confirmation in the approval, or a reply record. The flag is true whenever they are present. |
| v3 72 | Superseded by the job definition in §5.3 (`unidentified:<executable>` jobs need coverage like any other). |

## 4. Arithmetic

- **Child entry check.** It requires elapsed ≤ 60 and both remainders ≥ T + 600. The guard gave ≥ T + 660 at t_s, so a child within 60 s always passes the remainder checks, apart from monotonic and wall-clock disagreement on the authorization side (case 75).
- **End bound** (unchanged). The end lies in [T_cap, T_cap + 197 s]; clearance from D is ≥ 463 s.
- **Original margin.** Certified when T_cap + 600 ≤ S + I − 300. Proved short when T_cap + 600 > S + I. Unproved in between.

## 5. Residual risks (disclosed)

1. **Exhaustion by GPU contention** (unchanged).
2. **`NOT_STARTED_SPAWN_LATE` is class (四).** It requires the fifth admission to start more than 60 s late after four refusals. This is remote, but its consequence is "candidate out". Changing its class would need a user decision; none is proposed.
3. **Certified terminals without run evidence are class (四)** (unchanged from v3).
4. **More user interaction in two cases:**
   - each rerun's approval may need per-job confirmations whenever uncovered other-mainline jobs are present (for example CL98 or an rsync);
   - a new GPU job needs a reply from the other mainline.
