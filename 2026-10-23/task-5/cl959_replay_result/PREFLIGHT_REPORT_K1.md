CL891 step-0 check (read only). All 11 claimed SHA-256 values match the bound files. The dispatch's own SHA is bb02a029af2ef7a7fb7ff3d170438e22ce00aa492d8c9e2d42b3fb4e6849e7f1.

**BLOCKING**

1. **The three-system average is not defined for shares and counts.** The dispatch says "三系统平均 = 三个系统贡献的算术平均" (L17) and asks for the average of every item in §2 (L21–24). That covers the contributions (mm) and nothing else.
   - Not defined: the cell share of U_w, the weight share, the window counts, the quintile d_0 bounds and the per-group cell counts. The quintile cut points differ by system, so averaging bounds or groups has no clear meaning.
   - The share can be read two ways, and they disagree. CL247's own average takes the mean of the per-system ratios: SUMMARY.json `results/section2/average/decomposition|S-PI-med/switch_contribution_share_of_U` = 0.4789 = mean(0.6386, 0.5510, 0.2471). The ratio of the averaged contributions is U_switch/U = 4.6040/8.8989 = 0.5174.
   - The cell share is the number the paper sentence rests on (L9), and §6 says not to guess (L54). The executor would have to stop and ask.

**MINOR**

2. **Writing to the access log conflicts with "不改任何已有文件".** §3.2 says "不改任何已有文件" (L32). §3.4 says to append a record to the dev access log (L34). The access block (L65–88) has no WRITE line for that log and does not give its path.
   - In CL887 the path came from ENVIRONMENT.md line 14 (CL887 r2 L41, L102). ENVIRONMENT.md is not bound here.
   - Precedent: the same executor appended entry 62 under an access block that had the same gap (REPORT_CL887.md L97). The recipient knows the path, but a strict reading of §3.2 plus the access block could still stop it.
3. **"约七分之一" fits only one figure.** The dispatch says "只有约七分之一同时换了…最高概率编号" (L9).
   - B∣A pooled is 13.95% for S-PI-med (≈1/7) but 20.80% for S-PI-mean (≈1/5). Per system it ranges from 9.03% to 29.50% (REPORT_CL887.md L16–23).
   - This is framing only and does not feed any computation.
4. **"未修正基线" is not defined anywhere.** The phrase "未修正基线上那部分'翻模态'的收益" (L9) appears in no bound file (searched all bound files; SUMMARY.json has no correction or baseline key). Q2 ties the computation to the plain `U`, `U_switch` and `U_within`, so it is framing only.
5. **Naming mismatches the executor must map (not errors).**
   - SUMMARY.json has no key called "分解一项" (L39). The actual key is `results/section2/<seed>/decomposition|<policy>/{U,U_switch,U_within}/value`.
   - The cell names 都是/只A/只B/都不是 map to RESULTS keys 11/10/01/00. The mapping follows from count_overlap_r2.py L18 and L174 (cell = 2a + b).
6. **Empty values in non-acted windows.** In these windows `decomp|<policy>|Dsw` and `Din` are empty strings, while `U_w` is 0 (checked in all 6 system×policy CSV columns). A script that parses floats without zero-filling will crash. This is engineering the executor can fix under §7.

**Checked and consistent**

- **Q2 matches the stored values.** I grouped windows by recording = the log-name prefix of `window_id` and vehicle-day = (date, vehicle). This gives 40 days, 146 recordings and 2,915 windows, matching the `n_days`, `n_recordings` and `n_windows` stored in SUMMARY. With the L17 weights, the U_w, Dsw and Din sums match all 6 SUMMARY values to within 2e-15 mm, against the 1e-6 tolerance.
- **Q2's must-fail case fails.** With equal window weights, U for 20261006 S-PI-med is 9.2978 against 9.8809.
- **Cell attribution is consistent.** Dsw is non-zero only where A = 1. U_w is 0 in non-acted windows. So the four cells add up to U, U_switch and U_within with no leftover.
- **Q3 counts are available.** The four cell counts are in RESULTS_CL887.json for all 6 system×policy cases, and the input hashes are there under `input_hashes`, so `count_overlap_r2.py`'s config can be rebuilt without reading anything outside the access block.
- **Tolerance:** 1e-6 mm matches TOL_MM (count_overlap_r2.py L19).
- **Runtime:** "20 分 38 秒" matches 20:37.85 (REPORT_CL887.md L96).
- **Window count:** 2,915 windows per CSV.
- **The two prior rulings agree with this dispatch.** The CL889 rule cited at L43 matches RULING L30. The ssh_log.py wrapper allows host 241, and `nvidia-smi` and `free -g` are not on its deny list.

**Could not check**

- **CLAIMS receipt.** No CL891 CLAIMS receipt was in the materials. Discipline v4 C step 0 (L38) requires it to exist and end in `RESULT: PASS`. If it is missing on the PC, the executor must stop.
- **Window-table columns.** I could not confirm that the 241 "特征目录的窗口表" has `vehicle_day` and `recording_id` columns, or which file that is (eval_windows.csv or windows_index.csv; the dispatch does not name it). It is server-only. If they are absent, the executor must stop: the dispatch does not authorise deriving the grouping from `window_id`, even though that derivation reproduces SUMMARY exactly.
- **Source of the weight formula.** "CL247 报告实现细节第 15 条" (N02) could not be read because REPORT_CL247.md is not bound. My reproduction above supports the formula.
- **Server state.** The 241 ledgers, features, CL247 output and their current SHAs, the free space and the processes there are server-only. The target directory `/home/thsxw/cl131/cl887_flip_overlap` is CL887's task folder; the dispatch puts CL891's work in a new subfolder under it, which is consistent with L32.
- **Tools not bound.** The commit checker and `scan_session.py` are referenced by the discipline but not bound.
