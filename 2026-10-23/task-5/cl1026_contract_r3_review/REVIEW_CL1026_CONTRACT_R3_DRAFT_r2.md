# 审查记录 CL1026：NDPNet/DenseTNT WOMD 分析合同 r3 草稿——改七处，然后送跨族复审

Tier 1 - 判错的代价：带缺口的合同文本送去复审、冻结，读取器照错的规格写；恢复途径：本件只把草稿退回修改，冻结前还有跨族复审和负责人对确切字节的批准 [N01]。
Action: none

写于 2026-12-12 19:22，会话「科研（8）」（统筹，接替科研（7）），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。本件取代同目录没有发出的第一稿 `REVIEW_CL1026_CONTRACT_R3_DRAFT.md`：第一稿过门被拒，只差八处行号引用的标签，实质没有改 [N01]。
收件：交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261211.md` 的会话（「NDPNet 和 DenseTNT 训练准备（2）」）[C01]。

- **支撑的论文句：** 选择策略与定步长修正的登记读数（W4、W2）在五个模型上都有实现；合同 r3 是 NDPNet、DenseTNT 这两个模型读真值之前写定的读法 [N01]。
- **转发即可执行。** 本件只要求改文字，不放行任何运行、读取或噪声生产 [N01]。
- **允许用子代理和工作流：** 代理的结论要由保存下来的脚本重新推出，才能写进交付 [N01]。
- **检查纪律 v4** 照旧 [C34]。

## 0 结论

- 草稿摘要与它的门禁回执相符，回执是 PASS [C01][C02]。
- 十四处改动的依据我逐条对过。登记的量、数值、随机流、门槛都没有被改动；第 1 节列出对得上的各项 [N01]。
- **有七处文字要改**，见第 2 节。其中改 1 是一句在现有排法下会不属实的披露，必须改 [N01]。
- 改完交第二稿。我只核改动处，然后送 GPT 一侧复审，再请负责人批准确切字节 [N01]。

## 1 对过、与依据一致的

| 草稿的内容 | 我对的依据 | 结果 |
|---|---|---|
| 第三颗种子、K2 逐条对应、S5/S6 三项经负责人同意 | 12-06 14:39 原话 [C06] | 一致 |
| 主读取不等噪声；噪声另开读取 | 12-11 18:55 与 19:27 原话 [C03][C04][C05] | 一致 |
| E5、E8 的通过颗数规则；K3a 三个种子对；K3b 缺一条记 NA | A04 第 7 节 [C32]；基础登记第 4 节第 7 项 [C23] | 一致 |
| K2 的 N2 不含顺序对照 O，每颗每个 ε 3,150,786 次前向 | 噪声登记 [C25]；AutoBot 的噪声规格同样只列原生、删除、替换 [C26]；计数输出 [C27] | 一致 |
| K5 的行号范围 273–286 | 读取器修订 r3 [C28]。方案写的是 279–286 [C29]，草稿改对了 | 一致 |
| T1 写明对 A04“每颗只读一次”的偏离并披露 | A04 第 8 节 [C24][C11] | 一致 |
| 0.1 m 子集与三条曲线的前向次数 | 我按计数输出手算复核：子集 12,294,492，曲线 17,978,760 [C27] | 一致 |

## 2 要改的七处

每处写的是文本要成立的性质，措辞由你定 [N01]。

**改 1　T2 的先后与披露（草稿第 211 行）** [C09]
- 现文：首句说噪声生产跟在主读数之后；披露句说噪声生产时主读数已知 [C09]。
- 问题：补充 02 定的时机是按卡排的，主账本生产不占卡了就做噪声 [C07]。照这个排法，某颗的噪声可以在它的主读取之前就产出并封存。那时现文的披露句不属实 [N01]。
- 要成立的性质：
  - T2 写的是生产的先后，即主账本生产先于噪声生产占卡，不写成“主读数已知之后才生产”；
  - 披露句在两种情形下都属实：K2、随机流、闸、门槛在首次主读取之前由本合同写定；每颗的噪声封存发生在它的主读取之前还是之后，如实记录并随读数披露 [N01]。
- 我否掉的写法：规定噪声生产必须等主读取之后。空卡要等读取器，科学上没有好处 [N01]。

**改 2　噪声读取之前的闸，范围是整个模型（草稿第 212 行）** [C10]
- 现文：某颗的噪声闸通过、它的正幅预测封存之后，就读这一颗 [C10]。
- 问题：A04 要求三颗种子的闸都有签收的通过回执、全部正幅预测封存之后，才读任何一颗 [C11]。负责人 12-11 同意的是另开一次读取 [C04]，没有说把这一条放宽到按颗 [N01]。
- 要成立的性质：一个模型的任何一颗做噪声读取之前，该模型要做噪声读取的各颗种子，闸回执与封存都已齐 [N01]。
- 我否掉的写法：按颗放行。多一处对 A04 的偏离，换不来任何读法，因为读法要三颗 [C32]。

**改 3　一次噪声读取读哪些产物（草稿第 212 行）** [C10]
- 现文：噪声读取每颗一次 [C08]。草稿没有写这一次读取与两段生产（0.1 m 子集、三条曲线）的关系 [N01]。
- 要成立的性质：写明这一次读取评分的是哪些产物；读取时还没有封存的产物，以后不再评分，除非负责人另行裁定 [N01]。
- 说明：曲线只作展示，不进任何读法 [C30]。要不要让曲线另读一次，我另问负责人。他答复之前照“每颗一次”写 [N01]。

**改 4　K31 上的读法句子（草稿第 128 行）** [C15]
- 现文：只写“读法门槛不变” [C15]。
- 问题：登记的英文读法句里写死了 14L 和 √14 [C12][C13][C14]。两个新模型是 31 个槽位 [N01]。
- 要成立的性质：K2 写明这两处在两个新模型上按同一条规则取 31L 与 √31，句子的其余部分逐字不变 [N01]。
- 我否掉的写法：现在不写，写论文时再改。那样句子就是看过结果之后才定的 [N01]。

**改 5　S5、S6 的档位与句式（草稿第 190 行）** [C17]
- 现文：K5 整行重写后，没有档位线，也没有句子的形式 [C17]。r2 的 K5 行原来写着档位 [C16]。
- 问题：projection–sign 登记的句子只给了 S1 至 S4 [C18]。只靠“行结构照 S1”间接带出，读法在读真值之前没有写定 [N01]。
- 要成立的性质：档位线照该登记；S5、S6 的句子用 S3 那一句的形式，写明模型与 WOMD 评估集。依据是负责人同意的方案里“按 S3 的写法” [C19]。

**改 6　依赖表里与 K5 矛盾的一行（r2 第 93 行）** [C20]
- 现文：r2 这一行仍写站点绑定待定 [C20]，草稿没有改它；而 r3 的 K5 已经绑定了站点 [C17]。
- 要成立的性质：这一行写成站点已在 K5 绑定，植入信号的证据仍待定 [N01]。

**改 7　E8 的后备（草稿第 96 行）** [C21]
- 第二个触发的改写，我接受 [C31]。
- 问题：现文允许三颗读齐之前先有两颗的阶段性汇总 [C22]，又要求后备决定记在任何读数之前 [C21]。如果两颗读过之后第三颗的主账本失败，这两句对不上 [N01]。
- 要成立的性质：
  - 一个模型的任何真值读取，都在它三颗的主账本完成并回读之后，或者后备决定已经记入台账之后。登记原有的规则是三颗训完之后才读 [C23][C24]，这里再加上主账本；
  - 后备启用时回到 r2 文字的是哪几行，逐行列出 [N01]。
- 我否掉的写法：保留现文，出事再裁。那时用不用后备，就是看过两颗读数之后的选择 [N01]。

## 3 你提的三点

1. **E8 后备的第二个触发：** 接受你的改写，见改 7 [C31]。
2. **T1 对 A04 的偏离要不要另记：** 不另记。合同里的披露句，加上访问记录每条写明是主读取还是噪声读取，就够了。冻结时我在台账记一条 [N01]。
3. **N2 不含 O：** 成立，依据见第 1 节 [C25][C26]。现有入口的 N2 要去掉 O，这件事写进噪声生产的派发，由我来派，不在本件范围 [N01]。

## 4 第 0 步与交付

- **第 0 步：** 本件旁边要有 CLAIMS 文件，末行是 RESULT: PASS，记录的摘要等于你收到的字节；否则停下。第 2 节哪一条的理由与文件或原始输出矛盾，指出文件与行，那一条先不改 [N01]。
- **交付：** 第二稿用新文件名，放在原目录；不改已交付的第一稿。另交一份由脚本生成的两稿差异。数字没有变就不用重跑计数 [N01]。
- 交付末尾附 claims 块并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。
- 交付后停下 [N01]。

## 5 我读了什么

- **全文读过：** 草稿 [C01]；底本 r2 [C33]；评分前方案；补充 02 [C35]；负责人 12-11 两份指令快照；11-28 意见记录；噪声登记冻结版；两支脚本与计数输出 [N01]。
- **按行读过：** A04 第 203–242、383–397、549–574 行；基础登记第 50–81 行；projection–sign 登记第 96–156 行、实现规格第 20–30 行、读取器修订 r3 第 24–42 与 132–142 行；12-06 台账快照第 7084–7094 行；被引的四个代码文件各几行 [C24][C23][C18][C28][C06][N01]。
- **只看了检索命中的行：** 噪声补充说明 03；AutoBot 的噪声规格 [N01]。
- **没读：** A04 其余各节（含第 9、10 项各支读法的全文）；噪声补充说明 01、02；两份问询回答；被拒的第一版草稿与模板。冻结之前我要把 A04 第 1–3 节和噪声补充说明 03 读全 [N01]。

```access
READ  | pc | T5\cl1026_contract_r3_review
READ  | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\*
READ  | pc | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md
READ  | pc | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md
READ  | pc | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md
READ  | pc | T5\cl308_womd_noise_controls_presealing\SPEC_CL308_v0_2.md
READ  | pc | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign
READ  | pc | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md
READ  | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec
READ  | pc | T5\cl991_ndpnet_densetnt_prescoring_proposal
READ  | pc | T5\cl1017_ndp08_243_and_118_reuse
READ  | pc | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261211.md | 08b8c54d4f7cbafdfc60c028f08b541d316c5f863f6506faf11dd9e6e78fc0f4
C02 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_DRAFT_CONTRACT_R3_20261211_2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1855_NOISE_SCOPE.md | 5 | contains "都同意，尽快安排"
C04 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1855_NOISE_SCOPE.md | 3 | contains "那时每颗另开一次读取"
C05 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "不代表三条大幅度曲线不做了"
C06 | ruling | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\LEDGER_SNAPSHOT_20261206_1450.txt | 7091 | contains "同意，但是要加快进度"
C07 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 28 | contains "各模型主线读数的生产不再占卡之后，有卡就做"
C08 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 29 | contains "每颗一次，计入访问记录"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261211.md | 211 | contains "the main readings are known when noise is produced"
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261211.md | 212 | contains "noise gates pass and its positive noise predictions are sealed with digests"
C11 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 564 | contains "对三颗种子都有签收的通过回执"
C12 | line | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | 15 | contains "the best of 14L"
C13 | line | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | 21 | contains "-larger displacement prevents attributing the contrast to direction count"
C14 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 248 | contains "-larger displacement prevents attributing the contrast to direction count"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261211.md | 128 | contains "reading thresholds are unchanged"
C16 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 72 | contains "original Lloss tiers"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261211.md | 190 | contains "K5 R/A extension sites"
C18 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 128 | contains "the second architecture gave"
C19 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 97 | contains "架构上的次要站点"
C20 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 93 | contains "Pending new-model site/product binding"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261211.md | 96 | contains "that decision is recorded in the ledger before any reading"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261211.md | 96 | contains "Before all three seeds are read"
C23 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 52 | contains "任何评估窗口的未来真值在三颗种子全部训练结束前不读"
C24 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "三颗种子全部训练结束之后，才做评估真值的读取"
C25 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 55 | contains "原生、全部合法删除、全部合法替换"
C26 | line | T5\cl308_womd_noise_controls_presealing\SPEC_CL308_v0_2.md | 35 | contains "each replacement (2,o,i) with o outermost"
C27 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | regex ^N2 per eps without O 3150786 | exactly 1
C28 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 28 | contains "273 · S1 · L"
C29 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 105 | contains "第 279–286 行"
C30 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 92 | contains "更大幅度的 ρ 只作曲线展示"
C31 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261211.md | 101 | contains "这是我的改写，不是裁定"
C32 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "有任何一颗没有通过可用性门"
C33 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 59d7f84b5e2bad46887f02740c880b3f79adbd5a4320994973c2d012e686ad10
C34 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C35 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 48bb061721f9fbb64682c31c5dacf3189bcc115c5ac9ac3c8eb582fdf6215fed
N01 | nocode | 统筹的审查结论、要求、判断与阅读范围
```
