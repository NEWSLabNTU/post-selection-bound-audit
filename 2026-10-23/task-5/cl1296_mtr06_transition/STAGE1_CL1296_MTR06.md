# CL1296 | MTR WOMD 06 · 正式批接续单行证书，阶段一及历史汇总设计 [N01]
Tier 2 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 20:40 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 首阶段通过，后两阶段仍在等待 [C01][C02][C03][C04][C06]

- 241 GPU0 原批准链继续。本轮仅用 C07 只读状态。两次连接失败见 C18、C19 第 1–9 行。#9462 记录 C02 第 6–12 行，12 月 15 日台北时间 19:44:16 正式批 F 的原回读通过，5,858 窗、3,150,786 动作，退出 0。第 7–10 行四摘要与第 16 行一致 [C02][C03][C04][C07][C18][C19][C22]。
- 20:12:14 单行 C 已接续，距 F 终态 1,678 秒。C06 第 10–60 行含校验、等卡和启动条件，无法由现有截取拆分耗时。C02 第 15–22、25–28 行显示 241 原 GPU0 RTX 5090，驱动 610.57.04、Torch 2.11.0+cu128、CUDA 12.8、cuDNN 91900、NumPy 2.2.6，最高矩阵乘精度，两个 TF32 开关关闭。C05 第 195–231 行核来源构建和 F 的模型身份。F 原批，C 每次单行，摆放就是被测差异，不能用作普通同摆放效应证据 [C02][C04][C05][C06][C13][C23]。
- C05 第 46–49、279–285 行调用 C20 第 30–79 行核实际分片、列结构、同窗身份和顺序。20:13:03.536603 首片 0 的 931 动作试读通过，批长 1。原状态记录末行是第 28 行，先前速报的终行 29 更正为 28。20:30:50 已记 50 窗、31,321 动作。C23 第 8–11 行以 1,116.228308 秒除动作数得 35.6383 毫秒/动作，乘全部动作数推算 31.19 卡时、12 月 17 日约 03:24 完成计算。早期样本受预热、负载和动作结构影响，原回读另计 [C02][C05][C20][C22][C23]。

## 同精度内 F 与 C 比较，实测与待测分列 [C05][C08][C09][C10][C24]

| 窗口及精度 | >1 mm 动作，首选／六路按位／64 路同编号 | 变化，首选／六路次序／六路集合 | A / W 毫米 |
|---|---|---|---|
| 32 窗 medium | 1,244 / 7,352 / 21,357 | 6 / 88 / 31 | 0.250626 / 16.772206 [C08][C24] |
| 同窗 highest | 0 / 0 / 4 | 0 / 0 / 0 | 0.001012 / 0.002434 [C08][C24] |
| 5,858 窗 medium | 三栏均缺 | 1,529 / 14,023 / 4,445 | 0.397059 / 23.429005，混机 [C09][C10][C12][C24] |
| 5,858 窗 highest | 未完成 | 未完成 | 未完成 [C02][C24] |

C05 第 112–164 行定义单坐标最大绝对差严格超过 1 mm。A 按动作等权平均首选轨迹逐帧欧氏距离的帧均值，W 先取每窗该均值的动作最大值再按窗等权。C08 第 2–3 行和 C24 第 2–7 行为旧样本和旧全量，不预填本次同 32 窗 [C05][C08][C09][C10][C22][C24]。

**阶段二验收。** 以 C05 第 180–188 行和 C06 第 68–76 行的原 C 回读为准，核 certificate、模型、窗序、全部动作逐行、总分母、无标签标记、终态和原件摘要。首片通过不能替代 [C02][C05][C06]。

**阶段三验收。** C05 第 138–153、286–305 行逐超线动作记录窗号、零基动作号、三元组、峰值查询号、零基帧、轴、绝对差、所有超线查询及是否涉及任一侧首选或保留路，平峰取首个。另核两侧各取首选及六位的差。只存峰位，不声称逐坐标有符号全表。核明细数与各窗 64 路超线数，比较 sample_then、sample_now、windows_changed 及全部原 32 窗各字段，逐窗解释差异。现无全量终态，不能声明同 32 窗一致 [C02][C05][C09]。

## 历史 medium 补算，待另签，未执行 [C01][C11][C14][C15][C16][C17]

可在 241 低优先 CPU 顺序核 C14 第 1 行的旧正式和合并证书两根。仅取原运行、表头、回读、合并来源、分片清单和 2 × 5,858 个原 NPZ，按 C11 第 51–105 行验证身份，用 side_json、三元组、概率、首选、保留编号、轨迹按 C05 第 112–136 行同口径汇总。原 C11 第 107–120 行首选帧距离统计不足以倒推三栏。只产计数和缺项，不接目标源、不前向。缺件停报。须先核旧根仍可用 [C05][C11][C14]。

C23 第 12–14 行。两侧仅展开轨迹量为 2 × 3,150,786 × 64 × 30 × 2 × 4 = 96,792,145,920 字节，不等同实际压缩读盘量。以 C15 首行至 C16 第 2 行原 3 工作者任务 1,206 秒作参考，按相同或两倍墙时分别约 20、40 分钟，0 卡时。第二情景仅供安排，非实测或上限，当前磁盘状态未知。C24 第 4–6 行中 718 窗是同机 241，另 5,140 窗 F 在 241、C 在 133。后者不能分离环境与摆放，不把两组混合当单机证据 [C05][C09][C10][C11][C12][C14][C15][C16][C17][C23][C24]。

## 现在需要负责人决定的事项 [C01][C13]
本阶段无新增申请。建议先等全窗 C 的阶段二、三证据，再评估是否另签历史 CPU 核对，以及是否值得投入 07、08。原计划两颗仅在 139 GPU0，C13 第 49–51 行的分项合计约 60.25 卡时为样本外推。不提前重建，不据 32 窗作结论。GPU0 释放后下一顺位仍为另待批准的 AutoBot [C01][C02][C13]。

```claims
C01 | sha | T5\cl1293_wf241_exit_archive\REQUEST_CL1293.txt | f368a3e921ab37c60d2272cc2eaefac01d184f4c9e613e917a4e5a8f827a7897
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9462_10.4.42.241\stdout.txt | 7300077ecfaeb16d34f296c06d8ed477d74dde461d24cd2bd9065ed8c6d8bd68
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9462_10.4.42.241\meta.json | 69cc9c5e75fd6eff497896ecfa43ff7fa75c4f81946ed248db733c8a5e4bb36f
C04 | sha | T5\cl1286_mtr06_highest_certificate\RELEASE_CL1286_C06.md | adb2bcabe01be703c3097a8ff81fe337471e8380c6716865c27965bb87e015fa
C05 | sha | T5\cl1286_mtr06_highest_certificate\produce86.py | 7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1
C06 | sha | T5\cl1286_mtr06_highest_certificate\run86.sh | 7222e794e5d9ea642ddaea356ed2df43dd2346417b84bc4677748310f338ae24
C07 | sha | T5\cl1286_mtr06_highest_certificate\status86.sh | 04328fa72cfb9f262239f7e6748558ff9adf7efa6afc9234b822af9888365974
C08 | sha | T5\cl1282_mtr06_same_device\SUMMARY_CL1282.tsv | c09b978ef8580599cb3d7752071abceca6f53010e2a915407912070ef6481944
C09 | sha | T5\cl1291_mtr06_followup\TABLE_CL1291_STATUS.tsv | 76d5a8ce78698b88be63aa06d1aae5cb5f3ed60fe9c5b3518b22399496b91404
C10 | sha | T5\cl1280_environment_evidence\FLOORS_CL1280.tsv | 946fbb7bbfb7f82f17be12875e34ff48ba0dbce3560c88cd4600bf262de15d52
C11 | sha | T5\cl1244_mtr_womd_formal_single_compare\pair44.py | 01edd0b72001fb1c3e051dddc1bc67c09bf38e1b9645a93d388df69ec888e7a3
C12 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_SOURCES.tsv | 552120e70d9629c131827bb1e42f990168e50ab96273df9e0ff7c2e5717df5f4
C13 | sha | T5\cl1284_mtr06_highest_full\REPORT_CL1284_F_AND_C06.md | 207eb330e34a2fb17f557a2ea3a337d1e058f31b1cfb251e7be58f976ca18c33
C14 | sha | T5\cl1244_mtr_womd_formal_single_compare\roots06.json | 3d213705448a1abd7d9132504d3fe4953988b2f5b15a8bf7a6952296846ed983
C15 | sha | T5\cl1244_mtr_womd_formal_single_compare\start1_241.out | 4a2067da1d2d3763291908904ff2ba581eca929892dc71dc724e6b053e8e482c
C16 | sha | T5\cl1244_mtr_womd_formal_single_compare\done1_241.out | 4fe09bc20f7f9fc48f9dc49133050cc4d32f82218b866b36b5c527ccd6ff228c
C17 | sha | T5\cl1244_mtr_womd_formal_single_compare\run44.sh | aea9413943961e94fefdf58a8922de172e91652c320ebca408c40b897dbc40b5
C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9460_10.4.42.241\meta.json | 1db632bc2a1eb1df5f6d5aca25d19688546913848b980bae8534bb40f92c4c1b
C19 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9461_10.4.42.241\meta.json | e56b71f1654894a405bd45909590355cc17fcbd2ef9e5ca78c2b81b098505a5c
C20 | sha | T5\cl1286_mtr06_highest_certificate\downstream.py | a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca
C21 | sha | T5\cl1291_mtr06_followup\STATUS_CL1291_MTR06.md | ff5c6f14389742a426ec1d32393c3fb14b606a9bbfa2800605f746a1971b30ee
C22 | sha | T5\cl1296_mtr06_transition\build96.py | bf4f8264b1d06143c1fef319782dd6fd30bf6ba7f1658b816fd3ebf5e7212be6
C23 | sha | T5\cl1296_mtr06_transition\MEASURES_CL1296.tsv | 24906285f6c541345dee33eadf108f54a594d1f87175fc448fc0fd80fb11f854
C24 | sha | T5\cl1296_mtr06_transition\STAGES_CL1296.tsv | faf2f270067981b4100d286a0e58dcf427837dac194aa96a0bffe9233291e00e
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
