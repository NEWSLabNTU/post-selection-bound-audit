# 29L　WOMD 三格 A04 本机增量接线计划 [C1][C2]
Tier 1 - 资格、距离或去重范围接错会改变样本描述。本次可用人工数据独立核验 [C10][C12][C14][C16][C18]。
Action: none

## 1　第零步与范围 [C1][C2][C25]

29L 原单及其相邻回执和 28D、28D 续件、28E 派单与核收、28H 派单与两份交接共八对均核填时摘要及末行。C5142 是统筹本次补充点名的 Wayformer 原岗交接，未将其记为原 29L 正文声明。六件普通代码与原交接相符。沿第 07 版两技能与 v4，本机三格只用虚构输入。既有核验不重跑，旧件不改，未见与本次点名接口冲突的输入 [C1][C2][C3][C4][C5][C6][C7][C8][C10][C11][C12][C13][C14][C15][C16][C17][C18][C19][C20][C21][C22][C23][C25]。

## 2　事前手算 [C3][C4][C5][C24]

三格各五个虚构窗，去自车且未截断的对象数 14、31、32、45、65。锚速依次为 0、1/20、1/2、5 m/s 和缺失。三档加缺失为 2、1、1、1。严格低于 1/20 的近静止只有首窗。大于 31 的已知速度为 1/2、5，有效数 2，中位数 11/4，三档占比 0、1/2、1/2，缺速不进入占比。AutoBot 仅首窗不可换，NDPNet 前两窗不可换，Wayformer 第四窗为不完整非空动作，判未知，其余资格同 NDPNet。故全窗各 5，已核可换依次 4、3、2，近静止可换均为 0。未知和不可换分开。这里的槽数和合法对均为手例，不推出真实模型预算或资格 [C3][C4][C5][C7][C8][C10][C14][C24]。

自车先缺，末三帧横坐标依次 10、6、0。早时对象在原点但自车无效。锚前一帧有对象距当时自车 1、3、7、缺、11 并提前消失。锚点另一个对象距为 4、缺、10、缺、15，满槽时在槽外。故末距有效 3 缺 2，中位数 10，四阈值计数 0、1、2、3。历史最近有效 4 缺 1，中位数 5，阈值计数 1、2、3、4。各除各自有效数。首窗近静止末距 4、历史最近 1 [C3][C4][C12][C22][C24]。

## 3　首次专项验收 [C9][C24]

每行同用本目录 verify_womd29.py，摘要见 C24。每格原适配后以同一份内存沿原 report 和 increment 处理，再按原 choose 的已收状态取差集。核对数据流只到合成汇总，证据真假仍由原岗核。无真实数、凭据或原表输入 [C4][C5][C6][C7][C8][C9][C20][C22][C24]。

| 性质与执行脚本 | 正例及期望来源 | 单处违反 |
|---|---|---|
| 三格同源和手算距离 verify_womd29.py [C24] | 各格完整池及槽外距离、有效分母见第 2 节。独立核 24 个粗细计数向量与全窗支持 [C3][C4][C5][C24] | 各取异格增量代入原基表，拒 mixed-cell。跨格借批拒 scope [C9][C24] |
| 资格及池完整性 verify_womd29.py [C24] | Wayformer 缺一个菜单，仍保留同批已证窗，内部总计未知 1。资格有关 83 项待核，由两种可换支持 24 项、全窗和近静止各 1 项、三粗档各 13 项及计数 18 项合成。其余 61 项可独立交 [C6][C7][C8][C9][C20][C24] | 改纸样批号拒 way-crosswalk。缺全池凭据留 144 项缺口且无增量 [C8][C9][C24] |
| A32 识别与粗档速度余项 verify_womd29.py [C24] | 每格 144 个逻辑项。AutoBot 假设同源 24 个计数已交，另交 120 项。NDPNet 假设六个可换向量中 5 个已交、末档缺签收，待核 1 项，另交 138 项。计数加缺失已交不影响有效数、分位和占比 [C6][C9][C20][C24] | 跨格 A32 描述符拒 scope，套用到 Wayformer 拒 route。不得按形状或边际反推复用 [C6][C9][C24] |

脚本内先核八对文证及源码后再导入，同一 history_d1 实例，程序和脚本自身首尾核对。仅对本次新增组合留首证，文证工具按原设计处理 [C3][C8][C24][C25][C26]。

```claims
C1 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_PARALLEL_29L.md | 4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41
C2 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt | e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76
C3 | sha | T5\cl1329_keyan11\range_a04_28d_distance\history_d1.py | 7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281
C4 | sha | T5\cl1329_keyan11\range_a04_28d_distance\summary_d1.py | 98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36
C5 | sha | T5\cl1329_keyan11\range_a04_28e\counts_e.py | b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb
C6 | sha | T5\cl1329_keyan11\range_a04_28h\route_h.py | 88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44
C7 | sha | T5\cl1329_keyan11\range_a04_28h\adapt_h.py | 1694b8566fda7dbf14e332a495cb9397dcc681945098aa8abecc73971bb3a206
C8 | sha | T5\cl1328_wf_origin\range_a04_28h\wf_a04_28h.py | 4cdf17be269ff2457666b994b8e5a7ca7834b8198acef014954156e3931b6526
C9 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_womd\womd29.py | 658adb7e54536136c60b34085f613a45f94b1faf3b3b9ca8cd39276791f2776e
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md | d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt | 5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_DISTANCE_28D_01.md | bd4336b4092e134a61fb5512687f79da2f7a8b7f864d71959eeaf82218e3718b
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_DISTANCE_28D_01.txt | 8cf7dd912387ddc0e18156aaff4675508827da4fddba0b287a20fc7b5e382317
C14 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md | bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.txt | 74570f8737dd50f7b5297316418d0a5ba6ad38dd620e61bbb76a54946101e7a4
C16 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_A04_COUNTS_AND_VIEWS_28E.md | 3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218
C17 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_A04_COUNTS_AND_VIEWS_28E.txt | c9e2e209be32797443d20ea5cad65e22cd48bbffaad62172649c9a7aa2638b36
C18 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_RANGE_AND_SOURCES_28H.md | b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b
C19 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_RANGE_AND_SOURCES_28H.txt | 35b58e2f6c3aa321d1e44287dbb2dd91395e818e6ca4094aed22146761d7510f
C20 | sha | T5\cl1329_keyan11\range_a04_28h\HANDOFF_ROUTE_H.md | d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e
C21 | sha | T5\cl1329_keyan11\range_a04_28h\CLAIMS_HANDOFF_ROUTE_H.txt | b7cd74a498c106ae5bd4befc182a8512c9fa19dcb1eb24c544d941038ef9ca3c
C22 | sha | T5\cl1328_wf_origin\range_a04_28h\HANDOFF_A04_WF_WOMD_28H.md | bcf4dc21e69972436c452e7f8f5ade136849515c4213d800c3f41252e9f0bd0b
C23 | sha | T5\cl1328_wf_origin\range_a04_28h\CLAIMS_HANDOFF_A04_WF_WOMD_28H.txt | b087b805256f6a842501a7e54a4f72ca1602091e99f11da47c639884e68d5f12
C24 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_womd\verify_womd29.py | 33ccaf8176f6bc4ca22e75185e875372589d18f4bb26a36ce68565338149a774
C25 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C26 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
```
