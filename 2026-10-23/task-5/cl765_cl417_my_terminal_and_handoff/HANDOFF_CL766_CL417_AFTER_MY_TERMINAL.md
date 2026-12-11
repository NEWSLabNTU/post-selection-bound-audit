# CL766 交接：CL417 暴露重训在 M_Y 训完之后的审查工作（给新审查会话）

级别 1 - 写错的代价是新会话带着错的前提去准备暴露对的评估讨论；恢复途径是本文件每条事实都绑了原件，新会话按第 2 节通读原件后以原件为准。本文件不批准任何运行、任何打分。
Action: none
写于 2026-11-29 09:50，旧主审查会话（写出 CL645 把关记录 [C03] 的那个），skills 发布 `T5\cl635_skills_release_active`。收件：负责人新开的审查会话。

## 1 你接的是什么

1. 把关 CL765 派发 [C12] 的交付（M_Y 终态原件取回与本机复核）。
2. 之后，为暴露对（v3, M_Y）的 dev 评估准备讨论材料。评估本身是读 dev 标签的步骤，属于负责人 11-27 定的“讨论后单独决定”的事项（原话在台账与研究日志里，先读原话）。在负责人说可以之前，不写任何评估派发。

每一轮先调用 research-core。开工先读台账（Google Doc `10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU`）和研究日志（`13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk`）里 CL417 的条目，再读下面的文件。

## 2 要通读的原件

- 冻结的暴露设计 v1.0 [C06] 全文，连同它的三项裁定记录 [C07]、它引用的来源绑定与修订链。
- 11-23 关于初始参数实测重训的裁定与补充 [C13][C14]。
- 11-24 的放行稿 [C15]、M_Y 放行稿 r3 [C16]。
- M_X v3 终态把关 [C03]、两项比对的报告与把关 [C17][C18]。
- 3130 号采样 [C01][C02] 与 CL765 派发 [C12]。
- 总交接 [C19] 及其各份补充里 CL417 的段落。
- 设计 §9 的 P4、P5 点名的评估工具与输入（按设计里的名字在 `T5\cl750_t5_index\out\` 用 `find_t5.py` 找）。

## 3 我核过的（本机，绑了原件）

- M_Y 的 3130 号采样 [C10]：终态成功，第 1 到 100 轮检查点记录齐，全局步 411,100，两个进程已不在。这是执行方读数，原件尚未取回。
- 两臂每轮步数不同（M_X v3 为 4,137，M_Y 为 4,111）与设计一致的方向：设计的删表里 M_Y 保留的分片比 M_X 少 [C20]；两臂 100 轮步数的相对差约 0.63%（由 413,700 与 411,100 算出），远在 T1 的 0.10 线之内 [C08]。N_X、N_Y 的封存记录我没有打开，已在 CL765 里请执行方给出。
- 负责人 11-23 的条件第一条原文 [C21]：分析对为（v3, M_Y），v2 永不评分。
- 设计对 dev 的范围 [C22]：本检验在 dev 不做任何策略打分或重拟合。
- 设计对评估顺序的规定 [C23]：每臂先过无标签的身份与数值核对，再在 matched 上做 F3，该臂 F3 通过才开全量打分并做 T6；两臂回执齐备后才在盲态下算 T3。
- 第二对种子（20261008）：设计写的是由 T3 触发 [C24]。它不是一件排着队等卡的事；我在 11-29 09:44 的回复里把它列进了“等卡的事项”，那句话错了，以设计为准。

## 4 我没有读的

设计全文里除 37 至 60、105 至 123、243 至 267 以外的各行（即 §4、§5.1、§5.2、§5.5 至 §5.8、§6 至 §8）；设计的来源绑定与修订链；三项裁定记录 [C07] 的正文；P4、P5 点名的全部工具与输入；M_Y 放行稿 r3 的正文；3130 号请求的包装层（回执里记的请求摘要与本机请求文件的摘要不同，原因我没有查）。

## 5 评估讨论要带的东西（我的意见，待负责人确认，不是裁定）

- 评估是读标签且两臂各有一次机会的步骤，按第 3 级走：DESIGN 页（每个结果区间论文能写哪句话）、真实流程走查、易逝证据清单，并进 GPT 一侧的终审。
- 走查要按设计 §5.4 的真实顺序，把“该臂 F3 没过”之后还能做什么、不能做什么写清楚，在读任何标签之前交负责人。
- 评估用的工具链是给三颗正式模型写的；能否接收新身份的单臂入口（设计 P5）要在走查里用代码核，不从名字推断。
- 结果若不如意，先看对照、分辨率和构造的强度，再谈论文句子；不替负责人让步。

## 6 记账

每次把关或意见之后在台账记一条，时间取时钟。服务器上的状态一律写“执行方读数”。

```claims
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3130_10.4.42.241\stdout.txt | 9559e52c843e2aed7cbf6bbf398a7b367c07dc96c778ea4a75a544a4020e746e
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3130_10.4.42.241\meta.json | 8a5247ed62945b4d8ed9e787370b6bc3d715868f2f2140ea2e44e6c829887524
C03 | sha | T5\cl645_cl417_mx_v3_terminal\GATE_CL417_MX_V3_TERMINAL_AND_S1_FINAL_r2.md | 529c0609dd054aaab39eebbaab63853f0f586d46f97f4ceb32103f282f2e06ff
C06 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C07 | sha | T5\cl410_rulings_1539_freeze_exposure\RULINGS_2026-11-20_1539_three_items.md | c83048caee6b6b5ad43ce32f37d0483b7781475cef4e6448e358617d300a475e
C08 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 114 | contains "任一 r > 0.10 即在开训前停下报告"
C10 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3130_10.4.42.241\stdout.txt | regex "terminal": "completed_finished", "terminal_result": "finished" | exactly 1
C12 | sha | T5\cl765_cl417_my_terminal_and_handoff\DISPATCH_CL765_CL417_MY_TERMINAL_ORIGINALS.md | 8a3ef613f6109f0b1c17d6a90aa9f5fa87d8cb29d1a97d53c82f8c56f0d24eeb
C13 | sha | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | c94b227dda02c61209aba12fe7b33a6bfa0a1e6ac95a8cd33c3d7b5cc45bfdc0
C14 | sha | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT_ADDENDUM_01.md | 7caabbe24641469d95040415129c82c63165fef758a444625d9a67a4d794308f
C15 | sha | T5\cl613_cl417_cl612_gate\RELEASE_DRAFT_CL417_v3_MY_20261124.md | f2783af06c31d3240bdb5f2c380f97df469a054eda97808e2e49d0bc5b1a2be9
C16 | sha | T5\cl648_cl417_my_release_r3\RELEASE_CL417_MY_20261127_r3.md | 416beb6f14060d444b9eb65a47c6f1dde93054524ea14101472081883aa95d8d
C17 | sha | T5\cl650_cl417_my_launched\REPORT_CL417_TWO_COMPARISONS_r4.md | ce9d715055ca78398b592e004371706e4d8042e6d882f7e82a694e35bfd70ee2
C18 | sha | T5\cl652_cl417_two_comparisons_gate\GATE_CL417_TWO_COMPARISONS_ACCEPTED.md | ef848660dd2c692046bfe78d52e9b9acc6dcc40dbb148db4c89a6459289b9c1b
C19 | sha | T5\HANDOFF_CLAUDE_RESEARCH_HQ.md | ae9f11c9101354c7b16c3a2a22c207a77d91d7c086c9bd0dcf3fd28054e218b4
C20 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 112 | contains "116／483／4,131"
C21 | line | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | 9 | contains "书面指定分析对为（v3, M_Y）"
C22 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 55 | contains "本检验在 dev 不做任何策略打分或重拟合"
C23 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 120 | contains "该臂 F3 通过才开全量打分并做 T6"
C24 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 54 | contains "只有 T3 可触发 20261008 一对"
```
