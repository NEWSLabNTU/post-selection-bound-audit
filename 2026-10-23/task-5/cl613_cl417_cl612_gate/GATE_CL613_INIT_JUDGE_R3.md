# CL613 gate: init judge r3 (delivery DELIVERY_CL613_INIT_JUDGE_R3.md)

Tier 0 - if this is wrong we lose a judge revision on the PC; recovered by another revision before any record of v3 or M_Y exists.
Action: read-only
Written 2026-11-23 23:03 by the CL417 reviewer, under release CL635 (check discipline v4, reviewer tools v4). Inputs: the delivery note [C09], judge r3 [C01] against judge r2 [C02], the local test records, the manifest [C08]. Writes: this file. Downstream: the release file binds judge r3 [C01], not judge r2. Spend: none.

Governing text: `T5\cl613_cl417_cl612_gate\ANSWER_02b_INIT_JUDGE_R3.md` [C13], properties 1-4 and its two new test cases.

## Check table

| Item | Source | Result |
|---|---|---|
| Judge r3 digest | device sha256sum [C01] | equal to the delivery note |
| Judge r2 unchanged | device sha256sum [C02] | equal to the digest read on 11-23 |
| Diff r2 to r3, recomputed by me with CR stripped | my own `diff`, not the delivered diff file | three hunks: two docstring lines, one item line, the I6 block. No other line differs |
| Property 1: I6 decided by the parameter digest | judge r3 line 228 [C03] | the one I6 check compares `rec_pb` with the rebuild's first field |
| Property 2: state-file SHA as a record line | judge r3 line 230 [C04] | printed as `RECORD I6 ...`; no `check(` call carries it |
| Property 3: X1 unchanged | judge r3 line 244 [C05] | arm-to-arm state-file equality is still a check |
| Other uses of the state-file SHA | grep of judge r3 | lines 165 and 174 (I3 internal consistency, event row) are unchanged from r2 and do not touch the rebuild |
| Property 4: other checks unchanged | my diff above | holds |
| Frozen before run | frozen.sha256 [C10] written 22:46 local; WSL start 22:47:01 local | order holds; all 7 frozen digests OK on the device now |
| 21 r2 cases unchanged | my JSON comparison of cases r2 and r3 | the first 21 cases are byte-equal objects; two cases appended; `about`, `fixture` equal |
| 23 of 23 pass | judge output [C06] [C07] | 23 PASS lines and the summary line `failed=0` |
| New case: parameters equal, file differs | its judge output [C12] | two `DIFFERENT (recorded only` lines; every SUMMARY PASS |
| New case: parameters differ | its judge output [C11] | I6 FAIL in both arms; all other SUMMARY lines PASS, X1 PASS; the runner compares the full SUMMARY set, not a subset |
| CL612 files untouched | `sha256sum -c` of `SHA256SUMS_CL417_CL612.txt` | 0 lines not OK |
| Manifest | `sha256sum -c` of the CL613 manifest [C08] | 130 lines, 0 not OK |
| Context row (lowest SHA in the manifest) | `records\init_local_03\my_forward_schema_wrong.obs.txt` | opened; the stand-in mutation (`cl612-first-forward-v0` in arm my) matches the case name |

## Findings

- Accepted. Judge r3 [C01] has the four properties of answer 02b.
- Known defect, no revision: the r3 runner `wsl_run_init_cl612_r3.sh` drops the r2 step that re-checked the copied inputs after the cases ran (r2 runner line 32 [C14]). The copies are pinned before the run, and the frozen originals still verify. It is tooling; it decides nothing about the judge.
- Limit of the test: the stand-in state file is 21 bytes and not a zip archive, so the test shows the verdict logic, not a real torch layout. The real layout is first seen in the records on 241.

## Not read in this gate (owed before release, tier 2)

Judge r3 has not been read whole in this gate (judge r2 was read in part on 11-23); the full read of judge r3 is in the tier-2 reading list, with the watcher's remaining functions, the four start scripts, the comparison scripts, the judges v3v2 and smoke r2, and the three review records.

```claims
C01 | sha | T5\cl417_exposure_retraining\checks\20261123_cl613\compare\judge_init_records_cl612_r3.py | 3adcb225ee8bb42edb91ed86bbd490839ba83a60bcda86d5686480625421c638
C02 | sha | T5\cl417_exposure_retraining\checks\20261123_cl612\compare\judge_init_records_cl612_r2.py | 341aea67164c5a4820674b9b3c2f8f5b6cb278a7e18e65c391e9de49068d7cad
C03 | line | T5\cl417_exposure_retraining\checks\20261123_cl613\compare\judge_init_records_cl612_r3.py | 228 | contains "check('I6_REBUILD', arm, 'param_bytes_sha256_vs_rebuild_%s'"
C04 | line | T5\cl417_exposure_retraining\checks\20261123_cl613\compare\judge_init_records_cl612_r3.py | 230 | contains "print('RECORD I6 %s state_file_sha256_vs_rebuild_%s"
C05 | line | T5\cl417_exposure_retraining\checks\20261123_cl613\compare\judge_init_records_cl612_r3.py | 244 | contains "check('X1_ARMS', 'v3-my', 'state_file_sha256', sa, sb"
C06 | output | T5\cl417_exposure_retraining\checks\20261123_cl613\records\init_local_03_judge_output.txt | regex ^LOCALTEST_INIT cases=23 failed=0 | exactly 1
C07 | output | T5\cl417_exposure_retraining\checks\20261123_cl613\records\init_local_03_judge_output.txt | regex ^PASS  | exactly 23
C08 | sha | T5\cl417_exposure_retraining\SHA256SUMS_CL417_CL613.txt | a3671f55e28844564a93b8e6995a049b270711b1029d17cb7c874a33a4ed9511
C09 | sha | T5\cl417_exposure_retraining\checks\20261123_cl613\DELIVERY_CL613_INIT_JUDGE_R3.md | 988ce92bc2f88dcf7cf7bbd5fbca899c01fef112cff8939b64ed05723788462b
C10 | sha | T5\cl417_exposure_retraining\checks\20261123_cl613\records\frozen_init_03\frozen.sha256 | 765dd3b4f6df30e5aa93522f053fac8a8945970ae7c55c3572633ba93199c062
C11 | output | T5\cl417_exposure_retraining\checks\20261123_cl613\records\init_local_03\both_param_differs_from_rebuild.judge.txt | regex ^SUMMARY .* FAIL | exactly 2
C12 | output | T5\cl417_exposure_retraining\checks\20261123_cl613\records\init_local_03\both_state_file_differs_from_rebuild.judge.txt | regex DIFFERENT \(recorded only | exactly 2
C13 | sha | T5\cl613_cl417_cl612_gate\ANSWER_02b_INIT_JUDGE_R3.md | da52644907dbbacbfabfb12d7ac645d8f0bd4b8e1c4414ee2418128a50ce92bc
C14 | line | T5\cl417_exposure_retraining\checks\20261123_cl612\compare\localtest\wsl_run_init_cl612_r2.sh | 32 | contains "a copied file changed"
```
