# 审查记录 CL1035：合同 r3 第二稿——七处已改到位；再改两处（每颗三次读取、两句英文的排版），然后送跨族复审

Tier 1 - 判错的代价：合同把曲线和 0.1 m 噪声绑在同一次读取里，噪声读数被曲线拖住，或读取器照错的规格写；恢复途径：本件只把草稿退回修改，冻结前还有跨族复审和负责人对确切字节的批准 [N01]。
Action: none

写于 2026-12-12 20:58，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r2c.md` 的会话（「NDPNet 和 DenseTNT 训练准备（2）」）[C01]。

- **支撑的论文句：** 选择策略与定步长修正的登记读数（W4、W2）在五个模型上都有实现；合同 r3 是 NDPNet、DenseTNT 读真值之前写定的读法 [N01]。
- **转发即可执行。** 本件只要求改文字，不放行任何运行、读取或噪声生产 [N01]。
- **允许用子代理和工作流：** 代理的结论要由保存下来的脚本重新推出，才能写进交付 [N01]。
- **检查纪律 v4** 照旧 [C02]。

## 0 结论

- 第二稿的摘要与它的门禁回执相符，回执是 PASS [C01][C03]。
- CL1026 要的七处修订，我逐处对了“要成立的性质”，都到位，见第 1 节 [C04]。
- **还要改两处**，见第 2 节。改 8 来自负责人 12-12 19:44 的话，比第二稿的落笔晚，不是你的疏漏 [C05]。
- 改完交第三稿。我只核改动处，然后送 GPT 一侧复审，再请负责人批准确切字节 [N01]。

## 1 七处修订的核对

- 改 1（T2 的先后与披露）：T2 写的是生产的先后，披露句在两种情形下都属实 [C06]。到位。
- 改 2（噪声读取之前的闸按整个模型）：T3 要求该模型三颗的通过回执与带摘要的正幅封存 [C07]。到位。
- 改 3（一次噪声读取读哪些产物）：T3 写了读取清单，未封存未列名的产物不评分 [C08]。到位；它的内容由下面改 8 再改。
- 改 4（K31 上的读法句子）：K2 写明只做 14L → 31L 与 √14 → √31 两处替换 [C09]；我对了增订 04 的两句原文 [C10][C11]。到位；排版见改 9。
- 改 5（S5、S6 的档位与句式）：K5 写了三档线与 S3 的句式 [C12]；两句模板与登记里 B 句、C 句的句式一致 [C13][C14][C15]。到位。
- 改 6（依赖表与 K5 矛盾的一行）：改成站点已在 K5 绑定，植入信号的证据仍待定 [C16]。到位。
- 改 7（E8 的后备）：任何真值读取之前三颗主账本完成并回读，或后备决定已入台账；后备启用时回到 r2 的五行逐行列出 [C17][C18]。到位。

## 2 还要改的两处

每处写的是文本要成立的性质，措辞由你定 [N01]。

**改 8　每颗三次读取：主读数、0.1 m 噪声读数、曲线（T1–T4，R1-4 至 R1-6，第 4 节第 2 点）**
- 依据：负责人 12-12 19:44 的原话是“同意曲线另读一次真值” [C05]。每颗三次、依次是主读数、0.1 m 噪声、曲线，是统筹的建议，经他同意；合同里引他的话只引那一句 [C19]。
- 现文：T3 让每颗的那一次噪声读取同时评分读法子集和清单上的曲线块，并写“不因后到产物另开第二次读取” [C08][C20]。R1-4 也是一个入口读两类产物 [C21]。
- 问题：曲线的前向量是主账本的 5.4493 倍，读法子集是 3.7264 倍 [C22]。照现文，要么 0.1 m 的读数等曲线封存，要么曲线来不及就不评分。负责人 12-11 说的是曲线仍然要做，只是排在后面 [C23]。
- 要成立的性质：
  1. 噪声读取（每颗的第二次）只评分已封存的读法子集，即 T2 所定的那一组：N1 与 N1b 的 0.1 m，N2 的 0.01 m 与 0.1 m [C06]。它不等曲线的生产或封存。
  2. 曲线（N1 与 N1b 的 0.3、1.0、3.0 m）另开每颗的第三次读取，单独放行，单独记访问。曲线只作展示，不进任何读法 [C24]。
  3. 第三次读取之前要齐的东西照改 2 的口径，范围是整个模型：三颗的闸回执，加上清单所列曲线块带摘要的封存 [C07]。清单缺某个曲线块时，范围要在放行前定下，且与已看到的读数无关；这句现文已有，保留 [C08]。
  4. 某颗的曲线读取不早于它自己的噪声读取 [N01]。
  5. 每颗至多这三次。读取时没有封存并列名的产物，以后不评分，除非负责人另行裁定。现文那句“不另开第二次读取”换成与三次相容的写法 [C20]。
  6. T2 的披露句扩到曲线：每颗曲线的封存发生在它的主读取、噪声读取之前还是之后，如实记录并披露。曲线的随机流、幅度、展示形式在首次主读取之前由本合同写定，这一点现文已覆盖，核一遍措辞即可 [C06]。
  7. 跨种子的量不重开真值，三次读取都只写获准的标量；现文已有，保留 [C08]。
  8. T1 的偏离披露句与第 4 节第 2 点里“各一次”的说法，改成三次 [C25]。
  9. R1 规格同步：噪声读取入口与曲线读取入口分开写；访问记录分三种；三颗曲线读取之后要不要再跑一次联合，按曲线展示是否用到跨种子的量来写 [C21][C26]。
- 前向次数没有变，不用重跑计数 [C22]。
- 我否掉的写法：保持第二稿的一次噪声读取。负责人已就此裁定 [C05]。

**改 9　K2 下面两句英文的排版（第二稿第 141–142 行）** [C27]
- 现文：第一句是裸句；第二句行首带着两个声明标记，句子外面还套了引号 [C27]。
- 问题：这两句是冻结后论文要逐字用的句子。块里混进标记和引号，以后说不清确切字节是哪些 [N01]。
- 要成立的性质：文本块里只放两句本身，逐字，两句写法一致；声明标记放在块外的说明行上 [N01]。

## 3 第 0 步与交付

- **第 0 步：** 本件旁边要有 CLAIMS 文件，末行是 RESULT: PASS，记录的摘要等于你收到的字节；否则停下。第 2 节哪一条的理由与文件或原始输出矛盾，指出文件与行，那一条先不改 [N01]。
- **交付：** 第三稿用新文件名，放在原目录；不改已交付的各稿。另交一份由脚本生成的第二稿到第三稿的差异 [N01]。
- 交付末尾附 claims 块并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。
- 交付后停下 [N01]。

## 4 我读了什么

- 这次读的：第二稿的改动一览、E8、K2、K5 三行新文本、T1–T4 新节及说明、依赖表三处、R1 规格与第 4、5 节；projection–sign 登记里的 A、B、C 句；增订 04 的两句英文原文；噪声登记讲曲线只作展示的那一行 [C01][C13][C10][C24]。
- 没有逐行读：第二稿第 44–92、100–130、145–193 行里与七处修订无关的旧行；差异文件我只核了摘要 [C01][C28]。
- 仍欠：冻结之前把增订 04 第 1–3 节和噪声补充说明 03 读全（CL1026 第 5 节已写）[C04]。

```access
READ  | pc | T5\cl1035_contract_r3_review_draft2_three_reads
READ  | pc | T5\cl1026_contract_r3_review
READ  | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\*
READ  | pc | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md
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
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r2c.md | e086cfe39159dd3c4ae431086a751de8e622331237f2dab5ba14c618eacce1e2
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_DRAFT_CONTRACT_R3_20261212_r2c.txt | regex ^RESULT: PASS$ | exactly 1
C04 | sha | T5\cl1026_contract_r3_review\REVIEW_CL1026_CONTRACT_R3_DRAFT_r2.md | d90c18844ef04a37afef9fb417e837d4dde754f5801aba77747499f9e543a618
C05 | ruling | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 5 | contains "同意曲线另读一次真值"
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r2c.md | 228 | contains "record and disclose for each seed whether its noise seal occurred before or after its own main truth read"
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r2c.md | 229 | contains "require accepted pass receipts and digest-bound positive seals for all three registered seeds of that model"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r2c.md | 229 | contains "any product not sealed and named at access stays unscored unless the owner separately rules"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r2c.md | 131 | contains "with only the slot-count substitutions 14L → 31L and √14 → √31"
C10 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 244 | contains "the best of 14L [single-object / all-object] 0.1 m translations yields a mean gain more than half of mean H"
C11 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 248 | contains "its √14-larger displacement prevents attributing the contrast to direction count"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r2c.md | 200 | contains "Use the registered Lloss tiers L ≥ 0.80, 0.50 ≤ L < 0.80, and L < 0.50 without change"
C13 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | contains "mean loss-side sign agreement {reached 0.80 / reached 0.50 but fell below 0.80 / fell below 0.50} (L = {value})"
C14 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 128 | contains "the second architecture gave {B's clause form for S3}"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r2c.md | 208 | contains "On the WOMD evaluation set, the NDPNet architecture gave mean loss-side sign agreement that {reached 0.80 / reached 0.50 but fell below 0.80 / fell below 0.50} (L = {value})"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r2c.md | 268 | contains "S5/S6 site and product binding is fixed in K5; applicable measured planted-sensitivity evidence remains pending"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r2c.md | 99 | contains "Before any truth read for a model, all three main ledgers must be complete and their readbacks accepted, unless the owner has already entered that model's fallback decision in the ledger before its first truth read"
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r2c.md | 99 | contains "Restore r2 lines 56 (E5: two-passer label and reporting scope), 59"
C19 | line | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 18 | contains "三次读取的次序写成统筹的建议经负责人同意"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r2c.md | 229 | contains "Do not start a second read simply because more products arrive"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r2c.md | 296 | contains "每颗只评分清单上已封存的读法子集和曲线块"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r2c.md | 228 | contains "the reading subset is 12,294,492 forwards (3.7264 times the main ledger) and the curves 17,978,760 (5.4493 times)"
C23 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "也不代表三条大幅度曲线不做了，而是调整优先级"
C24 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 92 | contains "更大幅度的 ρ 只作曲线展示"
C25 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r2c.md | 234 | contains "补充 02 为两个新模型改成主读取与噪声读取各一次"
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r2c.md | 298 | contains "每颗获准的主读取、噪声读取各为独立条目"
C27 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r2c.md | 142 | contains "[C210][C212] “If only N1b qualifies as high"
C28 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DIFF_CL1026_CONTRACT_R3_DRAFT_1_TO_2_r2c.diff | 12608dd949b73b92c4d6c29a870c83014aa4f5c4375ddcd0680962864f70257c
N01 | nocode | 统筹的审查结论、要求、判断与阅读范围
```
