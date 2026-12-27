# CL1208｜AutoBot 留出多对象准备验收和一次访问签字单草稿 [N01]
Tier 3 - A failed additional access can permanently lose the held-out comparison. No launch or retry authorised.
Action: none

科研（9） · 2026-12-14 21:13 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]
Review snapshot of the unchanged CL1183 package on 241. One reader covers all three seeds. HOLD for the owner's exploratory grouping request, the bounded retention decision, independent final review and signature. No reservations, labels, data queries or production writes. Paths in the table refer to the numbered source bindings below [C01][C03][C10][C36][C41][N01].

## 已核的交付

接收 CL1183 准备件，限工程准备。三份交付摘要及相邻 PASS 回执吻合。重核清单 206 项，其中 201 项按本地字节，5 项按已有 241 回显，后者中 4 项再与本机程序比对。未复读实际封存包或标签。Q1–3 依据 a1 检查和交付所记的每系统 500 窗、全 4817 窗单动作核对、参照复算，Q4 合成对照通过且零跳过。Q6 仅覆盖文件、形状、隔离探针等既有检查，未逐字节证明全部管道内容 [C10][C11][C12][C13][C16][C17][C18][C34][C35]。

已核五个有效合成情形各一次，旧五次在读取前拒绝。a2 成功。b2 故意改变 20261007 的 N6-C-med 点值，24 字段核对检出，退出 4，无主结果，按 Q5 通过。c2、d2 分别在主表封存后故障及三颗供体核对失败，均退出 4。e3 子进程一次故障并有可选步骤故障，主表和描述表均复现 a2，退出 0。共十份采证完整。未把旧失败删去或当作正式运行 [C01][C10][C14][C15][C34][C35]。

已核 Q10。edit04 在 a2 未过之后修改。严格版原样保留。reh/a2/root/RESULTS_DESCRIPTIVE.json 和 reh/e3/root/RESULTS_DESCRIPTIVE.json 各于偏移 101582 命中，左右均为数字。e3 复现同一张表。依负责人 20:26 裁定，两处为小数尾部数值巧合，任何一侧非数字均应停报。边界版三种正常植入各 86/86，两版对 27 份 SSH 回显副本均零命中。H5 组名词表每 50 行抽取，不能外推到全部日志和全部组名 [C10][C14][C20][C34][C35][N01]。

## 待签内容，当前禁止签发运行单

**先后次序已核**。CL1016 开发集在先。WOMD 的 CL1178 已于 12 月 14 日 13:08:50 台北时间 rc 0 退出，首尾记账均回读，采证完整。科研（8）CL1183 已收，主读数未定。此次访问必须在 WOMD 结果之后，不能为此重跑 WOMD 或替换任何旧结论 [C02][C03][C04][C05][C06][C07][C08][C09][C39]。

拟签范围。仅 241 GPU0，AutoBot 留出集一次追加访问，日志第 2 条，三颗共用一次读取生命周期。目的原文「第二次接标签，只用于多对象分析」。先保 S_k − N6 并报告 S_k − S，k 取 2、3、5，主表先封存。事后臂、安慰剂、多删除失败不重读。以下三项尚待负责人逐项确认 [C01][C03][C21][C22][C26][N01]。

- Q6 取代设计页第 43 行的具体存储安排。标签、逐帧误差和估计分数只在内存，前向子进程不接触标签。当前代码另存不含键名的每窗每臂平均误差 WINDOW_ERRORS_MAIN.npz，仅 241 私有根权限 600。请定是否保留这些标量。若不留必须改入口及封存清单后重审 [C01][C03][C10][C26][N01]。
- 可选全部动作原生 Top-1 误差默认关闭。a2 合成测得 75397390 字节、4.5 秒。打开可供后续证书使用，增加私有留存。建议保持关闭，分组分析用不到此文件。若要开启须更新配置与调用摘要 [C01][C10][C26][C31][C41][N01]。
- **事后提出的探索性分析**。施教授提出按输入场景复杂度分组观察单次换对象 S(F0) 与一次前向修正 N6(F0) 的差异。开发集先探索并锁定输入量、分档、估计单位、区间、空格处置与趋势读法，登记另签。留出侧分组先于看结果，只从这一次内存中的两臂误差聚合，不增加访问，不据此调整主结果。旧目的只涵盖多对象，须明确签署纳入这项单次替换分组的用途，并同步核准日志、读取器及放行单的目的文字。尚无最终组定义和实现，此草稿不能当作授权 [C01][C21][C22][C26][C27][C41][N01]。

访问前仍须完成上述定稿、核摘要及独立终审。按更新后的真实入口用合成标签完成受影响部分演练，重出走查与证据表。核原始 7b、封存、三系统共同键、配置及程序摘要，排除并发写账，确认旧第 1 条已闭，独占追加和回读安排就绪。正式环境、GPU0、内存和两个盘实测可用，原根未占用，签字与按摘要放行齐后才可启动服务器 tmux。现有两份表覆盖旧版，含未覆盖行 [C01][C21][C22][C23][C24][C25][C26][C27][C36][C40][C42][C43][N01]。

写下访问记录后任何失败或不明状态均停报，不再启动父进程或再读。24 项核对不过不出多对象结果。核验终态、隐私、两版 Q10 和日志第二条闭合，禁止导出逐窗明细 [C01][C14][C22][C25][C26][N01]。

负责人 ______　时间 ______　用途与两项留存选择 ______　开发集规则及补充登记摘要 ______　最终入口及两表摘要 ______　状态 **草稿，未授权，未预约** [N01]

```claims
C01 | sha | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\DISPATCH_CL1183_MULTIOBJ_HELDOUT_LABEL_FREE_PREP.md | 697fc48ce8a478c0bc860790f77d0abc9b285650ad746f1ce9129200b01b0374
C02 | sha | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\GATE_CL1183_MULTIOBJ_WOMD_RESULT.md | e6ddc557824272f98ebb88274ff140d60c9abb87e3a4f19a46cbbfc022ce1409
C03 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C04 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\DELIVERY_CL1178_MULTIOBJ_WOMD_FORMAL_RUN.md | 43266ac6611c17c1b4ca6de12a27fdc54f1ee0e8b94a1fdd1f43dd00aee619c8
C05 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\EXIT | ea320390106466de7c33ddac8d4f26a45c8983820546a55933189a90898782d2
C06 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\EVIDENCE_CHECK.txt | 855d7bf86147a7ead81b77d62ed42a1d3a5ffb38c7326c384d7b38f60d6d888b
C07 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\POST_EXIT.json | 32ffb978407fafec1c262a519783125c8c8938e9a471e4612f82b608fe8e976a
C08 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\F2_READBACK.txt | 30e312a3651f64f1dbfd719c0b3b92478774849a9baed428f2765be3b43b2b29
C09 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\F7_READBACK.txt | 437c60a2ec30a9f11f589ccc639b40a218f2265c0e36927e5a1a6885487b015e
C10 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\REPORT_CL1183_PREP_r2.md | 062cf5415cddb1591f61e74052fb26ebc0a8613b6c71cc96f2aa22f8b00ffa64
C11 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\CLAIMS_REPORT_CL1183_PREP_r2.txt | e9ecc0e46b82cd54b3f1b4b36feef6f416d3f694393e3c3d62103895998caddc
C12 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\SHA256_CL1183_PREP.txt | 8dfec75e0a57555487621aab146589c09bdd799f6b49c5d4a28d4076e2984f2e
C13 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ACCEPTANCE_PLAN_CL1183.md | af8fffbdde31423cc450ab5d867cd44c5a186ef24c74b5df23ec2ef668a98a70
C14 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\Q10_DUAL.txt | 627c3de7456b3d80b34d3bd10013ed6739e50789739cfba23559cf6c11db288e
C15 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\REH_STATUS.txt | 8dfc25c9f79e7be4a3fd87fca7aee5b027586c5b1ff72eb0e2dd157bcae3241c
C16 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\SUMMARY_a1.json | c4ea34986b093bfb429e77e344a8e49390309f8c688ddf75ee40c9a74234e796
C17 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\P2_WAIT.txt | 505395042a74bc8242e9af913d723800e43eb42de8d5c6b806b1ca4f6ecbe609
C18 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\P2B.txt | ea5901493af8c87cc0a5e40462be667b2215dc918b2d31a64530d5d5d4c67f54
C19 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\LOG_CASES.txt | 3f8751d63d8fb56dafd67f38054118a779e9161cf28932c183bdc7da81e41c33
C20 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\SSH_COPY_CHECK2.txt | c79cbd9c62dfad6218a4c2da460ade3ceed838c0f6d6f7c49a54b12cf8e2f65f
C21 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\launch\make_release.py | fd7ad97c1b71c82d41fde225a765b9ca1e97e603c25bc794fd7e4d99516ca85f
C22 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\launch\ho_access_log.py | 3d70a151270ed7031670d45c8c094c9d06b8b4d68839340826ab5df83b3fa57d
C23 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\launch_gen\call_formal.sh | 3afd9b878a1067a159bc531770738344cfb8888fa89736277a9bc4179f58bf0a
C24 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\launch_gen\ho_start_common.sh | f0f4c4fc2f8158e328155338205977de428966076bc4fd985bc0afdc5d38bf17
C25 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\launch_gen\ho_evidence.py | cc9102225492e3a145b7afbec5c1eca18001dc7ea387b46348d54650223c2b1c
C26 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_label.py | 73aee7e4b1a421a1a21fbfb54881e3a3ad3f57a2bce8e80c823e5ad7fbbebeb1
C27 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_reader.py | 1c86cd8ef89e1339a6270cdb56910468db3ab55a8bf2268c280e699bb912d85f
C28 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_common.py | f3d6c0d5fa915f66c881dd671d3697b759a699796f79b26f08870afe7603408b
C29 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_pool.py | 4e636438b52f54e2d13cbdb6b5f55745b5740126c45f73bb38092314f397a70f
C30 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_sandbox.sh | f232d4f50de76c2130aa4a156f3de8299e08842e51a702c0e1a0cc2d9334b116
C31 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\make_config.py | 712651fbbd5b8e3440601acf99884b848b6b9db979bea8869a8c51880d7d1aa8
C32 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\launch_gen2\call_a2.sh | eb6fd82847cbb5b8df221bf05f243ff82bc980b3d5b6f23a481315a7748660de
C33 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\launch\registered_real.json | 2436dd3fccbdf4ba80528bc1ac7e827292057875f71ab2c1c5729f2e71d0feb7
C34 | sha | T5\cl1208_multiobj_heldout_prelaunch\review_receipts.py | 20bc5fed0b85ea31608985115c2e38598188c6b9a2cdcf67aaef5846de63d211
C35 | sha | T5\cl1208_multiobj_heldout_prelaunch\review01.txt | b6ec8e23de0d5d12dfe2ab7345fb715c81ae80db6e2a77d6bac0bc6a557ec650
C36 | sha | T5\cl634_replay_case_e2\SKILLS\pre-launch-gate.md | 7547992648e6fe18053c54ddb4039ba8012a07c84c31984b2b6a8e5ce6ec6b74
C37 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_child.py | 3d58f6b58b725033baa2989f91cf5f6970fd6a254660a521fb5655407299025e
C38 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_core.py | cb7279aa0fae83d1271e92048dd74911dfe4994f01df1cfb88d89e20268b5cb0
C39 | sha | T5\cl1016_cl1005_dev_gate_and_ndp08_placement\GATE_CL1016_CL1005_DEV_AND_NDP08.md | c4fb617332fc8c35a346ad41b247185e216ef1f793549e20c6d990629d62dd0e
C40 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_SIGNED.md | 14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a
C41 | sha | T5\cl1209_autobot_complexity_inventory\INVENTORY_CL1209_AUTOBOT_COMPLEXITY_r2.md | 70f3b9b27bf81648b4ad49cc8d1e262e42b9431006372c84f83bbd38dfc23836
C42 | sha | T5\cl1208_multiobj_heldout_prelaunch\WALK_CL1208_HO_MULTI_20261214_r2.md | b1d084a3f0966d3c984bd3f9a8acbfe147c631a194b5a6b5055595196f8f270e
C43 | sha | T5\cl1208_multiobj_heldout_prelaunch\EVIDENCE_CL1208_HO_MULTI_20261214_r2.md | ab5511f567f65f1f8ed3903f4065392c3ddba6d1fa751ad1eca6a7fd9cc61343
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
