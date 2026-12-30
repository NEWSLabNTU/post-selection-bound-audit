# 28I NW　Wayformer nuPlan 开发岗五项签收对应交接 [C201][C205]

Tier 1 - 若把生产放行、实现或邻列当作签收，会提前关闭缺证项。逐项核原批、覆盖及独立交接，缺证保持未知 [C201][C203][C215]。
Action: none
台北 2026-12-28 22:19。已交本机行政校验与五项交接表。点名行政件未提供新的原域独立签收。五行的实际移交人与交接号均未知。当前可按项接行政凭据，无需等其余行或再做实验 [C201][C203][C205][C215][C216][N01]。

## 0　第零步 [C201][C202]

核过本单、28H 核收及相邻回执、r11 第 29 行五项、本人本轮原答和纪律 v4。七件摘要与派发一致，两份旁证填时摘要和末行通过。另核本岗两份既有交接及其回执，未见与本轮理由矛盾的原据。沿第 07 版 research-core、research-analysis。只做本机工程和普通行政核对，保留 CL807 及其他旧停点 [C201][C202][C203][C204][C205][C206][C207][C208][C209][C210][C211][C213][C224][C225][C226]。

## 1　原据及下一笔接收 [C203][C205][C215]

[逐行交接表](scope_28i.tsv) 的归口取自 r11。28H 核收第 20 行保留开发噪声和 B4 的签收缺口，第 24–26 行限定 A04 适用范围。以下按原证分别接，不替原岗签收 [C203][C205][C208][C210][C215][N01]。

| 行 | 目前可证 | 按哪项先接 |
|---|---|---|
| N04 | 07 正幅见放行，尚无终收定位 | 开发生产岗交 07 正幅和 06、07、08 各自零幅终收。逐件封存覆盖只对已有签收另核，单项先到先核 [C205][C215] |
| N05 | 两序生产、普通转换、D2-B 均不足以证评分 | 开发评分岗按 N1、N1b 各四个原幅位及固定 U32 分开交。同幅的两个方法保持独立 [C203][C205][C215] |
| N06 | 两档和方案 C 见计划，专项签收未证 | 开发评分岗分别交 N2 两档重测、原赢家兑现和两个入向迁移参照，保留原方向 [C205][C215] |
| N12 | 第 5 项报告只证可接的两类行政状态。未确认具体持有人及已存列 | 统筹对接 B4 原持有人。先核原权限和既有纯汇总，只接同首选上界及原两上界之差的车日配对带各自签收。不重选、不补算 [C205][C210][C211][C212][C215] |
| A04 | 上轮已收本格虚构适配，未证真实同源。三格表一不抵本格 | 原历史与动作保管端分别交主视图、全窗和可换原序、截断前全池、纯历史、独立锚速含缺失、录制与车日、三颗菜单及资格的同批凭据 [C203][C205][C208][C209][C215] |

## 2　可调用的新增接点 [C212][C216]

[nw_receipts.py](nw_receipts.py) 的 reconcile(scope, expected, received) 每次只核一行。Scope 指定开发格、原批、版本、成员和覆盖基准，A04 同时固定主视图。expected 是独立原据投影的 Pin 元组，received 是已认证 Receipt 元组。按项对原义、覆盖、出具记录、交接、持有和签收对应。同一回执可明确覆盖多项。符号幅位和方向由原岗按原件映射，不在本机指定实际幅值或新方向 [C201][C205][C216][C217]。

- 未交、无凭据的项为 UNVERIFIED。已交项若不在独立预期中、重复、混批、换义或未认证，抛 Mismatch，不能据此认定原项目缺失。ADMIN_MATCH 只说明给定行政字段对应。本程序没有签发、认证来源、实读或评分功能 [C216][C217][C220]。
- N12 沿用 status5.compare 两个字段的行政状态。各状态须在同一已认证交接中绑定本列。未证、已证原具名汇总不含该列、已有列核符分别保留。无权时由原保管端直接报无权，不进入本口。未调旧入口，未把本机手例里的缺列当作真实结论 [C210][C212][C216][C220]。

## 3　验收计划、前提与扫描 [C217][C218][C222][C223]

[计划](plan_28i.tsv)列逐项来源、手造预期和单错。第 15 条先取[计划与脚本摘要](records/before_28i.txt)，第 16 条以 python -IBS -X utf8 执行 verify_28i.py 一次，实退 0。[原输出](records/verify_28i.txt)含三项入口身份检查、十八项分项和缺项比对、三十八项预列单错，共五十九项。前后摘要一致。仅用新造符号，不重复 28H 手例或旧检索 [C216][C217][C218][C219][C220][C221][C223]。

[底单](records/commands_28i.json)与[原扫描](records/audit_28i.txt)按节列前提、背景与工具。核 21 件和两项技能，覆盖本轮截点前 17 条本机命令、七次补丁及两件新增 Python 实现与验收脚本。所列破坏性及远端命令头未命中。截点后补底单、扫描、正文与相邻回执、摘要读取和原 v6 文证程序的 records/gate_28i.txt。未扫描解释器或绑定工具内部。无现场命令与读数。第 1 节未获项未另查目录、拒件、实物或受限记录，未改在办工作 [C201][C207][C214][C222][C223][C224][N01]。

SUPERSEDED-OK AUX_BOARD_20261228_r11.html 本次依 28I 指定版本逐行核交接，不主张是后续最新状态 [C201][C205]。

```claims
C201 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_28I.md | 545c7e658b59d579ca583bed67e24c4856bfd437b484f0f47519f9e633de35d7
C202 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_28I.txt | 6033627b9ab50031366808a267c5d776c710843f36be120eae1652221046c77c
C203 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_AUX_28H_r2.md | e387d046e643b515263bd5f7622bf96a6e66f66ab7a11a8e4fcb46eff3a6a899
C204 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_AUX_28H_r2.txt | ea42cc7232e3e47aa08c3c6d1a2e7a554d946a6d51f19ed463fc371c7291db50
C205 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_BOARD_20261228_r11.html | 42bced69bb4984845086581b01b7bc67cd8f6580cb637bb75166f995299aae42
C206 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_28i.json | 86636aace6cd0e95c5e64c4581c778e8724eac8490e4b810dfcf2b29fa299311
C207 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C208 | sha | T5\cl1331_wf_nuplan_142\range_a04_28h\HANDOFF_NW_A04_28H.md | 32ca4d46569749e6c93d8904412f723bafc20dc621be7600b4ed0c750e00c837
C209 | sha | T5\cl1331_wf_nuplan_142\range_a04_28h\CLAIMS_HANDOFF_NW_A04_28H.txt | 3518990535b7b69e121418a6ffb3cfb5d52423b3870755370628ac6c3b136a1b
C210 | sha | T5\cl1331_wf_nuplan_142\dev_summary5_pc_1228\REPORT_WF_DEV_EXISTING_SUMMARY5_PC_20261228.md | bcbc8d8d6ac57811f800dbb98fc698be21eb247d55d384d027224ebe9a7a757f
C211 | sha | T5\cl1331_wf_nuplan_142\dev_summary5_pc_1228\CLAIMS_REPORT_WF_DEV_EXISTING_SUMMARY5_PC_20261228.txt | c254cfff7f532e7a8c63e3eee843cbe5512c036d190b9cbd254b96e19939fe08
C212 | sha | T5\cl1331_wf_nuplan_142\dev_summary5_pc_1228\status5.py | c71d8a408abdfc9a11cf230d0976acda51a8aa8bdeac33dacc629c1c1f92b47f
C213 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C214 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C215 | sha | T5\cl1331_wf_nuplan_142\aux_28i\scope_28i.tsv | feabc8e7443b0a73e29ee56948f5deb68469831fce087edd848ba9059b0ed607
C216 | sha | T5\cl1331_wf_nuplan_142\aux_28i\nw_receipts.py | 45f756061cf1c8eb056d0f8bfdafad1290b16caf921daaa3a2f3ad7214acc5c6
C217 | sha | T5\cl1331_wf_nuplan_142\aux_28i\verify_28i.py | eba4662940328aaeeb038b5909a93696f9c123698db39bd55c42e50cc61755d1
C218 | sha | T5\cl1331_wf_nuplan_142\aux_28i\plan_28i.tsv | 80a4ad5a5c682645417f6a36b46749cac7d1cd7a81b099afdf42d118ecb640ff
C219 | sha | T5\cl1331_wf_nuplan_142\aux_28i\records\before_28i.txt | 4b924be71b25073c87ef3c5451152f703b1fb9ebbe4563df6c4c82f4007831d9
C220 | sha | T5\cl1331_wf_nuplan_142\aux_28i\records\verify_28i.txt | 9ec9352cdd9b65555e084d61fce26c775256f6fc36ca1c63440008d0351ce10b
C221 | sha | T5\cl1331_wf_nuplan_142\aux_28i\records\after_28i.txt | f98847d25d329cfa34f06d19af7c7c78a68cc58a3291d665313917580fbff811
C222 | sha | T5\cl1331_wf_nuplan_142\aux_28i\audit_28i.py | e9d84a1aa8855cb444b661ee10da760fa608f25b68b268a7fa421e279a13eb33
C223 | sha | T5\cl1331_wf_nuplan_142\aux_28i\records\commands_28i.json | e7eb7bb0768be76ca8a88ba6d5f5653d69322ae268ae3ac851a04225d3cbf0ba
C224 | sha | T5\cl1331_wf_nuplan_142\aux_28i\records\audit_28i.txt | 18545cc5db8fd26ca070a3ba0fe32a4ca5841bace5fb7d74d9affd9f14de9ebe
C225 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C226 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 只报原指定普通行政件中的已证范围。未知限于本次授权材料，不断言原域没有记录或原岗已经核收。
```
