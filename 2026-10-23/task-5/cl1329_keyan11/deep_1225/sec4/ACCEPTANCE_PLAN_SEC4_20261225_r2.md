# Acceptance plan, section 4 of note f5477f2b (four cells), research 11, 2026-12-25

Program: `deep_1225\sec4\deep_sec4_01.py` (e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0); local test `test_sec4_01.py` (8aeeb156e75a6c8745a0be91100a893ed17d1f3700a20990ad09160ef155ce72), run 02 ALL PASS (24 checks) on synthetic data. Supersedes ACCEPTANCE_PLAN_SEC4_20261225.md (155a2a2f): row R5 changed before any server run (folds reported per cell, not a stop), and the S5 line carries the AutoBot aggregate counts.
Post-hoc description, not a registered result. Reads stored records only; no stream, no truth, no label.

| Row | Property (note line) | Check in the program | Pass looks like | Must fail |
|---|---|---|---|---|
| R1 | Item 1: per window, stored increment over calibration + B = stored over-native column, S and N6 (l.46) | `prop_check`, lines `S1_PROP` per cell, seed, arm; STOP if over_tol > 0 | over_tol=0, max_abs_mm printed, tol 1e-3 mm | +1 mm on one window's stored increment: `mustfail=DETECTED` (selftest P2, test "W4 off by 1 mm") |
| R2 | Item 2: selected gain (no calibration) <= H per window (l.47) | `sel_check`, lines `S2_CHECK`; STOP if sel_over_H > 0 | sel_over_H=0 | B added to the numerator: sel_plus_B_over_H > 0 (selftest P3) |
| R3 | Item 3: in-fold choice does not enlarge S minus the chosen arm (l.48) | `oof`, lines `S3_OOF ... in_fold_not_larger=yes`; STOP otherwise | yes in every cell and support | in-fold worst choice gives a larger difference (selftest P5) |
| R4 | Item 4: common optimum <= separate optimum per window | `common_window`, `S4_COMMON ... common_over_separate_windows=0`; STOP otherwise | 0 | summing instead of averaging over models breaks it (selftest P8) |
| R5 | Registered outer folds | fold = womd-fold-v1 of the window id (wf16 readers39/features.py lines 23-25) for every cell; `FOLD` line prints its counts; `FOLD_CELL` reports, per cell and seed, whether the record fold column equals it (Wayformer: computed) | counts equal the roster fold_counts [1158, 1261, 1121, 1154, 1164] printed by resp_dt_b_03 (call record resp_dt_b_03_call01.txt) | a differing record column is reported as no, not hidden |
| R6 | Same draw table as the registered one | build_matrix digest equals every NDPNet seed.json bootstrap digest; `MATRIX` line | equal_to_ndpnet_records=yes | a different digest stops |
| R7 | H is the record's own upper bound | T1: from action_ade; AutoBot: H_top1 equals the store's max(0, e0 - min R) (1e-3 mm); Wayformer: b7 H equals J's | no STOP | a mismatched window stops ('AB H_top1 against the store', 'WF H against J') |
| R8 | AutoBot store order = identity order | store S0 error equals ARM_GAINS S0_ADE_mm (1e-3 mm); S row is a replacement | no STOP | mismatch stops |
| R9 | Wayformer calibration gain has a value | B = vars(z)['duals'][0][:, 0] (dual.one main columns B, W3, W4, N6_S0, W2, W1, S_S0, B_minus_W3; readers39/dual.py lines 7, 27); `S1_WFCOLS` prints arms N6/S against duals W4/W1 | R1 passes for Wayformer; WFCOLS max printed | R1's must-fail |
| R10 | Isolation | audit guard: only the named record files, W/deep_02.py, the output folder; probes for a truth path, the CL1156 folder, the B ledger folder and an unnamed restricted file are refused; `OPEN_CHECK` | PROBE refused x4; truth_word_paths=0 stream_paths=0 | an accepted probe stops (exit 6) |
| R11 | DenseTNT values only in a restricted file | every DenseTNT line (cell, pairs, four-model set) to `<O>/densetnt/sec4_densetnt.txt` (0600 in 0700); stdout `DT_FILE` bytes and digest | no DenseTNT value on stdout | - |

Not covered by a check: the meaning of a key match across architectures (object ids are compared as strings; the match counts are reported, the cause of a low match is read from the menus' definitions, not tested).
