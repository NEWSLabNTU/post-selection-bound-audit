CL900 step-0 check. I only read files; nothing was run. All 15 SHA claims (C01–C15) match the local copies.

**BLOCKING**

1. **Q4 closure fails for the three-system average.**
   - Dispatch text: "超比例量的点值等于该组贡献减 σ_G 乘出手部分贡献" (dispatch:52).
   - §1 (dispatch:20, 23) builds V_w for each system with that system's own σ_G, then averages the day series. So the average point is mean_s(U_G,s − σ_s·U_A,s).
   - §2.1 (dispatch:31) defines the average column's σ_G as mean numerator ÷ mean denominator (σ̄).
   - mean_s(σ_s·U_A,s) ≠ σ̄·mean_s(U_A,s) unless every σ_s is equal. The systems have different A and different d (for example 20261008/S-PI-mean has 1,749 acted windows against about 2,454 for the others; RESULTS_CL891.json quintiles). So a correct run would break the 1e-9 tolerance on the average column.
   - The executor has to ask two things: does Q4 cover the average column, and which σ defines the average excess?

2. **The required truth-access-log write is not authorised.**
   - Dispatch text: "在开发集真值访问日志追加一条记录" (dispatch:45).
   - The access block (dispatch:77–104) has no WRITE row for that log and gives no path. Only ssh_log\* and cl900…\exec\* are writable.
   - The CL894 precedent (REPORT_CL894.md:110, :125) does not supply the path either, and the CL894 dispatch is not bound.

3. **The CLAIMS receipt beside the dispatch is missing (blocking if it is also missing on the PC).**
   - Discipline v4, C step 0 (DISPATCH_CHECK_DISCIPLINE_v4.md:38) requires a CLAIMS file next to the dispatch whose last line is `RESULT: PASS` and whose digest equals the dispatch's.
   - The cl900 folder holds only the dispatch.

**MINOR**

4. **Q3's must-fail case cannot fail on real data.**
   - Dispatch text: "应失败的情形：把等于分点的窗口归入较高组" (dispatch:51).
   - In all six system/strategy pairs no d_0_mm value equals the linear 80% cut (I counted d==q: 0 each). Moving ties to the upper group changes nothing.
   - This case can only be tested on a stand-in dataset (CL894 precedent: check_plan.py, REPORT_CL894.md:111).

5. **The source of A is not named** ("A 是该策略出手的窗口", dispatch:17).
   - I checked that `<策略>|act`==1 in the CL247 files gives exactly the CL891 window sets for all six pairs (counts 2454/2455/2455/2454/2454/1749). The dispatch should still name the column.

6. **Claims the bound files do not support:**
   - "一个窗口的收益绝对值不超过所选输出的位移" (dispatch:9)
   - "σ_G 与 π_G 由不含真值的量算出" (dispatch:25)
   - No CL891 spec or code defining d_0_mm or cell is bound. d_0_mm is also not the CL247 `ADE_action_to_mode_m_mm`: for 20261006/S-PI-med the minimum matches (0.0571) but the maximum is 335.58 against 315.65 in SUMMARY.json.

7. **The average column is undefined for two §2 items:** the window count and the per-mm ratio (dispatch:31, 34).

8. **Rule hand-offs may not reach this task.**
   - CL889's rule says "只适用于本任务" (CL889:28), meaning CL887.
   - CL895 §3 (CL895:19) depends on the reproduced run's recorded config. For CL247 that config is not bound, and SUMMARY.json meta.script_sha256 records only the cl240–cl247 script SHAs, not the cl162 code SHAs. If a digest mismatch comes up, that rule cannot be applied, so the executor would have to stop.

9. **The CL894 script needs input changes.** INPUT_HASHES (preread_resolution.py:26–31) are for the CL259 files, which have the same filenames as the CL247 files. Lines 84–92 read `total|S|F0`. Both must be replaced, and the CL247 files must be uploaded to a new subdirectory.

10. **A naive Q1 text scan would fire.** core.py:5 and :763 mention `open_label_table` and `unlock` in docstrings. CL894 scanned only the definitions it actually used (REPORT_CL894.md:70).

11. **The SSH wrapper blocks `kill`.** Its DENY pattern includes the word `kill` (ssh_log.py:10), so a detached-run check that uses `kill -0` would be refused.

**Verified, consistent with the dispatch**
- The columns `<策略>|U_w`, `d_0_mm` and `cell` exist.
- The SUMMARY path `results/section2/<sys|average>/decomposition|<策略>/U` exists with `value`, `band/low`, `band/high` and `bootstrap_index_sha256`.
- In CL891, `quintiles[4]` and `cells/<格>` hold `n` and `U`, and the per-window file contains only acted windows.
- Recomputing the cut as np.quantile(d_0, 0.8) over A gives exactly the CL891 `n` and `lower_mm`.
- The CL247 window_id lists are in byte order and identical across seeds.
- alpha is defined at core.py:117. Options defaults are in report.py:31.
- The top quintile's share of U is 71.6% for med and 72.4% for mean (the dispatch says about 72%).
- The tolerance of 1e-9 matches CL894 (preread_resolution.py:17).
- The CL894 run took 1:12 (REPORT_CL894.md:110), and this task needs about 32 band computations, under 100.

**Could not check**
- The figures "61%", "0.97 mm" and "third system ≈0": they need Dev.alpha, which comes from the features folder on 241.
- Whether |U_w| ≤ d_w holds: I did not analyse the gain columns, because §3.4 treats reading them as a logged access.
- Whether CL247 built its bands through the same agg3 / analyze_effect path: the CL247 code is not bound. The bootstrap SHA 021077b7… is the same as CL259's; Q2 is the real test.
- The digests on 241.
- The CLAIMS file, the CL894 dispatch, the commit checker, scan_session.py, the log's path, and ssh_log_cl447_s15.py: none of these was bound.
