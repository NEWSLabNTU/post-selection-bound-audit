# 29N　241 容量测量新增分支的本机验收计划 [C7630][C7631]
Tier 1 - 错认额外卷或把实余当作授权会误排后续工作。实测仅在统筹分时和原令条件满足后一次办理 [C7700][C7702][C7704]。
Action: none
台北 2026-12-29 13:05。按 research-core 和 research-analysis 第 07 版、纪律 v4。工作目录 T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n。计划仅约束本机手例和发前核对 [C13][C27][C1800][C7600][C7630]。

## 0　第零步与权限 [C7600][C7601][C7630][C7631]
原单 c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37 [C7600] 及回执 e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64 [C7601]，续令 f21a542559dc9e9506c46286b1f9e3cf9752f68d4c8033c61c5e17ec9ef713f2 [C7630] 及回执 980ff96afbdf9a9a744d16d88f6a341f37219a4a902d8654431830167cd29df7 [C7631]。两次均已核填时和末行。首次工具在获知子目录要求前置于本岗 primary_29n，读单后在原岗上单目录下新增 29n。直接依据及原程序经 basis29n.py 核回。统筹另审该脚本文本，授权只限容量。无与本单相抵触的实证，仍须临发核窗和唯一性 [C7602][C7603][C7604][C7605][C7632][C7633][C7705][C7706][C7707][C7709]。
起草助手先取了不存在的草稿缓存键，拼接前即报错。诊断保留原值，另版仅从相同已核双卷原文取首段。会话原输入、诊断、差异和新输入均保存。无改预期或实发 [C7606][C7608][C7609][C7610][C7611][C7612][C7613][C7614][C7615]。

## 1　先锁预期和手例 [C7634][C7701][C7703]
被验原件 P06_CAPACITY_29N.sh 35daa79d3e2c82f64a0ca081423e09e2d796bc02ef62b87aee3800a3850a3d45 [C7616]。本目录 accept_capacity.py 4ed53e30182ca27411c9033b9917e619e35464b0c538fbb53006efceda63f261 [C7634]。内存替换目录、设备、挂载、身份、时钟和配额返回，执行原内嵌入口。原设备识别只核同源，不测真实系统。首轮输出 records/accept_capacity.txt [C7607][C7634][C7714]。
R1　本目录 accept_capacity.py 4ed53e30182ca27411c9033b9917e619e35464b0c538fbb53006efceda63f261 [C7634]。原首句、原双卷、原主机及本人能走完，单换主机或用户须只回 HOLD 且退 5。脚本文本另对原通道限制 [C3895][C7703][C7714][C7716]。
R2　本目录 accept_capacity.py 4ed53e30182ca27411c9033b9917e619e35464b0c538fbb53006efceda63f261 [C7634]。双卷独立、同盘额外分区与重复挂载只计一次。只将 evo 底盘换成 home 应拒。额外卷只撤可写性时可申请数降至零，保持待核 [C7701][C7710][C7712]。
R3　本目录 accept_capacity.py 4ed53e30182ca27411c9033b9917e619e35464b0c538fbb53006efceda63f261 [C7634]。手例前后实余 40960 和 36864 字节，用户限额余 31744 字节、4 个节点。只缺有效位则留未知。只将节点余数置零则无正余候选。不得生成授权 [C7703][C7704][C7711][C7715]。
R4　本目录 accept_capacity.py 4ed53e30182ca27411c9033b9917e619e35464b0c538fbb53006efceda63f261 [C7634]。一秒一扇区为每小时 1843200 字节。单改每秒扇区增量从 5425 到 5426，速率状态从合格转超线。负增量拒。独立手算整帧只含匿名结果，非本机卷不得进入 [C7708][C7713][C7716]。

## 2　前提和未覆盖项 [C1800][C7630]
第零步见两对原件与本机第一输出。第一节只依本机原请求、原双卷源码、原包装器和审查记录。容量候选不填配额证明、承诺清单、其他步控制根、实际装载或审批。执行前再核相邻回执和全部固定字节。扫描底单及原实退如有随交接 [C7606][C7607][C3895][C5838][C5839][C7702][C7704]。

SUPERSEDED-OK owner_primary29h.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C4038][C7600]。
SUPERSEDED-OK P06_VOLUME_ORDER_29J.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C4622][C7600]。
SUPERSEDED-OK ssh_log.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C3895][C7600]。
SUPERSEDED-OK capacity_offline_29n.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5838][C7600]。
SUPERSEDED-OK capacity_offline_29n.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5839][C7600]。

```claims
C7600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C7601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29N.txt | e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64
C7602 | sha | T5\cl1332_mtr_nuplan_118\primary_29n\step0_29n.py | 29576a5220084690d9c123cc37aaba6fc64f35c3d85e25b8276f202837b5f489
C7603 | sha | T5\cl1332_mtr_nuplan_118\primary_29n\records\step0_29n.txt | 90681990b6686e00516dc8bc617bd32b2d81ff9f1ff12e4e70a187d1ea22a926
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4622 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C7606 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DISKS_29I.sh | 0c02438c2894dbba19d0899b9324e3fef245dbbfffff92f134457a01669d7d55
C7607 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6
C7604 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\basis29n.py | c7dda6e1c6fa1986282471feb0fc083c753aa5c5c2f388319d6c90937e1fcf36
C7605 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\basis29n.txt | e7c0932bc1ad0c8d22dc8a5016a6837aa0b90f450399e0662b2d9889838d233f
C7608 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\author_first.txt | dd79ae80429d91a7efb9f03332452b9f136a55eadddb829b3c7a139f80bb9e97
C7609 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\diag_author.py | 78051883522caac7a06f7dab0279c8eb4509df1f229c4fd40529ddd5980ddad2
C7610 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\diag_author.txt | 49f17a29393d6bacde837c455273b29cb8d3f9c3a847b4c26250334519f42356
C7611 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\author_fix.diff | 8b2920794c38bed8c57599b4f130a451917d48547af3058d9cbc8523043dbf43
C7612 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\input_loc.py | ac9fa2e46b547c93195d6600f77d3ce6cd5f1930c8f9477d459097c2c89f8798
C7613 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\input_loc.txt | bd5c6384e7af2dbec2f1aa10112b7fdf86977fd087c845cb3e3df38a4b6ba4dd
C7614 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\author_original_js.txt | d6ec29927c0cfe56e74e5b7e5ffd8752c000a2508852367c532d7cabacb80dd1
C7615 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\author_local_js_r2.txt | a97f2fd09691f88066fdef22d5a5c711f7ab4c28e2399d715580048577fcc3f4
C7616 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\P06_CAPACITY_29N.sh | 35daa79d3e2c82f64a0ca081423e09e2d796bc02ef62b87aee3800a3850a3d45
C7630 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CAPACITY_ORDER_29N.md | f21a542559dc9e9506c46286b1f9e3cf9752f68d4c8033c61c5e17ec9ef713f2
C7631 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_CAPACITY_ORDER_29N.txt | 980ff96afbdf9a9a744d16d88f6a341f37219a4a902d8654431830167cd29df7
C7632 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\step0_capacity.py | bbf1389ea89503b70640615a45da6370883ed2ed7414daeee6d5a0a11bb38cb5
C7633 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\step0_capacity.txt | cea6ad23fcc8cd50852f22b4cc536eac6db07eb018bc1bcc9c3ea8cd03132c08
C5838 | sha | T5\cl_mainline_coord_resume_20261226\takeover\capacity_offline_29n.py | dcd1cccfbff05620f94e3a7c91943129ef93cde1245744ee74ea812f4e7c2fab
C5839 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\capacity_offline_29n.txt | 49ac6adacd35f3e110233d5b00fd2155e539d1477c760d93b278b95296fb2647
C7634 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\accept_capacity.py | 4ed53e30182ca27411c9033b9917e619e35464b0c538fbb53006efceda63f261
C7700 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | 4 | contains "现场申请由统筹另核固定原件"
C7701 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | 5 | contains "按原可用卷证据核有无第三块可申请本机盘"
C7702 | line | T5\cl_mainline_coord_resume_20261226\takeover\CAPACITY_ORDER_29N.md | 4 | contains "当日 14 时前按原通道受理"
C7703 | line | T5\cl_mainline_coord_resume_20261226\takeover\CAPACITY_ORDER_29N.md | 5 | contains "本用户配额只读"
C7704 | line | T5\cl_mainline_coord_resume_20261226\takeover\CAPACITY_ORDER_29N.md | 6 | contains "未知配额保持未知"
C7705 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\step0_capacity.txt | 4 | contains "C7631 filled observed"
C7706 | line | T5\cl1332_mtr_nuplan_118\primary_29n\records\step0_29n.txt | 3 | contains "C7601 last observed RESULT: PASS"
C7707 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | 10 | contains "241 环境由 118 原岗量、统筹核"
C7708 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 6 | contains "每扇区 512 字节"
C7709 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\capacity_offline_29n.txt | 31 | contains "OFFLINE REQUEST STATIC REVIEW ONLY"
C7710 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\P06_CAPACITY_29N.sh | 131 | contains "def candidates(point)"
C7711 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\P06_CAPACITY_29N.sh | 141 | contains "def quota_bound(q)"
C7712 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\P06_CAPACITY_29N.sh | 200 | contains "def round29(table,probe,ctrl)"
C7713 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\P06_CAPACITY_29N.sh | 240 | contains "def project(x,y,start,end,ns)"
C7714 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\P06_CAPACITY_29N.sh | 251 | contains "def collect()"
C7715 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\P06_CAPACITY_29N.sh | 249 | contains "quota_clearance=False"
C7716 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\P06_CAPACITY_29N.sh | 271 | contains "raise SystemExit(5)"
```
