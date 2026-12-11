CL949 step-0 check. I read only inside /home/claude/rp/w7f787536. All 11 sha claims in the dispatch (C01–C07, C10, C13–C15) match the copies I was given.

**BLOCKING**

1. **P2's three-system shares cannot match CL900.** Dispatch: "每个系统与三系统平均：…两个份额…等于 CL900 结果文件里的对应值".
   - CL900 averaged the numerators and denominators across systems, then divided (CL900 dispatch:31; excess_displacement.py:180).
   - Supplement:42 says the shares are "取三个同名系统值的算术平均".
   - From RESULTS_CL900.json, S-PI-med top group: CL900's σ is 0.6071639459, and the mean of the three system σ values is 0.6068902506. A correct registered implementation fails P2.
   - The same applies to the window count: CL900 gives a mean n (491.0), while supplement:42 lists counts per system and has no averaged count.

2. **P3 and R2 ask for a written failure case where items 3 and 6 have none.** Dispatch: "七项核对各有一个通过的情形和一个被检出的情形，后者是补充文本在该项下写明的应失败情形" (and R2 says the same).
   - Item 3 (supplement:89) and item 6 (supplement:99, "不设通过线") name no failure case.
   - Supplement:102 asks for a pass case and a detected case on proxy data only for items 2, 5 and 7.

3. **M5's cluster band cannot be built by only calling C10.** Dispatch: "V′、V″ 与 C_x 的两条带…调用 CL900 所用的那份统计代码 [C10]，不改它"; R1 requires "聚类带跑通并报可用状态与原因".
   - stat_inference.py contains only the day-level studentized bootstrap (analyze_effect at :177, analyze_family at :266). It has no two-way vehicle-ID/date cluster code.
   - The cluster algorithm is defined only in prose (v1.0:111–113).
   - No vehicle-ID or date mapping is bound. Dev exposes only vehicle_day and city_stratum (core.py:84–99).
   - Two authorisations are missing: to write new cluster code, and a named source for the ID/date mapping.

4. **P4's failure case is triggered by normal operation.** Dispatch: "标准输出、日志或返回值里出现组的成员数、份额或某个系统是否出手" counts as failure.
   - M1 has to return members, shares and act flags to M2 for sealing (supplement:44) and σ to M4/M5.
   - R1/P2 has to report group counts and shares.
   - The dispatch does not say which boundary "模块对外可读" refers to (process, entry point, or each function), so the acceptance plan cannot be written.

**MINOR**

5. **No index digest for the V bands in the results file.** P2 requires "重抽索引的摘要相同" with the expected value read from RESULTS_CL900.json. But the V band entries carry no bootstrap_index_sha256, because band_summary drops it (excess_displacement.py:79–84). Only the 8 Q2 entries carry one, and all 8 hold the same value (021077b7…). The executor would have to use that Q2 digest as a stand-in.

6. **The access-log append has no WRITE line.** §3 item 5 requires appending to the dev access log, which is `cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md` per append_access.ps1:7. The access block has no WRITE line for that path. CL900 had the same gap.

7. **M1's input list is incomplete.** "由每个系统的窗口键、三级窗口权重、S 与 N6 的出手标志、S 的输出、S0 的输出、N6 的输出" leaves out:
   - the recording–vehicle-day–city mapping, needed for the counts (supplement:71);
   - all S0 modes with their probabilities, and the selected action's mode probabilities, needed for the four-cell table (supplement:79–81);
   - the ledger row numbers (supplement:44; item 5's failure case at :98).
   
   Also, R1 has only the scalar d_0_mm (WINDOWS_CL891.csv header), not trajectories. On dev, M1 must therefore accept a precomputed D′, so its distance-from-outputs code path is never exercised there.

8. **Item 4 depends on code that does not exist yet.** It needs "用既有目录该签名的原束复算锚点", meaning the bundles of the v1.0 twelve-item catalog (v1.0:105). That catalog's call layer is not written yet (supplement:19). M4 and R2 would have to emulate it; the dispatch does not say this is in scope.

9. **The CL889 rule is narrower than the dispatch uses it.** The dispatch says "照 CL889 的规则处理", but CL889's rule is titled "只适用于本任务", meaning CL887. CL900 used it the same way.

10. **The M5 step-0 check can only match line content.** v1.0 §4 cites stat_inference.py by name and line numbers only, with no path or SHA. I checked that the cited lines 23–28, 122–128, 131–149, 177–219, 209–219 and 266–311 hold the cited content in C10. The step-0 check should pass, but only on that basis.

**Could not check**

- **CLAIMS file:** discipline v4:38 requires a CLAIMS file beside the dispatch ending in `RESULT: PASS`. None is in the copy. If it is also missing on the PC, the executor stops at step 0.
- **Dev city strata:** I could not confirm that dev contains all five EXPECTED_CITIES, including "未认证" (stat_inference.py:28; v1.0:103 requires passing all five). CL900 used band_strata='dev'. If a stratum is missing, the registered day band on dev is unusable and P2 fails.
- **d_0_mm versus D′:** I could not confirm that CL891's d_0_mm is the registered D′ (S Top-1 vs S0 Top-1, with Top-1 being the first maximum-probability mode; supplement:33, :81). The CL891 spec and the CL903 gate are not bound.
- **Server-only material:** the 241 code and features directories, the ssh_log directory, the dev access log, and the current state of 241.
