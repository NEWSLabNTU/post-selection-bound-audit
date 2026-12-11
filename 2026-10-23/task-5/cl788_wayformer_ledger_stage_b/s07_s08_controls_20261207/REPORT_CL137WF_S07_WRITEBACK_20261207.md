# Seed 20261007 in-place writeback comparison (CL137 port to Wayformer) — supplement 01 section 2 report
Tier 2 - if this is wrong, the seed-07 record of whether in-place writeback and compaction agree is wrong; the compacted main line does not depend on it, and the run can be repeated in about 8 minutes [C04]
Action: none
Written 2026-12-07 14:49 (Taipei time), session 「CL462 接续」 (executor).

**Recorded as found: status outside_tolerance; 132449 of 143158 in-place actions are over tolerance, with 3458 Top-1 changes** [C08][C01].
Tolerance: Euclidean distance of at most 1e-3 m over the first 30 frames and all six modes, and the same Top-1 [C12].
The largest first-30-frame difference is 5.1454794066297245 m and the largest probability difference is 0.08867570757865906 [C08].
The worst action is slot 4, candidate index 25, in window prefix 4687c41d2935 with L_w 51 [C09].
Slot 31, where the in-place input is byte-identical to the compacted one, has 0 of 4618 actions over tolerance, largest difference 0.00017620423441334264 m [C10][C11].
Per supplement 01 section 2 the result is recorded whatever it is, and the registered main line stays compaction [C05].
The run passed every one of its own checks, so nothing here holds 07 production, which was submitted after this run in the owner's order [C03][C06][C34].

## Run

Row A1 was read at 14:35:08: 08 chain exit 0, no CL807 process on the MIG, verdict OK [C14][C13][C07].
The child ran 14:35:12–14:42:41 and exited 0; the parent exited 0 at 14:42:41, ssh log #2292 [C15][C16][C17].
The model is the seed-07 epoch-150 checkpoint 1ed3f76a, equal to the ledger header and the model check (row W4) [C19][C18][C33].
The CPU plan pass (11:45:24) counted 143158 replacements on the 100 speed-list windows, equal to step 1 (row W2), and checked the ledger's compacted-input digests against this cache (row W3) [C21][C20].
Every in-place input was checked against S0 outside the replaced slot before its forward (row W1) [C25][C23].
The fixture cases for W1–W3, with their must-fail cases, passed before the run [C22][C24].
Each in-place input was forwarded once, per window in ledger action order at offsets of 128, in 1165 forwards [C26].

## Independent check and copies

check_cl137wf_receipt_r2.py passed 14 of 14 checks on the PC copies [C03][C02].
It found 143158 rows [C27], recomputed the overall, per-slot and worst-action summary from ACTIONS.jsonl and found it equal to the receipt [C28].
Its two must-fail cases (one difference raised by 1e-3 m; one row removed) were refused [C29].
Thirteen run and execution files were copied by sftp, and the two optional ERROR.json files are absent on 142 [C32].
verify_cl137wf_copies.py matched all 15 entries against the 142 inventory [C30], and the 100 per-window output files stay on 142, listed by path, size and SHA-256 in READ_RUN_01_RAW.txt [C31].

## By slot

Slot o is the replaced slot; each slot has 4618 actions [C01][C28].

| Slot | Over tolerance | Top-1 changes | Largest first-30-frame difference (m) | Largest probability difference |
|---:|---:|---:|---:|---:|
| 1 | 4618 | 177 | 4.855 | 0.0791 [C01] |
| 2 | 4618 | 154 | 4.594 | 0.0887 [C01] |
| 3 | 4618 | 152 | 5.133 | 0.0685 [C01] |
| 4 | 4618 | 146 | 5.145 | 0.0659 [C01] |
| 5 | 4618 | 155 | 4.831 | 0.0676 [C01] |
| 6 | 4614 | 165 | 4.098 | 0.0719 [C01] |
| 7 | 4618 | 165 | 4.863 | 0.0765 [C01] |
| 8 | 4618 | 176 | 4.169 | 0.0699 [C01] |
| 9 | 4617 | 157 | 4.966 | 0.0656 [C01] |
| 10 | 4618 | 15 | 4.926 | 0.0665 [C01] |
| 11 | 4618 | 149 | 4.476 | 0.0648 [C01] |
| 12 | 4618 | 169 | 4.259 | 0.062 [C01] |
| 13 | 4617 | 183 | 0.584 | 0.0535 [C01] |
| 14 | 4616 | 168 | 1.313 | 0.0496 [C01] |
| 15 | 4593 | 154 | 2.055 | 0.0494 [C01] |
| 16 | 4606 | 151 | 3.901 | 0.0491 [C01] |
| 17 | 4610 | 196 | 0.6094 | 0.0484 [C01] |
| 18 | 4567 | 154 | 2.022 | 0.0486 [C01] |
| 19 | 4536 | 170 | 0.8872 | 0.0317 [C01] |
| 20 | 4511 | 146 | 0.656 | 0.0406 [C01] |
| 21 | 4517 | 149 | 0.9668 | 0.0404 [C01] |
| 22 | 4501 | 149 | 1.636 | 0.0416 [C01] |
| 23 | 4441 | 22 | 0.6026 | 0.038 [C01] |
| 24 | 4378 | 11 | 1.754 | 0.0386 [C01] |
| 25 | 4265 | 6 | 0.7338 | 0.0543 [C01] |
| 26 | 4153 | 6 | 0.3809 | 0.0281 [C01] |
| 27 | 3988 | 2 | 3.501 | 0.0245 [C01] |
| 28 | 3767 | 5 | 2.219 | 0.0459 [C01] |
| 29 | 3550 | 3 | 1.236 | 0.0222 [C01] |
| 30 | 2822 | 3 | 1.007 | 0.0233 [C01] |
| 31 | 0 | 0 | 0.0001762 | 6.56e-07 [C01] |

The table rounds the receipt values to four and three significant figures; the full values are in the receipt [C01].
Every action is over tolerance at slots 1, 2, 3, 4, 5, 7, 8, 10, 11, 12, and no slot from 1 to 12 has fewer than 4614 [C01].
From slot 13 to slot 30 the count ranges from 4617 down to 2822, not monotonically, and slot 31 has none [C01].
For slots below 31 the in-place and compacted inputs hold the same objects in a different slot order, so these differences show that the seed-07 model's outputs depend on agent slot order on these inputs [C01][C22].
The comparison does not say which form is right; it records that the two forms are not interchangeable for this model, and the compacted main line is unchanged [C05].

## Scope

No label, truth, sealed record, CL807 window prediction file or MTR checkpoint was opened; the run read the seed-07 formal ledger index and the history cache [C04][C21].
No peer process was stopped or signalled [C07].
The tie-order comparison of the 403 records is not part of this supplement [C04].

```claims
C01 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\run_01\run\CL137WF_RECEIPT.json | e0c9a2abcfb7a6f6b15f8b21b93e3585ff1c722e15b17c5a80118b5038e2e5fe
C02 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\CHECK_RUN_02.json | 461ddfd2532262b78bf65b77e9771cc3781a96ea89f3b48d2364720463a4aa7e
C03 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\CHECK_RUN_02_OUTPUT.txt | regex ^CHECK_CL137WF_RECEIPT 14/14  | exactly 1
C04 | sha | T5\cl807_wayformer_noise_production\SUPPLEMENT_01_CL807_S07_S08_GATES_LABEL_FREE_CONTROLS.md | 8908f3d6d5f513e3b842aaf2301691359252c1cdb63ef35429f63be809e3ebe7
C05 | line | T5\cl807_wayformer_noise_production\SUPPLEMENT_01_CL807_S07_S08_GATES_LABEL_FREE_CONTROLS.md | 31 | contains "The result is recorded whatever it is, and the main line stays compaction"
C06 | sha | T5\cl807_wayformer_noise_production\records\OWNER_SIGNATURE_S07_RELEASE_R2_20261207_1353.txt | 607cf595e7f77276ef3bb2c0f49550f3bc8641bf939971e67665005f348ef6fb
C07 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\ACCEPTANCE_PLAN_S07_S08_CONTROLS_r1.md | e490f59b819d63f2478692295f55eb8691b8f2738ca8a88b1bc1284226a9dd01
C08 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\run_01\run\CL137WF_RECEIPT.json | regex "status":"outside_tolerance","summary":\{"all":\{"actions":143158,"max_abs_prob":0\.08867570757865906,.*"max_euclid_30":5\.1454794066297245,.*"over_tolerance":132449,"top1_changes":3458\} | exactly 1
C09 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\run_01\run\CL137WF_RECEIPT.json | regex "worst_action":\{"L_w":51,"i_index":25,.*"o_slot":4,"window_id":"4687c41d293534c89b393d3f4c30d6b4652472b1bcd641bf9f2f3fc3acf55b86" | exactly 1
C10 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\run_01\run\CL137WF_RECEIPT.json | regex "31":\{"actions":4618,.*?"max_euclid_30":0\.00017620423441334264,.*?"over_tolerance":0,"top1_changes":0\} | exactly 1
C11 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\run_01\run\CL137WF_RECEIPT.json | regex "last_slot_identical_inputs":4618, | exactly 1
C12 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\run_01\run\CL137WF_RECEIPT.json | regex "frames":30,"tolerance_m":0\.001, | exactly 1
C13 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\LAUNCH_CL137WF_A1_RAW.txt | regex ^A1_VERDICT OK$ | exactly 1
C14 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\LAUNCH_CL137WF_A1_RAW.txt | regex A1_ADMISSION\ \{"at":\ "2026\-12\-07T14:35:08\+08:00",\ "chain_exit":\ "0",\ "cl807_processes":\ \[\], | exactly 1
C15 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\LAUNCH_CL137WF_A1_RAW.txt | regex CL137WF_EXIT\ \{"at":\ "2026\-12\-07T14:42:41\.519\+08:00",\ "exit_code":\ 0,\ "mode":\ "run", | exactly 1
C16 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\LAUNCH_CL137WF_A1_RAW.txt | regex CL137WF_TERMINAL\ \{"at":\ "2026\-12\-07T14:42:41\.795\+08:00",\ "exit_code":\ 0, | exactly 1
C17 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\LAUNCH_CL137WF_A1_RAW.txt | regex ^\[ssh_log\] #2292 host=10\.2\.15\.142 rc=0$ | exactly 1
C18 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\run_01\run\LOADED.json | 2dac1fba36e04cdccd8b4893bb8f5d44640598b1976e0a905b295feb77178a70
C19 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\run_01\run\CL137WF_RECEIPT.json | regex "checkpoint_sha256":"1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f" | exactly 1
C20 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\plan_01\PLAN.json | 6b25c22f107fbcb4aede370930903835135bc774112c539ec80336575f85b3cb
C21 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\plan_01\PLAN.json | regex "total_replacements":143158, | exactly 1
C22 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\C2_CL137WF_FIXTURES_OUTPUT.txt | regex ^RESULT: PASS$ | exactly 1
C23 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\C2_CL137WF_FIXTURES_OUTPUT.txt | regex ^PASS must-fail in-place differs from S0 outside the replaced slot | exactly 1
C24 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\C2_CL137WF_FIXTURES_OUTPUT.txt | regex ^PASS must-fail window whose replacement count differs from the ledger | exactly 1
C25 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\cl137wf_s07.py | 06fc7a119ccee76d580430b5cf50245ebb719911b0efefbe08c6962ba6c29e46
C26 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\CHECK_RUN_02_OUTPUT.txt | regex "forward_events":\ 1165 | exactly 1
C27 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\CHECK_RUN_02_OUTPUT.txt | regex ^PASS C3 row count .*\"rows\": 143158 | exactly 1
C28 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\CHECK_RUN_02_OUTPUT.txt | regex ^PASS C9 summary recomputed from ACTIONS\.jsonl equals the receipt | exactly 1
C29 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\CHECK_RUN_02_OUTPUT.txt | regex ^PASS N[12] must fail | exactly 2
C30 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\VERIFY_RUN_01_OUTPUT.txt | regex ^VERIFY_CL137WF_COPIES all_match 15 copies; 100 npz kept on 142 | exactly 1
C31 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\READ_RUN_01_RAW.txt | a970e96220c0af5f200eaa3e024bc94020246b81bd8afa92b799f38b48eb417c
C32 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\READ_RUN_01_SFTP_RAW.txt | regex ^rc=0$ | exactly 1
C33 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\STEP1_SUMMARY.json | 5965fb33b27b949ff6cce0add02f9f613b1449ecc530a95cad3885b7a291a534
C34 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PRODUCTION_LAUNCH_RAW.txt | regex "at":\ "2026\-12\-07T14:44:45\.730\+08:00" | exactly 1
```
