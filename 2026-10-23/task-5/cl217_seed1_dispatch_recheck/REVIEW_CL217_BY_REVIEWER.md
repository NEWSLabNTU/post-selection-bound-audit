# REVIEW_CL217 — 种子 1 后续派发复查的复核

复核人：Claude（审查方），2026-11-15 21:1x +08:00。报告 REPORT_CL217.md（84d64d74bee5a607a8115bdcf078a3ea83f3cae1448018a58de60b1fb7ed08dc）。

## 结论：三个甲项我在原文件上逐一核实，全部成立；六个乙项全部采纳。

- 甲-1（CL181 v2 的 243 读取范围）：成立，是审查方写 v2 时的错误。CL185 第 212–214 行本来就把 RUN_LINEAGE.jsonl、run_end_record.json 与 epoch 100 checkpoint 列在 `runtime/task_CL107_formal_v3/formal-s20261006-v3/` 下，v2 却限定在 `code/` 内。
- 甲-2（B6 不能"前向并行、对账后做"）：成立。`cl178_b6.py` 的 `run` 在同一进程里依次前向（第 269 行起）、解锁读真值（第 278 行 TruthReader）、`reconcile(egorows, a.window_table)`（第 317 行，第 210 行打开窗口表）。只有 `preflight` 不读真值。
- 甲-3（种子 1 期望 SHA 的来源）：成立。`wrap_cl176.py` 的 `resolve_expected` 只接受 `list::`/`json::` 规格，条目必须恰好命中（第 91–109 行）；B7 逐窗表与 (1,2)、(1,3) 的 CL168 表 3、表 4 在 CL183 内部才产生，不可能出现在 SHA256SUMS_CL182.txt 中。
- 采纳时的一处调整：CL182 清单要求的 241 产物，在 CL217 建议的 actions.csv、store_s1.npz、records.csv 之外，再加 windows.csv 与 window_quantities.csv，因为 CL183 v4 第 0 节要从这份清单读这两项。
- 乙-6 的目录名采用 `/home/thsxw/cl131/cl183_seed1/`。
- 丙-1（241 上 CL189 包装副本路径写错）：不影响执行，CL183 用本机冻结副本。丙-2、丙-3（共卡下的用时与届时显存）留给执行时按共卡规则处理。

## 新版派发（由 apply_cl217_edits_by_reviewer.py 935354ecc5e28c02dde19053177a751f703c759e5102ddc43645d6d95537e556 逐条精确替换生成，每条替换原文恰好出现一次）

- CL181 v3：5f333d437af3ae42a325941419815db0580e2d51253a14ec0c66444936858075（v2 e948c352…）
- CL182 v4：a97bc4d51403500472a317d5a7ffa22f668fbd6080d0594da6ec240210e0e3be（v3 1c8481e6…）
- CL183 v4：15a8aae93f2fcfe28c7f88db50ce1bfeaa8890f43a4ca7125559b40ad8c60f96（v3 fff262ef…）
- 三份都须在种子 1 打分之前进入第 18 次推送。
