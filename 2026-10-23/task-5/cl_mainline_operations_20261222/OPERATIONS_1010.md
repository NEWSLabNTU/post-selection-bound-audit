# 五个模型的实验进度与交接

Tier 1 - 错记环节会漏排工作。逐项回到原回执补正，本文不签发实验。
Action: none

**2026 年 12 月 22 日 10:10，台北。** 对照[论文总表第 8 节](../cl_mainline_board_20261222/MAINLINE_BOARD_20261222.md#L307)，八组主结果已收三组。今天优先推进 **Wayformer nuPlan 留出前向** 和 **DenseTNT WOMD 首读收货**。两件可以同时进行。已完成指有该项的正式记录，训练结束、合成演练和程序仍在运行各自单列。〔[C01] 307–320 [C02] [C03] [C04]〕

## 本班逐项安排

| 模型与数据 | 最近可证的进度 | 谁负责下一步，何时交接 |
|---|---|---|
| **Wayformer nuPlan** | 三颗开发集首次拟合已锁。未取得留出前向启动凭据 | 科研（10）统筹四岗并行，见下表。第 13 项签定后先构建和比对，前向用 142 GPU0。无需等 MTR 08。〔[C03]–[C09] [C37]〕 |
| **DenseTNT WOMD** | 09:52，06、07 已闭合，08 已预约且进程在位 | 原 118/241 保管岗在三颗闭合、真实退出和原件核符后收一次。主线核过门颗数、Δ、W4、W2、W1 和原带。若 08 未闭，不能把两颗当最终表。〔[C23] [C33] 8 [C34]〕 |
| **MTR nuPlan** | 10:00，06、07 为 40/40，退出 0。08 在 142 GPU1，已核 16 轮双份回执。06 已有开发账与证书 | 训练岗沿原号完成 08。开发岗现在核 07 末轮、06 既有结果和各自放行范围。单颗检查可前移。策略收益须等三个正式原生误差确定本模型的 Δ。〔[C29] [C30] 75–89、167–176、257 [C31] [C32] [C38] 386〕 |
| **MTR WOMD** | 139 机时 09:48，08 C 已完成 3,040 窗、1,686,745 / 3,150,786 个动作。07、08 顺序主对照已收 | 139 原岗核 08 C 生产和读回。按原程序接 08、07 的证书。07 旧 C 的尾态未明仍需单列。留在原卡。〔[C01] 313 [C27] [C28]〕 |
| **NDPNet WOMD** | 09:52，三路各已进入下一组，已走完至少 5+3+3 组。进程内进度，尚非 107 组验收 | 241 原岗续算。每次交接比 CPU 增量和组序，遇停顿核实际原因。独立计时不能加进组数。〔[C24]–[C26] [C35] [C36] [C41] [C42]〕 |
| **Wayformer WOMD** | 正式主表三颗、原计数对照和补充比较已收 | 按原范围保留结果，另核噪声编号与资格映射，原封存记录不能替代后续效果表。〔[C01] 318 [C02] [C47]〕 |
| **AutoBot nuPlan** | 正式单换、Q6 已收 | 保持留出关闭。已完成的旧批次核验可供 Wayformer 申请复用。〔[C01] 317 [C16] [C17]〕 |
| **AutoBot WOMD** | 正式主表、原计数对照和终点误差汇总已收 | 使用既有结果，避免重复计算。〔[C01] 316 [C02]〕 |

每个模型仅覆盖总表中的研究范围。分开的噪声和辅助实验不随主读自动结项。DenseTNT 正控沿用本人限定例外，P1 未认证，24 格残差越界，保留全部 49 项标志。P2 仅支持所设剂量下的恢复和对应打乱后的衰减，不据小结果推出零效应。〔[C01] 261–265、312 [C33] [C34]〕

## Wayformer 的四条并行任务

| 接手方 | 现在做 | 可以验收的证据 |
|---|---|---|
| 142 原岗 | 将旧整卡前向和回读改绑到 GPU0 指定分区 | 设备身份、同一数值配置、前向及回读的实际入口和差异。GPU1 的 MTR 训练继续。〔[C03] [C07] [C29] [C43] [C44]〕 |
| Wayformer 原岗 | 在 241 准备沿用旧转换场景和独立枚举，核对名单与时间 | 预期与实际逐键比对，查重、遗漏和多余，每个窗口的 30 位全部逐项比对。获准后才可使用受保护输入。〔[C06] 331–349 [C07] [C09] [C37]〕 |
| 241 策略岗 | 核准三个首次成功记录与策略套用，检查 K31 和 19、44 分档 | 按原来源、次序与封存摘要的合成核验。使用真实封存件时由受信流程在原域核实际字节。〔[C20] [C45] [C46]〕 |
| 统计岗 | 将 K31 的合成输出送入原配对统计和日带 | 可复核的合成结果、支持与异常处置，不用开发收益挑版本。〔[C06] 344–347 [C07] [C09]〕 |

科研（10）汇齐第 1–12 项及职责声明，主线负责逐项审核并交负责人签第 13 项。第 13 项要点名 241 转换场景、独立参照、主机和批准摘要。策略参数、真值及封存文件不向 142 发送。前向只用历史缓存，结果回 241，再按冻结顺序完成策略和唯一标签连接。〔[C03]–[C10] [C20] 35–58、109–136 [C21] 135–164 [C37] 13–16〕

**封存证据。** 已绑定五份登记版本和三个训练末轮，三次拟合各有首份成功、退出与对账。归档证据限于主管声明和两端记录，原许可不扩大至留出。要在送签时明确本次套用接受的历史证据范围，保持封存与首次成功规则。〔[C05] [C20] [C21] 135–164 [C45] [C46]〕

**设备。** 10:05:45 的分区快照为 7g.40gb，6,042 / 40,443 MiB 已用。该次命令其后提前中止。10:07:31 补核成功，CUDA 只见同一分区，GPU0 有两条计算记录。两个时刻的观测不能证明此前一直空闲，也不能证明已经启动。241 的 /home 与 /mnt/evo 当时分别可用约 1,084 和 50 GB，新写优先采用 /home 的获准位置。〔[C22] [C39] [C40] [C43] [C44]〕

**缩短准备时间。** 48 份本机引用核符。旧独立枚举以 51 帧均有效为入选条件，窗口中的第 21–50 帧按零起始编号全为真。旧回执绑定了 243 段录制、2,430 个分片、4,817 个有序三元组的摘要，另有 144,510 位全核、位差为零。若批准复用此批，先在原域核齐独立摘要及键、起始标识与时刻，才能据入选逻辑逐键给出预期 30 位。新写入的每一位仍实比。仅凭总数相等不能复用。〔[C08] [C10] [C11] 62–99 [C12]–[C14] [C15] 165–185 [C16] 24、32、36 [C17] 56 [C18] 113–130 [C19] 45–54、75–100 [C35] [C36]〕

**交接责任。** 我在每次交班时对照以上八行。未启动的行交代缺哪一件、谁在办、下一次何时能给出实物。只更新了机器状态而未解决依赖的行继续列为未启动。

```claims
C01 | sha | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 281ae9341ae52be08c63a6c7be6043d0c03ecdf70a7a8b3ec708d94b6f8a3189
C02 | sha | T5\cl_mainline_meeting_20261223\BRIEF.md | 866889669247b2c648a4bc019ed1e5b7f24843cf0afa6cb94bc893b6ef12da51
C03 | sha | T5\cl_mainline_mtr_nuplan08_gpu1_20261219\OWNER_MTR08_GPU1_AND_WF_MIG_20261219.txt | 059b068f0c46e80494d7c0b30d79ffa45f160f0f09154bb99e06fa10bc174b0c
C04 | sha | T5\cl_mainline_wf_nuplan_pdiff_rehearsal_20261219\OWNER_WF_HELDOUT_BUILD_HOST_20261219.txt | 5eecc9f7043c7e2afc8711fd8278b8ad04453f68a93dc89c6cec05c891eb7d97
C05 | sha | T5\cl1330_keyan10\wf\WF241_RECEIPT_r2.md | 612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\ITEM13.md | 9ce23debb2905ec6a2c88591487327901cd88521903f9b92c7bf34a401eb8bf7
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\bindings.tsv | f79d7cec9c1dfb75dc7f6609bb3a11c1ebc9450c4f0ae3cc278966a8cd186499
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\RECEIPT_PC22.md | 75bb12d2bf8d553b5833ea1924ef2b8084c491c0960cca4edefb47238a43fbb4
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\keys241.py | af3ed499bc1367abe868ebb37b9287c1bc59c5818c27c83fc5f9871dd8ce34cd
C11 | sha | T5\cl965_heldout7b_apply_entry\exec2\enumerate_recordings_v1.py | 35e213f754dc977eeac5f8536681b22de6b202104e276e996992f7b12fff462c
C12 | sha | T5\cl965_heldout7b_apply_entry\exec2\anchor_grid_v1.json | abf3d93a7320a41f5b184f4ca9a0fd65dfada2c6473c6b21912bab5a592563ab
C13 | sha | T5\cl999_heldout_protected_build_prep\exec_build\originals\enumerate_dev_anchors.py | 6d014c7f71e6dfd1e3a1018e75572f948fa1238fcfb6952e59777e45e43596d2
C14 | sha | T5\cl999_heldout_protected_build_prep\exec_build\originals\task_B_config.json | 8d4c91fdeb0989b4abc69476614140d02eb9a4c842f0504db50ab4039459833a
C15 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb243_job_v4.sh | c4a77316a930dda0447cf4d1e02ce65fba0faa5058212df807eb194176c0b0d9
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 62063aa2939c58e7ec692c8c47b295cb88b7144069a5e85d2c5c57265486ab91
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 676262f0a57dc6fc8650e2f1c70193da64d7398a7d4774a511a51104cdb1b2dc
C18 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\protected_eligibility_param_v1.py | d6881880b6024da25c830df2a4423f9a79986826521c5e4545bffb9cc20dc2b0
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\census.py | 234fa360f038d179edc3db52f9e777ad5d40bfa3bb1b17ebd4fcbd508ed58635
C20 | sha | T5\cl1304_keyan10_execution\wayformer\apply_session_r5.py | c343e3ff3388d2f1b60d226e2bdd268ed59beba36879d3d41843237f79064d81
C21 | sha | T5\cl1307_keyan10\OWNER_CL1307.txt | 0e6acc4b40dff48b3f22d258f4c2d7f690867bd9b3dcdda2ceeb1f3559bc3d1b
C22 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10436_10.4.42.241\stdout.txt | d131e556fee52b64d4cbbbc7ae6f4754fe153127ba5a0257b37801a5cf8a6669
C23 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10434_10.4.42.241\stdout.txt | ed8ee2ddd16907a6198283382ac1e53bfba706243e0f1c56d05af3da53a9bba0
C24 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10435_10.4.42.241\stdout.txt | afdf3d1fd65a76d10a572c23466fc04367b6c5c8a0f930878e7a7abed89e9310
C25 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10432_10.4.42.241\stdout.txt | 725bafca282d85f9f85bf7452af59271f79571db663d6bf566ff144abbeafd3e
C26 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\retained107\GROUPS_CL1318.tsv | 55a7608372c08aaafd3dfcb8ab2c4556d967dab8472f8a1381c1bdca521b1952
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\phaseC08_0951.out | 440d301318a30e49117fbb1d6d6ef96833aa35dc015704e2e518b17fe3f9fde4
C28 | sha | T5\cl1330_keyan10\records\primary30_high_20261222_0704.json | 219ea10b466667808584477b3c7c37dfeb0f8dc78a7c91b4cfbf6a521e0d0d3a
C29 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3258_10.2.15.142\stdout.txt | d2e74cd8c992cc1d49114da0e5a76d51d301d1fc49dfee137326f7e30fe78b04
C30 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C31 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258
C32 | sha | T5\cl1108_ruling_mtr_nuplan_s06_first_and_correction\RULING_CL1108_MTR_NUPLAN_S06_FIRST_AND_CORRECTION.md | d590818d726949cd032d314f69f33d520aa8f184b1089213fa8c55e997683d9f
C33 | sha | T5\cl1330_keyan10\t1\REQUEST_r4.md | 8c9b02032ac90c6bda062a7ed012996f49eec9acced6e15ceb388037fba31946
C34 | sha | T5\cl1330_keyan10\t1\ISSUED_T1_r4.json | 327f5c1f1ea6c4043399db2e818784542d00d9d1041db8cffcc0bf131b32a57e
C35 | sha | T5\cl_mainline_operations_20261222\check_morning.py | 57e6aee8a6629e396cf5927381ab21197de022e14f4c013079fbe95be62ee721
C36 | sha | T5\cl_mainline_operations_20261222\MORNING.txt | 5d7c7db4975aaeb5e75b943fee72b39905eb0664299209da929997520ccd0716
C37 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\GATE_SIGN_CL1206_WF_7B_ROLES_AND_DEV_r4.md | 79bc96316ecf67a379aa8125491426a80279e0bf253da220ea5202adaa421d40
C38 | sha | T5\cl_mainline_board_20261221\MAINLINE_BOARD_20261221.md | 54d9e82654fb15e4ae736849f63108b331b0150fd038e7d8cccb3176fda56df6
C39 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3260_10.2.15.142\meta.json | a2e1c9da4cf07201ec1d4046173d7b611230e06645c235ecc6ea040a9063c971
C40 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3260_10.2.15.142\stdout.txt | cd1d82ca40144c09cabddaed4fe7ee0f6cb91d5c184aee6ee3ffc061d671c9bd
C41 | sha | T5\cl1330_keyan10\ndp\s5_buckets_pc.py | 3a01e7adbecc5a8c753ace14512959ac2c7e3961b17031257979bc794f69befe
C42 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\retained107\schedule.py | bf7a511a29f628e09a68d68eaea4718399efb67399c2af08772c6e670ca164c3
C43 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3261_10.2.15.142\meta.json | e65292baa773085d6d839d1b26f2e49b43af3ffa9484909ce3b2c0adb4d4196b
C44 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3261_10.2.15.142\stdout.txt | ca228884a5d0cff9960c01eed47013971265a31493a2e9bc51a0b90925b56f67
C45 | sha | T5\cl1330_keyan10\wf\approval22\desk22.py | 31e4f2e08a92452fcaf07f1c9958ed3f8d00c6e5453cb6ac2c11b86b321cce8c
C46 | sha | T5\cl1330_keyan10\wf\approval22\desk22.json | 9b0b270a050f58c2661561e05f91bc2640b0341303feacbe1229fefe4a024b48
C47 | sha | T5\cl1328_wf_origin\after_supplement\routes.json | d9cea4bde5fe18042e831d023a3b6670e1fa8e72e18b5cd92f8eea3064772f17
```
