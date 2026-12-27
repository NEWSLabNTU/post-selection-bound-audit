# 科研（11）第五版验收计划补页 02 核收

Tier 1 - 掩码错会改分组，赢家距离错会改交集。恢复时保留原表，按独立手例查错 [C83][N01]。
Action: none
台北 2026-12-26 14:42。按既有分工和两项研究规范核收纸面补页 [C27][C41]。已核设计定稿、设计补充 01 及验收计划补页 02 的原字节和有效回执，设计补充 01 认末尾 _2。和原计划、手例补页 01 并用 [C03][C04][C05][C06][C07][C10][C11][C21][C22][C24][C25][C69][C83][C84][C94]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 第五版为底稿，设计补充 01 限原性质内说明 [C04][C24]。

**核收结论。** 收性质 2、3、4、15 的纸面判据。保留原十五条，四个脚本均未写，登记终点与 MTR 首读不变 [C04][C83][C84][N01]。

- S、CG 与 N6 在关门窗也对回原增益，叠加用相同出手位。分数必须有限且严格大于门。手例中误把出手位从 1 记为 0 时，收益仍为 0，分组却从 10 变为 00。故保存了原位的逐窗比，只有计数的只比计数，不能把非零增益当作出手判据 [C04][C83]。
- 最近距离逐一枚举合法替换，不纳入不动或删除，独立于赢家。按补页第 69 至 83 行手算，四窗最短距离依次为 3、3、1、2，差距为 3、2、3、2。两条阈值都用严格大于，甲进交集，乙只进第一类，丙只进第二类，丁两项均卡等号。δ 依次为 −4、−3、−2、−2。双开时第二类均值为 −4，全部可换时为 −3。三类允许重叠。两套支持各报五个分位点，仅作描述 [C04][C83][N01]。
- 现有证据按补页第 91 至 96 行逐格保留。NDPNet 两臂可核原位，DenseTNT 的 N6 原位缺据，AutoBot 的 N6 只到总数，Wayformer 的两臂未证。四格 CG 的原位与逐窗增量仍有缺口。分位插值先依原约定，确无明文由科学侧先定。不得以同一程序自证或事后择法 [C04][C21][C83][N01]。

本次没有新开数据、运行研究脚本、改动原表或批准机制读取。新旧补页均保留。回主线总表（二）供科学侧核阅 [C10][C41][C94][N01]。

```claims
C03 | sha | T5\cl_mainline_owner_20261226\OWNER_MTR_FIRST_READ_ACL_SUPP01_1409_20261226.txt | b9e036f68490847dccb944703c778384d41c73cb99bc9e17554967692f66984f
C04 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md | a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6
C05 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN_2.txt | d04330adc90bca880e7f54945aaa8142c96f31fb3eb85e2264aced729531291b
C06 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_R5_SUPP01_20261226_r2.md | a1cc0624977840b13441d53b7675e9acca2f2ef541450c4299985a83515d480e
C07 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_R5_SUPP01_20261226_r2.txt | 1ba5d62422b46a0fde82a108237aad13bb05e8d38f9a8f36426382b89d4fe12e
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PREP_AND_GATE_20261226.md | c59594390dea5f1ad469189b7c208c3962187fcf9f6963acf5376fe68a45939f
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PREP_AND_GATE_20261226.txt | bf53ddc34c5ecf4242adc157b5cad26ccfd36e47606e04957397586f795da6d5
C21 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PAPER_RECEIPTS_20261226.md | f143aa195d23c233e5d7608f20936a41eb5da0c21b3ca5824ae673b0fa663ed2
C22 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PAPER_RECEIPTS_20261226.txt | 102a06d79c1fb6522674c4c0fd9c439e42c540314df6fb16aee0c0ffcb458af8
C24 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C25 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.txt | 8db9a3c9abd6028a2d90b7e9de2ed6f5b81afbcc9cb52b41e152c3b3d6705a2c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C41 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C69 | sha | T5\cl_mainline_coord_resume_20261226\takeover\review_texts.py | 659e7c51f8e8ab0eff5bb42875713c5c00ff4cef8b856b1d4ca358fac4a07fb6
C83 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP02_GATE_QMIN.md | df46bd1d33c495141389616a965ca10ef4c1828f8e0beb69a8237d2002c518b4
C84 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\CLAIMS_ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP02_GATE_QMIN.txt | 00f0764abc5c32a9c60acc6c6c58344dfdc1561e11f36e184e7660d49f950792
C94 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\review_gate02.txt | a1cf209f7bf99ac9233cdd0c9490f50342cb0c41cef43b4b345d149f65fbad4f
N01 | nocode | 纸面核收结论及手算说明
```
