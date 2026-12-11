# EVIDENCE：CL417 暴露对（v3, M_Y）dev 评估要用到、过时即取不到的证据（第一版）

级别 3 - 写错的代价是某条冻结条款在评估时无从核对，标签已经读过；恢复途径是本表在任何解锁之前写成，“取不到”的行先找补救 [C01]。
Action: none
写于 2026-11-29 10:13，CL417 审查会话，skills 发布 `T5\cl635_skills_release_active`。依据：冻结设计 v1.0 [C01]、11-23 裁定 [C02]、两臂终态把关 [C03][C04]、我逐行读过的工具（见走查 [C05]）。

**结论：不批准。** 表中 5、8–12 号的“由谁写”目前没有代码；3 号有补救（无标签的一次只读）。

| # | 需要它的条款 | 证据 | 由谁写 | 只在何时存在 | 用什么比 | 状态 |
|---|---|---|---|---|---|---|
| 1 | 设计第 116 行“另核实际初始化” [C06] | 两臂正式运行的初始参数记录 | 修订后的训练入口（CL612），两臂正式运行时 | 已存 | 判定器 r3，I1–I9 与 X1 | 已比过：CL652 两臂相同 |
| 2 | 第 116 行“软硬件” [C06] | run_record 的 `launch_record`、`platform`、`packages` | 训练入口启动时 | 已存（M_Y 原件已取回；M_X v3 原件在 cl645） | 两臂逐键比较 | 由运行保存；**尚未比较** |
| 3 | 第 116 行“数据顺序” [C06][C17] | 两臂的暴露记录 | 训练入口每批写一行 | 由运行保存，在服务器 | M_X：v3 对 v2 逐行（S1 的 E4，已过）；M_Y：只比过前 73 行 | **M_Y 未全程核**。补救：一次只读，比 M_Y 暴露记录与冻结清单 27d145bb… 在顺序采样下的预期顺序 |
| 4 | 第 252 行 P4：入口与输入身份（A3 新 dev H5、窗口表、场景映射、cache_v2 头、CL133 写入器、CL131 工具包、cl135、cl143、ego_scorer、reference_predictors）[C07] | 各文件摘要 | 台账头记 `tools_sha256`、cache 头摘要、模型身份（ledger.py:137–138 [C08]）；评分器摘要由加载函数断言（scoring.py:31–35） | 台账写成时 | 对照登记全文摘要，不凭前缀 | 由运行保存（台账尚未建） |
| 5 | 第 252 行 [C07]：批大小 128、评估 highest、确定性开启、CUBLAS_WORKSPACE_CONFIG | 台账头 `batch_size`；模型身份里的 `matmul_precision`、`deterministic` | ledger.py:138；model_adapter.py:109–114 | 台账写成时 | 逐值对照第 252 行 | CUBLAS 环境变量**不在台账头里**，须由运行包装记下进程环境 |
| 6 | 第 252 行 [C18]：T1–T5、置换与批次翻转的容差 | 自检输出 | cl135_steps、cl143_t3、cl131.invariants | 运行时 | 第 252 行的容差 | 由运行保存（尚未运行） |
| 7 | 第 122 行 F3 两项、观测均值也须小于 0 [C09] | 门对象 | ego_scorer.py:178–183 | F3 运行时 | 门对象本身 | 由运行保存；须进封存（第 175 行） |
| 8 | 第 175 行：门、打分、质控、触发四步的实现摘要、输入身份、NumPy 版本，在看到任何数值之前绑定 [C10] | 绑定记录 | **无代码** | 第一次解锁之前 | — | 取不到，须在实现里先写后跑 |
| 9 | 第 175 行：四步的全部输出进受限封存目录 | 封存目录与回执 | **无代码**；cl149_gate.py:266–269 与 scoring.py:159–179、194 会把数值写到文件与标准输出 [C11][C12] | 解锁后写出的那一刻 | — | 取不到，须由外层捕获全部输出 |
| 10 | 第 253 行 P5：同臂对账（checkpoint、lineage、cache、台账、打分与新标签切片的头与来源）与 Hdel 按 1e−9 与原表核 [C13] | 对账回执 | **无代码** | 打分之后、T3 之前 | — | 取不到；Hdel 抽取规则须先在正式种子的已存表上与 CL173 表核对 |
| 11 | 第 177 行：触发记录（门标志、带可用性、w 与 Δ 的比较、追加决定、实现与输入摘要、时间、NumPy 版本、方差调用方式）[C14] | 触发记录 | **无代码** | T3 计算时 | 完整性与封存回执 | 取不到 |
| 12 | 第 212 行：最后一个写入者关闭后，按同一清单复核正式件 [C15] | 复核回执 | **无代码** | 最后一次写入之后 | CL237 清单 | 取不到；M_X、M_Y 训练前后的 P6 记录我还没读 |
| 13 | 访问日志（核对纪律与 `DEV_TRUTH_ACCESS_LOG.md`） | 每臂每用途一条，先写后读 | 解锁步骤的包装 | 读之前 | 日志本身 | 由运行保存；各臂各用途的登记文件（unlock 的 `registration_path`，common.py:74–76 [C16]）尚未确定 |
| 14 | 训练期间卡上有他人进程的披露 | 两臂 `terminal.json` 的 `disturbed` 与 `affected_epochs` | watcher 终态 | 已存 | — | 已存（两臂均为 true） |

```claims
C01 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C02 | sha | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | c94b227dda02c61209aba12fe7b33a6bfa0a1e6ac95a8cd33c3d7b5cc45bfdc0
C03 | sha | T5\cl645_cl417_mx_v3_terminal\GATE_CL417_MX_V3_TERMINAL_AND_S1_FINAL_r2.md | 529c0609dd054aaab39eebbaab63853f0f586d46f97f4ceb32103f282f2e06ff
C04 | output | T5\cl767_cl417_new_reviewer_reading\CLAIMS_GATE_CL765_MY_TERMINAL_ORIGINALS_3131_2.txt | regex RESULT: PASS | exactly 1
C05 | sha | T5\cl768_cl417_eval_prelaunch\WALK_CL417_EVAL_20261129.md | db9e53f61acbd52b5ff8f6152e756f3fb1fb129ef9b61fd2bc330b08402472b8
C06 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 116 | contains "另核实际初始化、软硬件及数据顺序"
C07 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 252 | contains "批大小 **128**"
C08 | line | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 137 | contains "'tools_sha256': tools_sha256()"
C09 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 122 | contains "其两项观测均值也须小于 0（ego_scorer.py:178–183）"
C10 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 175 | contains "绑定实际 NumPy 版本号"
C11 | line | T5\cl149_seed2_usability_gate\cl149_gate.py | 268 | contains "json.dump(out, open(a.out, 'w', encoding='utf-8')"
C12 | line | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 178 | contains "json.dump(summary"
C13 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 253 | contains "按 1e−9 容差分别核"
C14 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 177 | contains "专用脚本写一次触发记录并封存"
C15 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 212 | contains "最后一个写入者关闭后，再按同一清单逐项复核"
C17 | line | T5\cl652_cl417_two_comparisons_gate\GATE_CL417_TWO_COMPARISONS_ACCEPTED.md | 13 | contains "smoke 有 73 个完整行"
C18 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 252 | contains "T5 同输入重复前向轨迹 ≤ 1e−5 m"
C16 | line | T5\cl131_post_seed2_tools\tools\cl131\common.py | 75 | contains "sha256_file(path) != reg"
```
