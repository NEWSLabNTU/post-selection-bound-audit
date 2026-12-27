# Plan amendment 04, CL1014 phase A: rows T0-T3 for the non-SIMD argsort remedy (supplement CL1014-04)

Amends `ACCEPTANCE_PLAN_P5A.md` (44723cb6...) after amendments 01-03. P4 stays byte equality.

Remedy 1, `NPY_DISABLE_CPU_FEATURES='AVX2'` alone, was tried first (241 #6853). The tie probe then equals 142's, but all 32 records differ from 142 (records/s4/P4X_DIFF_TABLE_142_vs_AVX2.txt): float results change, as with AVX2 and FMA3 off. So remedy 2 is used.

Remedy 2: builder `scripts/p5code_r4/build_eval_wf_r4.py` = r3 plus a proxy for the bound `base_dataset.py`'s `np`. It sends the three argsort calls (lines 624, 788, 916) to `scalar_argsort.py`, a Python port of numpy's non-SIMD `aquicksort_`. Every other numpy function is numpy's own, and an argsort from any other line raises. Generator `scripts/make_builder_r4.py`.

| Row | Property (supplement CL1014-04 section 2) | Check script | Expected value and its origin | Must pass | Single-field violation, must fail |
|---|---|---|---|---|---|
| T0 | `scalar_argsort` gives numpy's non-SIMD order | `p5code_r4/selftest_argsort.py` (1,500 fixed tie-heavy cases) | differing 0 against numpy's argsort where numpy runs non-SIMD | 241 with `NPY_DISABLE_CPU_FEATURES=AVX2`; 142 default | 241 default (SIMD): differing > 0 |
| T1 | tie probe through `scalar_argsort` equals 142 | same script, line `PROBE_SCALAR` | `[17, 29, 3, 0, 23, 24, ...]` (records/CANON_142_console.txt line 5) | 241 | `PROBE_NUMPY` under 241 default differs |
| T2 | the 32 P4 records byte-equal to 142, apart from the branch item of step 3 | `p5code_r2/compare_digests.py`, `diff_table.py` (PC) | every field digest equal (RULE_P4_32_RECORDS.md) | R4 (r4 on the 471-row list) vs `SELECT32_142_venv310_console.txt` | unpatched R1x vs 142: the 15 records of the stop report differ |
| T3 | every ego-centred training record of shard 00008 that 142 holds is byte-equal | same | every field digest equal | R4 vs `select_all_142.sh` output | unpatched R1x vs the same output differs |
| B3 | `dc081938196ce00a` map: code path of the 2 elements | `s4_diag_241.sh` (#6853) and T2 | a tie at line 788 or 916 is covered by the remedy; otherwise report the line and the mechanism | - | - |
