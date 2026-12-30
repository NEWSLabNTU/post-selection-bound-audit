# P09 原保管回执与监督合接　工程补正 [C6391][C6627][C6628]
Tier 1 - 两边独立验过的接点存在读取结束才会触发的口径差异，真实游标不启用 [C6554][C6629]。
Action: none
台北 2026-12-29 14:44。沿第七版两技能与 v4 全文，原单各自继续，先核第零步。本机只补原接口，先定验收与拒例。两岗在各自本机上单新目录下另开 access2，用普通程序、原行政凭据和自造数据。不得调数据、接站、取私件、启用真实凭据或拟合、封存。原版保留，旧验收不复跑 [C13][C27][C1800][C4038][C6389][C6391][C6392][C6482][C6627]。
1. joint_o.py 第 53 至 60 行要十一项，holder_o.py 第 200 至 217 行只返八项。原程序岗直接交十一项新版，沿同一对象、同一笔独立见证一次取账，分别按已核实的尝试与完成键序列求长度，另取独立见证所核的描述符身份，三项名为 attempts、lookups、generation。不得从监督期望倒填。第 95 行快照代号与第 159 至 163 行描述符身份分开。核两侧键序摘要规范，特别核换行、编码和类型。保留原独立来源、核对顺序及 audited 状态，原域最终行政记录和授权不扩 [C6470][C6475][C6554][C6629][C6630]。
2. CL812 独立岗仍按十一项逐项核，核后只记原八项。直接用对方实版 Port 的 close_receipt 与 audit_source 经本版监督的实际 _Port 接合，保留同一游标和对象，不用两个互相给预期的替身。原程序岗先交新版位置与摘要给统筹，统筹转给独立岗。独立岗先做手例和自身监督实装，交件即合，不等站点。核成功与漏项、错序、错代、重复取、关闭不实均在应有阶段处理。失败不得生成成功受理，不转下颗。无需重复两边各自已完成的旧例 [C6470][C6473][C6475][C6550][C6552][C6554][C6555][C6610][C6611][C6629][C6630]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C6389 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C6391 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_CG_real_29o.json | 39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760
C6392 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CG_DEV_PREP_AFTER_DECISION_29O.md | bb1cd75d1f713700acc92fcbd15bbfad0d10fc0116d24a8a607e86f068305833
C6470 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\cg_supervisor_o.py | dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d
C6473 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\launch_ready.py | 391a95bae8aeb1f44e6cd664db8fe697260d8298fc75eeec053f6d7a268f307e
C6475 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\reader_ready.py | 504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571
C6482 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_JOIN_P12_ADMISSION_29O.md | 941485d5b9cf1d1cd0bb1289a1d9fdc15f8cce89b130094b708f9514cb365005
C6550 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\HANDOFF_CG_READY_O.md | 607be209c5925f008a3129c68496cd4aa1fc8b9349858e09751e9aae0f07cef2
C6552 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\HANDOFF_CG_JOINT_29O.md | 045352bb7cff2fcbd2b7068070868c2ca0ffd9a526bfd2aadccc83d99e6e68a8
C6554 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\joint_o.py | 05610f013af74f518b23c064309ba51ab123f14826b5964120e6e9cb240a48d5
C6555 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\records\first.txt | 5a3774996d7e13efde85644dca0612bc476bb059446e9973c9d1ccc2e32930c3
C6610 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_cg_join_29o.py | 7ba7942344a838ed898f87313a6377a15a41721c45ac330fb01d44ae8baeaa0c
C6611 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_cg_join_29o.txt | 7d874550ed0c30f24a0123fc87cf89356d2c4b8760e026279a95e73d62beda60
C6627 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_PREP_LIVE_LINKS_29O.md | 71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d
C6628 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt | 3f67eee2372fb98f68883a1a0f93dbfbdde4d4eb7a7a9d0591bcbea83defd637
C6629 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\holder_o.py | cac6de2e5ac56bf08930ea42da10a857531d33332e2f53b3ced2825de74888b2
C6630 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\PORT_JOINT_O.md | ccd767276a81b19602d633fe224529cbddf1fc76985e9608fcfb5facea746f59
```
