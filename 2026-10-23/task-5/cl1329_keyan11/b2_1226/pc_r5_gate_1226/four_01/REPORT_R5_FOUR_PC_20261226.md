# 科研（11）　第五版四项检查的合成结果

Tier 2 - 零收益窗的门位错排和错误的最近项都可能通过汇总核对，须按键和动作逐一核验 [C01][C04][C83]。
Action: none

**交班结论。** 本机固定手例首轮退出 0，22 个正例通过，36 个单处错误示例都在指定首错处拒绝。原性质 2、3、4、15 各有一份合成检查候选。没有用真实研究程序、实测数据或其他分析，未验证任何模型的实际门位、增益和距离 [C01][C43][C47][C50][C51][C52][C53][C55]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 第五版合读设计补充 01 [C24][C04]。
SUPERSEDED-OK ACCEPTANCE_PLAN_WOMD_R5_20261226.md 十五条保留。补页 01 属其他四项，补页 02 补本单四项 [C09][C10][C83]。

## 第 0 步

派发及相邻回执原字节、填时后摘要、末行通过。正文第 9 行的目录要求在初验读取正文后才看到 [C01][C02][C13][C14]。第 0 步的 step0.py 与 records/step0.txt 已写在本岗同级 pc_r5_four_synth_1226_01，保留这两件并在指定 pc_r5_gate_1226/four_01 复核其身份，后续交付均在指定目录 [C13][C14][C31][C32]。
六组纸面文稿及原回执的对应见 [C32]。设计补充取 _2 回执。原计划 L23–25、36 与补页 02 L24–27、35–51、57–83 支持本次四个判据，补页 01 所补的其他性质沿原页保留。未发现与派发理由相冲突的材料 [C04][C05][C09][C10][C11][C12][C24][C25][C83][C84][C85][C86]。

## 验收计划与直接结果

首跑前固定同目录 PLAN_R5_FOUR_PC_20261226.md，SHA-256 c3f00ed7b6c48b6fb69c6d952b283ee83fbc646e67913dfebf0eb8d8f24fc380 [C44]。原 v6 回执通过，共 32 项，未递延 [C45][C46]。每条的脚本、完整摘要、手算来源、正例及单处错误均按该表。实际从 T5 用 python -IB -X utf8 cl1329_keyan11/b2_1226/pc_r5_gate_1226/four_01/run_four.py --fixture-only，Python 3.9.13。入口及七件脚本、手例、独立答案的首尾身份相符 [C36][C37][C38][C39][C40][C41][C42][C43][C47]。

| 原性质 | 正例 | 预定拒例 | 实核和限制 |
|---|---:|---:|---|
| 2 | 6 | 5 | 两臂参数与场分别核。CG 门为 2、分数 2 时关门，实际位移和增量为 0，假想收益仍是 2。错尺度、错岭、错分、错位和误加均检出 [C37][C39][C47][C50] |
| 3 | 6 | 6 | 替换内序号 0 对物理序号 2。把执行下标错为 −1 被拒。S 等门保留门前赢家，N6 取自己实际位移。两臂门位、实加量与原手例增量逐窗核 [C36][C37][C40][C47][C51] |
| 4 | 4 | 14 | 逐键追到消费位与四群。分数 2 对门 1、2、负无穷各为开、关、开。两种门下正无穷、负无穷及 NaN 分数均关。各臂单独验证 [C36][C37][C41][C47][C52] |
| 15 | 6 | 11 | 另从合成原坐标穷举合法替换。赢家距离、错用 S 的场、不动或删除混入均被发现。逐窗核两界、两严格条件、交集、等号、每套支持和分位列序 [C37][C42][C47][C53] |

**零增益例。** 10 窗和 00 窗的实际两臂收益各为 0。将两窗在消费映射中对调，四群仍各一窗，两臂总收益仍各 3 毫米。总额与计数对照通过，逐键比较先在 10.actual 拒绝。不能由增量重建缺失门位 [C36][C37][C41][C43][C47][C54][C83]。

**最近项。** 原例最小距离 2 毫米，赢家距离 4 毫米。只错成 4、0、1 时，两界仍可过，独立穷举拒绝。甲乙丙丁的最短距离为 3、3、1、2，差距为 3、2、3、2，δ 为 −4、−3、−2、−2 毫米。甲入交集，乙只入 A，丙只入 B 且最短距离等于 e，丁两条都在等号上，均不入 [C04][C37][C42][C47][C83]。

| 支持 | 最短距离均值 | 差距均值 | 不超过 e | A 的 n、比例、δ 均值 | B 的 n、比例、δ 均值 | 交集的 n、比例、δ 均值 |
|---|---:|---:|---:|---|---|---|
| 双开 | 3 | 5/2 | 0/2 | 2、2/2、−7/2 | 1、1/2、−4 | 1、1/2、−4 [C37][C47][C83] |
| 全部可换 | 9/4 | 10/4 | 1/4 | 2、2/4、−7/2 | 2、2/4、−3 | 1、1/4、−4 [C37][C47][C83] |

**待办。** 双开常值样本五个分位值均为 3。全部可换有序样本 1、2、3、3 保留 P10、P25、P50、P75、P90 顺序，值待定。须先对回原插值约定，若无明文再由科学侧定。两组都只作描述。量纲为毫米，支持数和比例除外。用例为单颗同轴常值演算，不能证明实版键序、模型参数、门位可得性、正式容差、跨颗归约或发布资格。下一节点是统筹核收四个合成候选 [C01][C04][C24][C37][C47][C83][C85][N01]。

## 前提文件与命令扫描

- 前提。第 0 步的正文及回执按上列标签对应。性质 2、3、4、15 分别依 [C39][C40][C41][C42]，共同依 [C36][C37][C38][C43][C44][C45][C46]。实核观察均来自 records/run_four.txt [C47]，逐项印观察和参照，分别按 [C50][C51][C52][C53] 核对四个总计，错位和退出见 [C54][C55]。没有其他物料作为科学前提。
- 背景为手例补页 01 与旁证 [C10][C12]。工具为 research-core、research-analysis、PowerShell、Python、编辑工具，第 0 步 [C13][C14]、文稿核对 [C31][C32]、原 v6 和本机调用器 [C15][C16][C35]。未沿文证件重开来源，未查原批其他线，未据缺证推断目录中缺文件。无查缺目录命令、站点观察或远程命令 [C01][C32][N01]。
- Codex 自扫工具 [C33]，原样附 records/scan_plan.txt 与 records/scan_report.txt [C34][C48]。后者覆盖本次 97316–97510 行共 22 条调用，97456 命中扫描正则本身。路径变量与嵌套调用按上述前提、背景、工具补齐。截点之后只新增本报告、本报告的相邻回执和 records/report_gate.txt，调用同一文证工具。没有执行破坏性操作 [C33][C34][C35][C48][N01]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_R5_FOUR_CHECKS_SYNTH_PC_20261226.md | 5dd2878eba0313ed91473656b368e535e47bc564d059d8e373ee2a9efe9d1648
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_R5_FOUR_CHECKS_SYNTH_PC_20261226.txt | 0d60bbae296f7d4a4691a84668a1f9f6fbb3f786328cb6f0f5b5922a8dcfef15
C04 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md | a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6
C05 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN_2.txt | d04330adc90bca880e7f54945aaa8142c96f31fb3eb85e2264aced729531291b
C09 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\ACCEPTANCE_PLAN_WOMD_R5_20261226.md | aafa7ec94126fe6ad1a51b7ee8d7db04ca481bb5032b3c4b143ea51c058a3436
C10 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP01.md | 1beedaa50bf252fb867d9684e05f31dcbfd88ff22e025abfc08b31c6ba28fad1
C24 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C25 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.txt | 8db9a3c9abd6028a2d90b7e9de2ed6f5b81afbcc9cb52b41e152c3b3d6705a2c
C83 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP02_GATE_QMIN.md | df46bd1d33c495141389616a965ca10ef4c1828f8e0beb69a8237d2002c518b4
C84 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\CLAIMS_ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP02_GATE_QMIN.txt | 00f0764abc5c32a9c60acc6c6c58344dfdc1561e11f36e184e7660d49f950792
C85 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_R5_SUPP02_20261226.md | 24a1c6b67fcb6ca5c4c0df6e652d002b568ca89222f04c36f821987e58160ac4
C86 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_R5_SUPP02_20261226.txt | 4a910ae5e1b5e9884a47e44c7e1d43b5064ef63bab80db02312dd13695215383
C11 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\CLAIMS_ACCEPTANCE_PLAN_WOMD_R5_20261226.txt | 796b490f7d4638a6137a7f87b4355bcadfa52befa778fc5d193ba46cfbfc2f97
C12 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\CLAIMS_ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP01.txt | 03e9452a79bb33a866f805d224cef2e50ef40bba2758888e9a1ae2d27bd5d4bd
C13 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_four_synth_1226_01\step0.py | c8871e8987b06007376d72d13955648ad4838eecb92e8f4dfdee24438e716aea
C14 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_four_synth_1226_01\records\step0.txt | ae852c106c9d5b88497fd394300f27dc3ce82413a85321d9d82d2cf75ca346fc
C15 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C16 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C31 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\paper_sources.py | aba90f8bee6e9f0e0f8438dba23168defe11b432a8f3284e46c75548b139e269
C32 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\records\paper_sources.txt | 1e4f6aad55fdb4f8fa45787a9d07653f5e5a4a38e255985fbd8410c2fcb54588
C33 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\scan_pc.py | 9aaa810f29e39a288486e247be0b5442d1ad23d64c8c98bd382ef97a892faef0
C34 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\records\scan_plan.txt | 44b4e7541d6261d223e8a77fdf0f202d07ce58277334f0ac077520028a450248
C35 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\v6_pc.py | 600fb3f36362ec443c36c170a568188bd80ad7c04ee5f1190ecc299a0ae2093e
C36 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\cases.py | 2f9537d153072017e6c5529ebf98d3b53909807089d1a07bee202b941bda049c
C37 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\answers.py | 80f4381c4e1c532d9af6b456637330fd55c7048534946fb375269105af7367c2
C38 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\mini.py | bbfd5a121aa367275d5bf308076459609843c8cff5e9d83fec49f276a80faa40
C39 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\checks\p02.py | 58930c9e36194647e5dd71ff6a456cf480942999f76ccc7e5138d2c9f1d22966
C40 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\checks\p03.py | adae550110df93056a190d28d2cced798d46bfd5143e3a4cf9af034792f59d86
C41 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\checks\p04.py | 8d34ae0044e85dade87cd61b885d947626ce06c9b51a3db679368a52bcd384ba
C42 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\checks\p15.py | c661a6ee267d02f66c6242aecf4d56717f39f831a45a4fd68919d7e536886427
C43 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\run_four.py | f135c5726e8cd5671cd4112e7073c121af3ca76df440ac5313e255055bfcac85
C44 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\PLAN_R5_FOUR_PC_20261226.md | c3f00ed7b6c48b6fb69c6d952b283ee83fbc646e67913dfebf0eb8d8f24fc380
C45 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\CLAIMS_PLAN_R5_FOUR_PC_20261226.txt | a59aea1e691f18071f0bea64df71ca03a8c6a49fe6831827e48e64ea5b397248
C46 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\records\plan_gate.txt | 0667d8efe993695b889bf3cff0d6d6959e23d8cbd46cabb57ce9ed01ab31d4d4
C47 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\records\run_four.txt | 18341b7e5ee6fb109505a9deadb334c97af3c9173eb9ba6b74e75e3bbdbbb8ce
C48 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\records\scan_report.txt | 68aec072be296a448e709d1f241f9cfd86a481d1644e212b4f30c2b939cdb0eb
C50 | output | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\records\run_four.txt | regex ^TOTAL 02 pass 6 rejected_as_planned 5$ | exactly 1
C51 | output | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\records\run_four.txt | regex ^TOTAL 03 pass 6 rejected_as_planned 6$ | exactly 1
C52 | output | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\records\run_four.txt | regex ^TOTAL 04 pass 4 rejected_as_planned 14$ | exactly 1
C53 | output | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\records\run_four.txt | regex ^TOTAL 15 pass 6 rejected_as_planned 11$ | exactly 1
C54 | output | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\records\run_four.txt | regex ^VERDICT 04 wrong_lookup observed reject:10\.actual expected reject:10\.actual$ | exactly 1
C55 | output | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\records\run_four.txt | regex ^exit observed 0 expected 0$ | exactly 1
N01 | nocode | 本次小例的范围、工程取舍及后续科学待定事项
```
