CL894 step-0 pre-read: I read and checked only. Nothing was executed, nothing was written, and no server was contacted.

**What checks out.** All 11 claim SHAs (C01 to C11) match the copies under /home/claude/rp/w880fe07e. The definitions in §1 match the code:
- `Dev.alpha`: core.py:108.
- `agg3` with keep=None covers all windows: core.py:174-198.
- `Options` defaults are 10000 replicates, seed 20261021, band_strata='dev': report.py:31, which also matches stat_inference.py:25-26.
- `Reporter.band` and `Reporter.average`: report.py:67-79 and 229-249.

The SUMMARY.json keys that Q2 names exist (`value`, `band/low`, `band/high`, `bootstrap_index_sha256`). The bootstrap hash is identical for all three systems and the average.

The per-window CSVs have 2,915 rows each, unique ids, in UTF-8 byte order. `act|S|F0` takes only the values 0 and 1.

I recomputed the point value of x_w through three-level means, grouping windows by recording (the window_id prefix) and by date plus vehicle as the day. The result equals the SUMMARY `value` bit for bit for all three systems.

**Blocking**

1. "照 CL891 的做法在开发集真值访问日志追加一条记录" (§4.4) conflicts with "不改任何已有文件" (§4.2). The access block (dispatch:94-117) gives no WRITE line and no path for the dev-set access log. The only pointer is REPORT_CL891.md:135,153 ("访问日志第 63 条", "派发要求追加的开发集访问日志"); there CL891's own dispatch authorised the write. An executor would have to ask for the log's path and for WRITE permission.

2. "种子序列为 [20261204, 系统编号, …]" (§2, dispatch:41) is ambiguous: "系统编号" could mean the index 0/1/2 (core.py:17 `SYSTEMS`) or the value 20261006/7/8 (the CSV names and the SUMMARY keys). §4.3 fixes the seeds before any result is seen, and §7 says "看不懂就停下问", so this must be settled before the run.

3. Step 0 needs the CLAIMS receipt next to the dispatch (DISPATCH_CHECK_DISCIPLINE_v4.md:38: exists, last line `RESULT: PASS`, digest matches). The materials folder holds only the dispatch file. CL891 had such a receipt (REPORT_CL891.md:134). If no receipt exists on the PC, the executor stops at step 0.

**Minor**

4. "`Reporter` 的构造函数会读标签表" (dispatch:32): the constructor does not open a label table. It takes an already-opened `lab` object and indexes `lab['D']` and `lab['Gdel']` (report.py:53-64). The conclusion "do not construct it" still holds.

5. "`band` 与 `average` 用到的是 `Dev`、统计模块与 `Options`" (dispatch:32) leaves out a dependency: `band` also uses `self.strata`, which the constructor builds from `dev.day_city`, sorted by UTF-8 bytes (report.py:55,73). The executor has to rebuild it as `expected_cities`. Q2's hash check would catch a mistake here.

6. "上传到 241 的任务子目录" and "SSH 经同一包装器 [C11]" (§6): ssh_log.py has only `--cmd` and `--script` and no file-transfer mode (ssh_log.py:22-24). No upload or readback tool is bound or authorised. CL891 used deploy.sh and readback.sh (REPORT_CL891.md:150), which suggests the executor has its own precedent.

7. The submission check (§8) and the destructive-command scan script required by v4 (DISPATCH_CHECK_DISCIPLINE_v4.md:41) are not listed in the access block. CL891 used "提交检查 v5" and a Codex scan.

8. Weighted sampling without replacement (§2) does not name a method, for example `Generator.choice(p=…, replace=False)` or a hand-written sequential draw. The same seed gives different groups under different methods. The executor should record the method in the acceptance plan before running.

9. The two stop or acceptance conditions that ordinary data could trip are not triggered by the bound files:
   - Magnitude sampling: every window in A has nonzero x_w (A sizes 1840, 1451, 1360, all nonzero).
   - round(f·|A|): none lands on a .5 tie, so rounding mode cannot matter. Sizes are 368/221/37, 290/174/29 and 272/163/27.
   - The "about ten thousand bands" estimate matches the count: 2 sampling methods × 3 f × 200 × 2 quantities × 4 (three systems plus average) = 9,600, plus 8 fixed bands and 4 for Q2.

**Could not check, and why**

- Whether the Q2 band (low, high, hash) will reproduce. SUMMARY.json `meta.script_sha256` shows CL259 was produced by cl240 to cl259 core/run scripts, not directly by cl162/report.py. Its band structure (`low`, `high`, `bootstrap_index_sha256`, identical hash everywhere) is consistent with `Reporter.band` under the default Options. But the city strata and the CL259 scripts are not bound, so I could only confirm the point values.
- Q3 alignment: the Dev `window_id` comes from eval_windows.csv in the 241 features directory, which is server-only.
- The 241 SHAs of report.py, core.py and stat_inference.py, and the existence of /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code.
- Whether `cl162/__init__.py` exists and what it imports (Q1 checks the import path). It is not bound.
- The location of the dev-set access log, and the CL891 dispatch that authorised it.
- `ssh_log_cl447_s15.py`, which the SUPERSEDED-OK line mentions; it is not bound.
- Runtime and memory on 241.
