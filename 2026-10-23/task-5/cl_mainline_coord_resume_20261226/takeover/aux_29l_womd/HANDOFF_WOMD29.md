# 29L　WOMD 三格 A04 人工联调交接 [C1][C2]
Tier 1 - 增量去重与缺失归类影响最终表格。本件只验新增组合 [C9][C24][C27][C30]。
Action: none

## 1　第零步、范围与接法 [C1][C2][C25]

收到 29L 后核原单、相邻回执及本次指定的七组说明和回执。八对填时摘要及末行相符，六份源码与交接一致，未见同本机任务相抵的原证。Wayformer 交接是统筹另点名的补充，沿原停点。本机只做人工数据，未接站、取研究件、运行旧验收或调整权限 [C1][C2][C3][C4][C5][C6][C7][C8][C10][C11][C12][C13][C14][C15][C16][C17][C18][C19][C20][C21][C22][C23][C24][C27][C30][C31]。

原受托程序将 C3 至 C9 的目录放在同一导入环境，只用一个 history_d1 实例。逐格调用 `import womd29` 后的 `result = womd29.run(scope, proof, batch, offers)`。前两参数分别为 route_h.Scope 与 route_h.Proof。末参只放原岗独立核符的既收 route_h.Offer 元组，确无既收项给空元组，签收待查项保留待查描述符。不要将本轮计算冒作签收 [C3][C4][C5][C6][C7][C8][C9][C20][C24]。

AutoBot 与 NDPNet 传 adapt_h.Batch。Wayformer 传 `womd29.WayBatch(scope, paper_batch, evidence, frames, options)`，由原岗核定两套符号在同批的对应关系。函数依次做适配、以有效证据走 choose、对同一内存输入走 report 与 increment，最后只把尚需交付的完整项放入 add。reuse 标复用来源，pending、missing、gaps 分开读。原程序可在内部形成完整统计，输出不带逐窗身份。须由原岗另核真实顺序、主视图、历史全集、截断前对象池、速度来源、资格及签收。本件无实物加载和认证能力 [C3][C4][C5][C6][C7][C8][C9][C20][C22][C24]。

## 2　验收计划和首证 [C24][C27][C28][C29][C30]

脚本和手算计划先定，计划第 3 节逐项写明正反例及来源，文证工具先核 26 项。一次新组合首跑退出 0，输出共 250 处核对，含原件和自校验。正例分别调用 run 的两个内部步骤以核对汇总中间量，错批及缺证例另经公开入口。未另跑旧例 [C9][C24][C27][C28][C29][C30][C31]。

三格各五个合成窗，非自车对象数为 14、31、32、45、65。锚速按 0、0.05、0.5、5 米每秒和缺速构造。三档与缺速计数依次为 2、1、1、1。自车移动、对象提前消失、槽外近物及双方未同时有效均纳入手例。锚点末距与历史同帧最近距各自有效窗为 3 与 4，各自中位数为 10 与 5 米，阈值占比各用其有效数 [C3][C4][C24][C27][C30]。

人工菜单中的已证可换数依次为 4、3、2。Wayformer 另有一窗非空但不完整，保留未知，83 项待核，其余 61 项可交。全池缺证的独立例保留 144 项缺口，没有增量。错批、三种异格增量、异格 A32 描述符、Wayformer 错批号及误套 A32 共七项按预期拒绝 [C6][C7][C8][C9][C24][C27][C30]。

每格核 24 个计数向量。AutoBot 模拟已收 24 项，另交 120 项。NDPNet 模拟已收 5 项，待签 1 项，另交 138 项。Wayformer 沿原目录无 A32 路径。28D01 的 speed_bins_n+missing 与 valid+q+speed_bins_share 分开，计数已交仍补后者。三类交付状态互斥。上述仅为人工用例，不说明实格收件、可换数量或同源状态 [C4][C5][C6][C9][C12][C16][C20][C24][C27][C30]。

## 3　前提文件和命令底单 [C25][C31][C32][C33]

本专项 Codex 会话自首查至首跑的 11 条命令、退出状态和三条新建补丁目标见原底单。扫描原输出逐行注明前提、工具及所支撑节号，列出新建与重定向，命令头危险词命中 0。未作全机或其他分支扫描，未使用服务器命令，未见本次应有却缺的本机前提文件 [C25][C31][C32][C33]。

扫描外人工补列。两技能为本轮沿用的背景。第 3 节的工具为生成底单、扫描及文证程序，前提为底单与扫描首证。底单截止后本机仅核读本件程序、计划、回执、首证与纪律，新增底单、扫描、交接正文及相邻回执和记录。文证程序按自身设计核所列项，运行记录仅在本件 records 内保留。没有另外的研究输入或现场承诺 [C9][C24][C25][C26][C27][C28][C29][C30][C31][C32][C33]。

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
C27 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_womd\PLAN_WOMD29.md | 5f2f0149ea3f9ebf402565625b4ae128b509ec5bb2a3e0197a1c7ab3a5a1f0c7
C28 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_womd\CLAIMS_PLAN_WOMD29.txt | 596650cb75023db905bbf27b73fe658de2d2ed5ddcc53d78a3b2661a6cc04e02
C29 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_womd\records\plan_gate.txt | b5811602de004bb02a0059ae03948acb36acbe2925e67c810dc05ddca86a7676
C30 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_womd\records\verify_first.txt | 02e977868f9a2a4414c7c26295c4b56efd23768e467e2865f38f51667d062677
C31 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_womd\records\commands.json | 0c22790edddb0b3c2edd080ba1739b8c6f6c3893fb3dd908722e53355e6a2137
C32 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_womd\scan_womd.py | 408578ca2d4445583f6625d3de1406fa8a40b77aedca956500365bddce6150ab
C33 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_womd\records\scan_first.txt | 2891c8b63b962e2a325f59096958af1b1a84aa5966345e4ba57d847ef9ebf44c
```
