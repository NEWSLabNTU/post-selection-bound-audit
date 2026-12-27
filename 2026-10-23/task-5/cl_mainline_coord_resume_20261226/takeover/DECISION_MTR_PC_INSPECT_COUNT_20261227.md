# MTR WOMD 原岗发前停报的工程处置 [C13][C1640]

Tier 1 - 保留首拒，严格执行原账户独享条件。原第二版同趟、同口、同件、同顺序，不增加一次现场机会 [C1500][C1516][C1640][C1641]。
Action: none
台北 2026-12-27 17:32。研究规范第 07 版。此页只裁定本机发前附加检查。由原岗继续原单，首行先交。原单中点名的现场程序、唯一命令和全部审批条件保持原样 [C13][C27][C1640][C1641][C1642]。

## 事实与决定 [C1655][C1656]

- 原岗第零步核符。首次附加检查完整核过一百四十四项，原第 53 行以 None 为附加预期，程序实际返回已核对象数，首证在第 184 行停止。余下未占和在途等均未核，原检查记失败，独占已退回。按 A 停报处理，不适用原岗自行修正的 E [C1657][C1658][C1659][C1660]。
- 依据早已绑定的 accepted_pc.py 第 48 至 69 行，逐件先查路径、账户、所有者和权限项，命令退出、错误流与数量都有检查，返回 len(entries)。传单一路径必须返回一件。None 属本机外加判定与受审函数约定矛盾。实际入口按原权限函数异常拒绝。本裁定不把观测结果当作授权，不改权限策略、首行、余表、科学检查、任何受审程序或既定测试预期 [C1539][C1586][C1657][C1660][C1640]。
- 原岗另名建立一次本机发前复核。原第 53 行仍调用同一函数核同一父目录，返回值须为整数，严格等于传入的路径数，另核父目录确为目录。其余检查原样保留，前后摘要、差异及输出另存。保留原拒件。原批、此件和两个相邻凭据均须先核回。未占、独享、无冲突、无在途、无撤回等每项均通过方可依原正式单使用尚未执行的唯一命令。任一异常仍停报，禁止重发。不得因原稿的错误判定降低任何门槛 [C1640][C1641][C1657][C1658][C1659][C1660][C1539]。

本件与原命令的权限分开，前者没有新访问。收件后同一时段交回原岗独占。原始双流只归保管端，统筹按授权投影核收，速度停点不动 [C1640][C1500][C1516]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1500 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_S_CG_ONE_VISIT_20261227_r2.md | 8a34cd55e4d7b579a3ba48341664cd8ab76e2aae6522a3d3098b601dbc102cb2
C1516 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_SC_GIVEWAY_20261227.json | e819eeac0483b5a391a7606d438ba03cf63e25de1fd1e9908d55267ddba4fcf8
C1539 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\accepted_pc.py | 64df4de2c7cdc5190e0b9c0d1666fad1dd037dd7e2fe928522f985e96c26d811
C1586 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\visit_receive_resource.py | 7966af94f3120362b5ed223c524b6609c91256177cce1367c8471e52f3b7a1f4
C1640 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_SCG_VISIT_AUTH_20261227.md | bd00e9d00f65fca3f441344b26763ae52660715fe1c6c2ccf963b3b62f74061a
C1641 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_SCG_VISIT_AUTH_20261227.txt | 923af945158e9adf82fb173c64eeafacda31f266273273c6e2aad65e6c5988dc
C1642 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\sc27_issue_live.json | 583f5a14929e1797729742786516d49ffcdc3bd0f362baba314c31105033dbba
C1655 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\live_visit_zero.py | 544d32943823ba060b893a6e5e7ccdb29f4162461ed9ab503572979e64e3102c
C1656 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\live_visit_zero.txt | d511c83b694cd2b10037c4624a34740c97a1ed71dc1e2c9911637f6ed3e06560
C1657 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\live_visit_before.py | c8c2857a95328d1196e3f6e0cfa7f6c108dba4219936b7b896746745fad29be2
C1658 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\live_visit_before.txt | 4f5053a9a21cb300b06be44ceeb1120f40295d4efc56d574c4bd10b37124405f
C1659 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\live_inspect_evidence.py | 4077111f601d5fe2a695a98e907482ff067ae16606e4ceede4fb179f9d7abc98
C1660 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\live_inspect_evidence.txt | 08c0ee93e93b8d1c6697e61c3c239758741907913ef59489f07deb15b98acecc
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
```
