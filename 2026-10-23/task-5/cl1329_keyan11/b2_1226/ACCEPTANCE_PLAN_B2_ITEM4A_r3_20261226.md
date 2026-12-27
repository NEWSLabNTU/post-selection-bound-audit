# Acceptance plan, batch 2 item 4 part A, revision 3 (research 11, 2026-12-26)

Supersedes ACCEPTANCE_PLAN_B2_ITEM4A_r2_20261226.md (914b38d6..., kept) for the program version below; every row of revision 1 (a000b2f4...) and revision 2 stays, with the row added here.
Tier 1 - if wrong we lose post-hoc description tables; recovered by a new version of the program and a rerun on the same stored records.
Action: run b2_item4_03.py (sha256 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30) on 241 into the new folder /home/thsxw/cl1329_b2_01/item4run03, read-only on stored records.

Why a version 03: run #12658 of b2_item4_02.py stopped with rc 1 (TypeError in deep_02.ding) at the first simultaneous band: the per-window differences (S minus each arm, M1 minus N6, DenseTNT C and CG minus H) were in the draw table but not in the point table. It wrote no table and no DenseTNT file; the lines it printed before the stop are not used.

Local test: test_b2_item4_02.py run against b2_item4_03.py, run01 24/24 PASS.

| Property | Check (where) | Must pass | Must fail |
|---|---|---|---|
| Every draw column has its point value | `run`: before the draws, each (cell, all or own, quantity) column must have a point array | each cell | a draw column without its point stops before any output |
