# CL1287 | Wayformer 142 入口和开发控制 r1 · CL1285 r3 第二节更新 [N01]
Tier 2 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 18:13 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 本次边界 [C01][C02]
仅交本机文本与逐行差异。项目源文件、控制记录和历史 True 全部保留。七份草稿只做语法解析和以下静态走查，没有部署、导入模型、调用前向、碰留出输入或执行正式尝试。C30 对照原路径和新文件。r1 不能直接拿去运行，两个域须分别重新绑定清单、启动包、名单、顺序与输入，旧环境审批不外推 [C01][C02][C22][C23][C24][C25][C26][C27][C28][C29][C30]。

## 对 r3 的更新和拟议留出范围 [C02][C03][C04]
签署 C04 第 9、13 行所指 C03 第 14、16–20 行取代旧固定置换和相关首选门。C05 第 327 行原为开发测速，C06 第 86–87 行约束摆放。本次按 C01 把同一构造预先写入留出域，留出名单不借用开发名单。这是待审的域扩展，未在 142 核验。原开发 B10 和全账名次证据仍只覆盖原件和原范围。开发全账名次在原处独立验收，不用速度名单替代。换批、地图和其他已签检查不变 [C01][C02][C03][C04][C05][C06][C12]。

- 每域在任何前向前分别固定名单。留出经独立枚举比对与投影后，逐窗核压紧和共同键，用 C08 第 15–31 行的注册键与正 L 排序，平分四层，余数给前层。每层按既有 swap-throughput-v1 哈希次序取前 25，合计 100 个唯一窗。数量不足立即停，不补窗。开发走同一算法和本域缓存。项目阶段把名单、顺序表、模块与缓存摘要锁入预核记录，完成件与阶段许可再绑定。代码重建名单和顺序的身份核验在 C22 第 21–56 行、C23 第 78–86 行、C24 第 12–30 行、C27 第 75–86 行。激活时仍须接受新的实际文件摘要 [C01][C03][C05][C08][C13][C15][C18][C22][C23][C24][C27]。
- 三颗终态逐颗核。名单每窗全部原生输入，包括适用的未满槽输入，以及所有单删除结果，按身份数计至少两个非目标占位才置换，不按锚帧有效数删行，不含替换。正 L 通常保证原生满槽，未满槽原生可能为零。删除后重新计数。四序为逆序与按占位数重置 PCG64 20261111 后连续三次置换。恒等序记录但不计。没有有效置换则停 [C03][C08][C12][C13][C22]。
- T5 先在名单全部原生输入独立重复，原阈值为最大平面差 1e-5 m，概率最大差 1e-6，首选相同。旧只换输入的坐标差和首选逐项记录，不设数值门槛。每个非恒等序仍须实际输入能与原输入区分、能与独立重排及同步输入逐位对上，且只换输入的输出有可检测变化。无可检测变化作为见证失败保留，不归因于未执行 [C03][C08][C09][C12][C14][C22]。
- 同步路径只动内存副本，目标两个位置与空槽固定。核前后检查点、原参数、副本独占存储与实际送入的张量。六路按号前 30 帧 xy 最大欧氏位移不超过 1 mm 且首选相同，任一超线、首选不同、无有效序、见证缺失或身份失败，均阻止写预测账。原生账仅用原模型。可捕获异常记录已得明细和原因后上抛，进程硬中断可能无终态，不能据此续发 [C03][C12][C14][C16][C22][C23][C24][C26]。

## 对旧 C16 第 62–69 行的逐分支静态推演 [C02][C07][C24]
旧 C16 即本页 C07。表内通过表示按源码可到达下一步，没有一次真实执行的含义 [C01][C02][C07][C22][C24]。

|旧行与新行|可继续的条件|另一分支及停止位置|
|---|---|---|
|62 → 65|许可、输入、顺序、权重、整卡均已对上，T5 全过|T5 任一失败或缺行，模型控制失败，未建账 [C07][C22][C24]|
|62 → 65|仅换输入大幅移动或首选变，见证成立且同步通过，继续。旧值 True 与 False 均不参与本次判断|恒等跳过，无有效序、无可检测变化、槽位或张量不符立即停止 [C03][C07][C22][C24]|
|62 → 65|同步恰等于 1 mm 且首选一致也通过|同步超线或首选改变，原参数、摘要或存储隔离失败，保留停止证据，不调用写账 [C03][C22][C24]|
|63–64 → 66–67|控制件绑定成功，指定新目标|无件、路径或摘要不符则停，不以历史检查件替代 [C07][C23][C24][C26]|
|65 → 68|写出器建目录前重读完整控制件，复核顺序、逐项见证、硬门及绑定，使用正式摆放|检查失败未建账。若独占创建失败或中途 I/O 异常则停，已产生的残件保留，不能声称未写 [C07][C22][C24][C26]|
|66 → 69|原 Ledger 按实际索引摘要打开|索引、头、批次或分片错误即停，不能进入成功分支 [C07][C24][C26]|
|67–69 → 70–75|缓存、模型、正式批 128、协议、控制摘要、内嵌字节及共同键序全符|上述任一不符均停。该处已写账，不能说是在写前停。旧固定置换字段不参与判断 [C07][C22][C24][C26]|
|后续 → 76–88|逐行形状、类型、计数与完成件通过，返回供阶段记账|任一失败不得记完成，已记访问不原地重发 [C16][C23][C24]|

开发完整路径从 C25 第 116–130 行直接把原适配器交给共同控制，实际两模型调用仍计入原测量器。C28 的完整控制验收只接受返回成功且资源守护通过，移除旧例外。原四窗历史演练分支仍隔离，不能作 r1 完整控制的通行凭据。原 R7 包及其引用摘要不转用。r1 原生账头用 control_protocol 和完整控制记录标识，未设旧布尔字段，旧消费方若硬读该字段必须先审。两套源码差异见 C29，r3 的限时推估尚不含此项新增同步前向 [C02][C07][C08][C09][C10][C11][C15][C17][C19][C20][C21][C22][C25][C26][C27][C28][C29]。

SUPERSEDED-OK run_full_ledger02.py 是 C20 第 22 行直接导入的开发驱动，原版用于还原历史分支，草稿只替换所列控制。forward142.py、phase.py、prechecks_r2.py、production_ledger_r6.py、run_stage_b_r6.py 为 C02 的相应实件和独立草稿。controls_r5.py、cl807_gpu.py、gpu_rehearsal_r4.py、r6_scope.py 是原控制、见证、资源测量与名单来源，不改动 [C02][C07][C08][C09][C10][C11][C12][C15][C16][C17][C20][C21][C29]。

SUPERSEDED-OK cl807_gpu.py 为同步置换核验源码，cl807_gpu_admission.py 处理资源准入而不替代 b10_checkpoint [C02][C12]。

```claims
C01 | sha | T5\cl1287_wf142_amend04_draft\REQUEST_CL1287.txt | c413d335aeda7a32c95e55d7c5dbca6e7ec15313927f34c7de51e489fcd25c7d
C02 | sha | T5\cl1285_wf142_code_and_slot\REVIEW_CL1285_WF_7B_r3.md | 4f4311e32503c00fb88be4370660fb0b35be8452ca89bbedd234bd7398d87728
C03 | sha | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | b3c1b3b3abc43912f37a3bf4b87448433035652edc1f6d70a8f6e063f4e73ffa
C04 | sha | T5\cl805_wayformer_amendment_04\SIGNATURE_2026-11-30_1842_WAYFORMER_AMENDMENT04_r5_b.md | 80a36269cfa92b217252cf3f2c7d2358e7b15846cd32c65d10bd2b8dc97d920b
C05 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C06 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\forward142.py | 88386abe3ecb5e14056118c5deb6a1fcd444e88dda23440ba01f6e2193980c7b
C08 | sha | T5\cl788_wayformer_ledger_stage_b\code\prechecks_r2.py | 13b88bf6c610f2247997552a8a518219338ae4e9d10534d3415889388e05f5fc
C09 | sha | T5\cl788_wayformer_ledger_stage_b\code\controls_r5.py | 28b88390b3124c6d7364645d694321f2768764fadba247da333160481e120f82
C10 | sha | T5\cl788_wayformer_ledger_stage_b\code\production_ledger_r6.py | dcfb0157d67b7987fcac7b2269bc6ea279c29220bff9163b76a737eb34e627d9
C11 | sha | T5\cl788_wayformer_ledger_stage_b\records\run_full_ledger02.py | af9c4aa2d19e32ee067dc50833e553f60f18f8bcfed8510a089c15e898da9b6a
C12 | sha | T5\cl807_wayformer_noise_production\code\cl807_gpu.py | 95040b976ce95334e4af002abbb6440702356816bb4bcb5a4a8dfd5a8e0923e1
C13 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C14 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C15 | sha | T5\cl788_wayformer_ledger_stage_b\code\r6_scope.py | f72a9229877913fbf15e6ec65cd66740110c74029c1c4df5d38ffce49071a5f7
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\phase.py | 43a2ee41efa82fc7412bb6078a106d0e5505ee0a45cf74ee84bda898bb5a3b78
C17 | sha | T5\cl788_wayformer_ledger_stage_b\code\run_stage_b_r6.py | 0f8bad32627c135db93ebe506845e7314b4e10238e5aace9673aa305cdf4ecd4
C18 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C19 | sha | T5\cl788_wayformer_ledger_stage_b\code\model.py | 1cb19a6ab1dd9751afba41fe1bb0b462a1ffe84c9dfca4458b0a1e2967dc2ab7
C20 | sha | T5\cl788_wayformer_ledger_stage_b\records\run_full_ledger02_r7.py | 6815a2d805df3abd6d968bf29cfe462153d1fda2974ee7d213cdd011f6f7501d
C21 | sha | T5\cl788_wayformer_ledger_stage_b\code\gpu_rehearsal_r4.py | dcb15f83fa1cf35bbef9a5e664104765625b990e588fde975dbfe38d62b42f9a
C22 | sha | T5\cl1287_wf142_amend04_draft\r1\code\control04.py | 942cc266831b0133114737f5cc8238e93b5a9c3ba64efe5c9b7640c115475afd
C23 | sha | T5\cl1287_wf142_amend04_draft\r1\host142\phase.py | 7ad5c20324205cf808c87a05f187548c2e4a6e882174a5aab0fdc4a1dabcfb50
C24 | sha | T5\cl1287_wf142_amend04_draft\r1\host142\forward142.py | 22b6e01929fa5ac7cc95f256b0ef88c6a7abba10485c33f654baa6f6d2358bab
C25 | sha | T5\cl1287_wf142_amend04_draft\r1\code\run_stage_b_r6.py | acd34156702a331fff5c9f93250aee52b874047567bf369eb50fe60a01ab427b
C26 | sha | T5\cl1287_wf142_amend04_draft\r1\code\production_ledger_r6.py | d0461ea281c449143f15e7ba6497220ed9e35922386732744c82375934aaa5ee
C27 | sha | T5\cl1287_wf142_amend04_draft\r1\code\prechecks_r2.py | 0bc38cc31031cedbf022877aef6c75b86c547c30e037488f3d2e353391b4262e
C28 | sha | T5\cl1287_wf142_amend04_draft\r1\dev\run_full_ledger02.py | b7d83b2f0bab58d38d4767acdb006ff84cef1bb212007dfb6b314df4d80bdb64
C29 | sha | T5\cl1287_wf142_amend04_draft\CL1287_r1.diff | e193ea8ab2cc0d284a0b22565c155f930b1b6bf1317e95bef883550df21404b5
C30 | sha | T5\cl1287_wf142_amend04_draft\FILES_CL1287_r1.tsv | fcfd98366b246e6a7e50672baa395e95116c8b85e19afe1fac017fefa86a6345
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
