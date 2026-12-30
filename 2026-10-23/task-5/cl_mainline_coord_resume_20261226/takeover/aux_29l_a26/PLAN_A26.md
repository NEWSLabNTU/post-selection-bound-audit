# 29L　AutoBot 原 H 两组入场和配对分母验收计划 [C1][C2]
Tier 1 - 分组错位或错分母会改变两组差的读法。可在本机另做合成复核 [C3][C5]。
Action: none

29C 原件、相邻回执、填时摘要和末行已查，第零步随脚本再记录。按第 07 版两技能与 v4 办理。本次限内存合成和静读普通程序，不动旧件、原入口或实物。旧 H 的共同组来自四格逐窗交集，旧其余组按整列比较。旧说明给出与小层同集的出处，现场绑定不在本次范围 [C1][C2][C3][C4][C5][C6][C7]。

每行同用本目录 verify_a26.py，源与 SHA-256 见 C16。原 28J 至 28K 已有单组手例、批轴与缺列分支，不重做。增量在独证接入、未改组数的移位、同一抽内各组不同次数以及两组同时空的并集计数 [C8][C15][C16][C17][C18][C19]。

合成轴 A 至 H。第一颗、第三颗过门，S 逐窗正负扰动互消，中颗在场不入均值。每窗相对校准的 S、CG、N6 三向量见 C16 的 ARMS。按 C5 的列序直接取 CG 减 N6、S 减 CG、S 减 N6，先在各组内平均，再作共同减其余。A 不可换，B 至 D 为其余，E 至 H 为共同。合法计数依次为 0、1、2、2、5、6、7、8，小层边界相等留在小层。独立答案直接按字母位置选取并计重，分数精算组均值和同抽差，排序后按 1/40 与 39/40 线性插值。与原浮点结果按相对及绝对各 1e-12 只比较这份合成手例。原程序判据保持不变 [C4][C5][C9][C12][C13][C16]。

| 性质与脚本 [C16] | 正例和依据 | 单处违反及应见结果 |
|---|---|---|
| 原组对接 verify_a26.py [C16] | 旧四格分组与独立入场两列一致，直接路径不请求 nR，提取一次 [C4][C8][C14][C15] | 换序、遗漏其余子集中的一窗、整对等量错分、改为三格任一均在取流前拒绝 [C15][C16] |
| 同集路径 verify_a26.py [C16] | 原岗核过同版整列比较、层号与引用时使用同一次计数。缺证不入 A26，单项不取流 [C6][C7][C12][C14] | 三格、空证给候选、单给文字、比较假、错层、错引、换路逐一拒绝 [C15][C16] |
| 两组分母 verify_a26.py [C16] | 四抽共同与其余次数依次为 4/3、1/5、5/1、4/3。逐组和组差共九项点带按字母手算。加入无共同、无其余及两组均空三抽，各组无效数为 2，组差为 3。有任何无效抽则相应带缺。另单加无共同一抽，保留其余组有效带 [C9][C16] | 改原其余掩码使其重叠，取前拒绝。漏掉可换窗导致并集不齐，原归约在一次取流后拒绝，不能再取 [C9][C15][C16] |

试验不处理实物认证。程序来源和原轴由原岗独证，脚本首尾核六个原模块、适配器和脚本本身。保留首次输出及命令，原检查工具按自身设计核本单引用 [C3][C8][C9][C10][C11][C12][C13][C14][C15][C16][C21]。

```claims
C1 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_SEPARATE_CELLS_29C.md | 017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0
C2 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_SEPARATE_CELLS_29C.txt | 884d5953a5fa25b72305d58400f0291c3c33096e6f18b7e228dd5f6f7d66fc38
C3 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C5 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\B3_CROSSWALK_20261226.md | e5f9c68d0d85828d6aea0ae58a901362e712ba4895733a45105fcd1cb3d960e0
C6 | sha | T5\cl1329_keyan11\aux_nd_28j\HANDOFF_AUX_J.md | e6d922ce71adf87c66e7320abb1881dc3cd505bc5895b4001591611b5491161f
C7 | sha | T5\cl1329_keyan11\aux_nd_28k\HANDOFF_AUX_K.md | bdee24b47dde9b3a257b2e7ed512529ae139b55e8fdceaacc21a0db0fb3744ec
C8 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\HANDOFF_ONE_PASS_K.md | 174de5cf03d9abcbec5c83a5b077b5554be10ee0222b1678413ad44925d6f483
C9 | sha | T5\cl1329_keyan11\aux_28i\aux_i.py | b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d
C10 | sha | T5\cl1329_keyan11\aux_28i_key\aux_i_key.py | 125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd
C11 | sha | T5\cl1329_keyan11\aux_nd_28j\cells_j.py | 8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825
C12 | sha | T5\cl1329_keyan11\aux_nd_28j\reuse_j.py | 1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0
C13 | sha | T5\cl1329_keyan11\aux_nd_28k\cell_k.py | 3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea
C14 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\one_pass_k.py | fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_a26\admit_a26.py | 7a966289d73dc1a41ca8ccdf7b3117e26fab39fa70306b9236f72d4bdcb38a9f
C16 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_a26\verify_a26.py | d1e715813013e6126bc1c22e00b6cc2f40c9dbcf803560571a36792ecf666a34
C17 | sha | T5\cl1329_keyan11\aux_nd_28j\verify_j.py | 1dcb30894b6dbbb07a46c79a4f59f94ce128cad4578fd01646ad96942cfdff1f
C18 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\verify_pass.py | 5517802468d49b60e9a99adfafb94585bda547e19cad1c545b0e7aa877c45a75
C19 | sha | T5\cl1329_keyan11\aux_nd_28k\verify_k.py | cf272f5059a19aac1626b061c27fda1004474d4d3b03ddfa70f186beb327c745
C20 | sha | T5\cl1329_keyan11\four_tables_28g\cells_g.py | e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8
C21 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
```
