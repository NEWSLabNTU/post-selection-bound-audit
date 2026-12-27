# CL1269 | NDPNet WOMD 零幅 V 与解释范围 [N01]
Tier 3 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 13:53 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**状态：未签草案。** 本页在见到 06 两窗的非零差和既有 S0 重复记录后提出，早于本次拟议科学判读。它是一项拟议登记偏离。保留旧 V 结果、原文件和程序，未经负责人签定不生效，不启动正幅或评分 [C01][C04][C05][C10][C12][C26][N01]。

## 1　对哪一条作何修改 [C02][C03][C04][C05][N01]

原文见 NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:20 和 WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md:211、280。N2 同分批全账本逐动作逐位一致是 V；R 是 N1 与 N1b 的零幅预测对 S0 核对，WOMD 看前 30 帧。R 的 1 mm 线不能移作 V 的放行线 [C03][C04]。

现有 243 执行路径已在同机观察到可重复出现的非零差。06 的样本足以否定本次所有动作均逐位相同，不能证明所有实现都无法逐位重现，也不能代 07、08 做逐动作结论。建议仅对 NDPNet WOMD 把 V 的解释前提改为下述逐颗实测与效应分辨规则，旧 V 仍按原口径并列。其他模型、原 R、原样本、幅度、顺序、分母及重抽规则均不变 [C01][C02][C03][C04][C05][C06][C10][C12][N01]。

## 2　既有观测，单位毫米 [C06][C07][C08][C09][C10][C11]

| 主机与对象 | 支持 | 六模态前 30 帧最大单坐标差 | 首选变化 | 证据 |
|---|---:|---:|---:|---|
| 243 同卡 06，S0 两遍 | 5,858 窗 | 0.0228882914 | 0 | [C06][C07] |
| 243 同卡 07，S0 两遍 | 5,858 窗 | 0.0228891004 | 0 | [C06][C07] |
| 243 同卡 08，S0 两遍 | 5,858 窗 | 0.0228206445 | 0 | [C06][C07] |
| 133 同卡 08，S0 两遍 | 5,858 窗 | 0.0271840065 | 0 | [C08][C09] |
| 243 同卡 06，N2 零幅启动检查对正式账本 | 2 窗，653 行 | 0.0095361215 | 0 | [C10][C11][C12] |

CL1167 对三颗 S0 均记逐位同行 0。133 的 0.270331775 是 **60 帧**口径。06 两窗的 60 帧最大差为 0.0133508806，分数最大绝对差约 1.848×10⁻⁶。check_zero.py:29–30、63–65 的 0/653 为 60 帧坐标与分数算术相等且首选同的联合计数，不是原始字节计数。返回码 0 不能证明 V 通过 [C06][C07][C08][C09][C10][C11][C12]。

| 正式解释所需 | 全键、身份和原序 | 前 30 帧最大单坐标差 e | 首选变化与分数差 | 结论 |
|---|---|---|---|---|
| 243 / 06 完整 N2 | 待完整回执 | 未知 | 未知 | 两窗已否定完全一致 [C10][C12] |
| 243 / 07 完整 N2 | 待完整回执 | 未知 | 未知 | 未判 [C01][C06][C12][N01] |
| 243 / 08 完整 N2 | 待完整回执 | 未知 | 未知 | 未判 [C01][C06][C12][N01] |

正式噪声底按每颗同机、同检查点、同代码、同摆放、同输入、全行动域计算。逐片记覆盖、缺重键、非有限值、首选变化、六模态最大单坐标差和原分数差，另列原 V 的字节证据是否齐备。跨机结果、S0 和两窗不能替全量。任何身份、顺序、覆盖或数值有效性失败即停。出现首选翻转时同编号坐标差不能约束赢家轨迹，停止相关解释并保留翻转数 [C01][C03][C04][C05][C10][C11][C26][N01]。

## 3　从坐标到可读效应 [C01][C02][C04][C05][N01]

**推导的条件。** e 是该颗完整零幅对照中观测到的最大值，单位 mm。以下是把该值作为每次摆放的变动包络所做的敏感性分析。一次零幅最大值不保证覆盖未来扰动、未见输入或随机内核，不能称分布上界或置信界。若已有配对证据超出该包络，暂不判读，不能事后扩大数字再过关 [C01][C03][C04][C05][N01]。

1. 在首选稳定、同动作、同场景且相同外部参照下，二维位移至多 √2 e。由逆三角不等式，每帧距离变化及 30 帧平均误差的绝对变化均不超过 u=√2 e。收益是两条误差之差，故每个固定动作收益的变化至多 2u。最大值对无穷范数为 1-Lipschitz，故包含弃权的 H 和其等权均值也有 2u 的包络。两个分别计算的收益作差保守取 E=4u；若两边 e 不同，取 E=2√2(e₁+e₂)。确定共享且同值的项可按原式抵消，不能假设独立或均值为零 [C02][C04][C05][N01]。
2. **建议的分辨要求。** 拟把“远大于”定义为扣除整个最坏数值包络后，观测绝对效应仍保留至少九成，即 (|d|−E)/|d| ≥ 0.90，等价于 |d| ≥ 10E 且 |d|>0。九成是事前拟定的相对误差预算，一个十进数量级分离，须由负责人决定；10 是这个预算推得的倍数，并非从已有两遍反推的统计常数。一般可容比例 η 对应 1/η。若不用这个预算，数据本身只能推出超过 E 才能在该包络下保号，推不出特定的“远大于”倍数 [C01][C02][C04][N01]。
3. 因此单个收益相对零需 ≥20√2 e，两个分别计算的收益差需 ≥40√2 e。它们都是同量纲比较，不能拿 e 直接和无量纲的 R、T、S、T′、S′ 比。N2 扰动后的兑现依赖原赢家，若原动作选择会变，以上固定动作推导失效。原最优与次优（含弃权）收益间距大于 4u 是稳定的充分条件；否则须包住全部可能赢家在目标侧的兑现范围，现有签准输出不足则记不可判，不能为此另读 [C02][C04][C05][N01]。
4. 对每个场景等权均值或已登记的重抽样本，先取得上述分子、分母包络。R = 原赢家在扰动侧的均值 / H̄′；T、T′ 依原方向各自先算两条迁移比再均分。正分母区间不含零时，以分子、分母四角商的极值包住比值。再对 S=(R−T)/(1−T)、S′=(R−T′)/(1−T′) 作区间运算。若分母跨零、必要输入不完整或已签产物不支持传播，则该比较不作解释，沿用登记 NA 与缺项次序 [C02][C04][C05][N01]。
5. 对要解读的差值 d 及其区间 [l,h]，令 E=max(|d−l|,|h−d|)，按上式核分辨力。对阈值陈述，d 为相对判定线的有符号余量。带端点用原共用重抽索引、原分位算法分别对上下包络取同分位数，不对两套无关带相减。不得由点值推断整条带。原 0.01 m 与 0.1 m 顺序、负向分支优先、三种子及 S 与 S′ 的联合条件逐项保留。只要数值包络可改变原分支或余量未达分辨要求，就报告数值并写“相对实测噪声底，证据不足”。不得改判为无效应或等价 [C02][C04][C05][N01]。

## 4　适用边界 [C01][C04][C05][N01]

本附录拟修改解释条件，不能用工程通过覆盖科学不一致。主读 T1 和噪声读 T3 分开，校验代码、计算任务和读取额度均未变更。拟议判读要在有权获得的对应输出内实现；如需新增输出或处理步骤，须先明确范围，并在正式读数前另审。负责人裁定及签署摘要 ______　日期 ______　当前不生效 [C01][C04][C05][C12][C26][N01]。

```claims
C01 | sha | T5\cl1266_mtr_womd_highest_139\OWNER_CL1266.txt | 7c4f3522bfa1eba777b3232ee32f17154027180339f14bda6a9b7708afdca55c
C02 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79
C03 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C04 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\DELIVERY_CL1167_243_NDPNET_REPEAT_20261214.md | b0b9fbea7a857725a33ae3c85f8b802857f0b9b9eb1d169386e774c3054737c7
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | 4760b0710e22c323082309edce3f982721dd90a1f6ec3e58d9900def66fc6b33
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\MEASUREMENTS_133.tsv | 3651bc0fd5d4cb68a82e56c65db9ea802faada087b5efb52d486145732f8659b
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\REPORT_CL1201_NUMERICAL_133_139_r2.md | f296a321cf6a0f6b4b3743f8fb416260146bc83772ff2ec4f4b82e7043456b93
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9392_10.4.42.243\stdout.txt | d0b65ec9ebcab18e0ad8dee477ba9b7b0b9c4dc909313ce9da687e3303903271
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4
C12 | sha | T5\cl1265_ndpnet06_243_zero_parallel\GATE_CL1265A_243_START_AND_HOLD.md | 4d44ecfdba8db06ba19c24a824892e0d2280757f3e16e2ae99cdaf41f85d843e
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\code\config_N2_06.json | 90931def7626e7acc7b8e16e4da51a538d27f113c6f231b22058b61ee76edc74
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\parallel_runner.py | 4e1e7d238b96765765ec0dca13055a2462582df2b319325594626d12faac97a4
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9395_10.4.42.243\stdout.txt | 4f649d7094602d0755ae25539a0f22140b450e8868d97674cca0f73b747a6eb2
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9398_10.4.42.243\stdout.txt | 38f71868b0f42118266f1cddb1f75521fdab5777d55ccf4829d46dcf851e32e3
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\prearm.sh | 2eb72fee3cc420685c9275ffab90bb34f0579f577dd9259b1b9a7c773e3be7a7
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\progress.sh | b380579238ada7b1d01436c924cc86af34246fde8607dee6159fbfca14f517e8
C19 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9382_10.4.42.243\meta.json | b057aaaf2cd71b8b468dd88c54428fb80916acd6a77df023debf38b431416330
C20 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9385_10.4.42.243\meta.json | 27df64016effdb3bac8748f6d8ffefb688f4a0d02d0d2fe096edbb93fcaa4adf
C21 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9387_10.4.42.243\meta.json | ea24b6e72cbda5da6dc2b48e9427588d1e40efb6d84bf26fafc8822a76f351f2
C22 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9389_10.4.42.243\meta.json | b6156a336a746ad83f250b42c7559960dd3d6fc2dc04397ef94fe03c9c90c68a
C23 | sha | T5\cl1265_ndpnet06_243_zero_parallel\APPROVAL_CL1265_NDPNET06_243_CONCURRENT_ZERO_r2.md | 14b63c77c58da0ee8242f391f980c686930e91eadde839b73bdd2e0704fba051
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\REPORT_CL1265_START_243_r2.md | d01af6200cfccbe75306aa4f8f7a3a1fb357fd42cef2b66c1e514c871ba3df16
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\stage.sh | 486aa13a8253cb85f75c96989ac072e5ce67ca5cb57e94969cb8da12f2261543
C26 | sha | T5\cl1249_ndpnet08_host_placement\RECORD_CL1249A_OWNER_AND_243_ZERO.md | abb461c9d1e767ca77fcd8d6675992f46931243249bbb5a89d204a101ee3ec2c
C27 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9377_10.4.42.243\stdout.txt | a638a0b0ad86f60e67b4ad9cb9b971b09df018d2d6a632418d22b97cbcd71c7e
C28 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9395_10.4.42.243\request.txt | 944a865715a1112fcd81a0f6efda658aff6199e61beb26cd77d0ec60f1c36b2a
C29 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\deployed.tsv | cb3c407518040255edfc5526ab4bb2bb03116cf4cb33e44c0ee8d9d462c0ad91
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
