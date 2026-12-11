# Wayformer seed 20261008 — independent changed-batch receipt (CL807 supplement 01)
Tier 2 - if this is wrong, the seed-08 F3 document under CL1001 binds a changed-batch receipt made on the wrong checkpoint or by a changed method; recovered by rerunning the label-free control in minutes [C05]
Action: none
Written 2026-12-07 14:45 (Taipei time), session 「CL462 接续」 (executor).

**Completed: 100 speed-list windows, 300 comparisons, status ready, integrity pass, and no Top-1 changes** [C36].
The largest six-mode first-30-frame coordinate difference is **0.007662848796838854 mm**, and the same value was recomputed on the PC from the four saved prediction files [C36][C37].
For comparison, seed 06's value was 0.007641 mm [C38].
The batch child ran 14:33:16–14:34:18 and exited 0; the control parent exited 0 at 14:34:18 on 2026-12-07, Taipei time [C04].
This is the seed-08 run of supplement 01 section 1, in the MIG gap after the 08 segment [C05][C06][C07].

## Binding and independent execution

Checkpoint 112099a1 (seed 08, epoch 150), the history cache and the ordered speed list are those of the dated binding [C12][C35][C16].
Model, configuration and source identities equal those of the T3 process; precision is float32/highest with deterministic algorithms [C15][C14].
The batch child is a fresh process, pid 1233759, started after the T3 child exited, with its own batch/ directory [C39].
Row A1 was read before the launch at 14:31:55, with no CL807 process on the MIG and verdict OK [C10][C09].
For each of the 100 windows the native S0 is forwarded alone, then first, last and in the middle of reversed companions, as in seed 06's method [C34][C18].
Rows D1, D2 and M6 passed before the launch: the derived files differ from seed 06's only in seed constants, roots and run-bound pins, and the batch layouts are the original ones [C20][C22][C25][C21].

| Item | Observed result |
|---|---|
| Windows / comparisons | 100 / 300 [C36] |
| Layouts | first, last, middle_reversed, each against the target alone [C03] |
| Largest coordinate difference | 0.007662848796838854 mm [C36][C37] |
| Top-1 changes | 0 [C36] |
| Integrity | pass [C36] |
| Disposition | ready; no investigation or hold branch triggered [C36][C32] |

The first, last and middle_reversed prediction files have the same digest (prefix a594a77f), and alone.npz differs (prefix 3dc2633d) [C40].
The PC recomputation gives the same largest difference and zero Top-1 changes for each layout [C37][C30].
The result is in the ready range under the unchanged comparator; no threshold or interpretation was relaxed [C03][C32].

## Originals on 142, PC copies and verification

Target root: /tmp3/thsxw_wf/cl788/controls_s08_20261207_01; receipt batch/CHANGED_BATCH_RECEIPT.json; per-comparison data batch/PER_COMPARISON.json; predictions batch/alone.npz, first.npz, last.npz and middle_reversed.npz [C26].
The 41-artifact target inventory, with path, size and SHA-256 of each, is s08/records/READ_02_INDEX.json [C26][C27].
The receipt, LOADED record, per-comparison data and the four prediction files were copied to s08/records/final_01/batch by sftp [C28][C03][C15].
verify_final_records.py checked 54 identity and aggregation properties [C29], and check_raw_controls.py passed [C31].

## Scope

No label, truth, sealed record, CL807 window prediction file or MTR checkpoint was opened [C05].
No peer process was stopped or signalled, and no registered method was changed [C08].
The T3 receipt for this seed is a separate file; fixed permutation and the formal/certificate packing comparison keep their own receipts [C05].

```claims
C03 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s08\records\final_01\batch\CHANGED_BATCH_RECEIPT.json | 58a5d0144628402d35234220326e1851f9c60b50acb81d3012b758d99fd92a73
C04 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s08\records\final_01\execution\TERMINAL.json | 4519fa2deb3d3510fa79e91a44f06c1dd669f330cf82e452e3c2dd4e3aef11d5
C05 | sha | T5\cl807_wayformer_noise_production\SUPPLEMENT_01_CL807_S07_S08_GATES_LABEL_FREE_CONTROLS.md | 8908f3d6d5f513e3b842aaf2301691359252c1cdb63ef35429f63be809e3ebe7
C06 | sha | T5\cl807_wayformer_noise_production\records\OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt | ce5e5bf925ec6abf4c4cc26290d87e912983b30f61700cbb441184b8bb607fe8
C07 | sha | T5\cl807_wayformer_noise_production\records\OWNER_SIGNATURE_S07_RELEASE_R2_20261207_1353.txt | 607cf595e7f77276ef3bb2c0f49550f3bc8641bf939971e67665005f348ef6fb
C08 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\ACCEPTANCE_PLAN_S07_S08_CONTROLS_r1.md | e490f59b819d63f2478692295f55eb8691b8f2738ca8a88b1bc1284226a9dd01
C09 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\LAUNCH_S08_CONTROLS_A1_RAW.txt | regex ^A1_VERDICT OK$ | exactly 1
C10 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\LAUNCH_S08_CONTROLS_A1_RAW.txt | regex "at":\ "2026\-12\-07T14:31:55\+08:00",\ "chain_exit":\ "0",\ "cl807_processes":\ \[\], | exactly 1
C12 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s08\records\prepared_01\BINDING.json | c0e32b5ead4ecd30c176806ba05040cfcc7c0c776d854782562943774a2ef0d6
C14 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s08\records\final_01\t3\LOADED.json | b361071aef791304d8c4a981f984f28a563e68f76649d1c33625aa2ec43689e1
C15 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s08\records\final_01\batch\LOADED.json | 5742cf8658a8daefdb0ad923f2d629d4c2b5ded26d0d1319ab523e7680ea30bd
C16 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\STEP1_SUMMARY.json | regex "observed":\ "112099a1fc6f7e1a8368616cf1ea99ed418860bde45c550aedfb959f941f33d5" | exactly 1
C18 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s08\package\controls_s08.py | 0bdd95d6f376600c70db878f7de3806066df7b2b97bdcbd622e1933283573f24
C20 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\D1_S08_FINAL_OUTPUT.txt | regex ^RESULT: PASS$ | exactly 1
C21 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\DIFF_S08_CONTROLS_FINAL.diff | 3a258579d7bc8f5da90ebffc4b0ee5afc75acc0c0bc4f96de154f409398f764a
C22 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\D2_S08_OUTPUT.txt | regex ^RESULT: PASS$ | exactly 1
C25 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\MECHANICS_S08_OUTPUT.txt | regex ^RESULT: PASS$ | exactly 1
C26 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s08\records\READ_02_INDEX.json | 6985792db6be8c4fbdbcf03931a73a3b03e10a0e5ca6b5782b852d2a4a06e70f
C27 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s08\records\PARSE_READBACK_02_OUTPUT.txt | regex ^ARTIFACTS 41$ | exactly 1
C28 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s08\records\READ_FINAL_01_SFTP_RAW.txt | regex ^=== local end  | exactly 1
C29 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s08\records\VERIFY_FINAL_01_OUTPUT.txt | regex ^VERIFIED_PROPERTIES 54$ | exactly 1
C30 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s08\records\CHECK_RAW_CONTROLS_01.json | 1aee7949c8316e2a2217045a4f00775211ce71b5ec5ae92b3ed41f5b6fe690b5
C31 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s08\records\CHECK_RAW_CONTROLS_01_OUTPUT.txt | regex "result":\ "PASS" | exactly 1
C32 | sha | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\ACCEPTANCE_AND_EXECUTION_PLAN_r4.md | 2cb515e3cd7e0a3a48f00bbd0ecfb17d83c993735bd8fd0cc00476d3e23b107e
C34 | sha | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\RECEIPT_CHANGED_BATCH_S06_20261205_r3.md | cbfb98edc0d29f1d3dedf587371e1e8d020aa122b3bc0fe4304174193d3a3e60
C35 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s08\records\final_01\batch\LOADED.json | regex "checkpoint_sha256":"112099a1fc6f7e1a8368616cf1ea99ed418860bde45c550aedfb959f941f33d5" | exactly 1
C36 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s08\records\final_01\batch\CHANGED_BATCH_RECEIPT.json | regex "comparisons":300,.*"integrity":"pass",.*"max_xy_mm":0\.007662848796838854,.*"status":"ready","top1_flips":0,.*"windows":100 | exactly 1
C37 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s08\records\CHECK_RAW_CONTROLS_01.json | regex "independent_raw_max_xy_mm":\ 0\.007662848796838854, | exactly 1
C38 | line | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\RECEIPT_CHANGED_BATCH_S06_20261205_r3.md | 12 | contains "0.007641 mm"
C39 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s08\records\final_01\execution\batch_LAUNCH.json | c9b67aa39371b07999354be4f52f9dd9b40eb4c06d2d90777c6d3b924f05ef01
C40 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s08\records\final_01\batch\CHANGED_BATCH_RECEIPT.json | regex "first\.npz":"a594a77f017cb900117142a2b2ae898a610393655310092cd8307ed34c1962c1","last\.npz":"a594a77f017cb900117142a2b2ae898a610393655310092cd8307ed34c1962c1","middle_reversed\.npz":"a594a77f017cb900117142a2b2ae898a610393655310092cd8307ed34c1962c1" | exactly 1
```
