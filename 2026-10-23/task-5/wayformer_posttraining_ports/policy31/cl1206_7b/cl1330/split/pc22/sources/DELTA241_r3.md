# Wayformer nuPlan | 241 构建、独立比较与分机交接 [C53][C54][C55][C56]
Tier 3 - A wrong source or handoff may invalidate the unique read. Keep the protected entry closed.
Action: none

**待审，未签发。** 科研（10）本轮限定 PC 代码、既交行政凭据及新增合成。未接站、未列读留出、未碰私件、真值或原封存，未再办开发或调卡。本文与清单供审核，不能启动作业。CL635 v6，research-core 与 research-analysis。[C24][C43][N01]

## 第 13 项最小裁定 [C21][C22][C23][C51][C52]

建议明列接受 CL999C 原独立枚举逐键有序投影作为既有独立结果，授权后在 241 才验证同批投影、场景、历史来源和新写入。保留 243 段整批与原口径。R 第 339–343 行、F2 第 97 行与 WF 计划第 331–349 行要求独立来源、双方查重、双向核键、逐窗原资格与全位比较。原文字未指定重复扫描分片。[C21][C22][C23][C03][C51]

**分歧处置。** 禁止从已有 ego 名单反推。身份见证必须命中独立原始摘要。若审核不接受同字节见证，另批原 243 的 enum/independent.json 按原序投影直交受保护核对，接口为 independent_projection。未核其留存，未申请重扫。原证不符即停，不切备用路径。[C06][C10][C21][C31][N01]

- **独立证据。** #6281 第 24、32 行，243 段、2430 分片、4817 键，缺多重复均零且顺序一致。第 36 行和 #6366 第 16 行均记 5446e179… [C65][C66]。后者第 60 行为生产回执 332ce77c… [C67]。第 38、41、53–54 行分别钉旧 manifest、原清单、safe 与场景总表。这里只用历史管理字段。[C01][C02][C03][C08]
- **推导。** 原启动脚本 3154–3157 行、作业 165–166、182–185 行和枚举器 62–99 行绑定原 Task B 及配置。Unix 原点，步长 15000000 微秒，含边界容差 25000，等距取早，单片连续原帧 161，隔帧取 81，锚点为下标 20，每段上限 20。原函数 144–165 行要求前 51 个采样均有效。故独立枚举逐键的第 21–50 位必然全真。该性质来自入选谓词。两个网格版本另钉。原转换入口与 CL1206C 网格所列转换摘要一致，仍须保留原 81 帧转换依据。三元组摘要不覆盖全部转换字段。[C04][C06][C10][C11][C12][C13][C14][C15][C18][C19][C44]
- **权限边界。** 点名原清单与同缓冲分组、原场景及映射、生产回执、原 manifest、from243 下的 rows.cbound.json、identity_sha256.txt、coverage.out、scene_sums.txt 和 safe/safe_keys.json。绝对来源与读取集见 port241 的 T、S、PATHS。仅用四个按序身份字段重建紧凑 UTF-8 三元组，原始行文件新摘要用于跨阶段防漂移。旧文件绝对前缀不当现址。safe 的 key 与 qualified 只作额外核对。未授权原 AutoBot H5 或原 DB。[C05][C07][C08][C09][C26][C31][C34][C51][N01]
- **实比。** 241 保护域沿用原写入器、整场景、原资格函数 217–253 行和计数，按新 H5 中的 ego 组与原场景校验。独立键和起点、场景资格位、新写入前 30 位均须相符且全真，按城核对后才可申请前向。旧批 144510 位零差无权代替新实比。故障保留原现场，禁止用缺窗后的子集过关。[C02][C03][C16][C17][C19][C20][C21][C25][C26][C31][C34][C54]

## 实装候选与分工 [C53][C56][C57]

- 采用 site241/SOURCES.tsv 的 50 项，以 site241/delta.diff 核相对 TREE 的两处入口改写。早期 review241.diff 仅留底。241 使用 /home/thsxw 下新独立一级根，禁卡。#10436 为行政快照，环境、配额、锁、目录、空间与 inode 须在原审批流程实核。构建主机的原 39 项校验保留。新版前向摘要与工具表须在两端按各自用途绑定。[C35][C39][C40][C42][C53][C54][C56][C57][C63][C64]
- 总 inventory 含 241、142 两表。241 的 peer.sources 与 peer.mig_uuid 对应 142 同名值。grouping_proof 钉 mapping22.json，grouping_sha256 为其外部摘要。初始配置不放 roster。获准后 build 读取清单单一缓冲并调用原助手，build 回执保留 roster。project 保存同序 batch。apply 按原 r5.application 受托链获取。R5 之外的应用测试、独立日带由其他岗承担。[C34][C41][C53][C55][C61][C62][N01]
- 241 发给 142 的研究载荷限历史缓存。经签原阶段证据另走受控链。send_history 和 receive_s20261006、receive_s20261007、receive_s20261008 由单次受托通道服务接入。收货核逐件摘要、前序、预算与本地 ACK，保留原端原件。原站代码表用于重算前向工具摘要。执行站点仍需受托服务、实测环境与写入依赖、原件和传输许可、隔离及运维核验。通道方法见 attach241.exchange，无自选连接或重发。[C25][C27][C28][C34][C39][C41][C53][C55][C63][N01]

## 本次新增验证 [C30][C36][C59]

- proof.py 经原枚举器及 Task B 处理 244 个模拟分片，涵盖等距、交叠及末位失效。243 键两种有序投影相同，7290 位零差。拒收 17 项，含两侧同错。原资格函数实调，写入侧为模拟位。PC 无 h5py，未验证真实 H5 读写。[C30][C31][C32][C33][C50][N01]
- joincheck.py 沿用原合成元数据。三颗共 12 项本地引用替换，原字段保持，拒收 7 项。未重复执行既验的收发或前向。checksite.py 核 50 件代码摘要和编译，模拟 3 段 4 窗分组到 batch，拒收 5 项。未运行生产入口、受托服务、正式拟合、应用或真实传输。[C29][C36][C37][C38][C45][C46][C47][C48][C49][C56][C58][C59][C60][N01]

原第 1–12 项仍按 ITEM13 和主线汇集结果核齐后再签。开发三颗已对账，不重开。签批、受保护构建及新比较验收、前向许可、套用与封存、唯一连接依次办理。没有放行推定。[C23][C24][C43][C51][C52][N01]

**第 12 项本人声明。** 本次 Wayformer nuPlan 工作中，本人未列举或读取 confirmation 数据或结果，未查看开发 P_diff 私有输出，未开封。已知范围包括公开代码、行政回执、开发锁定及对账状态和本机合成。本人无已知例外。[C24][C29][C43][N01]

SUPERSEDED-OK PLAN.txt 用于独立来源与掩码，PLAN_JOIN.txt 用于另一次分机回执引用验证，两项均保留。首轮门检因同目录两项计划名称相近而拒绝，现标明分工。第二轮因历史摘要缺逐行绑定而停，补原文凭据。[C30][C36][N01]

```claims
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 62063aa2939c58e7ec692c8c47b295cb88b7144069a5e85d2c5c57265486ab91
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 676262f0a57dc6fc8650e2f1c70193da64d7398a7d4774a511a51104cdb1b2dc
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999C.md | 750fae9ae86e30389924f02cbff1b0bc918ee40b221f3916c75470a1696823de
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\p4_243_prod_fresh.sh | 2b6dc9cccc5ef3c53f9fd534b9898f99aa6295ce059ff9a175a0739a0ff0cbe2
C05 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\p6_241_prod_fresh.sh | 6e1848bba655b9785dbb4d70eab24094276a31b490895bdb6e2484e3502aad40
C06 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb243_job_v4.sh | c4a77316a930dda0447cf4d1e02ce65fba0faa5058212df807eb194176c0b0d9
C07 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v4_r2.sh | 770767f127398c93ce6d3b7a460e146ee6aedf0977642e2aafaa645a708ae908
C08 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_build_receipt.py | d9cd32f186ec58784b1206b75c039d8318dfad18e358ecc47a16b871aec0b5cf
C09 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\protected_eligibility_param_v1.py | d6881880b6024da25c830df2a4423f9a79986826521c5e4545bffb9cc20dc2b0
C10 | sha | T5\cl965_heldout7b_apply_entry\exec2\enumerate_recordings_v1.py | 35e213f754dc977eeac5f8536681b22de6b202104e276e996992f7b12fff462c
C11 | sha | T5\cl965_heldout7b_apply_entry\exec2\anchor_grid_v1.json | abf3d93a7320a41f5b184f4ca9a0fd65dfada2c6473c6b21912bab5a592563ab
C12 | sha | T5\cl965_heldout7b_apply_entry\exec2\anchor_keys_v1.py | 4f8ba77c4cf30c066eadf61521e67a4c8163e0f5a51079e4363d0a6efac9b42e
C13 | sha | T5\cl965_heldout7b_apply_entry\exec2\coverage_v1.py | 926efa8a247f4395c522d3b5ae8d1f7aa9c345eabbf9cee62812a6078143f156
C14 | sha | T5\cl999_heldout_protected_build_prep\exec_build\originals\enumerate_dev_anchors.py | 6d014c7f71e6dfd1e3a1018e75572f948fa1238fcfb6952e59777e45e43596d2
C15 | sha | T5\cl999_heldout_protected_build_prep\exec_build\originals\task_B_config.json | 8d4c91fdeb0989b4abc69476614140d02eb9a4c842f0504db50ab4039459833a
C16 | sha | T5\cl999_heldout_protected_build_prep\exec_build\registered\eligibility_v1_0_1.py | 0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945
C17 | sha | T5\cl999_heldout_protected_build_prep\exec_build\registered\registered_counts.py | c5a099e586dbe35f20f7b4c1915459c36451b5991524f6dafdec3cd0ad1d23f9
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\grid.json | bc71ee8074bd98b4f1eaa04adf95cc1fa97047bef4ba8178eb95c10c5b349283
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\census.py | 234fa360f038d179edc3db52f9e777ad5d40bfa3bb1b17ebd4fcbd508ed58635
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\build142.py | 88a3635d54fb426105d36ed4e039c74411d6ec3e73f0d013c32f1fc9f2217c13
C21 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C22 | sha | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 032201e7e82d70e27cc6e5dc94ecb1335199d2fc0821520760307448984eb252
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\ITEM13.md | 9ce23debb2905ec6a2c88591487327901cd88521903f9b92c7bf34a401eb8bf7
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\split.py | 7f2121a5217c4adacd0ff6788b01dd2a6c918db0da06f6feaa38a25b0a9552f3
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\keys241.py | af3ed499bc1367abe868ebb37b9287c1bc59c5818c27c83fc5f9871dd8ce34cd
C27 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\receive.py | e219a97b2543d74b7c6a04a8ae257966948a8179862ab3ee3ec905a36f28bd54
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\return_bridge.py | 1f371df1a8d78c3786f05bfd3818572882dc9ef96403023168613aeee932b1ee
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\RECEIPT_PC22.md | 75bb12d2bf8d553b5833ea1924ef2b8084c491c0960cca4edefb47238a43fbb4
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\PLAN.txt | 250b984c51f8cc3bab3c5c42299369dbeec945e1aeb649dc1a10628a61a520af
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\reference241.py | b8e96f57db5dd40f6acb5bb91b0cf5bea4da774eb887ae2eacc7b35c53c70b98
C32 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\proof.py | f0c62ae961a8a22187a60cdbc887e7020532a4d0091b5995b773c2f03d3d8976
C33 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\proof01\receipt.json | b5c4d85ac4f149c18dd32d3f92838fc6abaab7d2e48c716656acb57641c7e0ed
C34 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\port241.py | 7411a9f0467dcf92ea7fc7315f9eebea783060161dd67adca83b0b912c911419
C35 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\review241.diff | 3a310f2cd6bb83f838381fb831e65cc61f61958b2c1e9a058419524a5f5a819a
C36 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\PLAN_JOIN.txt | ddee2aeab4e5e2b279f16f52fb43a8bf7c045581cc4be588196243c0462cb602
C37 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\joincheck.py | 5115f039a867a3289c644440dcd1b765482f302f1e98b49c01d930a3efd59d98
C38 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\join01.json | 73ef397eb18dfda9f4ec4ab367fee20ffa5c11da6a628d68a3d858f12110acaf
C39 | sha | T5\cl1303_keyan10_mainlines\wf142\phase.py | 328448bc0e5207b8d452eb0741169d2a391376a1fb2d58241e9dfa55aef7fef2
C40 | sha | T5\cl1302_keyan10_preparation\wf142\r3\host142\forward142.py | d7cef10ff90a03ba3bd946443bac80d4abbf0e7a471ef73d4287e2718e7ed588
C41 | sha | T5\cl1304_keyan10_execution\wayformer\apply_session_r5.py | c343e3ff3388d2f1b60d226e2bdd268ed59beba36879d3d41843237f79064d81
C42 | sha | T5\cl1306_keyan10\nuplan\TREE.tsv | 0b50e750647e09514b75fc96e7b72148fa2321239f4a8d7790bb797fbd350c83
C43 | sha | T5\cl1330_keyan10\wf\WF241_RECEIPT_r2.md | 612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce
C44 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\build_c_bound_lists_param_v1.py | e4fdf39e7495f12395342b9c84236492f589e716abc245bff25a3b1001b77d54
C45 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\check01\summary.json | b002838be257fac53da0da35197e896892ab0a6cb9960b29e3c3296ea03ec521
C46 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\run01\project.json | 85e10768a780ff7894901816683f2ec0977f73b16d7db828208dd3c831c254f3
C47 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\run01\s20261006.json | 78b887ddac0e9f7a5b0370ff46b0366af05535e183cd04ab6d018d24145409ca
C48 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\run01\s20261007.json | 84b170a5670dc74ad61aa457fe652ec0adbc825815f25aedfa7374cf9254ee25
C49 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\run01\s20261008.json | 2b209832e968423e8777ddf8a24b3dbd16777a537b0b49acfa84053352f75a4e
C50 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\stdout01.txt | 94d29ffb146ba6a93897f3046f35da71771fa0ee413533a80c270c787aa97be3
C51 | sha | T5\cl_mainline_wf_nuplan_pdiff_rehearsal_20261219\OWNER_WF_HELDOUT_BUILD_HOST_20261219.txt | 5eecc9f7043c7e2afc8711fd8278b8ad04453f68a93dc89c6cec05c891eb7d97
C52 | sha | T5\cl_mainline_wf_nuplan_pdiff_rehearsal_20261219\OWNER_WF_OLD_CPU_PACKAGE_AND_APPLY_HOST_20261219.txt | f9d58e89bea1493aaa3e8d01ff05fcfc278a32556f41d15fd7daa1261d8d5f14
C53 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\phase.py | 59a72d248cd6b9a4296bc9f220bed8b513a03a9990c98fba9d43d41a740425bd
C54 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\build142.py | 0cda383a1bdc5d94848072ff084ba098d40a29f12ad659d59c43b6a4cd92d44d
C55 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\attach241.py | f111a1cb17a03967637c5481a561c12854a5258bf2d80a3720dea26a43cfa527
C56 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\SOURCES.tsv | e3254f837fefc5c80ffc8fd520d9d08efb86feee90d39f6b499cd29575e034bf
C57 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\delta.diff | cf27cd7a47442c79d208db74faf77065965657b85eae96a59b4126da80349e61
C58 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\checksite.py | 5a784b3c3f96613cd1a5917f0041d48ecfe5e736d2ae99bbbf3e2f28d9d49030
C59 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\PLAN.txt | 7cdd70947282dabf17006d028451b93b302537e9f38ea834014a655c02159658
C60 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\check01.json | a963c97db3c5f39fa7dd1a4bf12aa41bf06b5e5141dab9be8fd412d6296cb688
C61 | sha | T5\cl1330_keyan10\wf\approval22\roster22.py | 8be0c79fdf8e66d35a147eb287b92dbbf124620e9b465f7fa725b191908e5cb8
C62 | sha | T5\cl1330_keyan10\wf\approval22\mapping22.json | 96334abe06a097a9464e33a9a1586ff5f1f43d43dc7a53bdb51728804c9038bb
C63 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\mig142_pc_r1\joint_lf\forward142.py | e37f483ba6d8101e3b8584fdcba9449e9e1ed4787fce623b6f3f55cf3311ca88
C64 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10436_10.4.42.241\stdout.txt | d131e556fee52b64d4cbbbc7ae6f4754fe153127ba5a0257b37801a5cf8a6669
C65 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6281_10.4.42.243\stdout.txt | 24 | contains "5446e1797a46957934186659670aeba45cef8e6c184bb8a1b9d6d3c8c8fc7346"
C66 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 16 | contains "5446e1797a46957934186659670aeba45cef8e6c184bb8a1b9d6d3c8c8fc7346"
C67 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 60 | contains "receipt sha256 332ce77cf38500845624132fe1251fbfdbc921e83f6e0c2a20249b54abcd0721"
N01 | nocode | Scope of this PC work, limitations and pending authorizations
```
