# CL767 阅读记录：新审查会话接手 CL417（交接 CL766）的开局阅读

级别 1 - 写错的代价是新会话以错的出处或状态去准备暴露对的评估讨论；恢复途径是本文件每条都绑了原件，可以重读重核。本文件不批准任何运行或打分。
Action: none
写于 2026-11-29 09:57，CL417 新审查会话，skills 发布 `T5\cl635_skills_release_active`。依据：交接 [C01]（摘要本机核对一致，回执 PASS [C02]）。下游：CL765 交付把关；暴露对评估讨论的准备。

## 1 交付状态

- CL765 派发 [C03] 的交付还没有到：`T5\cl765_cl417_my_terminal_and_handoff\` 下没有 `originals_*` 子目录（09:54 列目录）。台账 09:51 条写的是“待负责人发出”；派发是否已发出，本机没有痕迹可判断。

## 2 本轮读了什么

- 全文：冻结暴露设计 v1.0 [C04] 第 1–267 行；三项裁定记录 [C05] 全文；11-23 重训裁定 [C06]、补充 01 [C07] 与给执行方的补充 [C08] 全文；11-24 放行稿 [C09] 全文；M_Y 放行稿 r3 [C10] 全文；M_X v3 终态把关 [C11] 全文；两项比对报告 [C12] 与把关 [C13] 全文；3130 号采样的请求、输出与回执 [C14][C15][C16] 全文；CL765 派发 [C03] 全文。
- 部分：总交接 [C17] 第 11 行（CL417 一格）；交接各份补充里含 CL417、M_Y、暴露的行（grep 抽取）；台账与研究日志里 CL417 与“打分”相关的条目（grep 抽取，加日志第 134–139 节全文）。
- 未读：设计 §9 P4、P5 点名的评估工具与输入（已用索引查到本机位置，如 `cl100_f3_scorer\ego_scorer.py` 2c422b83…、`cl135_seed2_formal_labelfree\cl135_steps.py` cbba03e2…、`cl143_t3_supplement\cl143_t3.py` ed438257…，内容未读）；11-24 WALK/EVIDENCE、11-27 M_Y 的 WALK/EVIDENCE；N_X、N_Y 的封存记录。它们是评估走查的材料，在负责人同意开评估讨论后、写走查时逐行读。

## 3 交接里两处的核对结果

1. **3130 号请求摘要不符（交接第 35 行列为未查）：已查明，不是问题。** 本机的 `request.txt` 是 CRLF 行尾；去掉回车后的摘要为 b183ff77…，等于回执里的 `request_sha256` [C14][C16]。M_X 那次的 3030 号同理（本机 5d363485…，去回车后 7e80a859… 等于回执）。包装器记的是按 LF 发出的字节。
2. **“负责人 11-27 定的讨论后单独决定”的原话：在台账与研究日志里没有找到他本人的句子。** 我找到的出处都是审查方或放行文件写的约束：11-24 放行稿第 27 行“后续打分另行决定”[C09]；M_X v3 终态把关第 25 行“打分本身仍需 M_Y 训完并且是另一项决定”[C11]；M_Y 放行稿 r3 第 44 行“本文件不放行任何 dev 打分”[C10]；两项比对把关第 20 行同句 [C13]；研究日志第 135 节“下一步”里的“M_Y 训完后的打分各自待讨论”（审查方写的下一步）。结论不变：没有任何文件放行 dev 打分，打分须单独决定；但这是放行文件的约束，不应写成他 11-27 的裁定原话。若他在对话里说过而没有入档，以他的说法为准。

## 4 设计里与评估讨论直接相关的条文（已核原行）

- 评估顺序 [C18]：每臂先核无标签的模型、输入、动作身份、账本与数值契约，再在 matched 上做 F3；该臂 F3 通过才开全量打分与 T6；两臂合格回执齐备后才在盲态下算 T3。
- F3 [C19]：每臂单独，matched 上 Top-1 ADE 对 CV、minADE@6 对 K=6 两项，配对车日 bootstrap 双侧 95% 上界都严格小于 0，且两项观测均值也须小于 0；不能用 full 替换 matched，不能以另一臂代替本臂。
- 盲态 [C20]：门、打分、质控、触发四步的实现 SHA、输入身份、NumPy 版本在看到任何科学数值前绑定；四步的全部输出、日志、诊断进受限封存目录，对外只露通过／不通过与完整性计数。
- T3 [C21]：唯一触发量是首对在 26 天主域上的等块 e(J) 名义 95% 带半宽 w，未舍入比较，w > Δ = 3.1852250056378315 mm 才追加 20261008 一对。
- P5 [C22]：入口须能接收新身份的单臂切片；程序只接旧切片时，先补接入验证与授权，不能冒用旧身份、关守卫或产生策略收益。
- 本检验在 dev 不做任何策略打分或重拟合 [C23]；重训模型只取 J、H、Hdel。
- 若触发第二对：负责人 11-23 第 4 条，用同一个入口修订并记录初始权重 [C24]。

## 5 两臂步数（已核，本机计算）

M_X v3 每轮 4,137 步、M_Y 每轮 4,111 步（终态步数 413,700 与 411,100 各除以 100，均为整数）。按 T1 的公式代入更新步数，r = 2,600 ÷ 412,400 = 0.0063，在 0.10 线内 [C25]。保留分片比为 4,309 ÷ 4,131 = 1.043 [C26]，比步数比 1.0063 大得多：分片里的样本数不一，不能用分片代替样本数，这正是 T1 规定要用 N_X、N_Y 的原因；两数在 P2 的封存记录里，CL765 已请执行方给出。

## 6 对时间线的提示（推断）

暴露 dev 部分（含 T3 终局）挡在 nuPlan 留出集读取之前（设计 §7 第 1 条）。若首对 w > Δ，还要在 241 上再训两臂（按 M_X v3、M_Y 的用时，每臂约两天，估算），再做两臂评估。所以评估讨论的 DESIGN 页应当给出 w > Δ 的封存概率，以便负责人事先知道留出读取可能后推的天数。

```claims
C01 | sha | T5\cl765_cl417_my_terminal_and_handoff\HANDOFF_CL766_CL417_AFTER_MY_TERMINAL.md | f670b9aa09b598e1214ac22789c3a0b154c03e624b568f1dc7db1f2510e57022
C02 | output | T5\cl765_cl417_my_terminal_and_handoff\CLAIMS_HANDOFF_CL766_CL417_AFTER_MY_TERMINAL.txt | regex RESULT: PASS | exactly 1
C03 | sha | T5\cl765_cl417_my_terminal_and_handoff\DISPATCH_CL765_CL417_MY_TERMINAL_ORIGINALS.md | 8a3ef613f6109f0b1c17d6a90aa9f5fa87d8cb29d1a97d53c82f8c56f0d24eeb
C04 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C05 | sha | T5\cl410_rulings_1539_freeze_exposure\RULINGS_2026-11-20_1539_three_items.md | c83048caee6b6b5ad43ce32f37d0483b7781475cef4e6448e358617d300a475e
C06 | sha | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | c94b227dda02c61209aba12fe7b33a6bfa0a1e6ac95a8cd33c3d7b5cc45bfdc0
C07 | sha | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT_ADDENDUM_01.md | 7caabbe24641469d95040415129c82c63165fef758a444625d9a67a4d794308f
C08 | sha | T5\cl612_cl417_measured_init_refit\SUPPLEMENT_01_TO_CL612.md | 52c5c14ce4a468ecde99224322569163cf8e8b0a6468c558916febfcfb440643
C09 | line | T5\cl613_cl417_cl612_gate\RELEASE_DRAFT_CL417_v3_MY_20261124.md | 27 | contains "后续打分另行决定"
C10 | line | T5\cl648_cl417_my_release_r3\RELEASE_CL417_MY_20261127_r3.md | 44 | contains "本文件不放行任何 dev 打分"
C11 | line | T5\cl645_cl417_mx_v3_terminal\GATE_CL417_MX_V3_TERMINAL_AND_S1_FINAL_r2.md | 25 | contains "打分本身仍需 M_Y 训完并且是另一项决定"
C12 | sha | T5\cl650_cl417_my_launched\REPORT_CL417_TWO_COMPARISONS_r4.md | ce9d715055ca78398b592e004371706e4d8042e6d882f7e82a694e35bfd70ee2
C13 | line | T5\cl652_cl417_two_comparisons_gate\GATE_CL417_TWO_COMPARISONS_ACCEPTED.md | 20 | contains "本文件不放行任何 dev 打分"
C14 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3130_10.4.42.241\meta.json | regex b183ff77da7690a52c8d393786c54984b124c50a00743e973ed925878efb85d0 | exactly 1
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3130_10.4.42.241\stdout.txt | 9559e52c843e2aed7cbf6bbf398a7b367c07dc96c778ea4a75a544a4020e746e
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3130_10.4.42.241\request.txt | 7ceefc9789ba8b9404906e5f221ac93f2f33f8b075aeaeccd370f55735e5ded8
C17 | sha | T5\HANDOFF_CLAUDE_RESEARCH_HQ.md | ae9f11c9101354c7b16c3a2a22c207a77d91d7c086c9bd0dcf3fd28054e218b4
C18 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 120 | contains "该臂 F3 通过才开全量打分并做 T6"
C19 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 122 | contains "两项配对 vehicle-day bootstrap 的双侧 95% 上界都严格小于 0 才过"
C20 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 175 | contains "对外只露通过／不通过等运行状态和完整性计数"
C21 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 173 | contains "w > Δ = **3.1852250056378315 mm**"
C22 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 253 | contains "可接收新身份的单臂切片入口"
C23 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 55 | contains "本检验在 dev 不做任何策略打分或重拟合"
C24 | line | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | 12 | contains "用同一个入口修订，同样记录初始权重"
C25 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 114 | contains "任一 r > 0.10 即在开训前停下报告"
C26 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 111 | contains "117／495／4,309"
```
