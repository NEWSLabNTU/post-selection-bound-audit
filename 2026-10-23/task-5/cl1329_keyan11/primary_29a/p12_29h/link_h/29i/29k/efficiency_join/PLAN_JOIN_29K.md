# P12　29K 本机内积和固定上端联调计划 [C3570][C3571]

Tier 1 - 若把人工通过当现场等值将误报工程状态，只凭原件、差分与分段原证复核。无部署和真实数据权限 [C3570][C3575]。
Action: none

## 第零步与实现范围 [C3570][C3571][C3574][C3575]

核相邻文证、绑定和派单后，核原公式、副本来源及旧人工三档。旧记录有位宽、路径、重启及超限，没有完整权重和见证。新增比较只补缺口，不重跑成本计时或旧上端独立测试。对两件候选说明未发现相反证据。零步件沿前项目录，联调取新目录。第 07 版发布清单和 v4 沿用 [C3202][C3519][C3558][C3559][C3560][C3567][C3575][C4927][C4934]。

按 build_join.py 的原始差异，组装只在本目录。保留原平面内积两条路径。每个 execute 内部只缓存本问题的最小特征值下界，求逆所需 Gram 最大十行十列。归约用原列原次数重建缩放列和 Gram。原求解缓存最多一百二十八对完整证据，候选缩到一对并在消费后清空，点权重沿原点值顺序首次记录。完整归约结果仍按原容量。预计常驻的方向向量减少，但重建时要多一份缩放列，十列八窗三十帧双轴最多四千八百个分数，不能据此宣称峰值会降。原内积字典、分数位宽与逐抽 Part 仍会占内存 [C3232][C3239][C3288][C3572][C3576][C3577][C3578][C3579][C3580]。

## 计划与单项反例 [C3581][C3582]

用 compare_join.py、cap_join.py，末表给路径及 SHA。先运行二窗，再四窗、八窗。每档一个新 CPU 子进程，单线程环境，含新增比对在内限五十八秒，超时保存原输出不再试。独立七项在 base 与 joined 两个隔离进程各一次，原件摘要给候选直接比对。原始记录分别为 records/join_ 加二、四、八的阿拉伯数字或上述两个英文名称。只跑新增接点 [C3552][C3581][C3582]。

- 两份程序身份和人工输入。按首证固定样本、摘要与原配对首抽，核导入路径和三档点值与首抽的全部已存见证字段。替换一个位置计数应不符。两窗首抽重复仅核归约命中，四窗八窗首抽重解 [C3552][C3558][C3559][C3560][C3581]。
- 只复用求解端小矩阵。未命中需四次下界矩阵计算，两次求解、两次回核，命中均零。回核不得接收求解侧缓存，少一次 accept 应不符，消费后完整证据缓存必须空 [C3239][C3578][C3579][C3580][C3581]。
- 单步按原公式在提交权重上独立重建证书，重启、点值最小、下界最大、方向长度、原路径、超限和所选权重保持。只改原下界一项必须识别。原两窗及八窗点值第三步超限保留。未给定权重的旧计时不充当等值参照 [C3288][C3239][C3558][C3559][C3560][C3581]。
- 完整配对仅补人工双窗开关块。三颗同序，原两千次真实代码生成的抽号。七项分别核两端、最低六十抽原序和候选数。用精确分数和整数的无损编码后摘要逐项核，替换一个 B1 端点签名须不符。另留一个不可用位置，空支持沿原早退，不进入 make_band。改未定义计数应不符 [C3232][C3573][C3580][C3581][C3582]。
- 墙钟和内存只作观察。每档两条记录，少一条应不符。保留原号与候选阶段 RSS 及峰值，原证书复核不计在候选阶段里。同一人工小块只测一次，不外推倍数 [C3558][C3559][C3560][C3581][C3582]。

## 覆盖 [C3570][C3581][C3582]

首件后接续，保留所有原证。完整路径的旧程序比较只用新人工小例。未覆盖现场多格、真实数据、整轮计量、另岗正交加速候选。前提底单和命令扫描随交付 [C3570][C3577][C3581][C3582]。

SUPERSEDED-OK plane_29d.py 分别绑定原公式、统筹精确内积候选和本机仅复用求解侧矩阵的副本，三个文件分目录核验 [C3288][C3572][C3578]。
SUPERSEDED-OK paired_h.py 原配对与本机候选分别作为对照与受验件 [C3232][C3580]。
SUPERSEDED-OK reduce_29g.py 原归约与本机副本分开，原件未改 [C3239][C3579]。

```claims
C3202 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3232 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\paired_h.py | 27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b
C3239 | sha | T5\cl1329_keyan11\primary_29a\block_29g\reduce_29g.py | 596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa
C3288 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\plane_29d.py | 2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71
C3519 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3552 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\one_block.py | 384bdf89c4306c8112ba58ff793ce78d7781b8244c3a18d76a80c2368855a472
C3558 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\records\cost_2.txt | abd2ceb9a9f61a1cba06ed00dcc752e4e88c2c32cd4197b61e95bbec4aff91a3
C3559 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\records\cost_4.txt | 08a0832fb4f4ee44aa6b6385cd847d33bc90f7e5bc2f909385783b7454eae0d3
C3560 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\records\cost_8.txt | bb6873c7647115513363ab731a70f359e3053fea09c3a563f9634f344eb36831
C3567 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\HANDOFF_COST_29K.md | eea8174b9a155a9f5753aa18a5344b0339b35cd4f9ed2f662199fcc8af333045
C3570 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_PC_INNER_BAND_29K.md | 2d912b598e68321797555535956938e4fd3d0c2a7dfbf943b87f6abed91082a1
C3571 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_PC_INNER_BAND_29K.txt | 47d887a77f38d7aa14242d302ea27fed1c30ad01f4189c3320d5f9d8e69a0f28
C3572 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_exact_inner_k\plane_29d.py | 9a614677395284455cf1055c61ae5ee19bb7f4311483b481740fbb0e2353bacb
C3573 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_exact_band_k\band_k.py | b0dfe0138f426ceeb6ad84956f5853c6997554f21cbcd0c4ddd83da630872659
C3574 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\zero_inner_band.py | cbcc0ff57c491c5a90053c4b6c1097c92d0ad162f5b146bae5c46ec745399ffd
C3575 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\records\zero_inner_band.txt | 01ae8a98e4a2d57cbad94a64e36c96f1d6b3350863f2ac7e12d7d82be5353023
C3576 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\build_join.py | 3ed2acf01fdcb9afa479664762669f1a00f0f448b4ddacc2ee577c4caee4283d
C3577 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\records\build_join.txt | 6fb10029594959715b694148e7d795a72f10bb659d7088fafa1794ea1e355d4f
C3578 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\plane_29d.py | 686508b0dd134109879aadfaa65a8340c3c07321d6c885f622d3f36855464bd2
C3579 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\reduce_29g.py | b283eaf49b70d0a3200b73e97508e983181b5f8fad5af0b8c96e55ab1beea85f
C3580 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\paired_h.py | eadb285d49669a17c8a59525f114bc458cab9937674955bfce19b7a2f34423e2
C3581 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\compare_join.py | 807b040f15c491010ece8602b4c7f9265571d0afdc09b72e08108624c7a10247
C3582 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\cap_join.py | 720d8d71b70da2a6f9d4a5dcc06d810996033fdd1f2f6c1afa36c988e6a7d3ed
C4927 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_exact_inner_k\doc_r2\HANDOFF_P12_INNER_PC_R2.md | 37fe3b946da1dc273295b46afb510de1fe4e01bd2e61e19b5d6654c69cba15aa
C4934 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_exact_band_k\NOTES.txt | 1f481640574b7532a52223828e30575a1ccc967d9418b154952e390dd918e322
```
