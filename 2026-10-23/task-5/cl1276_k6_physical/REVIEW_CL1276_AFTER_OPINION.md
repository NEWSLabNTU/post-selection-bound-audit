# CL1276 | K6 独立意见复核与待裁定差异 [N01]
Tier 3 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 16:39 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 结论
r3 不宜按现文签发。保留原稿和原始意见，以下仅为修改建议。没有改判据、补抽、计时或评分。两模型仍需分别裁定，DenseTNT 若更换预测来源，须在新来源上绑定后续校准 [C01][C02][C07][C09][C10][C17]。
问题包、实际请求正文与发送前记录见 C03、C04、C06，发送脚本、原文及回执见 C05、C07、C08。回执第 7 行记录模型。以下逐项核对，独立意见不代替负责人决定 [C03][C04][C05][C06][C07][C08][C09]。

## 1　需要改的判据
1. r3 第 37–40、45 行把 M 写成描述量，同时用 M≤B、a≥M、c≥M、R<M 直接决定成败。这和负责人指定 M 的用途冲突。且若三个同剂量校准抽次和独立验收抽次连续可交换，验收值在四个值里最小的概率为 1/4。剂量或选档已受数据筛选时不能直接套这个概率。建议 M 只报三抽最小实得增量，删除自动门槛用途，保留负向异常的独立追查栏。锚点通过条件和同剂量恢复条件分栏，避免用更高档门槛要求 100 mm 低锚 [C01][C07][C09][C12][C13][C14][C15]。
2. 读前 U>B 是负责人指定的背景比较。B 可作为固定 19 次的经验参照，不能从“描述”推出经校准的错误率。参照与下一独立零档绝对值可交换、无并列，才有超过原最大值的 1/20 秩结论，严格大于在并列时至多为此值。若 W₀ 与 B 共用抽次，I 是配对增量，不能援引下一独立次。三次超过同一最大值，在 22 个连续可交换零值的假设里须恰占前三，概率为 1/组合数(22,3)＝1/1540，至少一次为 3/22。这不是实际植入检验的错误率。保留原 I>0、V>max(0,V_ref) 和三抽向上封闭，边界混合则不认证，不事后放宽 [C01][C07][C09][C16]。
3. L* 度量输入扰动，D 度量收益尺度，单位相同不保证等量传递。建议依负责人要求保留 L*/D>1 的“分辨不足”提示，限定为该剂量阶梯未展示 D 量级的输入恢复。B/D、M/D、R/D 另列在输出侧。比值不得改变既定门或替代真实效应的精度声明。若更换该提示的含义，应在启动前裁定。原登记在合同第 61、76 行和附录 04 第 389–392 行区分读前验收和读后 D [C01][C07][C09][C10][C11]。
4. P2 的横向 z 选纵向目标为有意约定，原动机无记录。保留固定向量比例，补列非零率、非零条件均值与方向符合率。第 4 档的位移向量取自菜单，但 P0 还叠加纵向层与微扰，不能由此断言合成未来必与菜单轨迹重合。P1 与 P2 共享 z，不能充作两份独立证据 [C01][C07][C12][C13][C16]。

## 2　预算与验收
- 我倾向保留每模型 57 组打断，分别报告各锚同一剂量的原增量和打断残余，避免把水平和增量或不同剂量直接比较。循环移位要记录实际变动，单例、同号及 P2 菜单错配分列。没有有效改变的打断不支持归因。即使残余较小，也不能证明信号完全来自场景对应 [C01][C07][C09][C16]。
- 若经零档计时决定只做 9 组，每模型节约 48 组，只能确认所查三抽的具体表现。不能估计同等的残余上尾，不能用零档水平代替打断后的配对增量参照。两个上限分别为 107 与 59 组每模型。计时 t 尚缺，不报虚构时长。预算需在看到非零档结果前决定 [C01][C07][C09][C16]。
- 10⁻⁶ mm 仅是两份决策单第 15 行和两份提案第 11 行所列连续量复算容差，限同一输入、同一随机流、同一算法的实现核对，未得到校准。离散键、选臂、门、折与支持仍须精确相同。不因独立意见擅加相对容差 [C01][C07][C12][C13][C14][C15]。

待负责人评定这些分歧后再准备新版本，当前选择单及独立原文均原样留档 [C01][C02][C07][C09]。

```claims
C01 | sha | T5\cl1276_k6_physical\SIGN_CL1261_K6_METHODS_SEPARATE_r3.md | 272e1dba3612c8a68a625a6c0f1a6516fd1f450ffae280c082a4815ff0d41081
C02 | sha | T5\cl1276_k6_physical\CLAIMS_SIGN_CL1261_K6_METHODS_SEPARATE_r3.txt | 7fb9edccddc3d449518e65e4835856903c12503ffd25f19ecc0c4c1835b69452
C03 | sha | T5\cl1276_k6_physical\QUESTION_CL1276.md | 880ff8a9424e1f504ad58ea596915f5333e5d3d5a6ef6699f23ae9164c65e70e
C04 | sha | T5\cl1276_k6_physical\REQUEST_CL1276.json | 89d4497fc61b0372309d5efdb7161746af1a781c28525bb6e35fcb4bc11e5b58
C05 | sha | T5\cl1276_k6_physical\opinion76.py | b61f0370ee01b644a600c36c16e7148ba09c2259e17dcc1891c9f4669a34a4fd
C06 | sha | T5\cl1276_k6_physical\PRE_SEND_CL1276.txt | 6eeac2804042b1fffd885d9d4c5a3f276b867ebfc1654252c55ffb6bf4134c2b
C07 | sha | T5\cl1276_k6_physical\RAW_CL1276.md | f382d2f52cf9b0c6005c8cf47c85e5646ab42579b994df8f5f47f3d3381414cb
C08 | sha | T5\cl1276_k6_physical\RECEIPT_CL1276.txt | 03cc6bb963f24e85e3e345ca78b03e8595a6a689066f43b4ca1e3816b7565551
C09 | sha | T5\cl1273_wayformer_full_standin\OWNER_CL1273.txt | 8d2d4ba958a0d17c3561a3d9f2799d8c93d1585743abfea4dcef2c7d299c9dca
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C11 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_DenseTNT_r2.md | 1372cc595ae9027ac39c2e460503b256a793a85c300adb3c103845c7bd40bb69
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_NDPNet.md | 5f607f5bd441d3f48d5ef5e8cb2a177acc27b2715009a9a470c98d4ddcfca24e
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1261_e9_text\K6_DenseTNT_PROPOSAL.md | 995fbc408b67994489a5867811aae78af914c373dad086793a3773d2f9bc864b
C15 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1261_e9_text\K6_NDPNet_PROPOSAL.md | 0d6d1b79bc8234010ea8659803111abe52e04ab48663e4d6e84cfe06ec445dbb
C16 | sha | T5\cl1268_k6_calibration_and_corrections\PLAN_CL1268_K6_CALIBRATION_r2.md | f64573f41c77b1c60564227d1178d4ad1db32c6653c4a37ad7213ea60a67ca2e
C17 | sha | T5\cl1280_environment_evidence\DRAFT_CL1280_PAIRED_ENVIRONMENT.md | 5575012d1b603331df92523d9644743f034ccc8beb808eecd4c1b09a67a2bf37
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
