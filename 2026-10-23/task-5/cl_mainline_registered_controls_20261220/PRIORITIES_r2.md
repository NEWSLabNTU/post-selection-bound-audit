# 三个新模型的近期执行建议，更新至 12 月 21 日凌晨

Tier 1 - 主线建议，供负责人判断。不构成批准、签发、科学放行或实验请求。
Action: none

**取代本目录的早稿。** 第三架构以先通过正式验收者为准。 三条 WOMD 线分别推进，不改变数值环境，保持主表先行，不把配套的机制分析设为门槛。[C170][C182][C193][C194][C200]

## DenseTNT 先把需要科学判断的部分说清

建议现在预审 [原 r4 合并申请](../cl1330_keyan10/t1/REQUEST_r4.md)。可提前确定的是读数范围、计次、内存、证据合格时由谁接手。仍未发生的 107 组验收、真实覆盖和现场准入不得先写通过。按照原 a03 裁定，T1 与私表新用途单独授权。若负责人希望夜间无须再等一次回复，应明确接受用事后核实的条件代替 r4 末段的送审时点，指定科研（10）负责当时的条件判断。没有这种授权就沿用原时点。[C59][C170][C195]

* 正控收尾后只看会改变结论的事项。原 E8 三颗成立，K6 的 107 组真实顺序、植入与打乱、故障检出、双向交叉评分、组内及跨组的共同资格、布局差异、退出、耗时和峰值全符合原要求。原 NO-GO 的处置和未覆盖项如实保留。真值安慰剂及其余规定的全预算拟合仍在 T1 同次完成。哪项实质不符就只报该差异。现有静态和合成核对不重复跑。[C59][C170][C195][C196][C197][C199][C226]
* 若负责人明批且上述要求和现场资源均满足，沿不变的 r4 走一次。三颗各一次规定的真值和私表用途，118 至 241 的密文交接先完成，桌面仅承担必需的初始环节，241 接管后自主完成。此前的正控票和 32 GiB 许可不延用。本次申请单独写明进程 32 GiB、作业 70 GiB、总时限 48 小时。按当时并发承诺核实余量。只交八列主表和 33 列补表，补表失败保主表。不另开守候、不预读、不自动重试。[C59][C60][C195]
* 不为速度表、选择器、位移效率或外审推演改动 T1。三颗的所有终态均闭合后按原过门名单和原配对带报告。读前解释另见 [判读表](READ_AHEAD.md)。[C59][C170][C200]

## MTR 已并行完成定位，下一步是科学验收

241 训练校正已收。原批允许并行。139 在 08 的 C 运行时已完成 07 三例定位，主机 00:03 复测 08 仍在推进。无需再安排 07 原例。原 C 退出 1、末态未知、选例回传 120 仍保留。不要把此前等待交还的方案当成现状。[C171][C172][C173][C174][C188][C247][C248][C249][C250][C252][C254][C255][C256]

06 和 07 所选六例的首个有效动态候选集合发生分岔，隔离固定该层候选后，与原批的最大同号坐标差全部降至 0.065 mm 以下。用现有结果先判断能归因到哪里，列出全量超线仍不能排除的共性故障及可能改变结论的最小缺证。并行准备 F 读取，保留科学锁。08 C 虽然是敏感性对照，现令仍须验收该臂，收尾按原票要求核实。不能凭极端六例放行，也不预设全量重算。[C171][C176][C178][C212][C215][C254][C258][C261][C262][C264]

## NDPNet 现在就处理独立的科学缺口

三颗历史主账的有效构建、精度缺证与噪声 V 分开。无噪声 T1 不等 V。按已有检索结论，仅列三颗能确认与不能确认的对应关系、对同一比较两臂可能造成的影响、最小可接受替代范围及代价，供负责人一次决定。不能用现环境替历史环境，也不默认接受旧账。并行准备本模型最终读者的 K6，复用收表接线。合成测试已走通不代表 K6 过关。暂不追加噪声、重复历史检索或全量重建。[C170][C179][C181][C182][C222][C223][C224][C225]

Wayformer nuPlan 的开发拟合与后续留出用途分开。保持留出关闭，按原有权限推进 MIG 绑定，单列仍需授权的构建步骤。它将检验动作排序和难度挑窗能否复制，不占用上述三个模型的首读时段。[C17][C139][C157][C184][C185][C186]

```claims
C17 | sha | T5\cl1330_keyan10\wf\WF241_RECEIPT_r2.md | 612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce
C59 | sha | T5\cl1330_keyan10\t1\REQUEST_r4.md | 8c9b02032ac90c6bda062a7ed012996f49eec9acced6e15ceb388037fba31946
C60 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\outer30_r2\summary30.py | 16f6c8e833527202c158fbc595e1b4fad443e5027d87d9ce23faf32df94a5dac
C139 | sha | T5\cl1330_keyan10\REPORT_CL1330_r5.md | 70701c301a9fe94ac3a9972fcf486f6ba1c0fb281db979ed7174850e7734062c
C157 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C170 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C171 | sha | T5\cl1330_keyan10\mt\DECISION_07B.md | bcf60b8d5267fbecc1e827bd77a0efb3be20aa56b34899babf87ca6ff882bcfb
C172 | sha | T5\cl1330_keyan10\mt\OWNER08P_r2.txt | aa92fa53a925f9004a6444774b55f39bfffd2c353cf2297bee7cb3cddd2782b2
C173 | sha | T5\cl1330_keyan10\mt\PRIORITY139_08.md | 97a432d6400ae97eac15bdc4f3b665ba9a799afbc435e0ed84465570362fd39b
C174 | sha | T5\cl1330_keyan10\mt\DIAG07_HANDOFF.md | aab43cfd8174cdce744d1af29c082d550d7867550f8cc99bfc9126174694bf38
C176 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C178 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C179 | sha | T5\cl1305_keyan10_mainlines\readers\READERS_CL1305.md | efd21584f2486bd22c4c6aff6fa27d1e546122b4eff1a5f69c172a73ab23d504
C181 | sha | T5\cl1307_keyan10\OWNER_CL1307.txt | 0e6acc4b40dff48b3f22d258f4c2d7f690867bd9b3dcdda2ceeb1f3559bc3d1b
C182 | sha | T5\cl1278_cross_environment_review\OWNER_ENV_SIGNOFF.txt | 4577a89493f14b42d9b48e5ad5a5448516fef22a195cf4181b8b0f0972a41f95
C184 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\GATE_SIGN_CL1206_WF_7B_ROLES_AND_DEV_r4.md | 79bc96316ecf67a379aa8125491426a80279e0bf253da220ea5202adaa421d40
C185 | sha | T5\wayformer_plan_amendment_01\AMENDMENT_01_WAYFORMER_NUPLAN_v1_0.md | 756e5335b1564ba310a140b7e929b4215e99ac495313c93bc7ecd18902d0a1df
C186 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\apply\actions.py | 6508c241e17ee653b075fc59e12d2042260ffe1d332ae12757aae3a280657e68
C188 | sha | T5\cl1330_keyan10\mt\CLOSED_241_MT_CL1308_a02.md | c47448c2ca4428649eae307738f921503b080d92d7d7f5f1e115765a536da4b4
C193 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C194 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
C195 | sha | T5\cl1329_keyan11\OWNER_RULING_K6_A03_20261219.txt | c0881f690d2e2fe5b96ec958ee51f45275b9268505e10339426a84782632a68a
C196 | sha | T5\cl1330_keyan10\records\layout.txt | c99ed4ca7d7dc557fe831fe467a2352027a5ece5bf435c25043368baeec63ff1
C197 | sha | T5\cl1330_keyan10\records\audit30.txt | 641f90038c5c027f2f23f2a9105c6faa5a1f63ddf83ffab9a3dd8d8b75c8b3be
C199 | sha | T5\cl1330_keyan10\records\fields30.txt | add58b7d9b021df0d1ebd913374e54aadfd679eb13640b629687b3b3c50e8e75
C200 | sha | T5\cl_mainline_registered_controls_20261220\READ_AHEAD.md | e6978fb701347e6564ccaaf95660a33251f3d02e93f4f0d73948c0a0816b03fd
C212 | sha | T5\cl1330_keyan10\mt\decision08p\resource.json | 27257236365373bd58a5631eafe9a40346ba007d6522f88d341a067ede8bd62d
C215 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\overlay\control.py | 2d40db552e072c715c0cb128b16aae1c28272be6b4ea8e7948310f39c640fdbb
C222 | sha | T5\cl1330_keyan10\ndp\receive30.py | 7965694977e1efcec6f67f980d20be2c77e15e90024a28acbe46651018a70e9b
C223 | sha | T5\cl1330_keyan10\records\ndp_join30.txt | ddb040eabb8927d8fee32b1c1ea62d3e863e54ec4e3ca48d2efa66708322bcdd
C224 | sha | T5\cl1279_ndpnet_version\REPORT_CL1279_NDPNET_VERSION.md | d7bf1884e0455774582138915d1bcb10577cfbd86f9758005ddb1f8d216682b1
C225 | sha | T5\cl1290_ndpnet_rebuild_estimate\ESTIMATE_CL1290_NDPNET.md | 1379dc37d1e1f550c4f785e4de33f0ef2773fd34b6b99c78ba5b4ec7ab4b57bd
C226 | sha | T5\cl1330_keyan10\records\join01.txt | 73fbe8fd68da4b2c44627555dd9d1902a04f8324d1f1cd7e5df9ca5295bdbf96
C247 | sha | T5\cl1330_keyan10\mt\slot_trace07_139c.py | a1643d8cd67d2eb02c01edf4193e8b261e10dbdbb4c886df8a9301c548c5b09f
C248 | sha | T5\cl1330_keyan10\mt\review_trace139r2.json | cc338a94281408a4e6822856c15acdfeac742133b10953888ff800c8c81e7d3b
C249 | sha | T5\cl1330_keyan10\mt\slot_trace07_139c.json | 802c11c417f002813019614705bcb1eb35a4f0f487d6832af08d023472790131
C250 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\trace139r2_joint.out | 4e1317db361ede3bcc0a00908f2284fb99d6473b1d48db21f42afb49f6e0b232
C252 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\trace139r2_issue.out | fd0111bd6f52042bd584d53d8d8a9bf4f32b6e931095f92888d981e7e1292393
C254 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\trace139r2_collect04.out | 5b5b0ec35b16206ae44f7e1eabbbd35326b4f4e718dec4d3e2ded1ee0bd75d39
C255 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\trace139r2_collect04.status | 92844da370b2fe5bd699af0135e1d405b91e3f9e90b76cfba6dc4b6189836599
C256 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\trace139r2_after.out | a6ded1b82e4179d21119fd6889c8120d7029645766d45e89c8bbc5c4ce804185
C258 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\trace139r2\instrument.py | e7abb1d342f19900c65d67f72472dfa1b7d76fd23202a8331ebd88d4e219b4fc
C261 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10235_10.4.42.241\stdout.txt | 19cb222c179cd55baba9628d054dd04a8bb5ebcabced8b76ffd9bf970fe108b6
C262 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\trace241r6\instrument.py | e7abb1d342f19900c65d67f72472dfa1b7d76fd23202a8331ebd88d4e219b4fc
C264 | sha | T5\cl_mainline_registered_controls_20261220\MTR.txt | 1e3f17e58f038b72057755846e48227676a09641163d392b10e8ba1dba552b24
```
