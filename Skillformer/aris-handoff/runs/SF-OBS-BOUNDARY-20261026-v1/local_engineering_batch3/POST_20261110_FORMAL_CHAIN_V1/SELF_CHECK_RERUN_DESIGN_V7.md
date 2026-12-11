# Self-check: rerun chain design v7

> 中文摘要：v7 送审前的自查。核对第 6 轮的 2 项阻断，新增用例 139–147，修订用例 125；其余用例仍然适用。

Author: Claude Opus 5.5, 2026-11-10. Design-level check of `RERUN_CHAIN_DESIGN_V7.md`.

## 1. Round-6 items

| Item | Closed by (design v7) |
|---|---|
| 1 Persistent wall-clock step | §6 step 2a: a pre-spawn clock-consistency check (the UTC and monotonic remainders to D agree within 1 s). On failure there is no spawn and no further admission, and the status is `CLOCK_INCONSISTENT_NOT_SPAWNED`. It is unclassified and gives `REPORT_USER`; the entry still counts as R's extra attempt, so the ledger is preserved (§3.2). Step 6 records `finished_monotonic`. §4.2 evaluates the rerun end window on monotonic durations. Amendment §9 gains two sentences to match. |
| 2 Narrow waiter check | §5.3: (1) waiter evidence refuses for every other-mainline process, whether listed, unlisted or keyless; (2) GPU-work evidence (GPU memory, a training or job entry, a CUDA setting) must belong to a listed, reply-backed job; (3) only processes with neither kind of evidence are covered by the window confirmation. |

## 2. New and revised cases

| # | Case | Expected result | Rule |
|---|---|---|---|
| 125 (revised) | Transient: only the child's wall clock is stepped back 120 s, then admission 2 runs to its cap | admission 1 is a valid exit 5; admission 2 spawns, because the scheduler's clocks are consistent; it is classified normally | §6 |
| 139 | Persistent: the server wall clock steps back 120 s and stays, before admission 2 | no spawn; `CLOCK_INCONSISTENT_NOT_SPAWNED`; `REPORT_USER`; no new reservation | §6, §3.2 |
| 140 | Persistent step before admission 1 | no spawn, same status; no training ran | §6 |
| 141 | Wall step of −120 s while a child is training; it ends at its cap | the end window is evaluated on monotonic durations; (一) if the other conditions hold | §4.2 |
| 142 | The recorded `finished_monotonic − started_monotonic` is T + 900 s | outside [T, T + 600] → not (一); class (四) | §4.2 |
| 143 | Zero-memory `task_CL107_formal_v3/wait.py` (CL107 is listed) | refused | §5.3 check 1 |
| 144 | Keyless `/mnt/disk1/thsxw/unitraj_av2_v1/scripts/wait_gpu.sh` | refused | §5.3 check 1 |
| 145 | Keyless process with `--mode train`, no GPU memory | refused | §5.3 check 2 |
| 146 | Listed CL107 `train_entry.py --mode train` holding GPU memory | covered | §5.3 check 2 |
| 147 | Keyless data rsync, no GPU memory, no waiter or GPU-work pattern | covered by the window confirmation | §5.3 check 3 |

## 3. Residual risks (disclosed)

1. **Exhaustion by GPU contention** (unchanged).
2. **Class (四) by the current text** for `NOT_STARTED_SPAWN_LATE` and for certified terminals without run evidence (unchanged).
3. **A clock-evidence stop uses up R's extra attempt** until the user decides otherwise. A persistent wall-clock step of more than 1 s on the server is rare.
4. **The waiter and GPU-work patterns are command-line heuristics.** They err on the side of refusal, and a refusal comes before init, so the attempt is not used.
