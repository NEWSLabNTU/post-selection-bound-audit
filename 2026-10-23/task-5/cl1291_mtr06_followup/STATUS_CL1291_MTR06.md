# CL1291 | MTR WOMD 06 · F 在跑，C 已排队，比较表待全量回读 [N01]
Tier 2 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 18:28 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 截至 12 月 15 日 18:25:47 台北时间 [C17][C18]
241 GPU0 的 F 沿用原放行。#9458 第 1–8 行显示 GPU 利用率 97%，原进程 3059670，18:24:58 进度 2,900/5,858 窗、1,620,962/3,150,786 动作。C 等待 F，尚无 C 成功回执。本次仅调用既有 status86.sh，只读，不重挂、不调队列，不接评估源 [C01][C02][C03][C06][C17][C18]。

以 17:15:42 到上述进度的累计速度约 390 动作/秒，剩余动作除该速度推算约 19:30 写完 F，原回读、校验与等待另计。最高精度单行 C 按同卡原样本 33.056584 毫秒/动作 × 3,150,786 ÷ 3,600,000 约 28.93 卡时。若 20:00 接续，纯计算至 12 月 17 日约 00:56，未计其他占用和回读 [C02][C08][C17][C20]。

## 全窗记录及停止条件 [C02][C03][C04][C05]
- run86.sh 第 6–37、58–74 行，单写锁，必须 F 退出 0、原核验 READBACK_PASS formal 5858 3150786 和 F_VERIFIED 成立，原程序、输入、产物、依赖及同一 GPU0 身份等都通过才接单行 C。首窗由下游读件核，验收时要看完整证书原回读。仅对列明的子进程中断信号从已提交窗续接，其他异常停报 [C02][C03][C04][C05]。
- 已部署 produce86.py 第 138–153、286–305 行按窗独立写 diagnostics/〈四位窗号〉.json，逐动作扫描 64 × 30 × 2。每个超 1 mm 动作存一条峰值记录，含零基动作序号、三元组 (a_type, o_slot, i_index)、峰值查询、零基帧、x/y 轴、绝对偏移 mm、全部超线查询编号和两侧首选或六路是否命中。并列峰值取第一个位置。记录的是每个动作最大绝对偏移的位置，不含每个超线坐标的有符号差。脚本硬核记录条数与超线动作数相等 [C03][C04][C05]。
- comparison.json 分开保存全体、本轮同 32 窗、原 32 窗及差异窗。全量完成须并列三组计数、三项变化、A、W，核原回读及动作明细覆盖。原抽样 4 行只到窗级，不能用这批结果预填动作键 [C02][C04][C07]。

## 同精度 F 与 C 相比，阶段表 [C02][C04][C07][C14][C19][C20][C21]
三组计数为前 30 帧单坐标差严格超过 1 mm 的动作数，依次取两侧各自首选、保留六路按位、全部 64 路同编号。A 是每动作首选轨迹逐帧欧氏距离的帧均值再对动作等权，W 是先取各窗内最大帧均值，再按窗等权。均以 mm 报告。无论文效应读数 [C01][C02][C04][C07]。

| 范围 | 精度 | 首选 / 六路 / 64 路 | 首选变 / 六路序变 / 集合变 | A / W | 来源 |
|---|---|---|---|---|---|
| 32 窗 21,357 动作 | medium | 1,244 / 7,352 / 21,357 | 6 / 88 / 31 | 0.250626 / 16.772206 | [C07][C21] |
| 同一抽样 | highest | 0 / 0 / 4 | 0 / 0 / 0 | 0.001012 / 0.002434 | [C07][C21] |
| 历史 5,858 窗 | medium | 三栏未有同口径汇总 | 1,529 / 14,023 / 4,445 | 0.397059 / 23.429005 | [C14][C15][C16][C19][C21] |
| 新 5,858 窗 | highest | 待完成 | 待完成 | 待完成 | [C04][C17][C21] |

历史 medium 的 C 有 718 窗来自 241，其余 5,140 窗来自 133，分开值见表第 4–6 行。旧 pair44.py 第 112–120 行保留首选欧氏位移统计，分位表不能反推三组单坐标超线计数。要补齐全量 medium 三栏，只能对既存 F、C 原始预测按同定义另做 CPU 配对汇总，不能以历史翻转数充当，也不能把混机差全归为摆放。本轮只延续已批 06 作业，未发起这项额外全表读取 [C01][C14][C15][C16][C19][C21]。

## 07、08 仅计划 [C01][C02][C09][C10][C11][C12][C13]
均留 139 原 GPU0，RTX 5090，核原 UUID、构建和新根容量后才有可排时间。另批时以 t 计，依次 07 F、08 F、07 C、08 C，各颗 C 仍须先过对应 F 原回读。按 times.tsv 第 10–11、22–23、34–35 行的每动作时长乘全量，分别约 3.91、2.52、26.92、26.90 卡时，共约 60.25 卡时，等待、回读和校验另计。未部署、未启动 [C01][C02][C09][C10][C11][C12][C13]。

```claims
C01 | sha | T5\cl1287_wf142_amend04_draft\REQUEST_CL1287.txt | c413d335aeda7a32c95e55d7c5dbca6e7ec15313927f34c7de51e489fcd25c7d
C02 | sha | T5\cl1284_mtr06_highest_full\REPORT_CL1284_F_AND_C06.md | 207eb330e34a2fb17f557a2ea3a337d1e058f31b1cfb251e7be58f976ca18c33
C03 | sha | T5\cl1286_mtr06_highest_certificate\RELEASE_CL1286_C06.md | adb2bcabe01be703c3097a8ff81fe337471e8380c6716865c27965bb87e015fa
C04 | sha | T5\cl1286_mtr06_highest_certificate\produce86.py | 7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1
C05 | sha | T5\cl1286_mtr06_highest_certificate\run86.sh | 7222e794e5d9ea642ddaea356ed2df43dd2346417b84bc4677748310f338ae24
C06 | sha | T5\cl1286_mtr06_highest_certificate\status86.sh | 04328fa72cfb9f262239f7e6748558ff9adf7efa6afc9234b822af9888365974
C07 | sha | T5\cl1282_mtr06_same_device\SUMMARY_CL1282.tsv | c09b978ef8580599cb3d7752071abceca6f53010e2a915407912070ef6481944
C08 | sha | T5\cl1282_mtr06_same_device\DECISION_CL1282.json | 3839a5596ba9cd6020e8dff60bc2a3c65c56fb939d2e1ebd37c08d11b4d7eb99
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\times.tsv | 00747f0259ac9e955142ac114e59b2aef7ecca61f53047745bc41022c0080e85
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\tools\run_womd_s07_139_20261210.sh | dd8ca7293206c6c05af1376528203fc2586ac702ef87e1c8eaf6c44e20e6ed13
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr08_ledgers_139_20261211\s08_r2\run_s08_139_r2.sh | b7dcb0ff150cd283116244169a3661f4c36ddb4115e4b41f82893be418acae8e
C12 | sha | T5\cl1284_mtr06_highest_full\site_139.out | 220fce122b473506260381a8c5b5740dafff0a8273640d855fe108ba1952da6c
C13 | sha | T5\cl1284_mtr06_highest_full\sizes_139.json | 1b36df6d0e1b6edd217e302f3f949de02a20b11dd1a9e4712cfd6c03c6d42a1e
C14 | sha | T5\cl1280_environment_evidence\FLOORS_CL1280.tsv | 946fbb7bbfb7f82f17be12875e34ff48ba0dbce3560c88cd4600bf262de15d52
C15 | sha | T5\cl1244_mtr_womd_formal_single_compare\pair44.py | 01edd0b72001fb1c3e051dddc1bc67c09bf38e1b9645a93d388df69ec888e7a3
C16 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_TOP_241.tsv | 684371ece67918feb5ad02a08914db541f5c2f6772107c2d27dd770138c94ab7
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9458_10.4.42.241\stdout.txt | 425326c3877026c46ce5bd99081c6ad2e247ce767b3ce58e74fd54752c88c9b7
C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9458_10.4.42.241\meta.json | 2085ce3bc3f22ca40d57e71e81b7d42751f307e1d8fe7a150cb8f6c1e361d50d
C19 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_SOURCES.tsv | 552120e70d9629c131827bb1e42f990168e50ab96273df9e0ff7c2e5717df5f4
C20 | sha | T5\cl1291_mtr06_followup\table91_r2.py | 9d4f8a19f5d05c603ebc9739bda443443ee047f8723b27913a2ed4b0a780d48c
C21 | sha | T5\cl1291_mtr06_followup\TABLE_CL1291_STATUS.tsv | 76d5a8ce78698b88be63aa06d1aae5cb5f3ed60fe9c5b3518b22399496b91404
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
