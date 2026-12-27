# CL1234 | MTR WOMD 零幅 R 核查和满批例外 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 01:00 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

首稿表头缺引用，退件保留。此版补引用和现场程序摘要。[C24][C25][N01]

## 已核 · 计算与准入分开 [N01]

241 的 08 零幅两段均正常交卷，R 均为 NOT_PASSED。两段的 1,358 窗整体暂缓并入，含没有 N1 行的窗。已核的是零幅一致性，未计算新的误差分数。本件不重跑、不改程序或边界、不挑窗、不使用这批输出给任何结论。等待负责人裁定。[C01][C04][C08][C14][N01]

## 已核 · 规则出处，文件均相对 T5 [N01]

- cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:19–20,28。N1 或共用路径的 N1b 以正幅路径做零幅，逐行对同种子同窗正式 S0，同窗按 q 连排、保留真实尾长。V 单独要求 N2 正式分批、同键动作逐位相等。[C12]
- cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md:211,280,527–528。通用条款写 60 帧，WOMD 专条指定 xy30。R 取 S0 所保留六个模态前 30 帧 x、y 各坐标绝对差的最大值，要求 ≤ 0.001 m 且 Top-1 相同。概率最大差照报。> 0.0001 m 必须查因，恰好 0.0001 m 不触发，恰好 0.001 m 且首选相同仍过线但须查因。[C12][C13]
- cl1189_ruling_mtr_womd_zero_top1_last_batch/RULING_CL1189_MTR_WOMD_ZERO_TOP1_LAST_BATCH_AND_R_COUNT_RULES.md:53–60。任一行越限或首选变则该窗失败，一窗不过则该种子不过。只数有 N1 的窗。查因须能对到末批且与 S0 批大小不同，满批例外立即列为原因不明。[C14]
- cl829_mtr_formal_training_entry/exec/cl1172_r_full/v3/verify_zero_seg.py:122–143,184–218。先核 V，再用该窗 N2 首行的 S0 作参照，双精度做差，按 S0 的 kept_ids 取六模态。满批统计另切掉最后一批。64 模态最大值、保留编号或顺序变化次数均另列，不用它们替代六模态或首选判据。取 SEG_VERIFIED 和它所绑定的逐窗表，未采用运行时旧计数。[C15][C16][C09][C10][C07]

## 已核 · 08 两段，序号为原 ordinal，区间左闭右开 [C01][C04][C08]

| 段 | V 逐位相同 | R 分母 | >0.1 mm | 仅查因 | >1 mm | 首选变 | 六模态峰值 mm（窗） | 满批峰值 mm | 概率最大差 | 出处 [C01][C04] |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---|
| [4500,5250) | 750/750 | 403 | 154 | 89 | 65 | 0 | 7.303237915（4615） | 0 | 0.0010275841 | [C01][C02][C03][C08] |
| [5250,5858) | 608/608 | 327 | 127 | 73 | 54 | 0 | 7.745742798（5304） | 1.252651215 | 0.0010669827 | [C04][C05][C06][C08] |

合计 119/730 窗失败，均只越过距离线，另 162 窗只触发查因。失败窗的末批合计 4,982 行，全体 R 共 662,191 行。末批规模不等于越限行数。两段 V 的 697,732 个动作全过。两段清单与逐窗源表各自的 SHA 见 SHA256_SOURCE_CL1234.txt，原回执逐字节比对，明细分开摘取源行。[C01][C02][C03][C04][C05][C06][C07][C08][C09][C10]

唯一超过查因线的非末批出现在 ordinal 5660，window_id 808c61dae0b715d5。R_FAILED_s08_5250_5858.jsonl:39 的满批差 0.0012526512145996094 m，首选不变，整窗最大值与满批相同。06 同窗满批差 0.0009136199951171875 m，首选不变，须查因且在通过线内。两颗该窗 N2 共 218 行，S0 所在批与 N1 首批均 128 行，N1 共 186 行，尾批 58 行。[C05][C08][C11][C17]

## 已核 · 其他种子 [N01]

- 06 已核 8/8 段，V 为 5,858/5,858，R 不过。3,247 窗中只超距 443、只变首选 2、两者 1，合计 446。1,302 窗超查因线，峰值 23.436561227 mm（1162），概率最大差 0.0027491450。失败窗尾批 19,887 行，全体 R 共 2,996,460 行。[C08][C09][C10]
- 07 已核 139 上前 3 段 [0,2250)。电脑 12 月 15 日 00:58:20 取样，主机 00:54:46。依次 71/426、60/427、53/405，合计 184/1,258 窗失败，全为超距，首选未变。三段最大差依次 4.630953、5.939484、4.768372 mm。目前峰值在 976，满批最大差均为 0。三段 V 全过。按全窗规则已能判 R 未通过，全种子最大差至少 5.939483642578125 mm，未定终值。未把未交卷段作零处理。[C19][C20][C21][C22][C14]
- 08 以上数值只指 241 收到的两段。两段已经足以判注册 R 未通过，不能推出其余六段的数量或峰值。[C01][C04][C14]

## 原因判断与处置 [N01]

**已核。** 241 的 s08/pkg/verify_zero_seg.py 和 zero_share.py 与 CL1172 v3 字节相符。[C15][C16][C24][C25] 两段检查点摘要相同，V 全过，核验链覆盖段清单及 R 窗表。零幅生产程序逐窗核 N2 输入和 N1 首批重复的 S0 输入。满批异常出现在首批，差异不能仅用尾批短解释。旧补量中按 S0 批长处理的 307 个小窗全同，但另外两窗 1276、4466 即使固定 128 行，同批有效车辆总数改变时也曾改变逐位结果。旧补量没有直接验证 5660。[C01][C04][C07][C08][C09][C10][C15][C16][C17][C18][C23]

**推断，按原规则仍记原因不明。** 优先怀疑同批动作组成影响数值计算路径。正式 S0 周围是不同动作，零幅 N1 首批是重复输入，等行数不足以保证有效车辆总数相同。现有材料无法证明同一批反复计算会随机漂移，也不能把其他窗的规律外推为本窗原因。没有支持换错权重、全局输入错位或环境漂移的直接证据，V 和首批检查降低了这些解释的可能性。仍不能排除仅 N1 下游代码、批构造或算子路径差异。坐标峰值不能直接作为最终分数的误差上限。[C14][C15][C16][C17][C18][N01]

**处置。** 只提交诊断。未经负责人裁定，08 本批全部不并入，既有作业不干预，不改容差或判定，不另做前向、补算、删行或评估。三颗原数及补量齐后再列科学处置选项。[C14][N01]

```claims
C01 | sha | T5\cl1234_mtr08_r_diagnostics\SEG_VERIFIED_s08_4500_5250.json | f03ce24f550e395818f1f9453b4b8680a7b7ef15d0727fa7d31d86062f5dbe1e
C02 | sha | T5\cl1234_mtr08_r_diagnostics\R_FAILED_s08_4500_5250.jsonl | a42fd0ea280502ae9776f3e36ad906c39f1216078261cc94a5e8ad40dcd6ebd7
C03 | sha | T5\cl1234_mtr08_r_diagnostics\R_DIAGNOSTIC_ONLY_s08_4500_5250.jsonl | a36dbeda333a0612dc6ffae9d174dae6100c9cb71f19a0977e99d6d2cc9d53ec
C04 | sha | T5\cl1234_mtr08_r_diagnostics\SEG_VERIFIED_s08_5250_5858.json | 9b30dd5de7e735f2bb8d2b468e2483f4f57d790a125ccf80f6b0b80e925e17f3
C05 | sha | T5\cl1234_mtr08_r_diagnostics\R_FAILED_s08_5250_5858.jsonl | f6766e21335663c543aa8abc05fd0176018a50f09f9563028521aa6bcad82c2b
C06 | sha | T5\cl1234_mtr08_r_diagnostics\R_DIAGNOSTIC_ONLY_s08_5250_5858.jsonl | 9dfae69fedf13f5730ccbc419eba89b2e135b6c85d2f0a277d40ddc29bf4dbc0
C07 | sha | T5\cl1234_mtr08_r_diagnostics\SHA256_SOURCE_CL1234.txt | 44fbe51491ff6d10a22781eadd9a7edd37ca989187be21661eb043ad547ee4d5
C08 | sha | T5\cl1234_mtr08_r_diagnostics\R_SEGMENT_TOTALS_CL1234.json | fcd36c88f443c91f696efa8070facae584bee0b0b83911e97eb732f6c00ab24f
C09 | sha | T5\cl1234_mtr08_r_diagnostics\read_R_receipts.sh | e4353b9a01f4a09ba5387ac9e339fbb699945a889a7726766f1c605a4901b826
C10 | sha | T5\cl1234_mtr08_r_diagnostics\extract_R_checks.py | 83aff3b0948c71f16bdfe5f6c238c4084416e163eb6431a493fb4ddc2814a364
C11 | sha | T5\cl1234_mtr08_r_diagnostics\prereq241.sh | b1aac5607f89fb296ac328fb5e3bc2371b4c482d315fbaabaaf9ca532155c32e
C12 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C13 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C14 | sha | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch\RULING_CL1189_MTR_WOMD_ZERO_TOP1_LAST_BATCH_AND_R_COUNT_RULES.md | 68d4af8dd0ffed2ffadc9a94dca66143d239de5dc1103d04ed2b0083bfe560e9
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\verify_zero_seg.py | b81af91e817fb2526499fd6b8d0b29d0bc1c331bed6cedd2116688ebc99b4f12
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\zero_share.py | a7ab12e58225c8ea84c5903cf1e8dab4b8c10a3b8e55ef0b54439ee9797a6fff
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9076_10.4.42.241\stdout.txt | 23468fa771117463acc50e3a686a919031f44bed235ba90a64dde21569540516
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\REPORT_CL1191_02_PAD_20261214_r2.md | c16bc256ee2f1592dbe78734e46c1a2267ba7072000abf3545868e7f2b775bd0
C19 | sha | T5\cl1234_mtr08_r_diagnostics\R07_CL1234_SNAPSHOT.txt | d66e967b5c10c3c4194fa237dcbe47b338c4b420b1ae0d00fd3a82b0269ad33a
C20 | sha | T5\cl1234_mtr08_r_diagnostics\R07_139_04.txt | a1f7461cd96cdd43fbe9f3087718a5661315905a54a3c72fd3a00f4f42dd9c98
C21 | sha | T5\cl1234_mtr08_r_diagnostics\read_R07_139.sh | ac0c7dcf116b3c5c2d3acad06533407d870bdfe919003efb8ed1ad55f42e62c6
C22 | sha | T5\cl1234_mtr08_r_diagnostics\read07_pc.py | ed80f3449e06f2f19a1c03115fb9f0e1e1464922b2bc732d7132ec7338f39e16
C23 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9075_10.4.42.241\stdout.txt | 900ad4bebb461f47873f37c8736b9e41ad2b3bf5c8bfcb8208f765d1d035e43b
C24 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9081_10.4.42.241\stdout.txt | 2b24c54c8b1ca9dac7ad821c833074a3b1145fce293e0fdf1a7fc1d3f2e92002
C25 | sha | T5\cl1233_241_queue_closeout\snapshot_241.sh | 24b0b1b8d97386b658e7ccce73a410ec14db88fbd73c8337f9cd169d2da17118
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
