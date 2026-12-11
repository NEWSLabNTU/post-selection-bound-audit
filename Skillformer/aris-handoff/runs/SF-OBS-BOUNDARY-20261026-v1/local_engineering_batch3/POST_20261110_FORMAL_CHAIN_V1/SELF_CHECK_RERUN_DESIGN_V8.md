# Self-check: rerun chain design v8

> 中文摘要：v8 送审前的自查。核对第 7 轮的 2 项阻断，新增用例 148–153；其余用例仍然适用。

Author: Claude Opus 5.5, 2026-11-10. Design-level check of `RERUN_CHAIN_DESIGN_V8.md`.

| # | Case | Expected result | Rule |
|---|---|---|---|
| 148 | Case 140 end to end: UTC steps back 120 s after launch and before admission 1; the clock stop occurs; the supervisor writes its terminal within 120 s, so the UTC finish precedes the UTC start | monotonic interval check passes; wire accepted; zero census → occupancy released; classifier `UNCLASSIFIED_CLOCK_STOP`; `REPORT_USER`; attempt counted | §7, §4.3, §3.2 |
| 149 | Forward step of 120 s: T + 700 s monotonic, T + 580 s UTC | `CLOCK_INCONSISTENT_NOT_SPAWNED` (the clock check takes precedence), not `NOT_STARTED_DEADLINE` | §6 step 2a |
| 150 | Clocks consistent; supervised remainder T + 500 s | `NOT_STARTED_DEADLINE` → (三) | §6 step 2a |
| 151 | Clock stop recorded, but the recorded values show the clocks agree | verification fails → (四) | §4.3 |
| 152 | Clock stop after admission 1 ended with exit 3 (a verified GPU refusal) | `UNCLASSIFIED_CLOCK_STOP`; linkage verified; `REPORT_USER` | §4.3 |
| 153 | Monotonic `child_finished_monotonic − child_started_monotonic` exceeds `child_hard` | terminal rejected (interval bound) | §7 |

**Residual risks** are unchanged from v7.
