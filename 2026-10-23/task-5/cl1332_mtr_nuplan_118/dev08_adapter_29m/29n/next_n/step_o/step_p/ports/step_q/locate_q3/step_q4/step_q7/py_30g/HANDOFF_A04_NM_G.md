# A04　MTR nuPlan 开发格原接法与最小来源 [C5500][C5501][C5601]
Tier 1 - 本格原保管岗交统筹，限本机既有普通软件及行政交接。仅给原调用，不开输入 [C5600][C5603][C5658]。
Action: none
台北 2026-12-30 12:44。本格已有完整调用。现持 a04_held_e.tsv 第九行在 28D01 基表和 28E 增量两栏均为本批未附，另无可独立核回的本批数值。不能登记成只缺增量。此处只说明所交批次，其他持有人是否已收未定 [C8438][C5605][C5606][C5665][C5602]。

## 第 0 步与原分工 [C5502][C5503][C5604]
沿第 07 版 research-core、research-analysis 及 v4。相邻回执先核存在、原摘要、末行 PASS、填时绑定和正文。派发第四项和本会话订正限定 118 开发格。既有八格接法中本格用三元组，和原适配器相符。交件表与基表增量均待原证的说明相符。只复用了方法和已有引证，未发现与本项理由矛盾的文件或状态 [C7012][C7013][C5028][C5500][C5501][C5502][C5503][C5600][C5601][C5604][C8446][C8447][C8448][C8449][C8277][C8278][C5518][C5519][C5605][C5607][C5610][C5629]。

## 1　原保管进程内的最短调用 [C5520][C5521][C5530]
1. 用原目录 bind_q7.py 的 from bind_q7 import bind。先按原 route_h.Scope 分别核 target、source 的 domain=nuPlan_dev、model=MTR、batch、view、order、pool。两者须相同，主视图取原登记。proof 用独立 route_h.Proof，ordered、main_view、all_windows、full_pool、history_only 五项是原窗级归约前提。anchor_source、legal_basis 分开控制相关字段。保留同一个 history_d1 模块实例 [C5608][C5611][C5612][C5615][C5616][C5617][C5618][C5619][C5671][C5672][C5673][C5678]。
2. 先用 p = bind(target, source, proof)。若主张复用已有字段，改传 bind(target, source, proof, offers=offers, reused=prior, status=status)，并带同格同批凭证。已有原表用 out = p.prior(base=base, increment=increment)，缺哪项就不传该项，不取窗。此路只核交进来的既存物 [C5608][C5609][C5679][C5684][C5664][C5627]。
3. 已持适配原返回，直接 out = p.returned(original, triple)。original 是独立签收的 history_d1.Contract，不得从 triple 拆回自证。若仅持已获准的同批原投影，才由原 nm28h.adapt_nm(origin, days, histories, replacements) 给 triple。此处用开发格 tuple 分支，无需另建读取器或走 WOMD 原生入口 [C5607][C5610][C5611][C5613][C5614][C5628][C5629][C5654][C5675][C5676][C5677][C5680]。
4. 若已持完整原基表而只缺增量，传 p.returned(original, triple, base=base)，base 用原字典。原 bridge_q5.summarize 按缺项接 summary_d1.report、counts_e.increment 和 check_cell_q.check_cell，已供层不重算。对象数取截断前非自车实数，按开发格原口径交叉计数及核原边际。原批内核全窗、可换和历史范围，只出获准汇总 [C5524][C5525][C5526][C5527][C5621][C5622][C5623][C5624][C5625][C5626][C5627][C5674][C5682][C5660][C5662][C5659]。

## 2　向原保管方要的最小缺件 [C5657][C5653][C5601]
- 优先收已获准的本格原基表、原计数增量和独立签收。若没有两表而有符合上节的原返回和独立 Contract，直接复用。两者都未能在本批文证中核实。以下只在缺原返回时列为来源需求，不据此另读历史 [C5605][C5606][C5607][C5609][C5657][C5603]。
- 原构建岗给 origin，含全选构建原序、批与主视图、录制、锚时、ego 及窗身份、逐窗输入和历史分片两项绑定，含原槽和槽外身份、截断前完整名单与计数。原缓存索引保管岗给 days，须同批同键同序的 recording_id 与 vehicle_day 独立关联，不用记录名推断。不能用同总数或另排序替代 [C5512][C5513][C5630][C5631][C5632][C5635][C5636][C5637][C5638][C5649][C5650][C5683][C5685]。
- 118 历史保管端须给已分离的 histories。原槽和槽外逐对象各自布尔掩码、平面位置，自车另有航向正余弦。原轴为含锚点二十一格、每格一百毫秒，保留缺口。锚速只用原生 ego_speed_t0_mps，缺失为 None。无独立依据就不能补算速度。不开混存件，不补帧 [C5633][C5639][C5640][C5641][C5642][C5643][C5644][C5651][C5655][C5681]。
- 本模型原动作保管端给逐窗 replacements，沿原 enumerate_actions 与 check_identity 的实际替换对、下标和紧排后身份。已核空集、已核非空和未知分开。无证明时保留窗位，bound_pairs、edits 同为 None。共用入口遇未知菜单会保留资格缺口，速度证和资格证各有依赖，不把未知作不可换或把其他模型结果移入本格 [C5634][C5645][C5646][C5647][C5648][C5652][C5656][C5620][C5661][C5663]。

## 3　验收计划、前提文件和扫描 [C5818][C5819]
原调用已能直接表达本格要求，未改方法、程序、预期或新设试验。沿原件所载合成验收和原调用签收，本次只核普通原件和调用关系。source_nm_g、routes_nm_g、nm_input_g 各脚本和 records 的同名文本为核对及逐行输出。原依据包括 28D、28H、28I、28J 行政交接，当前点名共用接法与本格一行。没有校验真实覆盖或任何研究数值，未运行原适配器、归约、预测或评分 [C5510][C5511][C5512][C5513][C5514][C5515][C5516][C5517][C5518][C5519][C5528][C5529][C5530][C5531][C5532][C5666][C5667][C5670][C5603]。
**工程首错单列**　本机 V8 显示助手的第一个表达式有一个多余右括号，编译即止。会话原始错误见扫描第 124 行，另附首次显示文本、原脚本、只印原值的诊断及输出、原因、另版和单字符差异。仅对相同已存文本再显示一次，原五段及长度不变，另版前后摘要一致。此错未发出系统命令，不影响任何原核查和输入 [C5927][C5533][C5534][C5535][C5536][C5668][C5537][C5538][C5539][C5669][C5540][C5945]。
附 records/scan_env_nm_h.txt 原样。来源为本会话 Codex 记录第 36085 至 36409 行，前段派单与首次核回接 records/scan_kg.txt。此次并行两项在同一底单内逐行标前提、背景和工具。五十二条命令、四十二次调用、十八次编辑，分类可交叠，未解析零。命中为先前记录引述和扫描文字。本格没有 SSH 调用，也未见破坏性动作。扫描后手补扫描器本身、两份交接的生成、门与回执及摘要回读。原门按设计读取引用和自身依赖，扫描不覆盖系统全局。缺件按交件表明列，不作目录不存在的推断 [C5045][C5193][C5028][C5818][C5819][C5925][C5926][C5940][C5941][C5942][C5949][C5928][C5605]。

SUPERSEDED-OK AUX_PRODUCE_30G.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C5500]。
SUPERSEDED-OK CLAIMS_AUX_PRODUCE_30G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5501]。
SUPERSEDED-OK a04_held_e.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C8438]。
SUPERSEDED-OK zero_a04_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5502]。
SUPERSEDED-OK zero_a04_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5503]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK mandate_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5028]。
SUPERSEDED-OK DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8446]。
SUPERSEDED-OK CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8447]。
SUPERSEDED-OK DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8448]。
SUPERSEDED-OK CLAIMS_DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8449]。
SUPERSEDED-OK HANDOFF_A04_29Q7.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8277]。
SUPERSEDED-OK CLAIMS_HANDOFF_A04_29Q7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8278]。
SUPERSEDED-OK HANDOFF_NM_A04_28H.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C5518]。
SUPERSEDED-OK CLAIMS_HANDOFF_NM_A04_28H.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5519]。
SUPERSEDED-OK bind_q7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5520]。
SUPERSEDED-OK calls_q7.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C5521]。
SUPERSEDED-OK nm28h.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5530]。
SUPERSEDED-OK bridge_q5.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5524]。
SUPERSEDED-OK check_cell_q.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5525]。
SUPERSEDED-OK counts_e.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5526]。
SUPERSEDED-OK summary_d1.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5527]。
SUPERSEDED-OK HANDOFF_NM_A04_28D.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C5512]。
SUPERSEDED-OK CLAIMS_HANDOFF_NM_A04_28D.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5513]。
SUPERSEDED-OK scan_env_nm_h.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5818]。
SUPERSEDED-OK scan_env_nm_h.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5819]。
SUPERSEDED-OK source_nm_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5510]。
SUPERSEDED-OK source_nm_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5511]。
SUPERSEDED-OK HANDOFF_NM_28I.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C5514]。
SUPERSEDED-OK CLAIMS_HANDOFF_NM_28I.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5515]。
SUPERSEDED-OK HANDOFF_NM_28J.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C5516]。
SUPERSEDED-OK CLAIMS_HANDOFF_NM_28J.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5517]。
SUPERSEDED-OK routes_nm_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5528]。
SUPERSEDED-OK routes_nm_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5529]。
SUPERSEDED-OK nm_input_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5531]。
SUPERSEDED-OK nm_input_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5532]。
SUPERSEDED-OK display_nm_original.js 只引用本单指定原版及其对应角色，旧许可不沿用 [C5533]。
SUPERSEDED-OK display_nm_first.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5534]。
SUPERSEDED-OK diag_display_nm.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5535]。
SUPERSEDED-OK diag_display_nm.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5536]。
SUPERSEDED-OK display_nm_reason.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5537]。
SUPERSEDED-OK display_nm_r2.js 只引用本单指定原版及其对应角色，旧许可不沿用 [C5538]。
SUPERSEDED-OK display_nm.diff 只引用本单指定原版及其对应角色，旧许可不沿用 [C5539]。
SUPERSEDED-OK display_nm_r2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5540]。
SUPERSEDED-OK scan_kg.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5045]。

```claims
C5500 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_PRODUCE_30G.md | 5d172ca573dbc1c7c14170ffbf7a356df3fed799c2f9ec563368c926419157d2
C5501 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_AUX_PRODUCE_30G.txt | 2a5df3c665901e83827e9af412ed010c97eed5dc6beb7fed3c61b53d155bf008
C5601 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\mandate_g.txt | 3 | contains "最小来源"
C5600 | line | T5\cl_mainline_coord_resume_20261226\takeover\AUX_PRODUCE_30G.md | 8 | contains "原返回到完整汇总"
C5603 | line | T5\cl_mainline_coord_resume_20261226\takeover\AUX_PRODUCE_30G.md | 9 | contains "不增加接站"
C5658 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md | 16 | contains "MTR nuPlan 118"
C8438 | sha | T5\cl1329_keyan11\direct_30e\records\a04_held_e.tsv | b971cc7bb6c31a5b624cf103d04a63e6d5e0ee39003ed06aab9d4521f9c2f5ca
C5605 | line | T5\cl1329_keyan11\direct_30e\records\a04_held_e.tsv | 9 | contains "本批无可核回件"
C5606 | line | T5\cl1329_keyan11\direct_30e\records\a04_held_e.tsv | 1 | contains "28D01"
C5665 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\source_nm_g.txt | 326 | contains "本批交件未附"
C5602 | line | T5\cl_mainline_coord_resume_20261226\takeover\AUX_PRODUCE_30G.md | 5 | contains "缺完整基表"
C5502 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\zero_a04_g.py | 9467ae7ef9b9f9deab21559ef4a7a26c2d11b51a958414eb80363a0d517b8af6
C5503 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_a04_g.txt | db6f441add83bf2de94e4a1387fe1c1191e25c8eb16a6f12eb9770a255143b86
C5604 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_a04_g.txt | 4 | contains "RESULT: PASS"
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C5028 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\mandate_g.txt | 2bd6ac6b3468c275abce2876895e134df47699d92c1723a32623191013125b46
C8446 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md | d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c
C8447 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt | 5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3
C8448 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md | bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f
C8449 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.txt | 74570f8737dd50f7b5297316418d0a5ba6ad38dd620e61bbb76a54946101e7a4
C8277 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\step_q7\HANDOFF_A04_29Q7.md | 9ea34013d067bc965d869410a2b979319653b461bc471524d47a8b84c97c6dd7
C8278 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\step_q7\CLAIMS_HANDOFF_A04_29Q7.txt | 8608eee1d7284f83538d9e1738a4bfe1e4eaf67ca5d306d79d10e0ae8913ebff
C5518 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\HANDOFF_NM_A04_28H.md | 657ba6e3fe52fb624e9f55669cd15e4f461a09d65eafe79aec1c7a32c795d54f
C5519 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\CLAIMS_HANDOFF_NM_A04_28H.txt | f192fd39d606b3aadb1eb6fe98d47084a9f6e61fa8b51bbe42cc7c06dc54f630
C5607 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\step_q7\HANDOFF_A04_29Q7.md | 23 | contains "adapt_nm tuple"
C5610 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\step_q7\calls_q7.tsv | 9 | contains "p.returned(original, triple)"
C5629 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 227 | contains "H.Contract"
C5520 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\step_q7\bind_q7.py | fef8a907d03e51ee61a4299891c77f603e5d85fc422861e83160c2c43dd72298
C5521 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\step_q7\calls_q7.tsv | ceb4505a4b541b38c4aae57e28acb47e45518209d9ebefedc9ad18feb2125b43
C5530 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 77cc4168d05914e628e412172f48a3144bd5860008f6aa9b5b075e0eb96c708a
C5608 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\step_q7\HANDOFF_A04_29Q7.md | 10 | contains "p = bind(target, source, proof)"
C5611 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\step_q7\bind_q7.py | 20 | contains "nuPlan_dev"
C5612 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\step_q7\bind_q7.py | 169 | contains "source==target"
C5615 | line | T5\cl1329_keyan11\range_a04_28h\route_h.py | 16 | contains "class Scope"
C5616 | line | T5\cl1329_keyan11\range_a04_28h\route_h.py | 25 | contains "class Proof"
C5617 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\bridge_q5.py | 124 | contains "history_only"
C5618 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\bridge_q5.py | 155 | contains "anchor_source"
C5619 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\bridge_q5.py | 156 | contains "legal_basis"
C5671 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\step_q7\bind_q7.py | 49 | contains "sys.path"
C5672 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\step_q7\bind_q7.py | 53 | contains "module-location"
C5673 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 8 | contains "import history_d1"
C5678 | line | T5\cl1329_keyan11\range_a04_28h\route_h.py | 61 | contains "no inferred default"
C5609 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\step_q7\HANDOFF_A04_29Q7.md | 12 | contains "p.prior(base=base, increment=increment)"
C5679 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\step_q7\bind_q7.py | 86 | contains "def prior"
C5684 | line | T5\cl1329_keyan11\range_a04_28h\route_h.py | 141 | contains "o.scope==target"
C5664 | line | T5\cl1329_keyan11\range_a04_28h\route_h.py | 149 | contains "independent-receipt"
C5627 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\check_cell_q.py | 435 | contains "def check_cell"
C5613 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\step_q7\bind_q7.py | 115 | contains "copying or unwrapping packet"
C5614 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\step_q7\bind_q7.py | 147 | contains "inputs[0]==original"
C5628 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 189 | contains "def adapt_nm"
C5654 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\HANDOFF_NM_A04_28H.md | 17 | contains "adapt_nm"
C5675 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\bridge_q5.py | 147 | contains "original-order"
C5676 | line | T5\cl1329_keyan11\range_a04_28d_distance\history_d1.py | 33 | contains "class Contract"
C5677 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\bridge_q5.py | 137 | contains "c==original"
C5680 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\step_q7\bind_q7.py | 113 | contains "def returned"
C5524 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\bridge_q5.py | 7cf7d4777c28f25a28c0b111eeea27ac6bf22680d17d43355093043df948fad3
C5525 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\check_cell_q.py | 120ae3060f65f40ff349d9ee3589ce802cb2e0f3f8c03ad17ac359956429afc1
C5526 | sha | T5\cl1329_keyan11\range_a04_28e\counts_e.py | b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb
C5527 | sha | T5\cl1329_keyan11\range_a04_28d_distance\summary_d1.py | 98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36
C5621 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\bridge_q5.py | 242 | contains "report(*inputs)"
C5622 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\bridge_q5.py | 245 | contains "intact-base"
C5623 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\bridge_q5.py | 246 | contains "increment(*inputs,base)"
C5624 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\bridge_q5.py | 247 | contains "_backend.check"
C5625 | line | T5\cl1329_keyan11\range_a04_28d_distance\summary_d1.py | 57 | contains "def report"
C5626 | line | T5\cl1329_keyan11\range_a04_28e\counts_e.py | 26 | contains "def increment"
C5674 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\bridge_q5.py | 272 | contains "modules[26].check_cell"
C5682 | line | T5\cl1329_keyan11\range_a04_28e\counts_e.py | 85 | contains "old-marginal"
C5660 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md | 11 | contains "以实际对象数交叉车速"
C5662 | line | T5\cl1329_keyan11\range_a04_28h\route_h.py | 116 | contains "counts.actual"
C5659 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md | 22 | contains "缺失不能补零"
C5657 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\HANDOFF_NM_A04_28H.md | 22 | contains "真正前件"
C5653 | line | T5\cl1332_mtr_nuplan_118\range_a04_28d\HANDOFF_NM_A04_28D.md | 33 | contains "统筹衔接"
C5512 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28d\HANDOFF_NM_A04_28D.md | ccc84ef1a9a05135eec8bc3f0b27d7c0c3c50124b83084bda1e4ea4052a14577
C5513 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28d\CLAIMS_HANDOFF_NM_A04_28D.txt | a3b9052fd12fb93e278e7d049b87108ac01b8ddba951bd6b8b8164b7a0a1e078
C5630 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 20 | contains "class Build"
C5631 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 34 | contains "class Origin"
C5632 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 46 | contains "class CacheDay"
C5635 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 112 | contains "utf-8"
C5636 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 118 | contains "history_valid"
C5637 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 220 | contains "row.key == k"
C5638 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 221 | contains "day-proof"
C5649 | line | T5\cl1332_mtr_nuplan_118\range_a04_28d\HANDOFF_NM_A04_28D.md | 15 | contains "recording_id"
C5650 | line | T5\cl1332_mtr_nuplan_118\range_a04_28d\HANDOFF_NM_A04_28D.md | 17 | contains "vehicle_day"
C5683 | line | T5\cl1332_mtr_nuplan_118\range_a04_28d\HANDOFF_NM_A04_28D.md | 28 | contains "核对 n_slots"
C5685 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\HANDOFF_NM_A04_28H.md | 18 | contains "独立缓存索引"
C5633 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 61 | contains "class History"
C5639 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 153 | contains "input-binding"
C5640 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 90 | contains "-2000"
C5641 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 56 | contains "33,34"
C5642 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 131 | contains "bool"
C5643 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 158 | contains "pose = tracks.pop"
C5644 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 160 | contains "ego_speed_t0_mps"
C5651 | line | T5\cl1332_mtr_nuplan_118\range_a04_28d\HANDOFF_NM_A04_28D.md | 21 | contains "物理分开"
C5655 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\HANDOFF_NM_A04_28H.md | 19 | contains "100 毫秒"
C5681 | line | T5\cl1332_mtr_nuplan_118\range_a04_28d\HANDOFF_NM_A04_28D.md | 23 | contains "ego_speed_t0_mps"
C5634 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 80 | contains "class Replacements"
C5645 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 169 | contains "bound_pairs is None"
C5646 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 183 | contains "R-post"
C5647 | line | T5\cl1329_keyan11\range_a04_28d_distance\history_d1.py | 146 | contains "legal is None"
C5648 | line | T5\cl1329_keyan11\range_a04_28d_distance\history_d1.py | 150 | contains "if m.legal else"
C5652 | line | T5\cl1332_mtr_nuplan_118\range_a04_28d\HANDOFF_NM_A04_28D.md | 29 | contains "enumerate_actions"
C5656 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\HANDOFF_NM_A04_28H.md | 20 | contains "两处 None"
C5620 | line | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\bridge_q5.py | 236 | contains "legal_basis=False"
C5661 | line | T5\cl1329_keyan11\range_a04_28h\route_h.py | 113 | contains "anchor_source"
C5663 | line | T5\cl1329_keyan11\range_a04_28h\route_h.py | 91 | contains "pool_x_status"
C5818 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\scan_env_nm_h.py | 954ea2242eaf2c7d2eb89026ec0e03dc80ec277720f268956f5b1eecb054e292
C5819 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_env_nm_h.txt | 4f984612de8115db62be522bf64914d6bc630b6aaab0641a6fa6ca6290aa826b
C5510 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\source_nm_g.py | 21e2b66647c6339eedb785df55188e2a55a068e934ad1997148bc799ee4e303e
C5511 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\source_nm_g.txt | 05307ce4d18e7ea05e74ef1dc4afbc3cc47bb2b58b53f615115811de7639ffeb
C5514 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\HANDOFF_NM_28I.md | 737affec66fe6162ca03c54a1191872e478c7850b4b5868bd01a069a773b34f9
C5515 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\CLAIMS_HANDOFF_NM_28I.txt | ff3f8be598529b3c78aca1df4f6e9ccd1f3efa13ed45cc29e2da9fd8afe1630e
C5516 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\HANDOFF_NM_28J.md | d6f334a286b180d2d0b50cc809ea6928dca0919c50b6a72a03c45df7daea71cf
C5517 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\CLAIMS_HANDOFF_NM_28J.txt | 50e971e27807193ad5fcbb0e87bc9def516df3b8906970b293958a02901ade5d
C5528 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\routes_nm_g.py | 27ccdddeefe78d688b20483ff3aa0985c737b5b3279ce56a620b104503b512ab
C5529 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\routes_nm_g.txt | ae816cc61fd79c2ea563963ee576cfd3d0bb6e834f18accaca195ab11968b36f
C5531 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\nm_input_g.py | 9e88b337148a8c2de34e26e7d207eda5c5a234129e18c90b958e4b91c12df2b2
C5532 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\nm_input_g.txt | fd73d79cfbce176e8beefd3b11bdb49d3106c8e4cfc83334d56822d41e56c182
C5666 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\routes_nm_g.txt | 966 | contains "No original objects"
C5667 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\nm_input_g.txt | 231 | contains "without import"
C5670 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\HANDOFF_NM_A04_28H.md | 7 | contains "35 个单错拒绝"
C5927 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_env_nm_h.txt | 124 | contains "DISPLAY_FIRST 36323"
C5533 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\display_nm_original.js | 96dbd26002278a1fa48b86f2af674d6b3bfdbbec8798aa16b3d626a7f76409cc
C5534 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\display_nm_first.txt | 2c3e3db7e952ab7edd0b25b141258b218073f1e1666862b7a63070624ee1f12c
C5535 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\diag_display_nm.py | 785d4c530e82e1adc93c4add5341e2041757c0d22c4d9c257ea9da6b96490f1c
C5536 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_display_nm.txt | b5be380672f65cfc6029483bccc7fdf608e2a2b13724213717e7097c86d96759
C5668 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_display_nm.txt | 7 | contains "Unmatched"
C5537 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\display_nm_reason.txt | 37ea1cce21b8c0a65de7d96920af8e0c40591aac534b453e96d91a88296c40f6
C5538 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\display_nm_r2.js | 948e7b7b704477303a3f0886a3fc249f68eb41ed14662e93841abd0fcbee99d5
C5539 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\display_nm.diff | fbb092ddec8461cfaef5348721b8d34ddde74aca459ecb84ccc78052802406ff
C5669 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\display_nm.diff | 3 | contains "@@ -1 +1 @@"
C5540 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\display_nm_r2.txt | 8a94bd7b11ec85e5a9eeb27b56b054482a0e4abb4bae07cf7b21f928f2e42e50
C5945 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_env_nm_h.txt | 109 | contains "display_nm_r2.js"
C5045 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_kg.txt | 5cd513815d8118c653460d7ad321446b1228319365472754ae39056cae6c2dcb
C5193 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_kg.txt | 217 | contains "SUMMARY 35444 36084"
C5925 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_env_nm_h.txt | 119 | contains "SUMMARY 36085 36409"
C5926 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_env_nm_h.txt | 120 | contains "FLAG lexical occurrences only"
C5940 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_env_nm_h.txt | 8 | contains "36098 SSH"
C5941 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_env_nm_h.txt | 113 | contains "36400 SSH"
C5942 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_env_nm_h.txt | 117 | contains "36408 SSH"
C5949 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_env_nm_h.txt | 122 | contains "SSH scope no new site call"
C5928 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_env_nm_h.txt | 251 | contains "SCOPE end 36409"
```
