# CL587: why r2 of the script, judge and local test (written before any r2 file runs)

Not a failed run: localtest_01 passed 8 of 8 (`records\localtest_01_judge_output.txt`). The independent review `wf_2a0e7686-824`
(`records\review_01\summary.txt`) left nine standing points; r2 acts on these:

- S3 (fidelity): several output kinds did not state observed beside expected, which section 2 asks of every line. Script r2 labels every
  line `observed=` and `expected=` (R_PY, A_FILE, A_LINEAGE, A_CKPT, B_PAIR, B_FIRST_DIFF, B_CK_EPOCHS, B_CK_TORCH, B_CK_SIZES, B_CK_SKIP,
  B_CK_DIFF, B_CK_DIFF_PATHS, X_ERROR, R_END). No value printed changes.
- S9: one exception in part A lost the inventory of every later run. Script r2 runs each WD in its own guarded part.
- S2, S5, S6, S8: the judge called every skipped checkpoint part (load failure, memory rule, time budget) and every error in B5 "E5 FAIL",
  the same word as a real difference. Judge r2 calls it SKIPPED unless a compared epoch already shows a difference; an error in a pair's B5
  part makes only that E5 SKIPPED instead of the whole output INCOMPLETE.
- S1, S7 (the E5 premise): unchanged in code; it is the question to you. Judge r2 prints, beside E5 as written, `E5_PRIME`: no
  difference other than `$.cl89_meta.binding_config_sha256`. Which governs is your ruling, before the send.
- S4: the 2,400 s budget bounds only the checkpoint part; the send's time limit will be 4,200 s.

Local test r2: `localtest\cases_cl587_r2.json` keeps every expected line of `cases_cl587.json` (`bc48dae8…`) unchanged, adds per case the
`E5_PRIME` and `JUDGE_E5_PRIME` lines, and adds one case (`checkpoint_unloadable`: E5 SKIPPED). World, driver and case judge r2 change only
file names, the new case, and the compared line kinds. One run, `localtest_02`. Any mismatch: stop and report.

Not acted on, with reasons in the report: the five refuted points; S4 beyond the time limit.
