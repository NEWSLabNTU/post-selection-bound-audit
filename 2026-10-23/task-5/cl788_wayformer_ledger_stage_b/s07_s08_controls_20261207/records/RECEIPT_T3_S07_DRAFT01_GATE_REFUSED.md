# Wayformer seed 20261007 — T3 execution receipt (CL807 supplement 01)
Tier 2 - if this is wrong, the seed-07 F3 document under CL1001 binds a T3 receipt made on the wrong checkpoint or by a changed method; recovered by rerunning the label-free control in minutes [C05]
Action: none
Written 2026-12-07 14:42 (Taipei time), session 「CL462 接续」 (executor).

**Completed on the registered support: original repeats and P1/P2/P3 outputs are bitwise invariant in both arms; the fixed positive control changes both trajectories and mode probabilities** [C01][C02].
The T3 child ran 14:25:12–14:29:09 and exited 0; the control parent exited 0 at 14:30:43 on 2026-12-07, Taipei time [C04].
This is the seed-07 run of supplement 01 section 1: seed 06's control package with the seed constants changed and the work root renamed [C05].
It ran in the MIG gap after the 08 segment, under the owner's 11:03 ruling 3 [C06], and in the order the owner's 13:53 signature keeps [C07].

## Admission, binding and loading

Row A1 of the plan was read before the launch at 14:25:10: 08 chain exit 0 and no CL807 process on the MIG [C10].
MIG memory in use was 196608 bytes, and the verdict was OK [C11][C09][C08].
The dated BINDING and POSITIVE_SELECTION were written by the CPU preparation before any model loading, and read back before the launch [C12][C13].
Both processes loaded the seed-07 epoch-150 checkpoint 1ed3f76a, float32/highest, deterministic [C17][C14][C15].
Step 1 had checked that checkpoint file on 142 against its binding [C16].
Row Q1 passed on the execution request, and its must-fail case (the same request with seed 06's checkpoint digest) was refused [C23].

| Role | Path on 142 and source lines (from LOADED) | SHA-256 prefix |
|---|---|---|
| Loaded Wayformer adapter | /tmp3/thsxw_wf/cl788/controls_s07_20261207_01/package/wfledger/adapter.py, lines 95–122 | 21667517 [C19][C14] |
| Object-value editor | /tmp3/thsxw_wf/cl788/controls_s07_20261207_01/package/controls_s07.py, lines 23–42 | c16aeee6 [C18][C14] |
| Forward dispatcher | same file, lines 122–124 | c16aeee6 [C18][C14] |

Row D1 passed: the derived files differ from seed 06's only in seed constants, roots and run-bound pins; the diff is kept [C20][C21].
Row D2 passed: the package equals seed 06's except the control file [C22].
Rows M1–M6 passed on the derived mechanics checks before the launch [C25].

## Fixed positive control

The selection was made from inputs alone at 11:41:24, before any forward: ordinal **0**, window prefix **00a5a6579eb9**, native slot **1**, object **d6a9f218d62f55bf**, P1 constant **7** [C37].
It repeats seed 06's selection [C36], and row Q2 passed with its must-fail case refused [C24].
**Trajectory changed: yes; mode probabilities changed: yes; original and edited Top-1: 4 and 4 (zero-based)** [C38].
The largest coordinate change of the selected case is max_abs_xy 0.12246894836425781, in the model's output units [C38].
The required disjunction passed without a winner change, and no alternative case was selected [C02].

## Registered padding results

Arm A holds the 959 underfull native inputs in 8 batches; arm B holds the 3100 deletions on the 100 speed-list windows in 100 batches [C01].

| Arm | Pass | Compared inputs | Skipped | Changed | Top-1 changes | Nonfinite |
|---|---|---:|---:|---:|---:|---:|
| A | P1 | 959 | 0 | 0 | 0 | 0 [C01] |
| A | P2 | 956 | 3 | 0 | 0 | 0 [C01] |
| A | P3 | 959 | 0 | 0 | 0 | 0 [C01] |
| B | P1 | 3100 | 0 | 0 | 0 | 0 [C01] |
| B | P2 | 3100 | 0 | 0 | 0 | 0 [C01] |
| B | P3 | 3100 | 0 | 0 | 0 | 0 [C01] |

The independent original repeat is bitwise identical in both arms [C01].
Per arm, the R0, R0prime, P1, P2 and P3 files are byte-identical: prefix 69297954 in arm A and 59222e20 in arm B, recomputed on the PC by check_raw_controls [C39][C30].
The three skipped A P2 inputs are the same inputs as seed 06's (row Q2 found the prepared inputs equal), where they have no occupied non-target slot and keep the registered placeholder [C24][C33].
No padding difference was observed on this support, so attribution is not stopped and no reproducible T3 difference is reported, per seed 06's dispositions [C32].
This holds for this checkpoint and these registered inputs and perturbations [C01].

## Originals on 142, PC copies and verification

Target root: /tmp3/thsxw_wf/cl788/controls_s07_20261207_01; receipt t3/T3_RECEIPT.json; per-input records t3/A/PER_INPUT.json and t3/B/PER_INPUT.json; the R0, R0prime, P1, P2 and P3 prediction files stay beside them on 142 [C26].
The 41-artifact target inventory, with path, size and SHA-256 of each, is s07/records/READ_02_INDEX.json, parsed from the read-back raw output [C26][C27][C40].
31 records and small outputs were copied to s07/records/final_01 by sftp [C28]; verify_final_records.py checked 54 identity and aggregation properties [C29], and check_raw_controls.py passed [C31].
The dated input records are in s07/records/prepared_01 [C12][C13].

## Scope

No label, truth, sealed record, CL807 window prediction file or MTR checkpoint was opened [C05].
No peer process was stopped or signalled, and no registered method was changed [C08].
The changed-batch test has its own receipt; fixed permutation and the formal/certificate packing comparison are not part of this supplement [C05].
Row M8 (attribution and disposition) is met by the receipt, verify_final_records.py and check_raw_controls.py above [C29][C31].

```claims
C01 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\final_01\t3\T3_RECEIPT.json | de8972b24930b15e2452b908061a1ed4b57741847e2613aa026a3c3d20619c20
C02 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\final_01\t3\POSITIVE_CONTROL.json | b34b6d15d7594ee841eeea3e83e46d385804fa5aa85eeba81963a1dcba753002
C04 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\final_01\execution\TERMINAL.json | ed9a920cb09cd37d2c4e6a30b932a28f6362bbdfa59514d1a63fc9d0272ddc3c
C05 | sha | T5\cl807_wayformer_noise_production\SUPPLEMENT_01_CL807_S07_S08_GATES_LABEL_FREE_CONTROLS.md | 8908f3d6d5f513e3b842aaf2301691359252c1cdb63ef35429f63be809e3ebe7
C06 | sha | T5\cl807_wayformer_noise_production\records\OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt | ce5e5bf925ec6abf4c4cc26290d87e912983b30f61700cbb441184b8bb607fe8
C07 | sha | T5\cl807_wayformer_noise_production\records\OWNER_SIGNATURE_S07_RELEASE_R2_20261207_1353.txt | 607cf595e7f77276ef3bb2c0f49550f3bc8641bf939971e67665005f348ef6fb
C08 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\ACCEPTANCE_PLAN_S07_S08_CONTROLS_r1.md | e490f59b819d63f2478692295f55eb8691b8f2738ca8a88b1bc1284226a9dd01
C09 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\LAUNCH_S07_CONTROLS_A1_RAW.txt | regex ^A1_VERDICT OK$ | exactly 1
C10 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\LAUNCH_S07_CONTROLS_A1_RAW.txt | regex "at":\ "2026\-12\-07T14:25:10\+08:00",\ "chain_exit":\ "0",\ "cl807_processes":\ \[\], | exactly 1
C11 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\LAUNCH_S07_CONTROLS_A1_RAW.txt | regex "mig_used":\ 196608, | exactly 1
C12 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\prepared_01\BINDING.json | 2e97d9f4243325385803abd60e89287ae8c663c64647c570b02f4e8836cb4d8f
C13 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\prepared_01\POSITIVE_SELECTION.json | b213d395991067ccbfc106846db9f2bf571b3e90509ccb54d5ba8ea09bbdd0c6
C14 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\final_01\t3\LOADED.json | 283da63862d37f66c463959bd4197dcdde0ce10e1073da1cb6bd93ab1b2e9e74
C15 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\final_01\batch\LOADED.json | 2520163bb7a54fe9ac2adc8621195635a505ae0206683f2352032bf922e420b2
C16 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\STEP1_SUMMARY.json | regex "observed":\ "1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f" | exactly 1
C17 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\final_01\t3\LOADED.json | regex "checkpoint_sha256":"1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f" | exactly 1
C18 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\package\controls_s07.py | c16aeee63c9474abcbb8d6310adbcd0fb9543d14f0555cab54a9ac11dd31f759
C19 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\package\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C20 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\D1_S07_FINAL_OUTPUT.txt | regex ^RESULT: PASS$ | exactly 1
C21 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\DIFF_S07_CONTROLS_FINAL.diff | 59e1e8b9def0b4d16d9832114bc51432884e0d096dac9143c0d4e11eec4bdf3c
C22 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\D2_S07_OUTPUT.txt | regex ^RESULT: PASS$ | exactly 1
C23 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\Q1_S07_EXECUTION_OUTPUT.txt | regex ^RESULT: PASS$ | exactly 1
C24 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\Q2_S07_OUTPUT.txt | regex ^RESULT: PASS$ | exactly 1
C25 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\MECHANICS_S07_OUTPUT.txt | regex ^RESULT: PASS$ | exactly 1
C26 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\READ_02_INDEX.json | eb9ce600df81f9d18b4fcae3b3c4fced27e12d85b2d469110585c6a07396706d
C27 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\PARSE_READBACK_02_OUTPUT.txt | regex ^ARTIFACTS 41$ | exactly 1
C28 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\READ_FINAL_01_SFTP_RAW.txt | regex ^=== local end  | exactly 1
C29 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\VERIFY_FINAL_01_OUTPUT.txt | regex ^VERIFIED_PROPERTIES 54$ | exactly 1
C30 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\CHECK_RAW_CONTROLS_01.json | c48d32cfdf3594908faf4f2fec4909bdaac943d669eb7d10fbddff75ba49655b
C31 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\CHECK_RAW_CONTROLS_01_OUTPUT.txt | regex "result":\ "PASS" | exactly 1
C32 | sha | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\ACCEPTANCE_AND_EXECUTION_PLAN_r4.md | 2cb515e3cd7e0a3a48f00bbd0ecfb17d83c993735bd8fd0cc00476d3e23b107e
C33 | sha | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\RECEIPT_T3_S06_20261205_r2.md | 27ff26cfda9adc6615c06c5c7b7912a0b7c7f13a6cda7a8ecb3f970d8864d368
C36 | line | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\RECEIPT_T3_S06_20261205_r2.md | 33 | contains "ordinal **0**, window prefix **00a5a6579eb9**, native slot **1**, object **d6a9f218d62f55bf**, P1 constant **7**"
C37 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\prepared_01\POSITIVE_SELECTION.json | regex "arm_ordinal":0,"constant":7,.*"object_id":"d6a9f218d62f55bf","perturbation":"P1".*"slot":1,"window_id":"00a5a6579eb94a17bbb0123f1de719919d4090e3e6b51729b04861f9c53b93ca" | exactly 1
C38 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\final_01\t3\POSITIVE_CONTROL.json | regex "changed_mode_scores":true,"changed_trajectory":true,.*"max_abs_xy":0\.12246894836425781,.*"edited_top1":4,.*"original_top1":4,.*"passed":true | exactly 1
C39 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\CHECK_RAW_CONTROLS_01.json | regex "R0prime":\ "692979544e077f7e45e0b7db0bbf04bc49ae01e676a07a6bfd525709a064e0d9" | exactly 1
C40 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\s07\records\READ_02_RAW.txt | 0c7e18ffa3d397b04a6cd76a544da8f6701744349a4ea0a6c2708e0afe17458f
```
