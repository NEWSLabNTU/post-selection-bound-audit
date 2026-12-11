# CL417 两对终局交付审阅

Tier 1 - 若判读有误，会影响开发集结论；可从已交付日表和原评分切片修正后处理。
Action: none
本件审阅交付与科学解释，不启动远端操作，不增加测试、检查器或防护，不改方法，不更新在线日志或台账。

使用 research-core、research-analysis；沿 CL635 核对纪律 v4、提交检查 v5。
技能读取版本（SHA-256 前 12 位；应用技能位于 T5 之外）：
```text
C:/Users/12254/.codex/skills/research-core/SKILL.md 2c40ce9e8df2
C:/Users/12254/.codex/skills/research-analysis/SKILL.md c1a08d440bc3
```

## 决定

接受本次“两对主分析到达终局”的交付。J、H 未达冻结精度目标；Hdel 达到精度目标，方向未定。既有日表的独立复算没有发现数值差异。§7 的 dev 全部工作尚未齐全，欠原登记历史锚点普查来源和 tight/wide 剔窗结果；这个缺项不改写本次主分析终局。[C01][C02][C03][C04][C05][C06]

## 逐项记录

本表路径相对本件父目录，规范文件用 T5 相对路径；行号是本轮实际定位。数值复算由独立脚本完成，没有导入生产统计代码。[C03][C07]

| 项目 | 来源 file:line | 结果 |
|---|---|---|
| 交付身份 | TERMINAL_DELIVERY.json；review_01/recomputation.json:14 | 交付索引与用户给出的摘要一致；索引所列 42 件本机产物/原始回执摘要一致。[C01][C03][C08] |
| 实际执行代码 | run_two_pair_terminal.sh:126；T5/cl131_post_seed2_tools/phase_b/ssh_log/5772_10.4.42.241/meta.json:5 | 发送脚本摘要与实读脚本一致。适配接入两个真实输出根，沿用既有身份验证、统计、终局函数；没有重新评分。[C09][C10][N01] |
| 支持和两种子合并 | review_01/recomputation.json:17；run_two_pair_terminal.sh:126 | 三指标四种支持的窗键集合相同，各 2,915 窗；覆盖为 146 录制、40 车日。逐日合并等于同日两种子均值，最大差 0。[C02][C03][C09][N01] |
| D5 六列、四支持、三指标 | review_01/recomputation.json:16 | 从交付日表独立复算 72 条带，点及端点最大绝对差 0 mm；可用性与退化抽数一致。[C03][C07] |
| 描述性车号刀切 | review_01/recomputation.json:18 | 12 处 SE 复算一致；实际贡献目标块的车号数为 7，沿原权重删去同号全部日。[C02][C03][C05] |
| 已知城市与逐车号/日期剔除 | review_01/recomputation.json:19 | 已知城市已报告条目与 84 行留一点值复算一致，最大差 0。[C03][C07] |
| 三正式系统安慰剂 | run_two_pair_terminal.sh:160；CL417_TWO_PAIR_TERMINAL_REPORT.md | 代码使用三颗原正式系统的历史切片，顺序及来源头已绑定；原运行无安慰剂异常。已审阅方法和报告；本轮没有取得其窗口量另行复算安慰剂带，不把这部分称为独立数值复算。[C02][C09][C11][N01] |
| 首对触发 | run_two_pair_terminal.sh:128；terminal_report.json | 原触发为 J 宽带，半宽 6.591870164612102 mm；重算首对 e 带与原封存一致的比对在原执行中成立。本轮日表复算也得到同一半宽。[C02][C03][C09][N01] |
| 逐指标终局 | review_01/recomputation.json:302；同文件:559；同文件:816 | J、H 的半宽分别超阈值 4.660304945723112、0.047189958464337156 mm；Hdel 半宽低于阈值，但合并带含零。现有主句正确。[C03][C05] |
| 写入关闭与 P6 | terminal_closed.json:1；P6_originals.json；P6_after_terminal.json | 原进程状态 0、写入已关闭；PC、243 包装器发送及私库采样均在关闭之后。243 自身时钟不作为跨主机先后依据。保存的 P6 对照及原始回执支持本次收尾通过。[C06][C10][C12][C13] |
| tight/wide 缺项 | run_two_pair_terminal.sh:182；T5/cl131_post_seed2_tools/phase_b/ssh_log/5774_10.4.42.241/stdout.txt；冻结设计:63、73 | 执行方如实留空，没有拿合成掩码填零。本机相关任务文件检索也未定位到真实命中表；这是“尚未找到来源”，不是“证明从未进行过普查”。[C04][C09][C14][N01] |
| 论文披露与 dev 完整性 | CL417_TWO_PAIR_TERMINAL_REPORT.md；冻结设计:224 | PC FAIL、r5 让步和共卡披露保留。主分析终局可接受；普查和剔窗缺项未齐前，不能标记整个 dev 部分完成。[C04][C05][C15][C11][N01] |

## 数字与科学含义

单位 mm。两对 e 均取相同四模型共同支持；完整端点见原交付和复算输出。[C02][C03]

| Q | 首对 e | 第二对 e | 第二对减首对 | 合并 e | 合并半宽 | 冻结终局 |
|---|---:|---:|---:|---:|---:|---|
| J | −2.590457 | 8.441003 | 11.031460 | 2.925273 | 7.845530 | 未达精度目标 |
| H | −2.512120 | 5.200024 | 7.712144 | 1.343952 | 3.232415 | 未达精度目标 |
| Hdel | −1.441733 | 1.992456 | 3.434189 | 0.275361 | 2.827500 | 方向未定 |

以上点值展示到六位，最终以原始全精度为准。[C02][C03]

观察：支持变化为零，三项点值都由负转正；两对各自的名义带均跨零。推论：两次实际训练实现没有形成一致的点值方向，现有数据没有支持稳定的联合删表方向。这里未对“种子间差异”另作显著性或总体方差判定。[C02][C03][C05][N01]

H 略超阈值仍按冻结规则记精度未达；无需改阈值或重跑。Hdel 达精度目标代表此估计的名义日带半宽达标，不代表已识别方向。正对照 FAIL 和固定联合删表比较的解释沿现行裁定，不把近零写成没有暴露效应。[C05][C15][N01]

## 缺项的科学用途及下一步建议

tight/wide 是冻结设计 §4 的历史时空邻近普查和剔窗敏感性。它检查训练池与 dev 是否存在共同观测，以及剔除原训练池核实命中窗后首对比较如何变化；并非新增检查器或为了工程完美设置的门。原条款明确命中数及两档差不触发主分析停止或降级。[C04][C16]

建议接受当前主分析结果，接续处理这个已有登记缺项：先定位既有普查安全键与回执；已有就复用，确实未做才按原 §4 完成纯历史源普查。两档为 100 m/10 s、300 m/60 s；按原名单及两臂保留名单报告原定三态覆盖，用两档原训练名单核实命中集合成对剔除首对窗口，复用现有评分切片重聚合点值。无需再训练、前向、F3 或评分。[C04][C16][C17][N01]

这项建议的理由是补齐原设计的共同观测解释，不是挽救主分析方向。实际缺少完整可验证纯历史源时，应报告具体来源依赖；不拿相对坐标、未核实城市或不完整覆盖充当零命中。无需为当前三项终局追加第三对或新增实验。[C04][C05][N01]

本件不是新的远端启动派发，也未声称已找到普查来源；后续执行应沿既有权限和真实来源，不另造测试与防护。[N01]

## 复算与阅读范围

独立复算从交付的 480 行有符号车日值开始，核对同名报告日表、全部主分析带、车号刀切和已知城市/留一点值。Windows NumPy 2.0.2 与交付记录的 2.2.6 在本次这些数值上完全一致。没有从远端窗口评分重新构建日表，也没有重新计算原模型误差；这些层沿已审阅的既有评分与同臂对账证据。[C03][C07][N01]

已读：本轮完整报告、交付索引、实际执行脚本、核心统计和终局实现、相关 P6 原件，冻结设计相关条款及此前同摘要全文读取记录、确认链与本机台账摘录。未读：真实标签、留出数据和服务器上的逐窗原始数值；本轮未连接服务器。未增加生产代码、检查器或测试。[C01][C02][C03][C04][C05][C06][C09][C15][N01]

```claims
C01 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\TERMINAL_DELIVERY.json | aae08f57de6d93ea0c9c64f0ed77874efe80b806128ddaed2e28faa7cb8c9776
C02 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\terminal_report.json | 69afbf4895a37d86a949f6f3d750446ef2e2052b181b0a77a7ab1ebbebd5641a
C03 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\review_01\recomputation.json | 562e8a228816360d8b74daf75e1d1e6ddbbbae9a171a0a2fdd154f2fe06f5e2e
C04 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C05 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 2d9ffe7decfd111ba68bfd0476f7bfdda2060e9c0d1c27415ffeb4d5273d2a3d
C06 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\P6_after_terminal.json | af197c1286712d32dfe34b2d384bca82e2d3bd1a80083f54b952040c1d265a72
C07 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\review_01\recompute_terminal.py | c5d523d6917b64dbd5f3836ceabe2cbcac8c2e3c12e07ce48750898af6bc9d6f
C08 | line | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\review_01\recomputation.json | 15 | contains "hash_mismatches"
C09 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\run_two_pair_terminal.sh | e1c9734410de66e65e0555bb648e2d8fe24cfe372c75741009f712b0668efcb1
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5772_10.4.42.241\meta.json | 752ed6dfd27053e3150d48eeaa2f33e4bfb800be0f5d67034dab653e6856bbd4
C11 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\CL417_TWO_PAIR_TERMINAL_REPORT.md | 7bbed78dada197e3fec8546e0cb53a4fcc6ebb39a7fd6781cd64bd606ef0b09c
C12 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\terminal_closed.json | 7be554b2e127ac193ba60b7713ed3d77e3bd1458168cfd06b4621c090c98a878
C13 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\P6_originals.json | 1a4392ea51f6dc76b3e7797905f6c1c682f8ca316436d427e51bc53e312eb240
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5774_10.4.42.241\stdout.txt | a838cda2c33f320b83dde6b1ab5bde2dc45118363ad031c260cdc2f0faaaa944
C15 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md | e292b86cfc9d9d3bbb1deb2774bf4b81895c9a4d33513c2ce8d4859b51981998
C16 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 73 | contains "不触发停止或降级"
C17 | line | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\amendment01\reporting.py | 52 | contains "points"
N01 | nocode | 科学解释、范围和后续建议，不声称未运行的工程行为。
```
