# CL1290 | NDPNet WOMD · 243 确定性重建与保留原账的成本 [N01]
Tier 2 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 18:25 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**三颗主账约 414.68–547.44 卡时，单卡串行约 17.3–22.8 天。** 这是排期推算，不能当作实测区间或保证上限。请求仅估算，本次不跑、不改账、不读评估源，K6 读前判据暂不送签。若当前需要满足原 V，不能以保留旧账并披露差异完成准入 [C01][C02][C03][C08][C09][C12][C19]。

## 1　时间依据和不确定性 [C05][C06][C13][C15][C18][C19]

| 种子 | 243 原启动日志至退出标志，小时 | 严格重建推算，卡时 | 依据 |
|---|---:|---:|---|
| 06 | 46.725 | 122.07–161.14 | FACTS 第 2 行、估算表第 2 行 [C13][C19] |
| 07 | 55.641 | 145.36–191.89 | 两表第 3 行 [C13][C19] |
| 08 | 56.369 | 147.26–194.40 | 两表第 4 行 [C13][C19] |
| 合计 | 158.735 | 414.68–547.44 | 按未舍入值求和，估算表第 5 行 [C13][C18][C19] |

- 目标为 243 项目 venv，Torch 2.8.0+cu128，最高 float32 矩阵乘精度，确定性算法硬开，cuDNN 确定性开、benchmark 关，CUBLAS 工作区 :4096:8。新进程须逐颗记录实际解释器、Torch 及扩展加载路径与版本和库摘要、驱动、GPU 身份、上述实际开关和批布局。费用未单独计入采证开销。旧版回放的 highest 和严格试验是两份证据，#7273 第 6、13 行未记录 matmul 精度，无法承诺目标组合已全量跑通 [C01][C03][C05][C06][C07]。
- 每颗 3,299,254 行，含 O。以 FACTS 第 2–4 行的 exit_mtime 减 log_birth，时间截至秒。06、07 记录 0，08 字段为 EXIT 0，三颗另核对应成功标志。初版只接受单个数字，因 08 格式停在本地，r2 按原文逐颗核同一退出码。三次时间有重叠，求和给的是各作业占用的累计时长，含共享、I/O 和回读 [C13][C15][C18][C19]。
- CL1073 第 9–13 行及 #7273 第 10、17 行，06 同一窗 N1 的 899 个动作两次默认耗时 78.531、94.244 秒，严格耗时 270.835、246.205 秒。原时长分别乘 246.205/94.244 和 270.835/78.531，脚本用原始浮点数得 2.6124–3.4488 倍。假设同类负载的减速比可移植，且将固定开销一并放大。若改为直接套用该窗严格绝对耗时，9,897,762 × 单窗秒数 ÷ 899 ÷ 3600 得 752.96–828.28 卡时。后一项仅作负载敏感性说明，不与前项相加。单窗图规模及并发不能代表整账，不能把这两个区间视为置信界 [C05][C06][C13][C15][C18][C19]。

## 2　如更换主账，沿依赖重验 [C08][C09][C10][C14][C15][C16][C17]

1. 权重、窗口、真实菜单键、折和顺序沿用已冻结身份，不重训。逐颗重做 S0、删除、替换和 O，保留原输出列、帧长及原生分数。重新核行序、有限值、首选、同输入复测、成功回读、来源清单与签发绑定。旧版本保留供复核，不拼接新旧行 [C01][C10][C13][C14][C15]。
2. 重建每颗 S0 参考及导出侧件，CL1169/1170 的 R9 与清单、接收记录和逐颗摘要均随新账重绑。按 CL1257 第 12、19–21 行、CL1268 的逐颗摘录，重新过 A1–A5、S0/F0、赢家几何 F0-29 和六权重 F0-36。旧接线约 86 CPU 秒、258 秒墙时仅为读取端参照。重核 K6/E9、E8、主读入口、正对照和独立复算对新账的身份。合同 R3 第 70–71、76、101 行的原输入第二轮、W4/W2 等从同一新账取数，账齐后不另需预测前向。任何涉及标签的步骤均另签 [C10][C14][C16][C17]。
3. 零幅 R 比新 S0，V 逐动作比新主账同键行。噪声附录 01 第 19–20 行、WOMD 附录 04 第 211、280 行。N1/N1b 仅在零幅输入、装批和存储同路径时共用一遍，按六路前 30 帧单坐标最大绝对差 ≤1 mm、首选相同、另报分数差，超过 0.1 mm 查因。N2 无 O，完整核所存登记动作字段逐位；首选相同或通过容差均不能替代 V。保留额外 60 帧诊断 [C08][C09][C11][C12][C15]。
4. 正幅必须与新基线同环境配对。合同第 102–104 行的 N1/N1b 0.1 m、N2 0.01/0.1 m 和 N1/N1b 0.3、1、3 m 曲线，已有旧环境产品不得直接并入，未生产的按新身份安排。重核随机抽取、菜单、覆盖、次序、分子分母、R 的幅度顺序与门。无噪声主读与后续噪声读数分开，T1 不以噪声完工作前提 [C09][C10][C15]。

若额外假定所有噪声动作与重建主账行等速，按 R3_COUNTS 第 2–5 行及估算表第 6–12 行，仅给工作量情景。三颗零幅 R 共用一遍约 377–497 卡时，不能共用则再加同量。V 约 396–523 卡时。正幅读数子集与曲线分别约 1,545–2,040、2,260–2,983 卡时。这是完整覆盖量，包含原本就需生产的任务，不是本次切换的净增量。未对各噪声臂实测速率，不能将这些数用作承诺工期 [C08][C10][C15][C18][C19]。

## 3　两条路各自留下什么 [C01][C03][C04][C05][C12]

- 保留现账新增主账 0 卡时，保留已核派生链。CL1279 第 10、13–16、23–25 行只能由两个候选排除无 CUDA 的系统版。08 等旧日志缺实际版本，重放不能倒填。CL1265 第 7–9 行的 06 两窗 653 行已出现前 30 帧最大差 0.009536 mm、分数差非零、首选零变化，原 V 的逐位条件在该样本已不成立。只停相关科学判读，不把这一结果外推为三颗失败比例。偏离草案未签 [C03][C04][C09][C12][C14]。
- 重建可建立新的同环境来源链。CL1073 两个严格进程相互 899/899 一致，但对旧 S0 的坐标与分数 899 行均不相同。只有新完整 V 才能验收，仍有不支持确定性算子、长尾输入、全量重复失败和后续重算成本。建议现阶段保留原件和上述缺口，不给 K6 发放行结论。本件不授权切换或尝试 [C01][C04][C05][C06][C09][C10]。

```claims
C01 | sha | T5\cl1287_wf142_amend04_draft\REQUEST_CL1287.txt | c413d335aeda7a32c95e55d7c5dbca6e7ec15313927f34c7de51e489fcd25c7d
C02 | sha | T5\cl1278_cross_environment_review\GATE_CL1278_ENVIRONMENT.md | 922df640e674c1495c1906afcea2d6a386b5b3ea741b9618229b1ebb4aadaac0
C03 | sha | T5\cl1279_ndpnet_version\REPORT_CL1279_NDPNET_VERSION.md | d7bf1884e0455774582138915d1bcb10577cfbd86f9758005ddb1f8d216682b1
C04 | sha | T5\cl1277_ndpnet_v\DRAFT_CL1269_NDPNET_V_SCENE_r2.md | 78422c51efad2b08c664cbe9912fcb35d7ec9f1145073b765f901f811b869b30
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1073_NDP_DETERMINISM.md | f009287085ccecd08a57979d3eaf5610de88a5aed2651179877dafd49027ac08
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7273_10.4.42.243\stdout.txt | dae225f8b57e86905603c62a8ddb22445edc36cd00213bd3aba40f97a7baeef1
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\PROBE_CL1073_r2.py | e30172d712bd1fa6430ba0829c8e49638ca16904dcd68db4fb597ab26fb98673
C08 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C09 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\REPORT_CL1265_START_243_r2.md | d01af6200cfccbe75306aa4f8f7a3a1fb357fd42cef2b66c1e514c871ba3df16
C13 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\FACTS.tsv | 88cd925ccdd2c589bc7f17886fb1e9f2d3c141fcd29f6f3d66820cc6f5d7b579
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\REPORT_CL1257_r3.md | bfb4844247cb9bd211b911ca4d50582870ab3cee55acda50fb725f4b1f76f078
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | c8d02eb76e6d9954c567d3f58ced565428a797449ee9d44de61dba4ea69129ed
C16 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1268_fix\REPORT_CL1268_NDPNET.md | e8a58453e3b048076cd0838de14ad7e5f5adb55c5ee3816e344feb6477ec7eef
C17 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\DELIVERY_CL1169_CL1170_NDPNET_DERIVED_20261214.md | c1e5a89059c07c86f26923a18c92eb8d27461552defc9b004f4993d9e39da786
C18 | sha | T5\cl1290_ndpnet_rebuild_estimate\hours90_r2.py | 7601d39bad653f708b546f70bfc399791c5b67d2f18384e489b455d57b2f085c
C19 | sha | T5\cl1290_ndpnet_rebuild_estimate\ESTIMATE_CL1290.tsv | 6d519fcf55797962af2701484449eb5595ade4dc7ea4eb59584b7a4238da00ce
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
