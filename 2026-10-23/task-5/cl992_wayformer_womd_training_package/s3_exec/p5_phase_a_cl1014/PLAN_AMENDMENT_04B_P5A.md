# Plan amendment 04B, CL1014 phase A: rerun of rows T0-T3 with scalar_argsort corrected (r4b)

Amends `PLAN_AMENDMENT_04_P5A.md` (ff499f64...), whose bytes are unchanged.

r4's T0 failed. Against numpy's non-SIMD argsort, the port differed in 1,329 of 1,500 cases, on 241 with AVX2 off (#6854) and on 142 (#2623); the tie probe matched. The cause is in my port: numpy's `SMALL_QUICKSORT` is 15, not 16. With 15, the self-test passes 1,500 of 1,500 against the PC's numpy 2.0.2 with SIMD dispatch off. r4b = r4 with that constant alone changed (`p5code_r4b/scalar_argsort.py`), deployed to `code_r4b` / `cases_r4b`; rows T0-T3 are unchanged and run again. r4's R4 output is not used as evidence. The heapsort fallback is not reached by the self-test cases (counter `heap_fallback_used`).
