# 把关 CL1041：合同 r3 第三稿——CL1035 的两处都改到位，不要第四稿；可以送跨族终审，冻结前先把 r3 全文装配出来

Tier 1 - 判错的代价：带着没改到位的读取次序去终审和冻结，读取器照错的规格写；恢复途径：本件只核改动并要一份装配稿，冻结前还有跨族终审和负责人对确切字节的批准 [N01]。
Action: none

写于 2026-12-12 21:31，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
本件取代同目录没有发出的前一稿 `GATE_CL1041_CONTRACT_R3_DRAFT3.md`：那一稿过门被拒，原因是用了两种在本类文件里不认的标注，这一稿换成普通标注，实质没有改 [N01]。
收件：交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md` 的会话 [C01]。合同 r3 的件以后都发给这个会话 [N01]。

- **转发即可执行。** 本件只要求装配文字，不放行任何运行、读取或噪声生产 [N01]。
- **支撑的论文句：** 选择策略与定步长修正的登记读数（W4、W2）在 NDPNet、DenseTNT 上的读法；合同 r3 是这两个模型读真值之前写定的 [N01]。
- **检查纪律 v4** 照旧 [C02]。

## 0 结论

- 第三稿的摘要与来信一致，回执是 PASS；两份被拒的回执都留着 [C01][C03]。
- CL1035 改 8 的九条性质和改 9，我逐条对了第三稿的行，都到位，见第 1 节 [C04]。
- 两句英文我用脚本逐字比过：与增订 04 的原句相比，各有一处替换，块里没有标记和引号 [C05][C06]。
- 冻结前我欠的阅读这次补上了：增订 04 第 1–3 节和噪声补充说明 03 全文。没有读到与第三稿矛盾的条文，见第 2 节 [C07][C08]。
- **不要第四稿。** 下一步是跨族终审；同时请你把 r3 全文装配出来（第 3 节），终审读的是装配稿 [N01]。
- **现在还不能冻结。** 还差三步：装配稿、跨族终审、负责人对确切字节的批准 [N01]。

## 1 逐条核对

| CL1035 的性质 | 第三稿 | 结果 |
|---|---|---|
| 8-1 噪声读取只评分读法子集，不等曲线 | T3：只评分 T2 的那一组，不等曲线的生产或封存 [C09] | 到位 [N01] |
| 8-2 曲线另开第三次读取，单独放行、单独记访问，不进读法 | T4 [C10][C11] | 到位 [N01] |
| 8-3 第三次读取之前要齐的东西按整个模型；缺块的范围在放行前定、与已见读数无关 | T4 第二格 [C12] | 到位 [N01] |
| 8-4 曲线读取不早于本颗的噪声读取 | T4：在同一颗的噪声读取之后 [C10] | 到位 [N01] |
| 8-5 每颗至多三次；没封存并列名的不评分 | T4 第三格 [C13] | 到位 [N01] |
| 8-6 披露扩到曲线 | T2：每个曲线封存相对本颗主读取、噪声读取的先后分别记录并披露 [C14] | 到位 [N01] |
| 8-7 跨种子的量不重开真值 | T3 第三格 [C15] | 到位 [N01] |
| 8-8 T1 的偏离披露与第 4 节第 2 点改成三次 | T1 [C16]；第 4 节第 2 点 [C17] | 到位 [N01] |
| 8-9 R1 规格同步 | R1-4 分成两个入口 [C18]；R1-5 写了曲线要不要联合 [C19]；R1-6 访问记录分三种 [C20] | 到位 [N01] |
| 引负责人的话只引那一句 | 说明行写的是统筹建议、经负责人同意 [C21]；绑定的是 19:44 的快照 [C22] | 到位 [N01] |
| 9 两句英文的排版 | 第 140–141 行：块里只有两句；标记在块外 [C05][C06] | 到位 [N01] |

三个第三稿版本之间的差别我比过：r3 到 r3a、r3a 到 r3b 只动了这两句的包装和 T3、T4 两行的标记位置 [N01]。

## 2 我补读的条文与第三稿的关系

- 增订 04 原来规定 WOMD 上不另开读取，全部正幅预测在读真值之前封存 [C23]。第三稿把它改成每颗至多三次，并在 T1、T2 披露；这是负责人裁定过的偏离，写法与条文对得上 [C16][C14][C22]。
- 搜索读法只用 0.1 m；更大幅度的曲线没有论文句门槛 [C24][C25]。所以曲线只作展示、不进读法，与登记一致 [C11]。
- 带槽位数的英文句只有这两句：高分支句和 N1b 的限定句；低分支句里没有槽位数 [C26][C27]。所以只做两处替换是对的 [N01]。
- 第 1a 步要把来源种子在原账本上的赢家，拿到目标种子的扰动账本上兑现 [C28]。原账本的赢家来自主读取，扰动账本上的逐动作标量要由噪声读取写出。R1-4 现在写的是两个入口只写获准的标量，没有点出这一项，见第 3 节第 4 条 [C18]。

## 3 请你装配 r3 全文（不冻结）

下面写的是装配稿要成立的性质，核对办法由你定 [N01]。

| 编号 | 性质 | 它保护什么 | 检查要能判为不过的情形 |
|---|---|---|---|
| A-1 | r3 全文等于 r2 底本加上第三稿列出的各处改动，由脚本装配；其余各行与 r2 逐字节相同 [N01] | 没有改动清单之外的改动 [N01] | r2 里一行不在清单上的文字变了 [N01] |
| A-2 | 两句英文放在 K 表下面紧接的位置，字节等于第三稿第 140–141 行块内的两句；标记写在块外 [N01] | K2 行说的是下面的句子，全文里要找得到 [C31] | 块内多出一个字符 [N01] |
| A-3 | 文件名和标题写明是候选，不带冻结字样 [N01] | 没有人把候选当成冻结件 [N01] | 无 [N01] |

并进装配稿的四处小改，都不改实质 [N01]：
1. 撇号统一成 r2 底本的写法。第三稿第 225 行同一行里两种撇号都有 [C32][C33]。
2. T3、T4 里的标记挪到它所支持的那句之后。现在第 227 行有一个标记排在句子前面 [C34]。
3. C222 与 C217 绑的是同一行，留一条 [N01]。
4. R1-4 的噪声入口补一句：写出扰动账本上的场景键、动作键和逐动作 ADE 标量，供第 1a 步跨种子取数，不写真值坐标 [C28][C23]。这一句在规格里，不在合同表里 [N01]。

交付：装配稿、r2 到装配稿的脚本差异、装配脚本与核对脚本的路径和摘要。新文件名，不改已交付的各稿。交付后停下 [N01]。

## 4 留给终审的两个问题

这两处不是这次改动带来的，我不在这里定，写进终审的问题清单 [N01]：
1. 有种子没过可用性门时，通过的种子要不要照旧开噪声读取和曲线读取。T3 现在写的是三颗的噪声读法不适用 [C35]；增订 04 的判读表写的是只报通过的种子的数值 [C36]。
2. T4 写曲线读取在本颗噪声读取之后 [C10]。某颗没有噪声读取时，它的曲线读取开不开 [N01]。

## 5 照旧的规矩

- 本件旁边要有 CLAIMS 文件，末行是 RESULT: PASS，记录的摘要等于你收到的字节；否则停下。第 1 至 3 节哪一条与文件矛盾，指出文件与行，那一条先不做 [N01]。
- 交付末尾附 claims 块并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。
- 我读了：第二稿到第三稿的差异全文；第三稿的 K2 一段、第 140–141 行、T1–T4、R1-4 至 R1-6、第 4 节第 2 点；增订 04 第 205–313 行；噪声补充说明 03 全文 [C37][C01][C07][C08]。
- 没读：第三稿里这次没有改动的各行（第二稿时读过与七处修订有关的部分，其余旧行没有逐行读）；装配要用的 `fill_r3_draft.py` [N01]。r3 全文我在装配稿交回后整篇读 [N01]。

```access
READ  | pc | T5\cl1041_gate_contract_r3_draft3
READ  | pc | T5\cl1035_contract_r3_review_draft2_three_reads
READ  | pc | T5\cl1026_contract_r3_review
READ  | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\*
READ  | pc | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md
READ  | pc | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md
READ  | pc | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md
READ  | pc | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md
READ  | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec
READ  | pc | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 6dd20ff86357e5b6e1108c2109a8e3b81e0fc961615cc301088a3e553637ba0f
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_DRAFT_CONTRACT_R3_20261212_r3b.txt | regex ^RESULT: PASS$ | exactly 1
C04 | sha | T5\cl1035_contract_r3_review_draft2_three_reads\REVIEW_CL1035_CONTRACT_R3_DRAFT2.md | 34d0c8a8786788ff7511fe619ca69d88839780bb8fc7ae20fb6d40f0cd5acb12
C05 | sha | T5\cl1041_gate_contract_r3_draft3\check_k31_sentences.py | d4ca4bed07354023ce99b942baf5230057e42fcaa422c20e20b2004aa7ba8cd3
C06 | output | T5\cl1041_gate_contract_r3_draft3\CHECK_K31_SENTENCES_01.txt | regex ^FAIL count: 0$ | exactly 1
C07 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 205 | contains "## 1–3. 第 9、10、11 项"
C08 | sha | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 227 | contains "main read and does not wait for curve production or sealing"
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 228 | contains "noise read, with separate release and a separate access entry"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 228 | contains "Curves enter no reading rule"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 228 | contains "If a scope omits a curve block, fix that scope before release, independently of observed readings"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 228 | contains "At most three reads per seed. A product not both sealed and named at its authorized access stays unscored unless the owner separately rules"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 226 | contains "separately whether each named curve seal preceded or followed its own main read and its own noise read"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 227 | contains "Cross-seed quantities use saved authorized scalars only; no truth reopen"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 225 | contains "replaced by the T1–T4 sequence of up to three reads per seed"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 302 | contains "两个新模型改为每颗至多三次"
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 294 | contains "两入口只写获准的标量与允许的身份键"
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 295 | contains "曲线若逐颗展示，不另跑联合"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 296 | contains "每颗的主读取、噪声读取、曲线读取分三种"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 232 | contains "是统筹建议、经负责人同意"
C22 | ruling | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 5 | contains "同意曲线另读一次真值"
C23 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 234 | contains "全部正幅预测在读真值之前封存并取 SHA"
C24 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 240 | contains "只用 δ = 0.1 m"
C25 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 254 | contains "更大幅度的曲线及候选数对齐版（第 4 条）均无论文句门槛"
C26 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 244 | contains "the best of 14L [single-object / all-object] 0.1 m translations"
C27 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 252 | contains "With the same number of tries, 0.1 m translations of one object or of all objects together"
C28 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 217 | contains "将选定的原动作以同一身份在 B 的 ε 扰动账本上兑现"
C31 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 131 | contains "use the registered WOMD sentences below with only the slot-count substitutions"
C32 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 225 | contains "Each seed's first truth read"
C33 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 225 | contains "owner’s rulings of 2026-12-11 and 2026-12-12"
C34 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 227 | contains "independently released and logged. [C219] Score only"
C35 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 227 | contains "A seed failing the usability gate makes the registered three-seed noise readings not applicable"
C36 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 262 | contains "搜索读法不适用；只报通过的种子的数值"
C37 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DIFF_CL1035_CONTRACT_R3_DRAFT_2_TO_3_r3b.diff | ee3fc56c0df3af6a7bacac808381e3333c359da311a6bf756ccd1426ddd27b68
N01 | nocode | 统筹的判断、要求、范围与阅读说明
```
