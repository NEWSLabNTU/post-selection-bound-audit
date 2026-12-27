# CL1294 | AutoBot nuPlan 留出多对象正式接口与科学审查稿 [C01]
Tier 3 - A misattributed opening or a mixed comparison could invalidate the paper claim. Preserve evidence and stop on uncertainty.
Action: none

科研（9） · 2026-12-15 20:48 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**先指定现场服务提供方，暂不送正式访问。** 这次把主入口、独立观察和两项创建的交易顺序写成对接源码。现场签发、持久计次、隔离存储和可信身份均尚缺可验交付，完整环境也未闭合。卡位仍为 MTR 06 释放后的 241 GPU0。本稿只据 PC 既有记录静态审查，未触发任何执行权限、主机操作、真实读取、签发、服务、试验或预约 [C01][C02][C04][C51][C65][C73][N01]。

SOURCES_CL1294.tsv 对照原件相对路径、SHA256 和一基行号。各表中 C 编号后的冒号接原件行号。本目录在 T5\cl1294_autobot_service，T5 为 D:\Codex\2026-10-23\task-5。历史证据与本次静态方案分列 [C01][C75][N01]。

## 1　需要纠正的实际顺序 [C03][C04][C08][C66]

CL1264 第 19 行原建议沿用 CL1260 第 292 行。我撤回这个顺序。主程序第 288–290 行先调用 heldout 构造，读取器第 240–245 行在返回前先执行日志 begin，紧接着读 H5 算摘要。若等构造返回才向独立服务登记，首个内容读取已发生，摘要失败还可能完全没有服务记录 [C03][C04][C08][C19][N01]。

新草稿在 begin 核对第二条前半之后、server 和 ACCESS 两份记录之前，唯一一次向服务登记，并在两份记录完成且服务确认关联之后才允许读取器继续。删除构造后的旧调用。注册应答不明时记录未知，即使退出码为 3 也不推定未用，禁止重试。切换详见差异第 11–46、95–110 行 [C03][C08][C62][C66][C71][C72]。

## 2　现场边界与同次身份 [C61][C62][C63][C73]

- 先在批准范围内绑定用途、配置、清单、独立运行号和授权记录，再生成 release 和两张各自绑定 release 的票。PC 保管人要独占日志，核首条已闭、第二条前半原字节、唯一追加与回读。旧日志工具自身不能证明跨人互斥，独占保管仍须外部落实。第二条、服务登记、reader 记录共同指向一次评估 [C09][C10][C11][C51][C55][C71][N01]。
- site_entry.py 第 27–90 行由独立监督端注入 site.identity，核 site.plan.run 与独立 caller_run。把实际 reader 进程 PID、主机启动标识和进程出生时点、证据目录、外部预期 RUN、票据计划摘要、首行摘要和包摘要合成一个绑定。身份由进程外提供，采证进程只有普通区能力，不持有计次库或签发权。第 93–118 行对实际退出、外部回执与同一绑定再核。现场加载器必须在导入前核不可变包，不能由 PID 文件、命令行或自报 RUN 自证 [C06][C07][C17][C61][C66][C71]。
- accounting_service.py 第 11–122 行及 service_schema.sql 第 3–18 行给出事务草稿。固定额度键跨运行根唯一，先校验独立主体、票和时钟，事务成功后才返回签名确认。目录预约提交并确认独占创建后才可预约文件，计次号逐次增加。首次写入仅记“写入字节摘要（未经回读）”，另核外部回执，文件同步及关闭与目录持久性分列。每次再打开单签单计，禁止自动回读和删除，任一不明锁定并停报 [C11][C51][C52][C54][C62][C63][C71]。
- AFFECTED_CL1294.tsv 第 2–24 行列受影响的九份候选修改、三份新增源码及依赖。ENTRY_CL1294.diff 第 1–290 行为变动，第 291 行起为新增文件。入口保留无条件退出，摘要未签，site_bootstrap.py 仍需现场交付。导入闭包、原始退出、独立签发、认证通道、时钟、恢复后不可回退、封存与终态对账均没有现场证明。CL1252 的合成 SQLite 不可当生产服务。WALK 和 EVIDENCE 只给步骤和验收条件 [C05][C11][C12][C20][C61][C62][C63][C64][C65][C66][C71][C72][C73]。

## 3　论文读法与分组 [C41][C42][C52][C74]

主量 S_k − N6 与增量 S_k − S 分别报 k＝2、3、5。正值表示前者前 30 帧平均误差更小。主量检验相对一次前向修正的收益。增量直接回答多对象比单次替换多多少，必须按窗配对重算带，不能相减两组端点。其表注为「看过 WOMD 与留出单对象结果后提出」，仅描述，不能自行触发或否决扩模型。已有开发和 WOMD 均未定。原两对照的 24 项未全部精确复现则不出新结果 [C03][C37][C41][C42][C47][C48][C52][C58][C74]。

共同支持的三系统均值与逐颗并列，日级带与车辆及日期双向聚类带分别列出。任一 k 甲为阳性，全部 k 带上端低于 Δ 为阴性，其余未定。状态函数为单带输入，现有留出实现返回点、两条带及参照位置。建议事前明确同一 k 两带均支持才记甲，阴性须三个 k 两带均满足，缺带不借单带加强。点值等于 Δ 时原状态可说达到，按冻结原文不能称超过。此处未自行新增裁定。具体阈值、支持、抽样、退化和原件行号列 METHODS 第 2–9 行 [C03][C37][C40][C41][C42][C43][C44][C45][C46][C59][C74][N01]。

CL1232 优先 A，C 兜底，B 本轮不开发。A 任何 K 档或非空机会子格不足 30 窗或 5 车日，关联表全部只留覆盖。L、速度稀疏构成向量跨档整组收起。C 始终只报覆盖和状态，放弃分档效应、机会率、条件均值、贡献、高低差、共同日和趋势解读。无扩展用途时另审 OFF，仅做原多对象目的，不进分组。主封排在描述与分组前，后续失败不重开。A 或 C 均需同步授权用途、读取器、放行单和日志 [C03][C08][C10][C13][C14][C15][C16][C52][C53][C55][C56][C66][C74]。

## 4　环境差异与先行补救 [C01][C68][C69][C70][C74]

ARM、PAIRS、HISTORICAL 三表由 derive_arms.py 从旧运行头、命令和统计回执整理。单动作头与组合子进程的主机 241、设备序号 0、检查点、Torch、CUDA、highest 和确定性字段相符。单动作头有 cuDNN，组合子进程未列，物理设备 UUID 和完整已载库仍缺。两个批长上限均为 128。环境路径、构建与实际字段见 ARM 第 2–73 行，预定值不能当实测。CPU 校正和后续统计与前向分开，H2 绑定核查进程版本不能填为前向版本 [C18][C21][C22][C23][C24][C26][C27][C28][C29][C32][C33][C38][C49][C50][C67][C68][C69]。

**红色缺口为批摆放。** 全菜单原账按窗连续切批，实际组合按窗将选中组合排序去重后独立切批。各系统原序抽核 500 窗轨迹及概率逐位相同，单次选择在各 4817 窗复现。前者只验证原摆放，后者只核单次选择。两者都不能量化组合批对主量或增量的影响。真实组合摆放的动作均值、窗最大值的窗均值和留出效应尚无读数。未来事后臂若更换进程或退到 CPU 不能混作同一 GPU 环境 [C21][C22][C25][C29][C30][C31][C34][C35][C36][C37][C39][C57][C69][C70][C74]。

先补既存现场身份材料。若仍需补证，再另签同环境、同窗、同行位、同批长、同陪行的无标签配对核查，原输出保留作锚，不直接更换已封存输入。原三颗单动作墙钟合计 14721 秒，组合子进程跨度 3463 秒。二者相加除以 3600 仅作两种旧规模各复走一次的卡时参考，不能保证固定模板工期。场地服务与卡位未核，当前未启动。见 METHODS 第 11–16 行的分支与估算 [C01][C22][C23][C27][C41][C67][C70][C74][N01]。

## 5　现在需要负责人决定的事项 [C01][C02][C51][C73]

1. **建议先指定签发人、独立计次保管人及 241 主机管理员，允许其先确认能复用的接口。** 暂不要求任何密钥或真实读写。若四项服务均须新建，初估 3–6 人日。接口、权限及人员到齐后，对接、环境和独立审查预算 135–255 分钟，等待、运行与返工另计。未认领的岗位不能报真实交期。暂缓则无法安全使用唯一追加评估 [C02][C04][C51][C73][N01]。
2. **建议选择 A 并事前批准 C 退路，分开签用途。** 可在充分支持时保留探索证据，直接选择 C 将放弃这些结果。若不扩用途，建议先审 OFF，主表优先，之后不为分组再开。各选项均无额外评分访问，同次的新增 CPU 耗时缺实测 [C01][C52][C53][C55][C73][C74][N01]。
3. **建议先审双带判读及环境补证边界。** 未定映射时不由单条带决定扩模型。补查旧记录无需新前向，不能闭合时再单签无标签验证。部署、演练、一次正式访问及两项不同对象的创建均待独立授权。原 Q6 A 已签，不重复申请 [C01][C40][C41][C42][C46][C51][C54][C72][C74][N01]。

```claims
C01 | sha | T5\cl1293_wf241_exit_archive\REQUEST_CL1293.txt | f368a3e921ab37c60d2272cc2eaefac01d184f4c9e613e917a4e5a8f827a7897
C02 | sha | T5\cl1283_142_slot_and_autobot_queue\QUEUE_CL1283_241_AND_AUTOBOT.md | 3abbc7060462e71c3d7cc3aedea975d251645e12bab44cb195274439913c294a
C03 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1260_main\ho_label.py | e93511be76e366ec5eb2fa378c98dab4aee6dfeebe1380ee1e1327fa4066747c
C04 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1264_offline\REPORT_CL1264_r3.md | 0b755147c0034282de16c2a37391578b3b810a30e320931f62154b2592376fa1
C05 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1264_offline\call_formal.sh | cba76c3aa12dabb1947e63f7a4c8d79b16b92ef1a0e6a9698b82af9b8c9fd101
C06 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1264_offline\ho_start_common.sh | 9703640c4de1aaef0c007a66c4c7321acd96ac41b126aeb467a563b125b218ce
C07 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1264_offline\ho_evidence.py | 47eb92b1c92256566906c0226cb5570932d8c4566ff614d94efdae6a0430f170
C08 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_reader.py | 1c86cd8ef89e1339a6270cdb56910468db3ab55a8bf2268c280e699bb912d85f
C09 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\launch\ho_access_log.py | 3d70a151270ed7031670d45c8c094c9d06b8b4d68839340826ab5df83b3fa57d
C10 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\launch\make_release.py | fd7ad97c1b71c82d41fde225a765b9ca1e97e603c25bc794fd7e4d99516ca85f
C11 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\q6.py | c69e75623cf80f07a51e1acd3ce1264765e597d8b9924df75fa2db80b083c3a9
C12 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\counter.py | 5479500a601673cc995a423126d031b123b2197cafcecf8e0911c7e7c431c063
C13 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\provider.py | 6ef4195b91071eb1c3906f5daf0567df3833932c68d7ea72a06c6096eda2942e
C14 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\audit.py | 8e8a6d95ec6628b64cbe43208ca36df73db2d0fd0629aa14e3dc1536a148ef36
C15 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\scene.py | 3495a47689bff88bd6cf1b39eac576aa1156d7cdb4ec39f0c376beb3db7ea38a
C16 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\history.py | 82f8cb19096717fdbd76fe0414805d331f4a299b47f7ab642d9015d584ca002f
C17 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\isolation.py | af72b376c4f4ab27f036905df46f58f79ece92cd54a1a85c0e0c8d67a5aea2b5
C18 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\make_config.py | 712651fbbd5b8e3440601acf99884b848b6b9db979bea8869a8c51880d7d1aa8
C19 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1260_main\REPORT_CL1260_r2.md | 263b40eaf6c38153f7cef6640b6cb6b0bcec2d4fac595f07651293ecd9d6eec3
C20 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\REPORT_CL1252_r2.md | 680066668fda488c9ed41a45a1665ea49db54afffc91a7d436cbee2f3b84bbdf
C21 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\H1_READONLY.txt | 461ab5454ae5dce97a88108256c3767b4a50a973ac4f43c85def8d4a4f89a336
C22 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\SUMMARY_a1.json | c4ea34986b093bfb429e77e344a8e49390309f8c688ddf75ee40c9a74234e796
C23 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | dd38b1bee51b4434b103090d92172777ee42893a408f4ce1cf33ae4c3f01a074
C24 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | f0c0d73afa8075d17105248c9efa09bbc1f3b16a54238541cc12081811707fd3
C25 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C26 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\P1_START.txt | f81fc9a79ae53d279e670cf9335858892ca464eb9ae472d7b6a21d2ed1e59377
C27 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\P1_END.txt | 3cd607aed54cff24a7f858f5026a9aba8f0aa0d7c67d638ab9870ed400f3da36
C28 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v1\make_config.py | 712651fbbd5b8e3440601acf99884b848b6b9db979bea8869a8c51880d7d1aa8
C29 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v1\ho_child.py | 3d58f6b58b725033baa2989f91cf5f6970fd6a254660a521fb5655407299025e
C30 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v1\ho_core.py | cb7279aa0fae83d1271e92048dd74911dfe4994f01df1cfb88d89e20268b5cb0
C31 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v1\ho_prelabel.py | b0b47e51338bd8196dcba36c3ef74fc972db330b23ba985a00ebb13b62ece4dc
C32 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v1\ho_common.py | f3d6c0d5fa915f66c881dd671d3697b759a699796f79b26f08870afe7603408b
C33 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v1\ho_sandbox.sh | f232d4f50de76c2130aa4a156f3de8299e08842e51a702c0e1a0cc2d9334b116
C34 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_common.py | f3d6c0d5fa915f66c881dd671d3697b759a699796f79b26f08870afe7603408b
C35 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_pool.py | 4e636438b52f54e2d13cbdb6b5f55745b5740126c45f73bb38092314f397a70f
C36 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_child.py | 3d58f6b58b725033baa2989f91cf5f6970fd6a254660a521fb5655407299025e
C37 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_core.py | cb7279aa0fae83d1271e92048dd74911dfe4994f01df1cfb88d89e20268b5cb0
C38 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\H2_BINDINGS.txt | 429647c1a28bc90b34e90a62c85e02e9a00fa776b6f94eb3d65bd9db2ada9244
C39 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\REPORT_CL1183_PREP_r2.md | 062cf5415cddb1591f61e74052fb26ebc0a8613b6c71cc96f2aa22f8b00ffa64
C40 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v1\cl1005_core.py | 4bd5962d8070742bd8bf9eb389ae7df68d7370163b019cf241fd49084a8abae4
C41 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C42 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C43 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md | 3e82ce313b4b16e5aa93b10db45913297cebbf914139399c4b579f3838b26164
C44 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_glue_rehearsal\join_build\bound\postlabel_analysis.py | 37b506e8b0ab35cc05bc891c8ccc9e63c1c6c31acbfc84f9a22a64d3a830e28e
C45 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_glue_rehearsal\join_build\bound\day_bands.py | 6521c64708e3fb823219a240850ddc7092b1cb17dbfb247d829950d0b474b4e4
C46 | sha | T5\cl1005_multi_object_autobot_dev\code\cl253_core.py | e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2
C47 | sha | T5\cl1016_cl1005_dev_gate_and_ndp08_placement\GATE_CL1016_CL1005_DEV_AND_NDP08.md | c4fb617332fc8c35a346ad41b247185e216ef1f793549e20c6d990629d62dd0e
C48 | sha | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\GATE_CL1183_MULTIOBJ_WOMD_RESULT.md | e6ddc557824272f98ebb88274ff140d60c9abb87e3a4f19a46cbbfc022ce1409
C49 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\REPORT_CL999F_APPLY_FORMAL_RUN.md | 81ff46cc8762f8fe03199aff9299feebbbe69e750f99c65ad51e438d3ca61f13
C50 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 2760cbdab981a9f9165a196cfdb7c32431de0af4a2358b08d722fbaed9608ae6
C51 | sha | T5\cl1235_q6_owner_record\RECORD_CL1235_Q6_COUNTS_A_r2.md | 33f18c3e8654f7b5a54235260231144cc992604612c8b4bc6f69c8de095e49e7
C52 | sha | T5\cl1225_owner_q6_and_boundary\DRAFT_CL1225_CL1208_Q6_AND_SCOPE.md | 9e342039cd208910345f6b08f4a67541b65c30adc82da0bace5ef6dab89c12c5
C53 | sha | T5\cl1232_heldout_small_cell_review\SIGN_CL1232_DISCLOSURE.md | 3e03ec9b2ae7444e056669ec4d1f6d8c00f07110bd08425ecc1b60caa5bf8b8c
C54 | sha | T5\cl1230_cl253_q6_interfaces\SIGN_CL1230_Q6_COUNTS_r4.md | 849c61725e61a191da18fd304ae5487341f9ad1376c011be3fce4e206b3037b1
C55 | sha | T5\cl1208_multiobj_heldout_prelaunch\GATE_SIGN_CL1208_HELDOUT_MULTI_DRAFT.md | 1c09eee93da29f6ffdb4065e6be8971d9cdb009e8f2f0ba3fb7b2910ba7d4f27
C56 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\REPORT_CL1230B_r2.md | fbf8fb85456234997abee7d9a7234e346442a95be628c3d72b5101b16d237bfd
C57 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_sandbox.sh | f232d4f50de76c2130aa4a156f3de8299e08842e51a702c0e1a0cc2d9334b116
C58 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\join_labels.py | 421c42acf07ab734f92b39e4d816331241069846de7f9766a1322abd672ac425
C59 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\cl1005_core.py | 4bd5962d8070742bd8bf9eb389ae7df68d7370163b019cf241fd49084a8abae4
C61 | sha | T5\cl1294_autobot_service\site_entry.py | 3bf2a96d355b878aed0648ec212544f25a2473e1b6b7e636bab97b46f7df8653
C62 | sha | T5\cl1294_autobot_service\accounting_service.py | b7df171ee5ba30b20ae372800dcbf9fee99f945581de5747de3a11f04f1918ae
C63 | sha | T5\cl1294_autobot_service\service_schema.sql | 0e447760b042a0a357d926ea595b5b2a825f4934c458130ef420d803f54dabb1
C64 | sha | T5\cl1294_autobot_service\assemble_review.py | 527be1507df6491f836eb97c7c02e31a1e60299fd76bfd4bf18d27519ffbb9a0
C65 | sha | T5\cl1294_autobot_service\AFFECTED_CL1294.tsv | fe52ff62c626a2ddef5ce979fa9b47aa1f401bf8e6c46ae9b0991c146da4d653
C66 | sha | T5\cl1294_autobot_service\ENTRY_CL1294.diff | 20a13c89ef34296e31950bb57841da7100e3cc418a5658f1358d245ef59bbd99
C67 | sha | T5\cl1294_autobot_service\derive_arms.py | 92f1d20ce6abbacb87cb3480f0ef8d3186c31023a8cc698a650659f6cb8fe442
C68 | sha | T5\cl1294_autobot_service\ARM_CL1294.tsv | 4d6ec43df5f4ef9e0da03e1b3dba2e491931706f72604680ee20c21c41911592
C69 | sha | T5\cl1294_autobot_service\PAIRS_CL1294.tsv | 8c001571a596458dee8ae017060d3810eed14649d17c4224d590278ea8e498da
C70 | sha | T5\cl1294_autobot_service\HISTORICAL_CL1294.tsv | ceb008cd173ce65a43e06326abfc37bbef6dec77b1fef56ad5649566623a6497
C71 | sha | T5\cl1294_autobot_service\WALK_CL1294.tsv | 1d55a6cf2bc76b925ac85898e0cbfcbba90c7a7542349661a66b73c05e492573
C72 | sha | T5\cl1294_autobot_service\EVIDENCE_CL1294.tsv | 693395d414a15b38f15a7b543807c9e897af19b62e8fc2d43d1184c46c564af0
C73 | sha | T5\cl1294_autobot_service\SERVICES_CL1294.tsv | b3f97cbc5b4ca6fa1038e797dd600a9a1b407849b6681828a3412c0b925da1fc
C74 | sha | T5\cl1294_autobot_service\METHODS_CL1294.tsv | 4b4dbe53e1bf1f5d22994bcdb9a8f08468adddde73fb455103ae0fdd80d39c7f
C75 | sha | T5\cl1294_autobot_service\SOURCES_CL1294.tsv | 1c1f2549b78447c6486d4c4c6ceb958a2ec0dceb5919130cf51de3312e6dad87
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, readiness limits, estimates, proposals and prospective owner decisions
```
