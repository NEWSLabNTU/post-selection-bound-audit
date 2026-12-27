# 五个模型八格复核　两处错误的影响范围与更正

Tier 3 - 把局部通过当成整体可用，可能浪费一次确认机会，或把错误参照带入论文。先保全历史，分开核对实收、代码和模拟。
Action: none

2026 年 12 月 22 日，台北。仅作内部复查记录。本文不给新作业发令，不改变登记、真实数据权限或旧结果。采用 CL635 和审查工具 v6。沿[台账定位与最初复查](WF_AUDIT_1049_r3.md)、[论文主线总表（四）](../cl_mainline_five_models_20261222/MAINLINE_BOARD_FIVE_20261222.md)的八格范围，以下以每项注明时间为准。〔[C03] 16–26、263–281 [C04] 9–13 [C07]〕

**我撤回此前对 Wayformer 已齐件的判断。** 我把各自通过的检查当成整条实验路径已经可用。MTR 的合成判定未经过正式模型配置比较，Wayformer 的分析演练也没有经过真实封存件的受托入口。核文件一致性只能证明拿到了预期版本，不能排除预期版本本身有错。〔[C04] [C10] 145–169 [C48] [C54] 49–57、109–115 [C55] 46–50 [C31]〕

## 一　先判断有无污染

- **MTR nuPlan 07。** 旧生成器复制 06 的权重说明，更新了权重、摘要和运行号，漏掉了参照路径。实际训练入口把种子写进配置，118 加载器只豁免五类数据字段，不豁免种子。原代码先装入权重，之后核配置，旧 07 若走到此处会因 /seed 退出。已有证据支持“会误拒这份 07 配置”，不支持“07 已用 06 权重产出结果”。原训练与 06 已用路径分开。旧稿撤回，保留查因。〔[C57] 36–45、62 [C11] [C12] [C13] [C08] 181–213 [C09] 23、64–93 [C02] 17–21 [C56] [C58]〕
- **Wayformer nuPlan。** 旧方案漏对历史暴露、参照与完整分析，还有相同分数时的排序键和版本适用性。第二版套用程序仍会把开发原件路径送进不接受它的根目录核验。第 13 项尚未签。按本轮各岗记录，未见用问题版本实际构建、前向或连接标签的证据。该判断不推及历史上所有人和所有权限。〔[C03] 276–281 [C04] 16–45 [C23] [C24] [C28] [C31] 7–17 [C54] 49–57、109–115 [C55] 46–50〕
- **现有科学结论。** 复核范围内，三格已交汇总均与总表一致，其他在跑任务未见使用上述错参照的证据。这里核了各自独立的身份链、已交汇总和程序分支。未重开逐窗数据，未重新训练、前向或评分，不能据此排除所有共用实现偏差。〔[C01] [C02] 1–13、23–28 [C03] 34–46 [C38] [C41] [C43]〕

## 二　五模型八格逐项核账

依据总表的 77 个直接文件摘要重核，三项复算分别得到 45、17、16 行，统一换行后与原输出逐字一致。另从三份原汇总与既有分种子表查 W4、W2、W1 及 W2 = W1 − W4。AutoBot WOMD 单颗 W4 含派生点，恒等式不充当独立复现。区间取原带，不拼带，不将不同架构各自的判读当作架构间检验。下表单位为 mm，区间端点向外取三位。〔[C01] 21–84 [C02] 1–9 [C03] 26、34–46〕

| 实验格 | 已核事实 | 可写范围或下一证据 |
|---|---|---|
| AutoBot WOMD | W4、W2、W1 分别 15.406、1.209、16.615。W2 的 95% 带 [−0.574, 3.071]。 | 含零，上端低于 3.789。保留已交结果。〔[C02] 5 [C03] 34–46、271〕 |
| Wayformer WOMD | 同序 0.588、1.445、2.033。W2 的 95% 带 [0.828, 2.086]。 | 正且上端低于 2.702。噪声另线的 5867、9、5858 数量和三份提交匹配，两个编号序列不全同。不能直接按行号合并。〔[C02] 6、27 [C03] 34–46、270 [C35]〕 |
| AutoBot nuPlan 留出 | 同序 2.530、3.794、6.324。日带 [1.981, 5.608]，双向聚类带 [1.755, 5.834]。 | 两带都排除零，又都包含 3.185。只报点值超过参照，保留原名义覆盖限制。留出保持关闭。〔[C02] 7–8 [C03] 34–46、272〕 |
| DenseTNT WOMD | 11:18 同一 T1 已闭合 06、07，08 已预约未闭合。11:20 同进程仍有计算增量。 | 等全体实退及唯一收件，尚无正式主表。本次 K6 仅限特批，P1 不认证，P2 限原剂量及同抽衰减，保留 49 项诊断标志，24 格均有残余越界。〔[C01] 99–136、153–167 [C02] 10 [C36] [C37] [C38] [C39] [C51] [C52] [C53]〕 |
| NDPNet WOMD | 11:20 与 09:52 比三路均有 CPU 增量。按同号组序至少已越过 6、3、3 组，共 12 组。 | 仍在正控。没有整桶退出或本模型正式主表。243 历史构建和精度未知，118 训练校准与评估来源分别披露。〔[C01] 137–167 [C02] 11 [C37] [C43] [C44] [C45]〕 |
| MTR WOMD | 139 机时 11:14:40，08 单动作证书生产 3325 窗，1,856,826 / 3,150,786 动作。〔[C02] 28 [C42]〕三颗顺序主对照已收，顺序证书仅 06 已收。 | 07 旧 C 退出 1，末态未知，不能用新顺序结果销去。等 08 C 回读及原父顺序证书，未放行科学读取。〔[C01] 168–181 [C02] 12、28 [C41] [C42] 1–9〕 |
| MTR nuPlan | 142 第 3258 号实录，06、07 各 40 轮成对，末轮各 110320 步，权重摘要各对本颗。08 当时 16 轮，无终态。 | 07 的开发无标签核对独立推进，修订只及 07，未给 08 预制新参照。正式生产、开发评分、留出另计。〔[C02] 17–22 [C20] 13–19、61–70、112–119、136–138 [C21] [C22] 22–34 [C50] [C58]〕 |
| Wayformer nuPlan 留出 | 三颗第 150 轮身份分别对上前向锁。新候选 r3 的 12 项、195 件和受托交接合成已核。 | 无留出数字。第 13 项尚未签，实物封存、受托服务和现场实流分阶段核。〔[C02] 13–16 [C23] [C24] [C25] [C26] [C27] [C28] [C29] 331–349 [C30] 14–16〕 |

## 三　修复后再用错件检验

**07 的实际比较条件。** 原 06 参照按原摘要保留。07 新参照只改顶层种子，新权重说明只换参照路径，权重和运行号不变。复核读取原配置解析器，基于留存 A1 和实际覆盖项运行加载器的比较分支。原 06、新 07 均通过。旧 07 错配、把 06 或 08 填回新 07、改对象数量均拒绝。没有实载模型、重建完整 OmegaConf 运行环境或重读权重。〔[C01] 244–362 [C02] 17–21 [C08] [C09] [C15] [C16] [C46] [C47] [C58]〕

**07 的收件。** 原判定按名字写入字典，同名可覆盖。新接收器另核七份结果、七个头、四个比较的同号、完整性、实测乘法精度、权重、参照及两侧来源。重跑一套模拟与 22 个拒例通过。身份核准后才解释数值，实测精度取框架读值，不能从手填说明推出。原端实际鉴真与一次核销不由模拟证明。〔[C10] 153–168、380–386、400–422 [C14] 15–44 [C17] 67–124 [C18] [C19] [C02] 22 [C61]〕

**Wayformer 的受托交接。** 核到 r3 与 r2 的 64 件中只改了套用入口，不扩大读取根。先核完三份公开回执，再由受托端按本颗提供不可变的同一份字节。真实服务须提供核销和防二取，不能用合成结果代替。三颗 101 窗、每颗 10952 动作合成已接至主交付和后置四预测。已核 19/44、账本窗口 ID 平手顺序、S3 种子 1/2/3、首轮参照、A13、暴露和日带路径。旧声明文件只保留原用途。〔[C01] 183–243、379–383 [C02] 13–16、25–26 [C05] [C06] [C23] [C26] [C27] [C28] [C31] [C32] 67、91 [C33] 44–65 [C34] 23、156 [C59]〕

**下一次真正消耗资源的界线。** 07 仅按替换后的整案查 K5 至 K8。11:09 的显存只是历史观测。按每个作业的实际新增量和当前可用量协调，已占用不重复扣，未发和已发分开。Wayformer 的 r3 是供本人核签的范围稿，只有三正式无标签链，未包括留出标签或单行证书。签后首次确认输入前核开发封存、33 件参照和适用分析版本。241 构建后交逐键和全部 30 位实比，另核后才上 142 的指定分区。243 原日期投影和双端交接仍欠实收。当前没有证据宣布整线已具备现场执行条件。〔[C21] [C22] 34 [C23] 20–28、42–66、76–91 [C24] [C29] 331–349 [C30] 14–16 [C31] [C49] [C50] [C56] [C58] [C59] [C60]〕

内部复查入口为 [audit_eight_1134.py](audit_eight_1134.py)，从 T5 根目录执行。见[本次校验输出](EIGHT_CHECKS_1134.txt)。文件中含定时点的断言，后续进度另附新回执。本文不替代实验授权、真实收货或科学认证。〔[C01] [C02]〕

```claims
C01 | sha | T5\cl_mainline_operations_20261222\audit_eight_1134.py | 71344548bad511fc1cc9798e2e29d33a1350c74e27ac7a5ea3bd5ff95d2d8ce9
C02 | sha | T5\cl_mainline_operations_20261222\EIGHT_CHECKS_1134.txt | 78db687e0de221e7f951acc2b05023c3478a98e4339ca88e027598b1afb418e3
C03 | sha | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | ec37a098b63bba966155e8faaff7a3acd3b69ac9d202f85445633ec15407e7d4
C04 | sha | T5\cl_mainline_operations_20261222\WF_AUDIT_1049_r3.md | a064bbdefa35a339b32b70576132553a87bac42f69ab7631c4344ab9857f8ac8
C05 | sha | T5\cl_mainline_operations_20261222\WF_RECHECK_1101_r2.md | a745808a890e605f1b33aa54bd938f1fd32deea12382b25394f17f1acd6ba1f2
C06 | sha | T5\cl_mainline_operations_20261222\WF_S3_CHECK_1056_r2.md | 82ba008a98cc0d5ee5874ceafbe391ba26d8d3b49a1f0721bc2c305c10009cfc
C07 | sha | T5\cl_mainline_operations_20261222\OPERATIONS_1010.md | 0c8f954a36e7dfe67c117180b5d1bc165325010ad77b36c4e1a864f0eccf5d2d
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\entry_r2\train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\formal_model_118.py | 643911881d12fe6d7840a05fc8044d4d9af6f3f42edd86802ddf1d3910093192
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py | 9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\payload\WEIGHTS_07_E40.json | 3954b9679ce5ebc4c6812bc2d880df582d527741fe696feb27233555b8590b85
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\payload\A1_EVAL_CONFIG.json | 2ffa4d2f987c1713d5ad314ff788716c6d494970f3d8b73d9d84dc6e1433591d
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\payload\EVAL_07_118_GPU1.json | 48863c3405bfa6a95b3406439d4122aa87b2d1d98ecc82e65ac855fec31672c2
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\tools\judge07.py | c0620b9be9a33968ce01684b90b6f9a99a4bd0995774dc55d034d8b48cdba889
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\replacement\payload\WEIGHTS_07_E40.json | 8814d9ceda863e6bce8ae9757c29e671e9d9df0dd879a4382967982e95c82fe7
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\replacement\payload\A1_DERIVED_FROM_06_SEED07.json | b45874cd1a51206ffdc769c25e7d46f7427597ebc25401da403c6c41581edffb
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\receive07.py | c60ba79e7ffe6bb0692e2a5b948d8bb15bf9cc4b62d05cb7f1b6c9f173005a4d
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\RUN_RECEIVE_01.txt | 71d9b61563feb0d79fcd2732b74bc4c84eeec0d0c57e1305c7be796fe80a8cce
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\ROLES07.sha256 | 89ceb92561d201e332fb3883c6d28591aa912344ad7044c82f0b0a452d9f1c97
C20 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3258_10.2.15.142\stdout.txt | d2e74cd8c992cc1d49114da0e5a76d51d301d1fc49dfee137326f7e30fe78b04
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\ACCEPTANCE_PLAN_4090_CHECKS.md | 686611e57ed7168b177ff736f152e0ba97e05a42be0717f327ffd8dadc924846
C22 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1017_21_S06_PRODUCTION.md | 5f4bbc7c3e8237d1bed07bce04c2fc4cc592dc727a4585bfbcd4d4f14222170b
C23 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\SCOPE13.md | 88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031
C24 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\INDEX13.json | 383a1e872d3d0aa5c5cb60f206d934bd9754723b835e3414ca52342dab294af4
C25 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\SOURCES13.tsv | cf6d847e0ac14c10b88d563ace06f4a7b73f3c3438eb4f18f0db7c070074f14a
C26 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\JOIN13.txt | 302e79094ac58ea7b87f97326a83a13989a82f7e7bfd4fa642ccb4ca51924b40
C27 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\VERIFY13.txt | 7c8acc16242c7ee001b10a96ea993831e1530213e0533574d1096b79fd7db37a
C28 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r2\DECLARATIONS13.txt | 0c2c55056f691f07cf8820eccfb375ea1c165782bc21c4199e4ff1ce7835369f
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C30 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\GATE_SIGN_CL1206_WF_7B_ROLES_AND_DEV_r4.md | 79bc96316ecf67a379aa8125491426a80279e0bf253da220ea5202adaa421d40
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\HANDOFF.md | 027c1adea87dfc543fd655b125ec55bd30a5be0848296a9d5ad3e83eb9d490aa
C32 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\ref22\actions.py | 84136294ab095864d96de0a991f2441b88b3b287e4b2051a6e1ef894cafecad2
C33 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\ref22\bridge.py | 40df866436a1682f5b36f7a13b8c41da5ed4e1e5a641a460c94289bc2af2538d
C34 | sha | T5\cl1328_wf_origin\nuplan_s3_pc22\r3\same_pass.py | 0ad630ae77707e0c5f335529980bc46bd7364c89400c7f46062609b863aecb7c
C35 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10438_10.4.42.241\stdout.txt | 6816506184268936125818bba4a95477a19852870f68f11ac2bedcea7e73e7d1
C36 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10439_10.4.42.241\stdout.txt | 54d574c51eafe1d2e4a0417606a07cecb409f3e0d07006fd66b4926a31283366
C37 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10440_10.4.42.241\stdout.txt | 6c39c59b7bba2600d327f3fda0c3f7a86be9d017fbaaf5c52802ee704d1c8687
C38 | sha | T5\cl1330_keyan10\t1\ISSUED_T1_r4.json | 327f5c1f1ea6c4043399db2e818784542d00d9d1041db8cffcc0bf131b32a57e
C39 | sha | T5\cl1330_keyan10\t1\ACCEPTED_K6_r4.json | bcee27517d1e40b264c9abc217351677093d6e346d11a3d96805a28cbec2e35a
C40 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\outer30_r2\pc24.py | 17242be6c21578e5d41d493c125b14fced12e4b923b5da36cfef1f7a7a4b09db
C41 | sha | T5\cl1330_keyan10\records\primary30_high_20261222_0704.json | 219ea10b466667808584477b3c7c37dfeb0f8dc78a7c91b4cfbf6a521e0d0d3a
C42 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\phaseC08_1118.out | 862c8951846432eef65ff8c66dbb062b85a5b251260b145bbfe391a83892a590
C43 | sha | T5\cl1330_keyan10\records\numeric_sources_ndp_r2.json | 72a19d104199d4acf80bda8c727ce51a40a96c73906b92a615231c8d15c144ef
C44 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\FILES.json | b6dfe63e19d39df5188bdaae8eda574161beca047d452a36bcf27663c323e604
C45 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_t1_pc\entry30\PC_INDEX.json | 989de66f029181d81f7c85712d3f4aa3df1f61f381b67932c05ea6b440c8225d
C46 | sha | T5\cl_mainline_operations_20261222\MTR07_CONFIG_AUDIT_r3.txt | 048c5d5cfaa9b95a38d6a960de6349915f71bc3970fe280dad137e84aead00e5
C47 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\RUN_RESOLVE_02.txt | 94374f97657e9cf761b5676c045a99a100fc063f5eb3a5805ec7fd6f78741a5e
C48 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\pc_accept01\PC07_CHECK.md | 8fe712c5e3625b13dda04acb3ac72fb6a4c66def89ec778e1fb72b923df83583
C49 | sha | T5\cl_mainline_operations_20261222\MTR07_SOURCES.txt | 83a75f8a22a364a7ee9bae1ba9ef91de9c6f2ead9463401e63775ab1ffdd029a
C50 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\ENTRY07_r4.txt | 5f3efa0197478d708a138b90fc9807712b5b605431921ff26ac6fdb17cb2c40b
C51 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\return03\receipt.json | a80b9fdc16821751439546592f4ec63da6c506fdfa061b9b5c53871a72bc7531
C52 | sha | T5\cl1330_keyan10\t1\OWNER_EXCEPTION_T1_r4.json | ca0b4eed3aa78b99f0fc060c912e2401d12de015a5e84262706254186791f14f
C53 | sha | T5\cl1330_keyan10\t1\DELEGATED_T1_K6_ACCEPTANCE.json | a4fb7535bf75161bdd1bec68c63c9d80b7a895534d56d1fd7033a89fb49caf63
C54 | sha | T5\cl1304_keyan10_execution\wayformer\apply_session_r5.py | c343e3ff3388d2f1b60d226e2bdd268ed59beba36879d3d41843237f79064d81
C55 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\phase.py | 0e5b94b219a6e4971a8fdb0c57658ecc47931c892b3ea6160ca9daa7923263fa
C56 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\admin07_118_once_01.txt | 13461925e062a91dcc63083b571ef154db366cf28d31a984679062bb693ae63b
C57 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\prepare07.py | 80e0fc8c4e14035bfa03158ad9255e0b52e95a89b86e347e1f8190034ade82af
C58 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\REVIEW07_REBIND.md | 05cf1b394b2a0c6200b7ce9f2b814db9890f56c701517a6366335400d872e01f
C59 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\RECIPE.json | e96b75160abae3964b547f7fbfe809c8b57a672c3378c7f382827f24aa4517a0
C60 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\CLAIMS_SCOPE13.txt | 154ed05dcc3a20b63e3ed71d58e622e456eaf05ff7ac3965e778d461912dc72d
C61 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\PRE_RECEIVE.sha256 | d03374a2174fc54a45c5dffefb8ef3ed60bbc463ca723562e249c1d3023e4807
```
