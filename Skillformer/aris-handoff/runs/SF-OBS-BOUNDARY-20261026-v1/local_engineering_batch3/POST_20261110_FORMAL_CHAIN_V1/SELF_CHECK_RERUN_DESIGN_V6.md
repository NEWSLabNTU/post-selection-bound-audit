# Self-check: rerun chain design v6

> 中文摘要：v6 送审前的自查。逐项核对第 5 轮的 3 项阻断，新增用例 125–138；v2–v5 自查的其余用例仍然适用。

Author: Claude Opus 5.5, 2026-11-10. Design-level check of `RERUN_CHAIN_DESIGN_V6.md`.

## 1. Round-5 items

| Item | Closed by (design v6) |
|---|---|
| 1 Exit-5 acceptance with a backward clock step | §6: the record carries `admitted_monotonic`, `now_monotonic`, both monotonic deadlines, `auth_expires_at` and `now_utc`. The recorded inputs must match the admission row. All four values are recomputed and compared with `failed_checks`. The cross-sample UTC ordering is dropped. §7: supervisor v15 attests `gpu_checks_dir_present[m]`. §4.3 uses that attestation instead of an empty evidence map. |
| 2 Ambiguous transport failures | §5.2: `transport_connect` needs a positive diagnostic naming `10.4.42.243 port 22`, or the exact banner-timeout line; corroborating lines alone are `other`. `transport_timeout` needs the helper's timeout as its only error, and empty stderr and stdout. The predecessor's phase is re-derived from its raw record at init, open and runner. |
| 3 GPU work before allocation; legacy branch | §5.3: the window question covers GPU work by any unlisted job, including jobs that started but have not yet allocated memory. Fixed contradicting-evidence patterns refuse. v24 replaces v23's `GPU_QUIET ⇒ RUNNING`, the single-reply check and the generic validator for `diag_rerun`, so R1 true with RUNNING false is valid. |

## 2. New adversarial cases

| # | Case | Expected result | Rule |
|---|---|---|---|
| 125 | Case 74 (child 90 s late by monotonic time, wall clock stepped back 120 s), then admission 2 runs to its cap | admission 1 is a valid exit 5 (`failed_checks = ["elapsed"]`); linkage valid; admission 2 classified normally | §6, §4.3 |
| 126 | Exit-5 record whose `admitted_monotonic` differs from the row's `started_monotonic` | invalid → (四) | §6 |
| 127 | Exit-5 record whose recorded `remaining_auth_wall_s` differs from `auth_expires_at − now_utc` by 30 s | invalid → (四) | §6 |
| 128 | Exit-5 admission with `gpu_checks_dir_present[m] = true` | not a late-spawn refusal → (四) | §4.3, §7 |
| 129 | Exit 255, stdout empty, stderr empty | `other` | §5.2 |
| 130 | Exit 255, only `Connection closed by 10.4.42.243 port 22` | `other` | §5.2 |
| 131 | Exit 255, `ssh: connect to host 10.4.42.243 port 22: Connection timed out` | `transport_connect`, eligible | §5.2 |
| 132 | Exit 255, `ssh: connect to host 10.9.9.9 port 22: Connection timed out` (wrong host) | `other` | §5.2 |
| 133 | Traceback on stderr, then the helper's timeout, no stdout | `other` | §5.2 |
| 134 | Helper timeout plus a stdout cap error | `other` | §5.2 |
| 135 | `_r1` summary says `transport_connect`, but its raw `stderr.bin` has no positive diagnostic | `_r2` refused at init | §5.2 |
| 136 | CL107 listed with its reply; at the readback probe CL107 has finished | R1 true, RUNNING false, accepted | §5.3 |
| 137 | Unlisted `task_CL110/train_entry.py --mode train`, no GPU memory yet | refused (contradicting evidence) | §5.3 |
| 138 | The window confirmation still has the v5 wording (waiters named, but nothing about GPU work by unlisted jobs) | refused until the confirmation is refreshed with the v6 wording | §5.3 |

## 3. Residual risks (disclosed)

1. **Exhaustion by GPU contention** (unchanged).
2. **Class (四) by the current text.** This covers both `NOT_STARTED_SPAWN_LATE` and certified terminals without run evidence (unchanged).
3. **The contradicting-evidence patterns are heuristics on command lines.** They refuse conservatively. They cannot prove that a process is not GPU work; that fact rests on the user's window confirmation, which is the purpose of the R1-style evidence.
4. **A real transport failure whose client message is not in the fixed list leads to `REPORT_USER`.** One user message then resolves it.
