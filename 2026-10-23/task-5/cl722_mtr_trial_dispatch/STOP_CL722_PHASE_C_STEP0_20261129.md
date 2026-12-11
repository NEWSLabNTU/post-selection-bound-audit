# CL722 Phase C stop at Step 0

Tier 2 - an incorrect memory premise or a contaminated preceding window can distort the map and batching decisions. Recovery uses a corrected ruling and a verified R7 baseline condition.
Action: none

The incoming r2 digest matched the owner-supplied SHA-256. Its adjacent claims receipt recorded the same digest and ended in PASS. The Phase B delivery digest also matched. Two substantive discrepancies remain under the active Step 0 rule. [C01][C02][C03][C04][C05]

## 1. Memory units in the Phase B gate

The gate's table quotes the correct MiB values. The prose then gives 37.8 GiB and 37.6 GiB for R2 and R3 respectively. The raw peaks give the following conversions. The raw byte values are the measured quantities. [C01][C05][C06][C07]

| Phase B reading | Peak allocated bytes | Peak allocated MiB | Peak allocated GiB |
| --- | --- | --- | --- |
| R2 | 39,677,761,024 | 37,839.6616 | 36.9528 |
| R3 | 39,450,924,032 | 37,623.3330 | 36.7415 |

## 2. The waiting minimum does not guarantee a clean R7 window

For the next segment, R7 takes a preceding window with the **next segment's** number of during rows. Waiting for the **previous segment's** number is a lower bound that can be too small. The Phase B evidence already contains a consecutive pair with the necessary counts. R3 used 89 during rows and R4 used 162. With a gap of 89 rows, the new dispatch's minimum for this pair, the 162-row preceding window would still contain 73 rows at or before the end of R3. This is a counterexample to the guarantee in the dispatch. The 89-row gap here is hypothetical. [C01][C05][C08][C09]

An observable condition for a clean preceding window is that the start offset of its first complete row is at or after the previous segment's end offset in the same timing file. A corrected ruling can specify how to handle a segment whose preceding window fails that check. [C05][C08][C09]

## 3. Disposition and provenance

Phase C is held at local Step 0 under the active discipline. This task made zero SSH calls and started zero Phase C segments. The owner or reviewer can resolve the hold by correcting the gate's memory units and specifying a verified Phase C R7 baseline rule. [C04][C05]

The bound local checker read the two incoming documents and the four named Phase B JSON files to recompute the conversions and the R7 counterexample. Its invocation was `python -B cl722_mtr_trial_dispatch/check_phase_c_gate_step0_20261129.py`. The original documents and evidence remain at their existing paths. The command scope was local hashing, file reading, the checker, and writing this task's evidence and report. [C01][C02][C05][C06][C07][C08][C09][C10]

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\GATE_CL722_PHASE_B_AND_SUPPLEMENT_02_PHASE_C_r2.md | 461bfe24a05f2922d3ca9024bce4e2c9f11b392efeaf704346d76e05ce1a515e
C02 | output | T5\cl722_mtr_trial_dispatch\CLAIMS_GATE_CL722_PHASE_B_AND_SUPPLEMENT_02_PHASE_C_r2_2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_PHASE_B_20261129.md | c3c5e4fd62a1c630e46d6042f0fb3a57aa062ae344316be0da7bfd1b6df190f7
C04 | line | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 22 | contains "审查方理由与证据矛盾"
C05 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\step0_reconciliation.txt | ef3c4d04dcd3b218162433059be6ad54fcf7a82a3c0d2d7f018c0eb2dc6d305a
C06 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r2r5\trial_result.json | aee82e617ffb8937c9af51d7bd8b9038a37fcc338f464a773f91fc889e94113b
C07 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r3r5\trial_result.json | 5c1fecf22d305196558eaf10bf57b17fc22872a0a89feb761f1db12b4673601e
C08 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r3r5\r7_wayformer_timing.json | 01a886b45257340fde2a52ce40f47ee51526d73aab7d5135e0da66c4820830c4
C09 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r4\r7_wayformer_timing.json | 5fef119731d78fcab4171f87317210e3740369bdb17b5629b0a8900f3378bd25
C10 | sha | T5\cl722_mtr_trial_dispatch\check_phase_c_gate_step0_20261129.py | 75e477f7f1680af139e3e25c7e58fa05d08a84c506546fb7a7c93a667706a6d2
```
