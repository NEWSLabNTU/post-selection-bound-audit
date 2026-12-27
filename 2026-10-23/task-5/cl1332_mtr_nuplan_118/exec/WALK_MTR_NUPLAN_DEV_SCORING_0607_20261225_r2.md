# MTR nuPlan 06、07 开发集评分：走查（第 2 版）

Tier 3 - 漏看一步，标签可能白读一次，补不回；恢复途径：本件只读代码和回执，不放行 [N01]。
Action: none

写于 2026-12-26 09:37。**本件代替 `WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225.md`** [C40]，因为评分包换成了第三版。申请件不变；证据清单也出了第 2 版 [N01]。06、07 走同一条路，只有种子、检查点和账本不同 [C01][C02]。每颗开两次标签：先可用性判定，再打分 [N05]。

**结论：机器能先查的都查过了，还不能放行。** 剩下的是：

- 负责人签两句：打乱次序超线、装批差异 [N03]。
- 四次读取逐次签 [N03]。
- 第 7 步打开真实标签文件，不碰标签就演练不了 [N05]。这一段代码和 Wayformer 07 真实开过两次的那段相同，只换了登记摘要、种子和日志标题 [C33][C34][C35]。第三版没有动它 [C41]。
- 第 9 步对账，要在 06 开标签的前一刻做 [N02]。

上一版写着“没有演练过”的四步（拷账、部署、全量名单、全量打分），现在都在 241 上用真账本和造的标签跑过 [C36][C37]。

“入口”指 `scoring_entries.py`，“读标签层”指 `access_io.py`。行号取自凭据 [N05]。

|步|进程和代码|读什么|留给下一步|这里会怎样停|停了怎么办|谁演练过|
|---|---|---|---|---|---|---|
|1 建两种装批的索引|118，`index_mtr_ledger.py`|生产账本，只读|INDEX.json 及摘要|分片摘要或行数不对|没花标签，查因重跑|两颗四套账各 2,915 窗，全量跑完 [C30]|
|2 账本搬到 241 本机盘并复核摘要|241，`copy_ledgers.py`|Lab Drive 上的四套账|本机副本|空间不够；断线；摘要不对|没花标签，续传|**做完了**，每套 2,915 片逐片核过 [C42]；在 241 重建索引，四套都与 118 的摘要相同 [C43]|
|3 部署评分包第三版|本机到 241|第 1 步的摘要|程序包|没绑定就拒绝，入口第 61 行 [C04]|改绑定，重跑单测|**做完了**，单测两颗各 13/13 [C05][C31]|
|4 核对评估名单（a1 模式）|241，入口第 67 行 [C06]|无标签输入、开发集缓存|A1.json|身份或名单不符|没花标签|**全量两颗都过** [C44][C54]|
|5 全量合成标签演练|241，正式启动器|真实账本加合成标签|用时和内存峰值|内存、磁盘、写盘|没花标签|**两颗都全过** [C36][C37]|
|6 可用性判定，开标签之前|241，入口第 73 到 90 行 [C07][C08]|放行件、回执、名单、分组表；整本正式账先读一遍|两个新建输出目录|任一绑定不对就拒绝|没花标签。日志没写，可以重来|全量演练里各有 36 种错误绑定，都在开标签之前被拒 [C29]。真实的次序回执：没有签字的处置件就拒，签了才过 [C32]|
|7 可用性判定，打开标签|241，读标签层第 111 到 134 行 [C10][C11]|开发集标签文件|访问日志一行；ACCESS.json|打开失败；打开后摘要不对|**这次已花掉**，报负责人|合成标签文件演练过；真实路径这一支**没有**，见上 [N05]|
|8 读 795 窗并判定|241，入口第 98 到 104 行 [C12]|标签|F3.json，两份|某窗重复读；分组或链接异常；两份都写不下|**这次已花掉**|全量演练过 [C36]；同一份标签文件 Wayformer 读过，795 窗全过 [C13]|
|9 对账|本机与 241|访问日志|日志回到本机|两边日志不接|停下，不打分|Wayformer 做过；MTR **没有** [N03]|
|10 打分，开标签之前|同第 6 步，另查证书索引、装批处置、判定结果 [C07]|证书回执、处置件|—|没过判定就拒绝|没花标签|装批处置件同样试过该过和该拒 [C32]|
|11 打分，正式账|241，入口第 105 到 118 行 [C14][C15]|2,915 窗标签；正式账再读一遍|正式得分两份|**读账本出错；进程被终止**；两份都写不下|**这次已花掉**，标签在内存里，补不回|**全量演练过** [C36][C37]|
|12 正式账的严格数值界|入口第 119 行 [C16]|内存里的标签|FORMAL_RADII|出错只记失败，不停 [C17]|正式得分不受影响；界缺失|全量演练过 [C36]|
|13 打分，证书账|入口第 121 到 134 行 [C18]|证书账，**开标签后才第一次读**|证书得分两份|出错记失败并结束|正式得分保住；证书得分缺，不再开标签|全量演练过 [C36][C37]；注错只在小规模、用 06 的包演练过，正式结果保住 [C19]|
|14 证书的可用性描述和数值界|入口第 135 到 146 行 [C20]|内存里的标签|两份描述|只记失败|同上|全量演练过 [C36][C37]；注错同上 [C19]|
|15 关日志、对账|读标签层第 139 到 142 行 [C21]|—|READ_COUNTS、日志收尾|写不下|结果已在，补对账|全量演练过 [C36]|
|16 打分后的残差核对（T6）|241，不再读标签|已存得分|异常窗清单|有异常就标出|不停，解释前处理|注错只在小规模演练过 [C22]|

## 量到的用时和内存

|颗|从头到尾|其中打分，两种装批|单个进程最多用|整机最少还剩|
|---|---|---|---|---|
|06 [C36]|5.2 小时|2.4 小时|7.7 GiB|55 GiB|
|07 [C37]|6.6 小时|3.8 小时|7.6 GiB|50 GiB|

真读标签时，判定和打分是分开的两次启动，中间要对账 [N02]。每次只用 0 到 7 号核 [N02]。

## 第三版评分包多了什么

- **三秒终点误差。** 每个动作多存一个数，标“描述用” [C45]。登记的指标、收益、数值界逐字节不变 [C46]。独立重算过 [C47]。
- **次序处置件的入口。** 回执超线时，只有“原因已查明”和“负责人签字”两件都绑到这份回执，才放行 [C48]。少一件、错一件都拒 [C32]。
- 其余文件和上一版相同，差异全文 [C49]。

## 等待、共享和先后

- **等待：** 开标签之后没有任何一步在等显卡、等人或等网络，账本已在 241 本机盘 [C42]。
- **本机盘：** `/home` 是机械盘，与别人共用，已用约 97% [N05]。演练时最少还剩 242 GiB [C50]。真读之前再看一次空间，不到 200 GB 就先停 [N02]。
- **共享：** 访问日志与别的会话共用，写入时加锁，编号取当时最大值加一 [C23]。本机那份日志的保管方要排队，每个用途单独一笔 [N02]。
- **内存：** 正式和证书的得分都先放内存再落盘 [C24]，全量占多少见上表。
- **四次读取的先后：** 06 判定，06 打分，07 判定，07 打分。前一次对完账才开下一次。06 出错时 07 还没花，可以先停 [N02]。
- **后面几颗的输入先查：** 07 的账、索引、装批回执在 06 开标签之前已经齐了 [C43][C37]。还差两句签字 [N03]。
- **不算收益：** 整条路不算、不打印任何策略收益和事后上界 [N05]。这是主线总表（二）给“先评”的第一个条件 [C51]。第二个条件，08 用哪个检查点，计划里早就写定：第 40 轮跑完的那一个 [C52]。

## 登记里会让整件事停下的规则

- **判定不过：** 该颗不打分 [C25]，报负责人。
- **某窗标签损坏：** 该窗搁置，回执写成“要负责人处置” [C26]，Δ_MTR 锁不了。同一份标签文件，Wayformer 07 读完 2,915 窗没有一窗损坏 [C27]。
- **正向并列（CL176）：** 本入口里没有这条规则 [N05]。它在后面的可加性读数里。NDPNet 就是读完标签后停在这一条 [C28]。能先查的是无标签的并列暴露，两颗都是 0 个动作 [C53]。
- **最后一步怎么重来：** 第 16 步不读标签，换新目录重跑 [N02]。

SUPERSEDED-OK WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225.md 绑它的摘要，只为说明本件代替的是哪一份；内容以本件为准 [N01]

```claims
C01 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C02 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C04 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 61 | contains "require(FORMAL is not None"
C05 | output | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\test_units_s07.txt | regex ^UNITS PASS 13/13$ | exactly 1
C06 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 67 | contains "if mode == 'a1':"
C07 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 77 | contains "check_preconditions(req, formal, root, mode == 'score')"
C08 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 88 | contains "formal.read_predictions(meta)"
C10 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 111 | contains "number = log_row(request, purpose, 'reserved_before_open')"
C11 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 134 | contains "raise ValueError('whole H5 digest differs; access unusable')"
C12 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 98 | contains "result, count = gate.run_gate(es, asm, F3Reader())"
C13 | output | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\RECONCILE_REAL_F3_S07_OUTPUT_01.txt | regex ^F3_READ_WINDOWS 795$ | exactly 1
C14 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 112 | contains "formal_files.collect(formal, labels, first=True, prediction_reader=read)"
C15 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 118 | contains "event(primary, 'formal_committed'"
C16 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 119 | contains "stage.radius_stage(primary, 'FORMAL_RADII'"
C17 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 191 | contains "rigorous_enclosures='undetermined')"
C18 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 124 | contains "cert = ledger_from(req['certificate'], 'certificate')"
C19 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\small_s06_b.log | regex ^PASS R13 formal result survives:  | exactly 3
C20 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 146 | contains "stage.radius_stage(primary, 'CERTIFICATE_RADII'"
C21 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 139 | contains "json_new(destination/'READ_COUNTS.json'"
C22 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\small_s06_b.log | regex ^PASS R14 residual flagged, other windows unchanged: T6  | exactly 1
C23 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 69 | contains "fcntl.flock(stream, fcntl.LOCK_EX)"
C24 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 109 | contains "self.actions.write(canonical(row)"
C25 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 64 | contains "f3['passed'] is True and"
C26 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 121 | contains "receipt.update(status='owner_disposition_required'"
C27 | output | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt | regex ^(READ_COUNT 2915)$ | exactly 1
C28 | line | T5\cl1329_keyan11\REPORT_T1_FAULT_CL176_20261225.md | 29 | contains "规则**：某窗的交换增益矩阵里"
C29 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\full_s06.log | regex ^PASS R03 refused before the label file:  | exactly 36
C30 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_facts_08.txt | regex ^IDX index_[a-z]+_s0[67]\.out INDEX .* windows 2915 actions 2563170$ | exactly 4
C31 | output | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\test_units_s06.txt | regex ^UNITS PASS 13/13$ | exactly 1
C32 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_dispositions_02.txt | regex ^DISPOSITIONS 2026100[67] PASS 16/16$ | exactly 2
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\DIFF_vs_wayformer_s07.diff | 8bf15f4ecf210beba3d4b7e2b6b5a5b3bfc586534eec2c9a9ce9a51c2ccbd9f9
C34 | output | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\RECONCILE_REAL_F3_S07_OUTPUT_01.txt | regex ^CHECK access_h5_digest PASS$ | exactly 1
C35 | output | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt | regex ^CHECK access_opened_usable PASS$ | exactly 1
C36 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\full_s06.log | regex ^REHEARSAL PASS 51/51 \[\]$ | exactly 1
C37 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\full_s07.log | regex ^REHEARSAL PASS 51/51 \[\]$ | exactly 1
C40 | sha | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225.md | 1dc26216d714c1bae22bcc707fe1c831789a8b25b9686051051272dbcd691e8a
C41 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C42 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\copy.log | regex ^COPIED prod_[a-z]+_s0[67] shards 2915  | exactly 4
C43 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\index_all.log | regex  INDEX_SAME [a-z]+_s0[67] [0-9a-f]{64}$ | exactly 4
C44 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\full_s06.log | regex ^PASS R01 a1 | exactly 1
C45 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 18 | contains "DESCRIPTIVE = {'top1_endpoint_3s_mm'"
C46 | output | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\test_desc_s06.txt | regex ^PASS every other field and the best action are unchanged$ | exactly 1
C47 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\full_s06.log | regex ^PASS R09 independent recomputation, formal  | exactly 1
C48 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\order_gate.py | 20 | contains "object order over the line needs the investigation and the owner disposition"
C49 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\DIFF_vs_bound.diff | 90d8f1a280cf15a64217e9c6133ec4a4338c536a138d3bcefe7db98ff0d5e1a4
C50 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\watch241.txt | regex ^.* free +242G  | exactly 1
C51 | line | T5\cl_mainline_mtr_nuplan_dev_20261225\JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md | 19 | contains "Δ_MTR 在看任何策略收益之前锁定"
C52 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 75 | contains "use the checkpoint at completion of epoch 40 of its predesignated run"
C53 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_facts_08.txt | regex ^TIES 0[67] .*"tied_actions": 0 | exactly 2
C54 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\full_s07.log | regex ^PASS R01 a1 | exactly 1
N01 | nocode | 分级说明、收件人和配套文件
N02 | nocode | 我的安排或承诺
N03 | nocode | 没有做、没有量或还没有结果的事项；要别人定的事项
N05 | nocode | 由代码和回执直接读出的事实
```
