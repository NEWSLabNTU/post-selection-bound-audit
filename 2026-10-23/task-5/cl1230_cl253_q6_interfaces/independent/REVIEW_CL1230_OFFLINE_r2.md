# CL1230 独立终审｜AutoBot 留出多对象离线 r2 与走查两表 [C01][C02][C04]
Tier 3 - 误放行会消耗追加机会并造成小格披露。退回受影响路径，保留原证据 [C03][N01]。
Action: none

2026-12-15 00:24 · T5\cl635_skills_release_active · v6 · research-core 与 research-analysis [C28][C29]

**结论　可单独征求 Q6 创建计次的准备口径，退补分组披露，暂缓正式签发。** 维持主比较、扩模型条件和既定期限。WALK r3 和 EVIDENCE r2 已明确限于离线准备，原件及报告回执均通过文档检查。未运行测试、连接服务器、查看真实输入、日志、凭据或受限产物。59 件的全表匹配采用协调方记录，本次重核文末所列依赖 [C01][C02][C03][C04][C05][C19][C23][C24][C25][C27][N01]。

## 退补项

1. **稀疏档可由同时输出的字段反推。** C03 第 30 行规定低于 30 窗或 5 日仅报覆盖。C06 第 103–136、142、150–152 行会隐藏该档，却保留全体 E 及另两档的贡献和权重。恰有一档缺失时，以全体 E 减另两档贡献得到它的贡献，再除以 1 减另两档权重得到它的原权重均值。C07 第 70–77、145–149 行的现成合成例正好只留高档 4 日，每日两个三窗录制段，每段一个高档窗。该例原权重均值等于档内均值。断言只查空位、覆盖和不报高减低，仍会通过 [C02][C03][C06][C07][C08][C26]。

   同理，若某档可见且有机会子格不足，C06 第 81–83、132–141 行仍输出 p 和 E，p 大于零时 E/p 恢复被隐藏的条件均值。建议保持原阈值和内部核算，输出前联查互补项，缺档时收回可解方程所需的贡献列，机会不足时联抑制 p 和能反推 p 的组成项。全体值已能从主表获得，单删分组页的全体列无效。更新 C01 第 18 行与 C02 第 17 行，沿用原稀疏例核对发布字段 [C01][C02][C03][C06][C07][C11][N01]。

2. **Q10 区分拒绝遍历与逐命中取证。** C15 第 22–36 行和 C16 证明两版在遍历前拒绝受限根。普通输出的严格版 check_run.py 第 48–64 行与 C17 第 48–68 行给计数；C06 第 181–207 行的逐命中记录只用于内存归档字节，拒绝时还会提前抛错。终版需指明普通文件沿用哪条取证路径，记录文件、偏移及两侧字符类别，不打印数字。既有植入与双侧判定保留，勿据两个计数自行放行 [C01][C02][C06][C07][C10][C15][C16][C17][C19][C27][N01]。

## 可采证据及剩余边界

- C12 第 19–64 行检查原序、锚点、槽与候选。C11 第 129–156、285–341 行保持一次父进程、24 字段核对先于主结果、分组在后。C06 第 38–76、155–179 行与 C20、C21、C22 支持按日及整录制配对、三系统同抽、总误差 S 减 N6。C07 第 117–144 行用同一合成表构造参考并改一字段，证实比较器与符号，未证明现场重现 [C01][C02][C06][C07][C08][C11][C12][C20][C21][C22]。
- C09 第 114–175 行拟分别预签计次建目录与独占建文件，每项操作前登记，写入字节摘要、长度、文件同步与未回读状态对外记录。闭合不明停报。C13–14 用模拟服务。正式入口另须实绑运行身份、签发、不可重放计次、可信日期和目录隔离。C10 第 24 行和 C11 第 363 行拒绝正式模式。先补上述差异和实机依赖，再按最终摘要复审两表、用途、前次闭合和签发依据。准备口径不授权执行 [C01][C02][C03][C04][C09][C10][C11][C13][C14][C18][C23][N01]。

```claims
C01 | sha | T5\cl1230_cl253_q6_interfaces\WALK_CL1230_HO_MULTI_20261215_r3.md | afb64ae2e4a435baf828bfed395b23da242d5dd5430370405db0f4b75d0359e0
C02 | sha | T5\cl1230_cl253_q6_interfaces\EVIDENCE_CL1230_HO_MULTI_20261215_r2.md | 3c650d05eedbbc75848ca074c37bc21725a546a3bb3864560b12dc587f756a4d
C03 | sha | T5\cl1225_owner_q6_and_boundary\DRAFT_CL1225_CL1208_Q6_AND_SCOPE.md | 9e342039cd208910345f6b08f4a67541b65c30adc82da0bace5ef6dab89c12c5
C04 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\REPORT_CL1230_INTERFACES_r2.md | 3c156f6e3f55aaf42a0e23549a094f49e89c125e10badf6b8d6771a14e783905
C05 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\CLAIMS_REPORT_CL1230_INTERFACES_r2.txt | c12d9066046e42e28a8e855aff2383522c14900a130e72615e3e65f18d251bf1
C06 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\scene.py | 0aaf694f5ae88bde00623a91009aab07beac94a3d644c7e54596a753df7cc029
C07 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\test_interfaces.py | 29b198318916fab16beea7acf167f9ee92203488c15ba320002a2aacf6e7d885
C08 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\test_interfaces_final.txt | 3ba9202579c019c5987e565f2725e8e61c8495b316109d5128b8a6436e0b3dad
C09 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\q6.py | f741ffb4decd0e3743911124003990aa1f95c2fc34247779dead60c464e215b6
C10 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\provider.py | 3ccf227659dead2468d8d2eda55770c843768fdd601a33f330885554bb51c44e
C11 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\ho_label.py | 18477c6943f43e0920560e24b26036877dc111dce8a6b4ba4bf4ad05c1254b54
C12 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\history.py | 82f8cb19096717fdbd76fe0414805d331f4a299b47f7ab642d9015d584ca002f
C13 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\test_q6.py | a76feff07ba5f73c9f33fa241847cbf6a16e141c52500959664b6828f5739002
C14 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\test_q6_final.txt | 4145c0c3416210321db839f25147a107e1623a79cb0e2b704622274b808217a2
C15 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\test_guards.py | e752591db47d99bc40699147f314efe4391dea99cda76586a1d1774710c4907e
C16 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\test_guards_final.txt | 6ae1120d87176a5fd5147fb1b30dcf442cb415d6ed6b781b075a603569c256c4
C17 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\check_run_2.py | 9dfe584a257a5fe9b4066f591b8063f69ecae8596830376f4a68ff29a8d0d444
C18 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\isolation.py | af72b376c4f4ab27f036905df46f58f79ece92cd54a1a85c0e0c8d67a5aea2b5
C19 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\BINDINGS_CL1230.txt | ce5e4916c9b15bc7eeebda1a47911a968dedd99b9fe77345fbfa7d9839b5cafe
C20 | sha | T5\cl965_heldout7b_apply_entry\exec2\day_bands.py | 6521c64708e3fb823219a240850ddc7092b1cb17dbfb247d829950d0b474b4e4
C21 | sha | T5\cl965_heldout7b_apply_entry\exec2\postlabel_analysis.py | 37b506e8b0ab35cc05bc891c8ccc9e63c1c6c31acbfc84f9a22a64d3a830e28e
C22 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_core.py | cb7279aa0fae83d1271e92048dd74911dfe4994f01df1cfb88d89e20268b5cb0
C23 | sha | T5\cl1220_multiobj_readiness_and_deployment\GATE_CL1220_READINESS.md | 6bf175153d7e7f836b141e018b8182b31928ad4964c9466538d0609701835a21
C24 | sha | T5\cl1230_cl253_q6_interfaces\CLAIMS_WALK_CL1230_HO_MULTI_20261215_r3.txt | 8ad1b8d5bfe27f50f96c50a1a453cc56fad0e00eb3be63d7a85596447258a70c
C25 | sha | T5\cl1230_cl253_q6_interfaces\CLAIMS_EVIDENCE_CL1230_HO_MULTI_20261215_r2.txt | ac79ffa04f9b0fa834409d38b5da0c14c46d9e2e38d00af1a579b90f7d3434b5
C26 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_stats.py | fce6020c672465f8592692543daaf175ab4d70bf2c1931b377fd9a768845f8f1
C27 | sha | T5\cl1230_cl253_q6_interfaces\DISPATCH_CL1230_CL253_r2.md | 505130695baddfbd2af12455eb8e87a006b634d8a03ef8ccd93b74160818aeed
C28 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C29 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Review scope and recommendations. No permission to launch.
```
