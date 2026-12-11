# Wayformer seed 20261007 — independent changed-batch receipt (CL807 supplement 01)
Tier 2 - if this is wrong, the seed-07 F3 document under CL1001 binds a changed-batch receipt made on the wrong checkpoint or by a changed method; recovered by rerunning the label-free control in minutes [C05]
Action: none
Written 2026-12-07 14:45 (Taipei time), session 「CL462 接续」 (executor).

**Completed: 100 speed-list windows, 300 comparisons, status ready, integrity pass, and no Top-1 changes** [C36].
The largest six-mode first-30-frame coordinate difference is **0.011460388040384177 mm**, and the same value was recomputed on the PC from the four saved prediction files [C36][C37].
For comparison, seed 06's value was 0.007641 mm [C38].
The batch child ran 14:29:09–14:30:43 and exited 0; the control parent exited 0 at 14:30:43 on 2026-12-07, Taipei time [C04].
This is the seed-07 run of supplement 01 section 1, in the MIG gap after the 08 segment [C05][C06][C07].

## Binding and independent execution

Checkpoint 1ed3f76a (seed 07, epoch 150), the history cache and the ordered speed list are those of the dated binding [C12][C35][C16].
Model, configuration and source identities equal those of the T3 process; precision is float32/highest with deterministic algorithms [C15][C14].
The batch child is a fresh process, pid 616875, started after the T3 child exited, with its own batch/ directory [C39].
Row A1 was read before the launch at 14:25:10, with no CL807 process on the MIG and verdict OK [C10][C09].
For each of the 100 windows the native S0 is forwarded alone, then first, last and in the middle of reversed companions, as in seed 06's method [C34][C18].
Rows D1, D2 and M6 passed before the launch: the derived files differ from seed 06's only in seed constants, roots and run-bound pins, and the batch layouts are the original ones [C20][C22][C25][C21].

| Item | Observed result |
|---|---|
| Windows / comparisons | 100 / 300 [C36] |
| Layouts | first, last, middle_reversed, each against the target alone [C03] |
| Largest coordinate difference | 0.011460388040384177 mm [C36][C37] |
| Top-1 changes | 0 [C36] |
| Integrity | pass [C36] |
| Disposition | ready; no investigation or hold branch triggered [C36][C32] |

The first, last and middle_reversed prediction files have the same digest (prefix c5dbf627), and alone.npz differs (prefix b506173a) [C40].
The PC recomputation gives the same largest difference and zero Top-1 changes for each layout [C37][C30].
The result is in the ready range under the unchanged comparator; no threshold or interpretation was relaxed [C03][C32].

## Originals on 142, PC copies and verification

Target root: /tmp3/thsxw_wf/cl788/controls_s07_20261207_01; receipt batch/CHANGED_BATCH_RECEIPT.json; per-comparison data batch/PER_COMPARISON.json; predictions batch/alone.npz, first.npz, last.npz and middle_reversed.npz [C26].
The 41-artifact target inventory, with path, size and SHA-256 of each, is s07/records/READ_02_INDEX.json [C26][C27].
The receipt, LOADED record, per-comparison data and the four prediction files were copied to s07/records/final_01/batch by sftp [C28][C03][C15].
verify_final_records.py checked 54 identity and aggregation properties [C29], and check_raw_controls.py passed [C31].

## Scope

No label, truth, sealed record, CL807 window prediction file or MTR checkpoint was opened [C05].
No peer process was stopped or signalled, and no registered method was changed [C08].
The T3 receipt for this seed is a separate file; fixed permutation and the formal/certificate packing comparison keep their own receipts [C05].

```claims
C03 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\final_01\batch\CHANGED_BATCH_RECEIPT.json | 657b7f5ef41fb195a70709ee4cd90d65f97c9bea5092c71be3ad5026bcabd042
C04 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\final_01\execution\TERMINAL.json | ed9a920cb09cd37d2c4e6a30b932a28f6362bbdfa59514d1a63fc9d0272ddc3c
C05 | sha | T5\cl807_wayformer_noise_production\SUPPLEMENT_01_CL807_S07_S08_GATES_LABEL_FREE_CONTROLS.md | 8908f3d6d5f513e3b842aaf2301691359252c1cdb63ef35429f63be809e3ebe7
C06 | sha | T5\cl807_wayformer_noise_production\records\OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt | ce5e5bf925ec6abf4c4cc26290d87e912983b30f61700cbb441184b8bb607fe8
C07 | sha | T5\cl807_wayformer_noise_production\records\OWNER_SIGNATURE_S07_RELEASE_R2_20261207_1353.txt | 607cf595e7f77276ef3bb2c0f49550f3bc8641bf939971e67665005f348ef6fb
C08 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\ACCEPTANCE_PLAN_S07_S08_CONTROLS_r1.md | e490f59b819d63f2478692295f55eb8691b8f2738ca8a88b1bc1284226a9dd01
C09 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\LAUNCH_S07_CONTROLS_A1_RAW.txt | regex ^A1_VERDICT OK$ | exactly 1
C10 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\LAUNCH_S07_CONTROLS_A1_RAW.txt | regex "at":\ "2026\-12\-07T14:25:10\+08:00",\ "chain_exit":\ "0",\ "cl807_processes":\ \[\], | exactly 1
C12 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\prepared_01\BINDING.json | 2e97d9f4243325385803abd60e89287ae8c663c64647c570b02f4e8836cb4d8f
C14 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\final_01\t3\LOADED.json | 283da63862d37f66c463959bd4197dcdde0ce10e1073da1cb6bd93ab1b2e9e74
C15 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\final_01\batch\LOADED.json | 2520163bb7a54fe9ac2adc8621195635a505ae0206683f2352032bf922e420b2
C16 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\STEP1_SUMMARY.json | regex "observed":\ "1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f" | exactly 1
C18 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\package\controls_s07.py | c16aeee63c9474abcbb8d6310adbcd0fb9543d14f0555cab54a9ac11dd31f759
C20 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\D1_S07_FINAL_OUTPUT.txt | regex ^RESULT: PASS$ | exactly 1
C21 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\DIFF_S07_CONTROLS_FINAL.diff | 59e1e8b9def0b4d16d9832114bc51432884e0d096dac9143c0d4e11eec4bdf3c
C22 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\D2_S07_OUTPUT.txt | regex ^RESULT: PASS$ | exactly 1
C25 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\MECHANICS_S07_OUTPUT.txt | regex ^RESULT: PASS$ | exactly 1
C26 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\READ_02_INDEX.json | eb9ce600df81f9d18b4fcae3b3c4fced27e12d85b2d469110585c6a07396706d
C27 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\PARSE_READBACK_02_OUTPUT.txt | regex ^ARTIFACTS 41$ | exactly 1
C28 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\READ_FINAL_01_SFTP_RAW.txt | regex ^=== local end  | exactly 1
C29 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\VERIFY_FINAL_01_OUTPUT.txt | regex ^VERIFIED_PROPERTIES 54$ | exactly 1
C30 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\CHECK_RAW_CONTROLS_01.json | c48d32cfdf3594908faf4f2fec4909bdaac943d669eb7d10fbddff75ba49655b
C31 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\CHECK_RAW_CONTROLS_01_OUTPUT.txt | regex "result":\ "PASS" | exactly 1
C32 | sha | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\ACCEPTANCE_AND_EXECUTION_PLAN_r4.md | 2cb515e3cd7e0a3a48f00bbd0ecfb17d83c993735bd8fd0cc00476d3e23b107e
C34 | sha | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\RECEIPT_CHANGED_BATCH_S06_20261205_r3.md | cbfb98edc0d29f1d3dedf587371e1e8d020aa122b3bc0fe4304174193d3a3e60
C35 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\final_01\batch\LOADED.json | regex "checkpoint_sha256":"1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f" | exactly 1
C36 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\final_01\batch\CHANGED_BATCH_RECEIPT.json | regex "comparisons":300,.*"integrity":"pass",.*"max_xy_mm":0\.011460388040384177,.*"status":"ready","top1_flips":0,.*"windows":100 | exactly 1
C37 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\CHECK_RAW_CONTROLS_01.json | regex "independent_raw_max_xy_mm":\ 0\.011460388040384177, | exactly 1
C38 | line | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\RECEIPT_CHANGED_BATCH_S06_20261205_r3.md | 12 | contains "0.007641 mm"
C39 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\final_01\execution\batch_LAUNCH.json | 2b28181373f6ec7f7bbe319b9ed37119d5019b89968ae48f9c5fae46f01c2389
C40 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\final_01\batch\CHANGED_BATCH_RECEIPT.json | regex "first\.npz":"c5dbf627338eb1ef2058ec5c55d1271cd999ccea5ac996e1eb3dfe3b882cd007","last\.npz":"c5dbf627338eb1ef2058ec5c55d1271cd999ccea5ac996e1eb3dfe3b882cd007","middle_reversed\.npz":"c5dbf627338eb1ef2058ec5c55d1271cd999ccea5ac996e1eb3dfe3b882cd007" | exactly 1
```
