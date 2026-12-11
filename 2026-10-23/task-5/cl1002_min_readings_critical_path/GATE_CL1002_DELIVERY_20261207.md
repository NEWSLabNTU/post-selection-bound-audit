# 把关记录：「最小读数与关键路径」交付（CL1002）

Tier 1 - 若错，负责人会按错误的清单与排程定优先级与取舍；由本记录逐条核、交付方重出即可恢复。
Action: read-only
输入：交付的七个文件与它们引用的原件（只读）。写入：只写本文件。下游：科研（5）据此给负责人建议。花费：无 [N01]。

写于 2026-12-07 12:19，会话「科研（5）」（统筹），skills release `T5\cl635_skills_release_active`，审查工具 v6 r3 [N01]。

## 1 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 七个交付文件的摘要 | 设备上重算 | 全部与交付方所列一致 [C01][C02][C03][C04][C05][C06][C07] |
| 张力：nuPlan 开发集 S − N6 为 +2.50 mm，带在零之上 | 备忘快照第 25 行 [C08] | 属实（备忘转述，原始报告交付方与统筹都没打开；它不进入本次任何决定）[C08] |
| nuPlan 开发集 Δ 为 3.185 mm | 备忘快照第 438 行 [C09] | 属实 [C09] |
| WOMD 各线每颗只读一次、噪声在同一次读取里 | MTR 登记第 267 行 [C10]；Wayformer WOMD 排程 P7→P8→P9 [C11]；NDPNet/DenseTNT 关键路径表 V 行 [C12] | 属实 [C10][C11][C12] |
| Wayformer nuPlan 计划里没有真值安慰剂供体比值 | 计划全文按 placebo、安慰剂、donor、供体检索 [C13] | 属实：命中只有 M2 决策时供体、O19 供体使用、第 242 行排除的正式种子安慰剂（引 X 设计，属暴露检验）[C13] |
| Wayformer nuPlan 的 W4、W2 类读数是留出集主终点与关键次要 | 计划第 160、161 行 [C14][C15] | 属实 [C14][C15]；“必须走 Wayformer 自己的 7b”按计划第 331 行属实 [C16] |
| NDPNet、DenseTNT 的 nuPlan 没有分析合同 | NDPNet/DenseTNT 关键路径表 U6 行 [C17] | 属实 [C17]；负责人 11-27 20:29 裁定这两个模型先只在 WOMD 上训，见备忘快照第 290 行转述 [C18] |
| DenseTNT 噪声读法子集每颗 237.0 h（不稳初速） | 同表第 60 行 [C19] | 属实；175.5 h 是交付方按速率线性换算，已标为假设；三颗 21.9–29.6 天的乘法我复算无误 [C19] |
| MTR WOMD 06 在 241 断联之前已停 | POLL_LOG 第 5 行（03:47:34 轮询：第 31 轮，子进程退出码 1）[C20] | 属实。这是统筹此前不知道的：我此前只记到 a0012 于 00:09 续跑 [C20] |
| AutoBot 留出受保护构建在等负责人对 50 GB 上限的决定 | 台账快照第 99、100 行（留出线7b 08:31 条）[C21] | 属实 [C21] |
| FDE 不在 Wayformer、MTR、NDPNet/DenseTNT 的登记里 | 三份原件按 fde 检索 | 属实：命中只在十六进制摘要串里 [N02] |
| AutoBot WOMD 已打开的读数里没有 FDE 五量 | READINGS.json 键树 [C22] | 属实：键树里没有 FDE 项 [C22]；12-04 15:47 的裁定要在读取里算五个 FDE 聚合量，见台账（Google Doc）该条 [N02] |
| S2 训练次序与 MTR nuPlan 的卡型安排 | 科研（4）交接第 60、67 行 [C23] | 属实 [C23] |
| 已过时的一处 | MIN_READINGS 2.3 噪声行写 07 放行单 r1 待签、MTR 停机待定 | 负责人约 12:05 已签补充 03（r2），这一行已过时；不影响结论 [N02] |
| 交付方自报的限制 | READING_CL1002.txt 末段 [C05] | 记忆文件与研究日志没读；Claude Science 在它的会话里没有；属实，可接受 [C05] |

## 2 结论

交付可作为给负责人建议的依据。逐项结论与给负责人的建议写在本会话回复里，不在本文件里重复 [N03]。

## 3 本次没有读的

AutoBot nuPlan 留出登记（cl413，按规则只能按文件名读指定行）；Wayformer 修订 01；nuPlan 开发集 S − N6 的原始报告；交付方的 schedule 脚本只核了输出的乘法，没有逐行读 [N02]。

```claims
C01 | sha | T5\cl1002_min_readings_critical_path\MIN_READINGS_20261207.md | ae61c0c5a75c6437311a61a47c507af8687ed766969d60bf0e5a4ad651466f1e
C02 | sha | T5\cl1002_min_readings_critical_path\CRITICAL_PATH_20261207.md | b9edee52328b981dce6a9ad1961e1a9e3aeb38aaa27a502a3045438da5f9cf4b
C03 | sha | T5\cl1002_min_readings_critical_path\TRADEOFFS_20261207.md | b8a601e4df04bf321139728f95eac0178006f079666ad804cc70b3357956abd7
C04 | sha | T5\cl1002_min_readings_critical_path\SECONDARY_METRICS_20261207.md | d8f99f171ad3112c40e1ab5b0a3886c5536d3d81ea55e8fb866c8ef92cd81018
C05 | sha | T5\cl1002_min_readings_critical_path\READING_CL1002.txt | 8605cc5572e6d87074c79fc10b14eb73aa8ad78ecd655f83ca7c2341d2242a83
C06 | sha | T5\cl1002_min_readings_critical_path\SCHEDULE_OUTPUT_CL1002.txt | 407578944014fecd16cf37c0bb906af21d2444fbc0c8fbbd8614dd20f44c1ae7
C07 | sha | T5\cl1002_min_readings_critical_path\tools\schedule_cl1002.py | c1dab8693e2590cfcb8ec74bc30bc8909a98c30754c9dba8bc432c918486961a
C08 | line | T5\cl1002_min_readings_critical_path\MEMO_SNAPSHOT_REV44_20261207.md | 25 | contains "S − N6"
C09 | line | T5\cl1002_min_readings_critical_path\MEMO_SNAPSHOT_REV44_20261207.md | 438 | contains "Δ = 3.185 mm"
C10 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 267 | contains "one-process-per-seed"
C11 | line | T5\cl992_wayformer_womd_training_package\SCHEDULE_WAYFORMER_WOMD_20261206.md | 84 | contains "P9"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CRITICAL_PATH_NDPNET_DENSETNT_20261206.md | 75 | contains "每颗一次真值读取"
C13 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 242 | contains "正式种子安慰剂"
C14 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 160 | contains "N6 − C-med"
C15 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 161 | contains "S − N6"
C16 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 331 | contains "自己的 7b"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CRITICAL_PATH_NDPNET_DENSETNT_20261206.md | 88 | contains "分析合同未写"
C18 | line | T5\cl1002_min_readings_critical_path\MEMO_SNAPSHOT_REV44_20261207.md | 290 | contains "11-27 20:29"
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CRITICAL_PATH_NDPNET_DENSETNT_20261206.md | 60 | contains "237.0 h"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\night_watch_20261207\POLL_LOG.txt | 5 | contains "seed 06 stopped"
C21 | line | T5\cl1002_min_readings_critical_path\LEDGER_SNAPSHOT_20261206_2315_20261207_1138.txt | 99 | contains "50 GB"
C22 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C23 | line | T5\cl994_handoff_keyan_4\HANDOFF_CL994_KEYAN_4.md | 67 | contains "MIG 7g.40gb"
N01 | nocode | header lines written by the coordinator; no statement about code
N02 | nocode | results of the coordinator's own read-only greps and reads on 2026-12-07 12:10 to 12:17, and items not read; no statement about code
N03 | nocode | pointer to where the conclusions are given; no statement about code
```
