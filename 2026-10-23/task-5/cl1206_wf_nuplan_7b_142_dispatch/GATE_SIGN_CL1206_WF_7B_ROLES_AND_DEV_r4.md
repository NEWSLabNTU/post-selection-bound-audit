# CL1206｜Wayformer nuPlan 自有 7b 把关、职责与分阶段签字单 [C01][C02][N01]
Tier 3 - A premature permission changes protected access. Hold both stages until exact evidence is bound.
Action: none

科研（9） · 2026-12-14 21:21 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]
**裁定 c，负责人签。** 我接收 241 拟合与 142 构建准备件作静态审阅。暂退回补齐，不能签发启动单。未核到必须由另一个名为「留出线7b」的对话批准的条文。不必为签字另开该对话。CL997 的 AutoBot 准入不能转给 Wayformer [C01][C02][C04][C12][C24][C28][C49][C51][N01]。

## 原文及分工

| 环节 | 原条文 | 谁做、谁批 |
|---|---|---|
| 开发侧盲终拟合 | CL704 清单 27 行「正式盲拟合用获批 dev 标签输入，访问须登记且负责人签」 [C26] | Wayformer 线在 241 CPU 准备，日志保管人协调唯一桌面日志与 CL286，负责人单签，协调方独立核准后才可执行 [C02][C28][C49] |
| 7b | CL704 第 28 行「Wayformer 自己的 7b 逐项核 1–12 并由负责人签第 13 项」。冻结方案 331 行「批准前不列、不读 confirmation」，347 行「批准人、时间及确切批准摘要集合」 [C21][C22][C24] | 执行方供原件，我逐项核，负责人签第 13 项。没有协调方替签权 [C01][C02][N01] |
| 受保护构建 | CL704 第 29 行「密封输入只能在签过的 7b 范围内构建」。冻结方案第 349 行「一台机器按整场景处理所有中心与对象，仅 SDC 享移动豁免」 [C01][C02][C25] | 负责人第 13 项授权后，Wayformer 执行方在 142 单机重建获批的 243 段录制。不得替补或分给 243 主机 [C01][C08][C25][N01] |
| 键、掩码与前向 | 349 行「双方查重复，双向比对遗漏／多余、核全部 30 位评分掩码，前向前交比较器回执」。清单 30 行「同机键／30 位掩码回执通过」 [C23][C25][C27] | 执行方独立枚举并交付比较器原回执。我核两侧重复、缺失、多余、身份差和全部位数，按授权另放前向。第 13 项不代替实际比较 [C01][C02][C54][N01] |

## 决定 A　已同意记账口径，补充后待签

负责人已对 C70 所指的原件第一项同意「待核可能访问」处置。本页整合三项补充，保留原件。此次还没有实际预约或不明访问。签署本项不启动盲拟合，不签署后两项，也不授权查私有目录 [C49][C70][N01]。

### 一、盲态和留出资格分别认定

已核。冻结方案第 330 行要求不查看开发精度或输出，外部只见许可字段。第 337 行要求实物与许可日志，第 355–371 行要求每次启动记账、披露中断、首份成功封存定案，禁止依字段值挑重启。CL439 第 116、136 行还限制失败位置和时序泄露 [C01][C38][C49]。

拟裁定。访问是否发生和研究人员是否看到结果是两件事。受保护进程读开发标签本来就是盲拟合的一部分。若只见许可回执和「待核可能访问」，无人查看私封内容、失败位置或据此调参选跑，暂未发现破盲证据。不能据此宣称零访问、一次成功、盲态已证明或合格封存。若发生越界可见性、按结果选跑或无法核清暴露，标记盲态待审，隔离该系统，报负责人裁定，不把它作合格盲拟合 [C01][C38][C49][N01]。

后果。开发侧存疑不消耗留出侧唯一接标签名额。受影响的系统不能交齐第 3、4 项有效封存及记账凭据，三颗作为一套的第 13 项不能签发。停止后续尝试，封存原预约。获准证据能核清时只追加更正，不涂改旧记录。确认存在首份完整匹配的成功件，按规则复用。确认失败也不自动重试，任何恢复另按 O4 复核。始终无法核清则继续挂起并在台账和论文披露实际已知启动、中断及未知项，不把未知并入零次 [C01][C22][C38][C49][N01]。

### 二、保管职责及确认

已核。正本是本机 T5 下 cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md。CL439 第 116、118、165 行要求互斥追加，协调 CL286 所用快照。CL969 第 112 行把原 CL812 执行方的职责限定为当时 F3 与登记打分。本次材料没有任命现任保管人。没有证据表明额度已尽的留出线 7b 对话自动担任本次保管人 [C38][C49][C69][N01]。

拟任命。请负责人签字指定科研（9）担任本次唯一桌面日志保管人，Wayformer nuPlan 执行方为将来另签后的唯一启动方。授权只涉及正本的管理记录，不含真值或工作进程私有目录。科研（9）在放行前确认独占期、最新摘要和实际尾号，取得 CL286 相关保留期解除或无冲突依据，逐次核对预约、启动和实际结果回执并追加、回读，出现争议由负责人确认。未经任命或无法确认独占即不预约。改任须负责人另行点名 [C38][C49][N01]。

### 三、私有标记的权限、计数与证明力

已核。worker.py 第 258–271 行先校验开发解锁，再独占创建 ACCESS_ 加尝试号的文件，写入摘要、系统号和纳秒时间并同步。其后才可能计算 H5 摘要、校验分组并构造读者。时间与失败阶段可由标记泄露，超出科学读者的许可投影。**已写标记不足以确认打开，未见标记也不足以证明没读**。单查标记无法把「可能访问」改成有或无 [C36][C37][C38][C49][N01]。

拟裁定。当前只有受保护工作进程按代码创建该标记。负责人、保管人、协调方、执行方和审稿人均无本项授予的人工探查权，禁止列目录、查存在性或读时间戳。若确需核账，须负责人另签范围、主体和允许输出，只能由指定的受保护核账程序或独立核账人核验。若技术上只核行政标记且完全不触及 H5、缓存标签和私封科学输出，单独登记一次行政核查，不新增一次开发真值访问，不改原尝试的存疑状态。任何未经授权查看仍属可见性偏离，即使未新增真值访问也须停报 [C36][C38][C49][N01]。

需区分 H5 字节读取、读者生命周期和实际取窗。只有获准且能覆盖相应事件的独立凭据才可改变分类。经认证未发起或已证实在任何 H5 访问前拒绝，可记零并保留原预约。确认 H5 字节访问即记，即使未建读者。成功回执核实后记一次读者生命周期。其余状态保留可能访问，不补造细节，不二次试读 [C36][C38][C49][N01]。

**A 项签署句**　本人同意上述记账、盲态待审及留出阻断规则，指定科研（9）为本次唯一桌面日志保管人，按本页第三项封闭标记 [C38][C49][N01]。仅确认管理权限和处置原则，不授权启动或查看私有标记 [N01]。

负责人 ______　台北时间 ______　签署本修订件最终摘要 ______　日志保管人接受并确认独占期 ______　状态 待签 [N01]

## 签字单 B　正式开发盲终拟合，待补齐后才可签发

拟限定 241 CPU 三颗逐一独立首次尝试，顺序 20261006、20261007、20261008，每颗一次读者生命周期，2915 个开发窗，N6、S、P_diff 按原约束私有封存，不读留出。各颗在允许的发布槽收取许可字段。所有失败保留、停报，不重发。拟每 900 秒发布，时限 28800 秒。操作身份和三颗绑定按 C28、C30–35、C49，原文件三套各 43 项代码及启动器本地摘要核齐 [C26][C28][C30][C31][C32][C33][C34][C35][C49][C67][C68]。

待补为新入口的合成端到端凭据、获准落点、外部签字来源、日志保管与恢复处置、正式走查和独立终审。旧演练有两次合成同摘要，不能覆盖变更后的实际启动器。签署时列出本页、C28、C30–35、C49、补件和最终入口的完整摘要，限定 wf20261006_a01、wf20261007_a01、wf20261008_a01，任何更改重审 [C05][C28][C34][C49][N01]。

负责人 ______　台北时间 ______　批准范围及所附确切摘要 ______　状态 缺件，未授权 [N01]

## 签字单 C　自有 7b 第 13 项，未满足签署条件

| 冻结方案 335–346 行 | 本次核验与待补 |
|---|---|
| 1、2 | 冻结计划 C01 与 D2-B 审定 C06 具备。修订日志和完整 D2 清单须一起列明 [C01][C06][C28] |
| 3、4 | 补正式分别封存的拟合物、无标签套用验收、P_diff 三颗回执及未读声明。没有用合成结果代替 [C01][C05][C28][C49][C51] |
| 5、6 | 补揭盲前锁定证据、模型落点和 nuPlan 08 末轮来源链、待办登记情况。WOMD 08 只关系交卡 [C01][C28][C51][C55][C62] |
| 7 | CL1128 只支持共享映射下的索引覆盖。附暴露版本、历史普查、四标志、两套命中与原跳过项处置 [C01][C07][C28] |
| 8、9 | /tmp3 可用 1314180231168 B。估算情景余量 418269845380 B，含未知并发及场景开销，未实测峰值。仍缺环境、输入和地图依赖、S05 记账、签署空间上限与复核后的绑定。拟用 142 /tmp3/thsxw_wf/wf1206。host142r2 为 UNBOUND。比较器实现含双向差和逐位统计，尚无真实回执 [C47][C51][C53][C54][C59][C63][C67] |
| 10 | 补日带调用、分析、19/44 切点套用与合成端到端证据 [C28][C51][C64][C65][C66] |
| 11、12 | 先批准、构建与比较，再无标签前向、各项封存，再单签接标签。执行方和本次审查未列读 confirmation，须收齐相关声明 [C01][C21][C28][C51][N01] |

第 13 项拟签署句。本人逐项核对以上附件后，仅批准所列输入、范围和主机依序做受保护构建与独立核对。无标签前向须在同机回执及资源复核通过、协调方按摘要放行后进行。任何键、掩码、身份、容量、来源或许可异常即停报。禁止访问真值、修改登记或删除服务器文件 [C01][C02][C23][C27][N01]。

负责人 ______　台北时间 ______　各项工件、日期、确切摘要集合 ______　状态 缺件，禁止签发 [N01]

```claims
C01 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C02 | sha | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 49f7a086e4b3bc82d6ea1c3d26994ca02192c22382e57e05c8aad35b4381ced1
C03 | sha | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SECOND_ROUND_PREP_AND_CAPACITY_20261211.md | dfbf9208d5bd435c2fa78e8994ea1d885942bcdadae7807f12371899ba579a7f
C04 | sha | T5\cl1113_mainline_five_blocks_backward_plan\PLAN_CL1113_FIVE_BLOCKS_BACKWARD_TABLE_CARDS_SIGNOFFS.md | 242b24b62134fdcf67c4e654ba564b753644b4fb40739b4b9b48f62774950984
C05 | sha | T5\cl1119_gate_wf_nuplan_cl1025_sections_3_4_5\GATE_CL1119_WF_NUPLAN_CL1025_SECTIONS_3_4_5.md | 0b4127bdc18b843cfa6219abad97e3d27fbb581c8c8cea1352558234335f50ba
C06 | sha | T5\cl1088_gate_cl1085_wf_d2b_formal_return\GATE_CL1088_CL1085_WF_D2B_FORMAL_RETURN_r2.md | 861b091d9b14bee443084f8e6086897b6270ad7cb9daa9716c13caf6a5fc5847
C07 | sha | T5\cl1128_gate_wf_e1_mapping_and_what_it_proves\GATE_CL1128_WF_E1_MAPPING_AND_WHAT_IT_PROVES.md | 1d1f6d2857a9038404fc7508f75a3390ea01fc8efa6713f37b319ab33ce9e6e7
C08 | sha | T5\cl1165_approval_wf_nuplan_subset60_243_and_xarch_ruling\APPROVAL_CL1165_WF_NUPLAN_SUBSET60_243_BY_SHA_AND_XARCH_RULING.md | 3b7d984094ee334ec8a113552349eb8fccfe305ba7b4665ee77f1465043368d2
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1166_CL1168_SUBSET243_AND_PC_STOP.md | 2d11cedd7ed3f195ed6b182097709a07fcac7f66795b83b6d386d9ed368c9501
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_B_BLINDFIT_A02.md | bf390a20f74030a5dcbe1e3d8f839504872a4f6f8768074be3e84f366ac5d1b8
C11 | sha | T5\cl1025_wf_nuplan_postfit_three_segments\DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r3.md | 577b4dafa1c35afbce2eb15d574a911110282874213884499750a79d3dfc90f8
C12 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_SIGNED.md | 14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a
C13 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C14 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2862_10.2.15.142\stdout.txt | 4e3b39976b47804d63d2d1cd397d6f21a7bd7beea980a4ac84423d21677e78ee
C15 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2863_10.2.15.142\stdout.txt | 101a3c573128f079035d7015f48a67f7adf9bffd6293f3144b76bbd2d6d3a75b
C16 | sha | T5\cl1203_keyan9_scheduling_and_receipts\audit_01.txt | 765ba916526601475d2a8b38f097f2e35293ef188c631a79e8a14ee21ec05324
C17 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2853_10.2.15.142\stdout.txt | cc1b04b4fbb6e260a0551b1deee8e2d41933273896ed7a364c6381ad7ee17e31
C18 | sha | T5\cl1017_ndp08_243_and_118_reuse\RELEASE_CL1017_20_MTR0708_TRAINING.md | e1e65425563191422ebbb74e9b18704f74666a16b22f9e47abac8047c7040d5c
C19 | sha | T5\cl1129_gate_mtr08_delivery04_and_wf_womd_pace\GATE_CL1129_MTR08_DELIVERY_04_AND_WF_WOMD_PACE.md | d517902963c47ef04169151e16e908fbbd09749eecf3b2466ce4298f358c5b96
C20 | sha | T5\cl1104_ruling_mtr08_restart_basis_lab_card\RULING_CL1104_MTR08_RESTART_BASIS_LAB_CARD.md | 847c810bee5cd1fc94c4f5ece0171a6dfa5364f1ce44623357b64bef116f9ca4
C21 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 331 | contains "批准前不列、不读 confirmation"
C22 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 347 | contains "批准人、时间及确切批准摘要集合"
C23 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 349 | contains "前向前交比较器回执"
C24 | line | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 28 | contains "由负责人签第 13 项"
C25 | line | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 29 | contains "独立双向键比对及全 30 位掩码核验"
C26 | line | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 27 | contains "访问须登记且负责人签"
C27 | line | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 30 | contains "同机键／30 位掩码回执通过"
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206_FIRST_r3.md | f9f284d3fc131df76d9310a76b8e46f38ad5d6927f5e809775f2e01c9c3b41c4
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\CLAIMS_REPORT_CL1206_FIRST_r3.txt | de344d7d9e2df1f389958180f0291e90199dc536c1bf1b12456d18db35a283bd
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\sign.json | 9b8ff88de7a6e3137958acd912ef82b2022faa927069c7cff06a9001d43cb5a9
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261006.json | 1b6c94b946bd3d4dca8c6778cc99cea77307d8d0d6e9c1e84874176d0b2c5885
C32 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261007.json | 564eb44ef6a63c6dd992a5153e1111f436d0ca3c37000b0afc1407b530e42e96
C33 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261008.json | ab8a2aae36134db0ca52f9457b4a469e4202cf62f8620b7abdd8b9faa86e9338
C34 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\launch241.py | 4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7
C35 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\launch\blindfit_launch.sh | 6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35
C36 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C37 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\supervisor.py | 256a25eec8ae0dc0b7b1a6026f3fe68ee038fcdd06dd0450a29a9ce3cfdc5476
C38 | sha | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 032201e7e82d70e27cc6e5dc94ecb1335199d2fc0821520760307448984eb252
C39 | sha | T5\cl997_heldout7b_approval_package\SPLIT_REPORT_LINES_EXCERPT.txt | 860e4923a5f0abd44502a3108b0dd5036030f69c82ad2523b639d38d1bc666ab
C40 | sha | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v2.md | a29d025feb99a5632f553d861b573ec9e58933bc2f82963e6db61fac060e3116
C41 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s05_drive.py | 36d05ea454a71ed835cc24d38c715ba5353174a10cc7fa371306aa91b5c0294c
C42 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb243_job_v4.sh | c4a77316a930dda0447cf4d1e02ce65fba0faa5058212df807eb194176c0b0d9
C43 | sha | T5\cl447_wayformer_train_h5_build\evidence\s14\real\real\plan.json | c54a86a681454e6cd11af7f6d388c9a680af0156c92e0033ad8df18b8e0dc9f0
C44 | sha | T5\cl447_wayformer_train_h5_build\code\s14\run_wf_dev_h5_v1.py | d0e939f6e861bd6b56644c97438ba8d309bd5a0e8bf17018fc31948f323a66b2
C45 | sha | T5\cl133_dev_to_241_and_783\tools\base_dataset_provenance_cl133.py | 651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7
C46 | sha | T5\cl133_dev_to_241_and_783\tools\cl133_guard.py | 4bf6687104d073b0db88e860990cc34ac23adda50635cbd634b8dd74ae364780
C47 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2871_10.2.15.142\stdout.txt | 11050e9b07c6ea601bee67a2fba69ecf21687f28ef49f3ad2a0e02c3d3862533
C48 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\SUPPLEMENT_CL1206B_CAPACITY_AND_CODE_r3.md | 4565ffd67f22b05e968fba35b8c9727707ebb0d0cc8c464f02b84aadc87eb00e
C49 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_LOG_r2.md | dccdfd4e26ddb3d4e41aef1ba799e2e1a7cddc63479dd029b7271c3a90f9f879
C50 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\CLAIMS_REPORT_CL1206C_LOG_r2.txt | 3965fa9239d5ddd9825c0e68c4ccb922e85d3b393146c92ed9febe27c00ae3cb
C51 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_142.md | efd45f939fda0b44edea719443f7e6a4ba08b071ea4aac946980095d29dc30e1
C52 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\CLAIMS_REPORT_CL1206C_142.txt | 1e3fe2aaba4ce22e0d81144769edea98677b68ad833ec21fd3df533532c3e180
C53 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\phase.py | 43a2ee41efa82fc7412bb6078a106d0e5505ee0a45cf74ee84bda898bb5a3b78
C54 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\census.py | 234fa360f038d179edc3db52f9e777ad5d40bfa3bb1b17ebd4fcbd508ed58635
C55 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\build142.py | 88a3635d54fb426105d36ed4e039c74411d6ec3e73f0d013c32f1fc9f2217c13
C56 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\forward142.py | 88386abe3ecb5e14056118c5deb6a1fcd444e88dda23440ba01f6e2193980c7b
C57 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\grid.json | bc71ee8074bd98b4f1eaa04adf95cc1fa97047bef4ba8178eb95c10c5b349283
C58 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\convert142.py | 3acd0b6b3c2bc6da725ff67bcdcfa6c32eafbbc79b3605f1a74821fe64337897
C59 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\contract.json | 630fea0c37c0ad2ad9628e7625e4ebc23f9efd5b3a95a7f99772e02e1650b524
C60 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\receipt.template.json | 958230b79ca0ab0fdfb39bc5d5639a4943efd2a6f2bc857c8d4a3a53d58a103c
C61 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\conversion.template.json | 3f52913bac6b6d61b54794fbd21d93671dc71ae5d97921fba14686ddbf851424
C62 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\models.template.json | 2fac349b4c94859421ce6b0dcf9e85bd8c8faa6402cb68260b3144e246ea5227
C63 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\inventory.review.json | 27c19cd9613da37cc873073dc7bbb5524ddf3a771ff4e71c0766a9a83943039a
C64 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\apply\actions.py | 6508c241e17ee653b075fc59e12d2042260ffe1d332ae12757aae3a280657e68
C65 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\apply\handoff.py | cee9800ec3db3eb9150eeaf6702beef02864cfd2bdf4e9c2c10f38f0f7bd2e66
C66 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\apply\bridge.py | 3d1fcfbf2b2d7fcd03abd6c0938c141d24358a4b0491117dd8dfa21ef87be125
C67 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\source_audit02.txt | 19f2e7a6b3d589d73e9231f10b3e78637d4e85fc316516749b30ade8697370ab
C68 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\review_sources.py | 0274d9968afac2ba9ad4462bf47f6447a9aa75699b28e8c845aa1ffc527d2dc9
C69 | sha | T5\cl969_handoff_keyan_3\HANDOFF_CL969_KEYAN_3.md | 115f54cd931da0492e6c43ad42a2d6eb30687a863ce924de5c3820dee1f04757
C70 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\OWNER_CONDITIONS_CL1206A_20261214.txt | 3694f5b9059c7c1df8c72bd97c1a1d9e455194d3583293620b2f729817fa3882
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
