Step-0 review of DISPATCH_CL887_FLIP_DEFINITION_OVERLAP_r2.md (local SHA bc8b1022c7b0d60fdf4d789d05e3919c3d780d104fcdd1f0dbcf574e96bf1c09). I ran nothing and wrote nothing.

What checks out: all 25 claims match the files (C01–C25). Every SHA is equal, and every quoted line holds at the cited line. remote_sha.txt:1-3 matches the three local PER_WINDOW files. The 241 paths in the access block match config_real.json (lines 2, 10, 81, 85-104) and the CL247 report (line 5). From PER_WINDOW_s20261006.csv I recomputed the A share for S-PI-med as 326/2454 = 0.1328. "12.75%" is the S-PI-med three-system average in REPORT_CL247.md:50, and the pooled figure is also 0.1275 (939/7363). "1 h 43 min" is at REPORT_CL247.md:3541.

**BLOCKING**

1. **CLAIMS receipt is missing.** §6: "核对本件旁的 CLAIMS 回执末行为 RESULT: PASS". The dispatch folder holds only the dispatch, and Discipline C step 0 says to stop if the receipt is absent. It may simply not have been copied here.

2. **Two constraints contradict each other.** §3.2 says "不改任何已有文件", but §3.4 says to append an entry to the existing dev truth-access log (ENVIRONMENT.md:14).

3. **No write permission for that log.** The access block (lines 91-116) grants writes only to `ssh_log\*` and `cl887…\exec\*`. Nothing covers `T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`. Also, the "做法" the dispatch cites in CL248 Supp02 §4 (REPORT_CL248_SUPP02.md:61) only says "见下" and points to entries 14/15 of the log itself. So the entry format can only be learned by opening an unbound file.

4. **Locating the ledger module needs access the dispatch does not give.** §5: "账本读取模块在241上的位置本件没有给出，由执行方第1步定位". The module is `from cl131 import ledger` (cl247_run.py:197). config_real.json has no path for it, and the CL247 report gives only SHAs (REPORT_CL247.md:3452). The likely clue is `real/run2.sh` (remote_sha.txt:9), one directory above the granted `cl247_bias/real/out`. Finding it means reading or listing outside the access block, which Discipline D / A7 forbids.

5. **Delivery tools are not authorised.** §8: "报告带声明块并过提交检查". The discipline (C) also requires `scan_session.py`. Neither commit_gate (v5 per ENVIRONMENT.md:24, or v4 per line 10, so the version is also unstated) nor scan_session (ENVIRONMENT.md:10) is in the access block.

**MINOR**

6. **Re-checking "files" would open forbidden files.** §5 says to verify the "seeds 与 files 两项" of config_real.json. Those items also hold the unlock files (lines 16-35, 60-63, 87/92/97) and `table_HEADER.json` (line 77). Hashing them means opening unlock or label-table files, which §3.1 forbids, and they are not in the access block. The dispatch should restrict this to the `*_ledger_header` keys and the v1.2 code.

7. **Commit-gate carve-out conflicts with the discipline.** §7 treats annotation-only rejections as engineering to fix. Discipline A says category-6 refusals stop "无论…是否在授权动作之中，一律优先停下". E.1 excludes checks that judge the deliverable. This only bites if the gate rejects a draft.

8. **P1 is wider than constraint 1 and may fail during correct operation.** P1's fail case is any "打开 H5 或标签表的语句" in the script *or imported modules*. Constraint 1 only forbids the *dev* H5. If the ledger shards or the cache are HDF5, or `cl162.core` imports `labels`, P1 fails on correct code. I cannot verify this (server-only modules).

9. **P4 rests on an unchecked assumption.** P4 assumes every replacement row's ledger `top1` equals argmax(probs), lowest index on ties. Bound code only checks the S0 row (cl247_run.py:238; REPORT_CL247.md:3474). For other rows this is untested.

10. **SSH wrapper limits.**
    - Its DENY regex (ssh_log.py:10) rejects the bare words `kill` and `su` anywhere in a `--script` body. An aliveness check like `kill -0`, or such words in uploaded code, would trigger a category-6 stop. Use `ps`.
    - It only accepts the host as `10.4.42.241` (line 9).
    - It has no file-transfer mode, so code and CSVs (about 2.1 MB each) must travel inside the script body, as CL248 Supp02 did.

11. **Cited files are not in the access block.** Claims C01/C14/C15-C18/C21-C23 cite REPORT_CL247.md, SPEC_CL247, the registration amendment, REPORT_CL248_SUPP02 and remote_sha.txt, none of which are in the access block. Discipline D allows opening named files one at a time, but the allowlist and the claims disagree.

12. **Window-table claim is only partly supported.** §5 says Supp02 §3 shows how to get the window table without the label table. Supp02:50-55 shows `dev.window_id` was used and the label table avoided. It does not describe the `row_off`/`widx` mapping that P2 needs.

13. **Quantile method unstated for Part 2.** Part 2's per-window quartiles do not name a method. Part 1 specifies `numpy.quantile` linear.

14. **Runtime estimate is thin.** The basis for "under an hour" is weak: the CL247 dry run without truth already took 1:31:56 (REPORT_CL247.md:3536). It is labelled an estimate, and no stop condition depends on it.

**Could not check**

- Everything on 241: whether the paths still exist, their current SHAs, ledger.py (shard format, the per-row `top1` field, imports), v1.2 `cl162/core.py` (whether `Dev` touches label files), and the cache format.
- The CLAIMS receipt itself.
- The DEV_TRUTH log contents and entries 14/15 (forbidden name, and not bound).
- `ssh_log_cl447_s15.py` (the SUPERSEDED-OK line-12 claim).
- commit_gate / scan_session behaviour.
- RUN_CHECKS.json pass timings.
