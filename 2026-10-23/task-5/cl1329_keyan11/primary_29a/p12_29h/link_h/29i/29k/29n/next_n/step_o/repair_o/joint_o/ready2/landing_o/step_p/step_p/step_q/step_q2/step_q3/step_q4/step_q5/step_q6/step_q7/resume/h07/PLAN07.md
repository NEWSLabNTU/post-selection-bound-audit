# 29Q07 受托独核改号静核范围 [C9110][C9111]
Tier 1 - 只核改号和调用次序，原证、原岗权限及所有判据不变 [C7012][C9110]。
Action: none

## 第零步 [C9113][C9101]
30H 相邻回执已核，旧号专审不能移用，新号限本机受理前准备，前台先记开始再交监督，现有原证与理由未见具体冲突 [C9110][C9111][C9113][C9101][C9105][C9114]。
旧版 review7 按固定旧号验原署，第十三行必须绑定新号，另存改号件，原件不动 [C5265][C9103][C9115]。

## 验收计划 [C9118][C9110]
只用本目录 delta07.py 对照文字、字节和语法树，摘要按末栏，原输出 records/delta07.txt，不调用授权或业务函数，不重复演练 [C9118][C7012][C9110]。
- 只准标题及固定笔次由 06 换为 07，二者与原文逐字节比对，单换回旧笔次必须不符，长度和原署检查函数不变 [C5265][C9115][C9118][C9110]。
- 原加载处改用本件精确路径和摘要，单改为旧摘要必须不符，独核函数体保持一致，原接点静态编译通过 [C5359][C9115][C9116][C9118]。
- 前台次序按原受理程序及原装载表静读，列原行，既有起跑和退出不重验，不能由管理标记推断唯一原因 [C9110][C9105][C9114][C8876][C9118]。

## 前提文件 [C9118][C7012]
本轮原版、另版、加载行和检查程序为前提，命令、工具与新增行政件随交接底单补齐 [C5265][C9115][C9116][C9118][C7012]。

```claims
C5265 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\review7.py | fde0a8997ae9929d591ce6bc34cec0d740f55698850b3a0c866d84d47f476649
C5359 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\step_q8\bind8\join_live.py | 0d7983f5d63eef6ce9d90f4fd172fbe48f593d9ae239ea60bdcff66213ec8b6c
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C8876 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\foreground_29n.py | ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164
C9101 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\h07\records\zero07.txt | bb84acdaad71ac2f78079ee9b4bb2a9c08be53f80e1d5be3d829fa2f1584b033
C9103 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\h07\records\edge07.txt | 2aa4bb2665bcbb4c8b3818402288b80b185a242fefc6ec15ad58f53b978d208a
C9105 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\h07\records\chain07.txt | f59445d4535fa33e3ac1a6c59b7de1a4ef2001f40c583d79fa6386e43dfdcabc
C9110 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ND_AUTHORITY_30H.md | 9fa35504f01a4b782d90d84544bc7284000e9434d69e4f5d8f9805eee32af7ce
C9111 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ND_AUTHORITY_30H.txt | 2a0c756dc45e1a51f8bc91f61abff90757f79d902a3cf5ae6dc57e9fd02cfcc3
C9113 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\h07\records\zero_h07.txt | acfd5a08253cad6ece4953b6a99480f30ffcb24a0041f4a6d7005c8f9126aca1
C9114 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\h07\records\link07.txt | e691717113c468f77a960e09833f18d27800ab7041382de4df987a615f222f5c
C9115 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\h07\review7_07.py | 6091317fd7cf0ea82e16d261569e6fdf3ae4a3a33d3267ff207024b5af02d0f8
C9116 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\h07\BIND07.txt | 5d32a2b4fe6573bd97defd8065605d9a11831d87ee39f9efa0b27d5533549348
C9118 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\h07\delta07.py | d3dbf49166da85fa0aa9271d36bcaab1a12e4d912bd0a72fea704dde7e90c9e4
```
