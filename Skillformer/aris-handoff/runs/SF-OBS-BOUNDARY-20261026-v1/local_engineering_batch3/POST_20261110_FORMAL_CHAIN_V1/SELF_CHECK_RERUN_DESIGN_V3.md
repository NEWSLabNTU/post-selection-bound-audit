# Self-check: rerun chain design v3

> 中文摘要：v3 送审前的自查。逐项核对第 2 轮的 6 项阻断和预算估算的意见，列出新增的对抗性用例（v2 自查中的 38 条仍然适用，编号沿用，下面从 39 起），以及对 v2 用例的修订。

Author: Claude Opus 5.5, 2026-11-10. Design-level check of `RERUN_CHAIN_DESIGN_V3.md`. The cases of `SELF_CHECK_RERUN_DESIGN_V2.md` still apply, except where §3 below revises them.

## 1. Round-2 items

| Item | Closed by (design v3) |
|---|---|
| 1 Executable path to supervisor v15 | §2.2: new bundle with v15/v17r; the exact watchdog command; imports from the verified bundle root under `-I`; write scope; watchdog-startup tests (a)–(c) |
| 2 One time sample | §6: stamp before spawn = guard sample = `started_at_utc`; 60 s late-spawn refusal in run-one; end bound; §4.2: original margin certified only by the lower receipt bound, straddling reported as unproved |
| 3 Explicit evidence checks | §4.3: progress, agreement and step-0 parsing by the classifier; earlier admissions proven pre-training refusals; overdue per admission (v17r) or attributed by duration (original) |
| 4 Certified terminal versus unresolved | §3.2: state table; certified terminals → (四); reservations without server contact are not attempts; `RELEASED_NOT_RUN` fix |
| 5 Readback sequence | §5.2: r1 → r2 → r3 for the same target and marker, eligible predecessors only; per-invocation probe, VPN and clock measurement, all named in the approval |
| 6 Coexistence | §5.3: P1 kept; P2 job-scoped GPU coverage; later job via a new reply record |
| Estimator | §8: v4 terms kept (E, F = E − T, U bounds, scenarios, occupancy); only the row source changes |

## 2. New adversarial cases

| # | Case | Expected result | Rule |
|---|---|---|---|
| 39 | The upload plan for `a4_dr_bundle` lacks `a4_detached_supervisor_v15.py`, or still holds v14 | refused by common v24 (exact file set) | §2.2 |
| 40 | One bundle file on the server differs by a byte at launch | launch refused before `launch.json` (`verify_files`) | §2.2, test (c) |
| 41 | A test launch uses a copy of the old bundle for `diag_rerun` | refused | §2.2, test (b) |
| 42 | `PYTHONPATH` on the server points to an older `a4_detached_process_v3.py` | ignored under `-I`; the bundle root is first on `sys.path` | §2.2 |
| 43 | The guard passes at t_s, but `Popen` takes 3 s | admission valid: T_cap = t_s + T, and the guard was checked at t_s | §6 |
| 44 | The child starts 75 s after t_s (heavy load) | run-one exits 5 before data, GPU or `training/`; readmission under a fresh guard | §6 |
| 45 | The child starts 59 s after t_s | allowed; its end ≤ T_cap + 59 + 137 s < T_cap + 600 s | §6 |
| 46 | Rerun: recorded remainders < T + 600 at `started_at_utc` | (四) (guard record contradicts) | §4.2 |
| 47 | Original: T_cap = S + I − 600 − 100 (straddling the 300 s interval) | (四) with `MARGIN_UNPROVED`, `REPORT_USER` before use | §4.2 |
| 48 | Original: T_cap = S + I − 950 | margin certified | §4.2 |
| 49 | Accept v14 passes the batch, but run R's failure evidence is `FAILURE_PREFIX_EVIDENCE_INVALID` | the classifier re-parses; if G or progress fails → (四); if D holds as well, both are named | §4.3 |
| 50 | `steps.jsonl` with updates 1…4,800, 4,802… (a gap) | route (ii) unavailable → (四) unless another route proves H unfinished | §4.3 |
| 51 | Failure record `last_completed_update` 9,600, diagnostics `failure` row 9,550 | (四) (G) | §4.3 |
| 52 | Route (二) claimed, but `diagnostics.jsonl` holds an update-0 row | not (二); (四) | §4.3 |
| 53 | Admission 1 exit 2 (not 3), admission 2 final | (四): admission 1 was not a pre-training refusal | §4.3 |
| 54 | Admission 1 exit 3 without a GPU refusal line or observation | (四) | §4.3 |
| 55 | Original: run-level `overdue_terminated`, two admissions, admission 1 lasted 1,900 s | flag attributed to admission 2 (1,900 s < T + 60 s) | §4.3 |
| 56 | Original: flag set, admission 1 lasted T + 130 s, then admission 2 | overdue route unused; termination needs the stderr line or the failure record | §4.3 |
| 57 | Rerun readback outcome `WATCHDOG_KILLED`, zero census, accepted | `TERMINAL_CERTIFIED_NO_RUN_EVIDENCE` → (四) → L out (if R is an L run) | §3.2 |
| 58 | Launch opened, then refused at the open freshness check; runner never created its record | `NOT_RUN_NO_RETRY`, `RELEASED_NOT_RUN`; `RESERVED_NO_CONTACT`; next reservation `_k2` allowed | §3.2 |
| 59 | Launch runner record exists but no `SUMMARY.json` (`UNKNOWN_NO_RETRY`) | `LAUNCH_ACTIVE`; readback r1 eligible; no new reservation | §3.2 |
| 60 | Server launch preflight finds the root absent and refuses (`RELEASED_NEVER_STARTED`) | `NEVER_STARTED_CERTIFIED`; next reservation allowed | §3.2 |
| 61 | `_k2` requested while `a4_dr_<R>` is `LAUNCH_ACTIVE` | refused | §3.2 |
| 62 | `_k4` would be needed | `REPORT_USER` | §3.2 |
| 63 | An entry in a state outside the table (for example `UNKNOWN_NO_RETRY` on a readback) | `REPORT_USER`, no output | §3.2 |
| 64 | `_r3` opened while `_r1` and `_r2` are unused | refused | §5.2 |
| 65 | `_r2` after `_r1` returned `COMPLETE` | refused: the target is released, and the predecessor outcome is not eligible | §5.2 |
| 66 | `_r2` with a marker different from the launch's | refused | §5.2 |
| 67 | Readback 30 h after launch with the launch's clock record | refused: each invocation needs its own clock measurement | §5.2 |
| 68 | Probe shows a same-account `python train.py` outside both roots | P1: refused before init | §5.3 |
| 69 | Probe shows `task_CL108_x` of the other mainline holding 6 GiB of GPU | P2: refused until a CL108 coexistence record with its reply exists | §5.3 |
| 70 | Probe shows the CL98 production entry and an rsync, neither on the GPU | allowed under the bottom line; listed; never signalled | §5.3 |
| 71 | Probe shows CL107 on the GPU | covered by the V3 decision and the CL107 reply | §5.3 |
| 72 | A GPU-holding other-mainline PID whose command line has no `code/task_<JOB>/` segment | P2: uncovered → refused | §5.3 |
| 73 | Budget estimate uses only training seconds of the reruns | not allowed: E and F from the accepted attempts' admission rows are kept | §8 |

## 3. Revisions to v2 cases

| v2 # | Revision |
|---|---|
| 9, 10 | Entry names now include the reservation suffix. A second reservation is allowed only after a no-contact state (cases 58, 60). |
| 11 | The accounting check is the state table (§3.2). Unresolved entries are reported, not hidden. |
| 18 | Superseded by cases 68–72. |
| 21–23 | Guard now on the pre-spawn stamp (cases 43–45). |
| 27 | Superseded by cases 47–48. |
| 32–34 | `RUNNING_BY_READBACK`, `UNRESOLVED` and transport failure stay pending with r2/r3. A certified `WATCHDOG_KILLED` is (四) (case 57). Launch-unknown is `LAUNCH_ACTIVE` (case 59). |

## 4. Arithmetic

- **Guard:** T + 660 = 58,260 s at t_s, against both D and the expiry.
- **End bound:** end ≤ t_s + 60 + T + 120 + 10 + 2 + 5 = T_cap + 197 s. Also end ≥ T_cap: the child's own deadline is `started_child + T` with `started_child ≥ t_s`, and the trainer raises only once `monotonic ≥ deadline`.
- **Clearance from D:** the end comes before D − 463 s, since T_cap ≤ D − 660.
- **Overdue attribution threshold:** an admission is overdue only after its monotonic elapsed time exceeds T + 120 s. A wall elapsed time below T + 60 s therefore excludes it, allowing 60 s for the stamp gap and the drift.
- **Original receipt interval:** [S + I − 300, S + I]. Certified when T_cap ≤ S + I − 900, proved short when T_cap > S + I − 600, unproved in between.

## 5. Residual risks (disclosed)

1. **Exhaustion by GPU contention** (unchanged). A rerun that never gets admitted within W, or that is refused five times, counts as exhausted (amendment §3.1).
2. **Wall-versus-monotonic drift at the lower edge.** This is now smaller than in v2: the child's start lags t_s by spawn time plus interpreter start, and the guard keeps 60 s of slack against D.
3. **One user message per rerun**, plus one other-mainline reply if a new GPU job appears (P2).
4. **Certified terminals without run evidence count as definitive failures** under the existing rule (case 57). A watchdog kill caused by infrastructure would therefore remove the candidate. Changing that would need a separate user decision; it is not proposed here.
