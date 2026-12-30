# P12 29H AutoBot 共用模拟目标至首段校准与拟合

Tier 1 - 仅验证同格共用目标下的原校准及稀疏岭回归接口。原生产未被本轮执行。[C01][C07]
Action: none

## 已交及第零步

拟合接线单及相邻回执相符，回执末行为 RESULT: PASS。沿第 07 版两技能和 v4。先收完原接头与分列交付。分列首拒 C06 比原始观察值多一位，按续令只删该重抄字节另存 r2。原稿、首拒、差异、代码和结果留存，r2 十七项通过。未重跑原验收。[C01][C02][C03][C04][C05][C06][C07][C08][C09]

## 可接的第一段

继续使用共用 intake_h.project 的全窗对象与同一份 intake_h.shared 目标。接 autobot_fit_h.py 的 fit_shared_target，提供该格的可换特征侧对象及 original_math.py 绑定的纯函数。共用侧一次给同键同序目标，本岗接头不产生逐颗目标。投影已将原生和物理替换位移交毫米。校准和岭以米制原生误差运行，回交原生误差、按原折校准的输出、P3 和折外 P10 速度层、折外残差，以及分外折和原岭强度的可换行先验。没有在本模块重新排序、换原折、取历史校准或写任何研究产物。[C01][C03][C07][C10][C11][C12][C13][C14]

- **校准与分母。** 全窗顶层仍含无替换窗。原校准从当次同一模拟目标构成误差，在排除相应折的可换窗拟合，P10 缺层走原 P3；查询覆盖原完整轴。全窗效用按原场景等权，没执行的窗占原分母。二十列视图保留同轴，校准从它单取原 v0 及外部原折。[C07][C10][C11][C15][C16][C18]
- **拟合与可换支持。** 只将原三十六列可换矩阵交原 Ridge，键、原位置、原折和 v0 均绑定全窗。对外折 a 的目标行用排除 a 的拟合。向内折 f 供训练用先验时排除 a 和 f，训练残差的校准还排除训练行自身折。原岭强度沿用。输出保持可换原位置，不用二十列或缺值补矩阵。[C07][C11][C12][C13][C14][C17]
- **绑定。** original_math 先按摘要核普通源码，再只编译显式命名的纯定义。正式候选的校准实现与本地普通 CL279 源逐字节相同。旧入口、真值提供器、旧评分、原私表与正式模型均不导入。本段不执行选参、门控、学生或合用规则；这些阶段由共同侧按已定合同接本轮模拟先验。[C01][C11][C13][C14][C15][C16][C17][C18]

## 首轮合成及来源缺口

在新手例只运行新增验收。三颗用同一组二维目标，十九项全部符合独立期望。按原支持核空菜单窗的校准、P3 兜底、全窗分母、恒定特征的嵌套岭截距及留出窗扰动不变性。目标换序、将二十列冒充可换输入、改可换折次序均拒绝。核验入口、计划和新模块前后摘要一致。该例证明接口及这些人工情形，对正式数据覆盖、全流程选参或资源时耗没有作测量。[C10][C13][C14][C19][C20][C21]

实际采用前仍缺首读绑定的原有序无标签名单、逐颗原账逐件许可及生成证据，特别是第三颗 S0 的生成者和首读内容同一绑定；原折和特征实物尚无本轮调用。签收手续与实际来源绑定分开。原输入就绪后仍须按授权共同组装模拟目标及后续拟合。本轮只交本地程序，未接站。[C01][C03][C07][C21][C22]

前提与预期见正文及冻结验收计划。首证与命令扫描在 records，现场命令、编号和输出为空。[C19][C20][C21][C22]

```claims
C01 | sha | cl_mainline_coord_resume_20261226/takeover/P12_FIT_LINK_29H.md | 31c04314f3b7d64bf6bf32517b40895b7f9c410ede2aca680b3505fa00a63849
C02 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_FIT_LINK_29H.txt | 1cfc15ff2cba76ad583f02a4daf9790060aba8d7acb46836a1aa065838a05d83
C03 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/HANDOFF_AB_P12_29H.md | 2cfd093645709ea712a01cc58f413a453304985e6adfff5649adf2cbb6d1c98b
C04 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/HANDOFF_AB_P12_F0_SPLIT_29H.md | 12df2e23e4dff5344342abd701408d875cb6f1e4a11d34f3da8d4ac35bffac91
C05 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/CLAIMS_HANDOFF_AB_P12_F0_SPLIT_29H.txt | 8a5afaad1e3c74515ee0dbaf2a8e459e8812969d7e10ea00c5a8774e36c07733
C06 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/records/C06_only_r2.diff | 76a9722673b09332f4320ad91cf0615dfd320340fc15902a6e85929c7e31179b
C07 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/HANDOFF_AB_P12_F0_SPLIT_29H_r2.md | e1f79f70bf9e206d9a233879fc0c887bec2ec7c0af605807b5c8c2cf1d7a6ffa
C08 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/CLAIMS_HANDOFF_AB_P12_F0_SPLIT_29H_r2.txt | 0dac5a691484ef7e2aa8786b2c38f1af331c7f10990a252f29cda0a733954c4e
C09 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C10 | sha | cl1329_keyan11/primary_29a/p12_29h/intake_h.py | 6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf
C11 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C12 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl253_core.py | e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2
C13 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/autobot_fit_h.py | b0d6405338eaa225d6f9c94584ba22aad86311fba32730674b5ea5daf90e1a49
C14 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/original_math.py | f1efcd2ee9fc85b5c9091179686e0a2f4e83ebb13fa5d6793b76116ea116e717
C15 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/analysis_core.py | 7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267
C16 | sha | cl279_womd_analysis_port/port/analysis_core.py | 7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267
C17 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl245_core.py | d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb
C18 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/stand_in.py | 98a2b487b196ed68afbcd8db83f0528867b8ee505f4232a2c5e5e48aaa03f814
C19 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/PLAN_AB_SIM_FIT_29H.md | 8b20ed7d5eee1bc108706fe4af7fd710016c705e40e71495d3bdd6b4e9bb0f7e
C20 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/check_autobot_fit_h.py | 9c4e734d21a11f294489863e5f1a6d7f110e5970b0766c40b5e3f761218c2374
C21 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/records/synthetic_fit_first.txt | ea2df6ddc55195e1ce23c779dbe263dc567a3b0102d58de63b9a969123280011
C22 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/records/command_scan_fit_29h.txt | dcca950fe5c0461a941e41c603ecf1aa2ce08fbea9f85821715e1388f455fa04
```
