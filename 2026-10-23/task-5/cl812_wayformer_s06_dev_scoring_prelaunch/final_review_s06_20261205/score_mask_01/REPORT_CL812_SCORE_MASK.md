# CL812 Wayformer 20261006 | Scoring mask submission for coordination
Tier 1 - An incorrect projection changes the registered development support. Retain the frozen F3 tree and review the isolated score revision before signing.
Action: none

## Affected source and score invocation

Local paths relative to D:\Codex\2026-10-23\task-5 and full SHA-256 appear in C01–C05. Only registered_scores.py changes (C01 → C02). The CLI copy (C03 → C04) is byte-identical. The unified patch C05 applies to C01. The real F3 launch remains bound to /home/thsxw/cl812_s06_rehearsal_01/candidate_01/scoring_entries.py and its original sibling adapter. The saved real F3.json SHA-256 is b1fd19d7cb3b78fa71ba906531b2ac806f2802d315b7d39243b8065c7a591a4b. [C01][C02][C03][C04][C05][C07][C08]

Prepared 241 command for the unsigned scoring sheet (the request path and hash are signature-time fields). [C04][C08][C14]

```sh
PYTHONPATH=/home/thsxw/cl812_s06_rehearsal_01/candidate_01:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl812_s06_rehearsal_01/score_mask_01/scoring_entries.py score <score-request-path> <score-request-sha256>
```

Python's script directory comes first, then the three explicit PYTHONPATH roots in the displayed order, then the interpreter defaults. Intended registered_scores.py: /home/thsxw/cl812_s06_rehearsal_01/score_mask_01/registered_scores.py (bec7fac511609dba68e08cc67ff7325388a13a729559b2128be338aee84ef6ec). The existing F3 command starts in /home/thsxw/cl812_s06_rehearsal_01/candidate_01, whose manifest binds /home/thsxw/cl812_s06_rehearsal_01/candidate_01/registered_scores.py to ed0331919dc0915201a8344eaa9bf7d3e566049fb0575e8a05a85d48ae4eef4d. Target-side resolution of the new module remains OPEN. Automatic approval rejected staging internal code to 241. Read-only connections for the existing entry also ended before remote execution (#5939, #5940). C14 records the attempted staging and import check, not a successful execution. No scoring request, reservation, development label read or rehearsal run in this submission. [C01][C02][C04][C08][C14]

## Evidence reconciliation for the unsigned sheet

| Property | Reusable observation and applicability |
|---|---|
| Shared projection (WALK access two; E4/E8/E17) | 2,915 unique reader calls for both ledgers. Formal calls Labels.read once and certificate takes labels.projected by identical window order. Both radius stages take the same mapping. The matched raw subset serves descriptive certificate F3; malformed entries stay outside labels.raw. [C02][C03][C09][C10][C11] |
| Registered scoring (E5–E7/E9–E10/E16) | For each role the paired fixture produced 2,563,170 action rows and 2,915 window rows, zero flagged rows. score_window, registered losses, best selection and residual handling are byte-preserved by the single hunk. These counts describe the fixture. [C01][C02][C05][C09][C11][C13] |
| Commit order and outputs (same E items) | Formal ACTIONS/WINDOWS/RECEIPT committed first, followed by formal radii, certificate commit and descriptive certificate F3. Both radius receipts passed. Primary and backup matched within each role; formal and certificate have distinct receipt digests in DEC05_AUDIT_RESULT. The complete pair observed successful writes, with no exception or write failure. [C03][C09][C10][C11] |
| New raw binary check, outside the earlier fixture evidence | Labels.read lines 64–69 applies NumPy membership to the original first 30 mask values before registered.read_label converts them to bool. Valid all-one/true scores; a binary prefix containing zero remains unscorable. Trailing values do not participate. Existing coordinate finiteness and registered shape checks persist. PC in-memory cases cover boolean, numeric, tail, mixed zero/nonbinary, negative, NaN, text, short/rank, and nonfinite coordinates. [C02][C05][C06][C12][C13] |
| Owner disposition | Lines 71, 98 and 115–118 of C02 propagate window_id and reason into <request.destination or request.backup>/<formal or certificate>/INVALID_WINDOWS.json. Each committed role receipt binds its invalid count, file hash and owner_disposition_required. The ordinary binary-zero case stays in WINDOWS.jsonl. Local check exercised both role writers with the same Labels instance. [C02][C03][C06] |

```claims
C01 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/exec/registered_scores.py | ed0331919dc0915201a8344eaa9bf7d3e566049fb0575e8a05a85d48ae4eef4d
C02 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/score_mask_01/registered_scores.py | bec7fac511609dba68e08cc67ff7325388a13a729559b2128be338aee84ef6ec
C03 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/exec/scoring_entries.py | 595839d1b46373b0f402af439befdbb0f1d8bb227ab4276b57304784fd8fbe5d
C04 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/score_mask_01/scoring_entries.py | 595839d1b46373b0f402af439befdbb0f1d8bb227ab4276b57304784fd8fbe5d
C05 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/score_mask_01/SCORE_MASK.diff | c662c90772cf120549d576b8e1faa8906fa773731a68f89d6d7dbc3f6e70a4cf
C06 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/score_mask_01/LOCAL_MASK_CHECK.txt | 85ecfbc2eac94f532db49042ff22e5c0dbf4d724606f24a7dfc506a7c8396075
C07 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/real_f3_06_01/primary/F3.json | b1fd19d7cb3b78fa71ba906531b2ac806f2802d315b7d39243b8065c7a591a4b
C08 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/real_f3_06_01/launch.sh | a736354c0ca08e1edd1eae7c6830072e7cfdda952a156e9511302726fa6961a3
C09 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/DEC05_AUDIT_RESULT.txt | 98a822e9c3edfe8688a8f7532b2a001aa29227d0ff6e05088ecd209f64373332
C10 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/WALK_CL812_S06_DEV_r3.md | 7c3d1ec6ed9b1d28ffbed32d683ab3b4399fa1655eae17d239389650ff373a69
C11 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/EVIDENCE_CL812_S06_DEV_r3.md | 51bba4da131282048228bf97eac01b4cfae96847f4d3086372add43f882d7f16
C12 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/HANDOFF_CL812_S06_F3_AND_MASK.md | bf2348f8c6da494f67a526b63929f748814614a8afbb6d55ed1e2faae13b64a0
C13 | sha | cl471_wayformer_training/cl787_stage_a/wfledger/scoring.py | a6bc9aa3adb6c30304396de6aa97e1eab4e48bd4ab55a08a3e77aecdd4ab8e12
C14 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/score_mask_01/STAGE_AND_RESOLVE.sh | 70c9265274d0141495b18d4ae335adeccf1419ce4affd0d1252779a6da9a2d03
```
