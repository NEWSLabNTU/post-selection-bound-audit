# 把关记录 CL1023：MTR WOMD 对补充 CL1020-34 乙节的回报（133 与 139 共用领段队列）

Tier 1 - 若判错，噪声段漏算、重算或让卡空着，或者把时间表排错；恢复途径：噪声段不读标签，可以重算，主线账本没有碰 [N01]。
Action: none

写于 2026-12-12 18:36，会话「科研（8）」（统筹）。本件取代同目录未带 r2 的那一稿（门禁拒绝：第 5 节一行缺标签，内容未变）[N01]。技能发布 `T5\cl635_skills_release_active` [C01]，审查工具 v6 [N01]。交付方：「MTR WOMD（241）」（CL829 执行）。回报写给科研（7），由我接收 [N01]。

这件事服务的论文内容：MTR 在 WOMD 上三颗种子的噪声对照（登记的读法要求三颗都满足 R(0.01 m) ≥ R(0.1 m) [C02]）和幅度曲线（曲线没有论文句门槛 [C03]）。两者都是辅助实验，不是主句 [N01]。

## 1 结论

- 交付接收：摘要与主聊天给的一致 [C04]，回执为通过 [C05][C06]。重试 60 秒、显存门、给 DenseTNT 让卡、共用领段表、写 NAS 的办法，都对得上脚本原件（第 2 节）[N01]。
- **时间表不成立**：回报说两台在 12-14 09:33 到 10:23 之间一起跑完 [C07]，但外推脚本里没有 DenseTNT [C08]。DenseTNT 08 主账本按估计约 12-13 03:15 在 133 开跑 [C09]，估计要 20 到 28 小时 [C10]；它在跑时 133 的队列一段也不起 [C11]。按我的估算，两台大约在 12-14 17:28 到 21:43 之间结束 [C12]，这是估算不是实测，假设见第 3 节第 4 条 [N01]。
- 四条意见的处置在第 3 节。现在不需要给执行方发新件，服务器上已挂的队列不用动 [N01]。

## 2 核对表

| 项目 | 原件 | 结果 |
|---|---|---|
| 交付摘要 | 本机重算 [C04] | 一致 |
| 回执 | `flags: 0`、`RESULT: PASS` [C05][C06] | 通过 |
| 新队列已在两台启动 | 139 [C13]、133 [C14] 的启动记录 | 执行方的 ssh 记录，我没有连服务器，未独立核实 |
| 队列包与本机脚本是同一份 | 包摘要表里的队列摘要 [C15] 与本机文件摘要 [C16] | 一致 |
| 重试 60 秒 | `share_queue_r1.sh` 第 25 行 [C17] | 一致 |
| 显存门 12,288 MiB，133 上有 DenseTNT 账本进程就不起 | 第 53 行 [C11]，进程名样式在第 26 行 [C18] | 一致 |
| 零幅 32 窗核对在服务器队列里做，不过就停 | 第 66 行起跑 [C19]，第 69 行查四个字段 [C20]，第 70 行停队列 [C21] | 一致；结果文件留在服务器的种子目录里 |
| 139 的曲线段要等 08 证书读回 | 第 111 行 [C22] | 一致 |
| 领段：一段只有一个主人 | `claim_r1.sh` 核表摘要 [C23]；表摘要钉在队列第 24 行 [C24]；两台同时领 80 段的演练 [C25] | 一致；演练是执行方记录 |
| 133 写 NAS：临时文件、落盘、改名 | `noise_share.py` 第 4 行 [C26] | 一致（`atomic_write_bytes` 的实现在别的模块，没有读） |
| 133 写 NAS 的段，核对通过才改成正式名 | 驱动第 17 行选核对程序 [C27]，第 54 行改名或报失败 [C28] | 一致 |
| 写盘拖慢显卡超过 5% 就不再领 | 队列第 116 行 [C29] | 一致 |
| 新程序仍带登记算术的逐位核对（N2 每个对象） | `noise_share.py` 第 23 行用 `noise_reg` [C30]，第 183 行打开核对开关 [C31]；`noise_reg.py` 第 93 行在导入时装上 [C32]，第 72 行不一致就拒绝 [C33] | 一致；N1、N1b 的那一半在 `noise_curve.py`，没有读 |
| 新程序与现有程序逐字节相同（每颗 8 窗） | 执行方记录 [C34] | 执行方记录，CPU 替身模型；真实显卡上没跑过 [C35] |
| 并行写完从 NAS 读回无差异 | 执行方记录 [C36] | 执行方记录 |
| 139 证书退出后的空闲显存 | 18:15 读数：证书进程 6,444 MiB [C37]，空闲 11,032 MiB [C38]；相加 17,476，比门槛多 5,188 | 算术一致；读数是执行方记录 |
| 两台一起跑完的时刻 | 外推表 [C39][C40]；外推脚本不含 DenseTNT [C08] | 不成立，见第 1 节 |

## 3 四条意见的处置

**意见 1：把 08 的 N2 0.01 m 八段放进共用表，是否有授权。**
- 事实：补充 CL1020-34 乙节只点了曲线段 [C41]；补充 CL1017-35 定的是每台的次序（N2 0.01 m 三颗在曲线之前 [C42]，前四项排完才开始曲线 [C43]），没有写 133 可以算 08 的 N2 0.01 m。所以两份补充的字面都没有授权，执行方自己在回报里也说明了 [C44]。
- 裁定：追认，不改表。这两份补充都是统筹写的约束，不是负责人的裁定，所以由我定 [N01]。
- 理由：08 的 N2 0.01 m 是登记读法的前提 [C02]，两台合领比 139 独做完成得早；它排在全部曲线之前，合补充 CL1017-35 的次序 [C42]；登记算术的逐位核对在新程序里仍然生效 [C31][C32][C33]。
- 风险：新写盘程序没有在真实显卡上跑过 [C35]，第一批真实段恰好是登记项。若第一段出现拒绝、核对失败，或核对计数为零，队列会停下报告，我再定是否把这八段交回 139。
- 没选的办法：把这八行从表里拿掉。表摘要钉在队列里 [C24]，改表要停掉并重起两台已挂的队列，登记项反而晚完成，没有科学上的好处。
- 一处说法不准：回报说不这样做 133“只能空等或插队” [C44]。133 自己的前四项做完后本来就可以领曲线，不会空等。不影响裁定。

**意见 2：133 领的段只有 NAS 上一份，要不要回拷。**
- 裁定：不回拷。
- 理由：这些段不读标签，可以重算；写入是落盘后改名 [C26]，核对通过才用正式名 [C28]；每片的摘要另有一份运行账本留在 133 本地盘 [C45]，日后任何一方都能重新核对 NAS 上的内容。回拷要把约 431 GB [C39] 从 NAS 再读一遍，而 133 同时在往同一处写，可能触发 5% 停领规则 [C29]。
- 什么会改变这个决定：生产里出现 NAS 不可写或文件错误的报告行；或者以后的读数要求全部段在同一台的本地盘上。
- 没选的办法：回拷到 139 的本地盘。它防的只是 NAS 丢失，代价上限是一张卡重算 133 领的那些段。
- 没核到的：139 能不能读这个 NAS 目录，我没有查。

**意见 3：零幅核对的读取靠本机轮询。**
- 事实：核对本身在服务器的队列里做 [C19]，四个字段缺一个队列就停 [C20][C21]，结果留在服务器盘上。本机的观察脚本只是把结果读回 PC [C46]。PC 重启丢的只是“读回”，核对和它的结果不会丢。
- 裁定：不改，不发补充。服务器端的自动核对落盘已经有了。
- 剩下的缺口：观察脚本读到三颗的零幅结果就结束 [C46]，之后曲线的零幅核对没人读。某台夜里停下，要到下次读数才知道；这期间另一台照样从表里领段。约定的读数时点：12-13 08:10 起由执行方的观察脚本读；12-13 晚上和 12-14 早上各请执行方会话只读一次。
- 没选的办法：在服务器上再加一个核对程序。它与现有的重复；核对不过时判据不许自动放宽，所以也减少不了空档。

**意见 4：133、139 的下一项，和 DenseTNT 08 主账本一起排。**
- 先更正时间。前提“12-14 约 10:00 两台同时没活”不成立：133 从证书段结束到 DenseTNT 08 主账本结束这段，由主账本占着 [C09][C10][C11]；之后 133 先做自己的五项约 9.67 小时，再领共用段 [C47]。估算两台在 12-14 17:28 到 21:43 之间结束 [C12]。假设：DenseTNT 约 03:15 开跑、历时 20.4 到 28.4 小时、139 不被拖慢、证书段按外推结束 [C48]。这些都是估计。
- **133 的下一项：DenseTNT 噪声 A，三颗依次做。** 每颗推断约 50 小时 [C49]，只能在 133 上做：跨卡结果不逐位相同，改容差的路已经关闭 [C50]，负责人 12-11 已同意撤回 139 的准备 [C51]。
- 它排在 MTR 曲线之前：DenseTNT 噪声一就绪，133 不再领曲线段，曲线由 139 独自做完；按执行方外推，139 独做约到 12-15 00:54 至 01:44 [C39][C40]。依据：登记的噪声项先于没有论文句门槛的曲线 [C03]。这是我们自己线之间的排序，届时另写补充给两条线。
- 前置都在我这里：审合同 r3 草案、收 DenseTNT 噪声的首小时交付、写正幅派发。主账本最早约 12-13 23:39 结束（估算）[C47]，所以这三件要在 12-13 白天做完。若 r3 审出问题，133 接着领曲线，不会空。
- **139 的下一项：现在定不了。** 139 上只有 MTR 的环境；曲线做完大约在 12-14 晚上到 12-15 凌晨。候选要先查两处：MTR WOMD 线自己的后续服务器项；能否把别的线的段移过来（要先过跨卡逐位重现）。我在 12-13 18:00 前给出决定。
- 139 显存不够时的对策：139 每 60 秒重试，133 照样从同一张表领段；但 139 自己的五项只能等。12,288 这个门槛的出处，我在旧队列和两份回报里没有查到。请执行方在第一段真实噪声跑完后报进程的显存峰值，我按“峰值加余量”重新推门槛；没有推导之前不改。

## 4 回报没有写、或与原件不符的地方

1. 时间表没有计入 DenseTNT 08 主账本 [C08]。回报只写了没有计入别的用户的负载变化 [C52]。
2. 队列演练第一次没有全过：139 上三个案例失败 [C53]。原因是演练的替身目录缺 08 证书读回文件，队列因此正确地等待；第二版演练补上后两台全过 [C54][C55]。队列文件在两次演练之间没有改 [C15][C16]，启动脚本里写明并机器核对了这一点 [C56]。这是演练工具自己的缺陷，自行修正合规，但回报正文应当写。
3. 第 3 节意见 1 里那句“只能空等或插队”不准 [C44]。

## 5 没有核的，和原因

- 两台服务器上的一切现状（队列在跑、证书进度、显存、磁盘）：我不连服务器，都是执行方的 ssh 记录 [N01]。
- 这些文件在 PC 上，我没有读，按工具类关闭（Tier 1，可重算）：`verify_reg_seg.py`、`verify_curve_seg.py`、`zero_reg.py`、`noise_curve.py` 里 N1 的核对、`atomic_write_bytes` 的实现、两版演练脚本的各个案例、安装与发送脚本 [N01]。
- 133 核对 NAS 上的段时，读到的是不是服务器盘上的内容而不是本机缓存，没有核 [N01]。
- 12,288 MiB 的出处没有查到 [N01]。

## 6 读了什么

- 全文：回报、补充 CL1020-34、补充 CL1017-35、`share_queue_r1.sh`、`claim_r1.sh`、`noise_share.py`、`noise_share_driver.sh`、`start_share_r1.sh`、`watch_share_r1.sh`、`read_shareq_r1.sh`、外推表、证书结束范围、两台 18:15 前后的读数、两台的启动记录、第一次与第二次演练的记录。
- 部分：`noise_reg.py` 第 1 到 112 行；`SHARE_TABLE.txt` 头 10 行与尾 3 行；cl993 的服务器工作表里含 133 的行；台账快照里的三行。

```claims
C01 | sha | T5\cl635_skills_release_active\research-core_SKILL.md | 38c2257afa27b8af501b8be46c57c6f5d4231c02651ffffcce971695f1eae0b6
C02 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_35_MTR_WOMD_NOISE_ARITH_AND_ORDER.md | 36 | contains "三颗都要 R(0.01 m) ≥ R(0.1 m)"
C03 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_35_MTR_WOMD_NOISE_ARITH_AND_ORDER.md | 37 | contains "更大幅度的曲线没有论文句门槛"
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP34_SHARED_QUEUE_RECORD_20261212_r2.md | 9d9e3cc66343891b5fe7e220902d9bbfe17f01b6089040beec51072ac4d7eab9
C05 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\CLAIMS_SUPP34_SHARED_QUEUE_RECORD_20261212_r2.txt | regex ^flags: 0$ | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\CLAIMS_SUPP34_SHARED_QUEUE_RECORD_20261212_r2.txt | regex ^RESULT: PASS$ | exactly 1
C07 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP34_SHARED_QUEUE_RECORD_20261212_r2.md | 12 | contains "预计 139 和 133 在 12-14 09:33 到 10:23 之间一起跑完"
C08 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\project_s34_r2.py | regex [Dd]ense | exactly 0
C09 | line | T5\cl1021_handoff_keyan_8\LEDGER_SNAPSHOT_20261211_1530_20261212_1739.txt | 210 | contains "DenseTNT 08 账本约 03:15 在 133 开跑"
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\SERVER_WORK_TO_1229_20261211.md | 31 | contains "06 实测 20.42 h、07 实测 28.37 h"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 53 | contains "ready() { ! dense_alive &&"
C12 | output | T5\cl1023_gate_mtr_womd_supp34_shared_queue\EST_133_WITH_DENSE08_01.txt | regex ^RANGE both hosts end between 12-14 17:28 and 12-14 21:43$ | exactly 1
C13 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_65_share_start.txt | 4 | contains "SQ_START host 139"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_67_share_start.txt | 4 | contains "SQ_START host 133"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\PACKAGE_SHA256.txt | 4 | contains "193c739de0a014ab27e214e2779298684166a2fcdc2a5aa52aca24d6cac79903  share_queue_r1.sh"
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 193c739de0a014ab27e214e2779298684166a2fcdc2a5aa52aca24d6cac79903
C17 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 25 | contains "RETRY=${SQ_RETRY:-60}"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 26 | contains "DENSE_PAT='[r]un_ledger_133"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 66 | contains "SQ_ZERO_START seed $1 $p free_mib"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 69 | contains "all_windows_bitwise_equal"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 70 | contains "zero check $o lacks $want"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 111 | contains "certificate/READBACK.json"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\claim_r1.sh | 7 | contains "CLAIM_REFUSED the table digest differs"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 24 | contains "d9d693d3355884687853fe93e99e97393449fe08e02480bbf30c5be2875a7af9"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_63_share_job.txt | 56 | contains "CLAIM_TEST rows 80 by 139 74 by 133 6 tokens 80"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\noise_share.py | 4 | contains "SEG_DIR (temporary file, fsync, rename)"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\noise_share_driver.sh | 17 | contains "V=tools/verify_reg_seg.py"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\noise_share_driver.sh | 54 | contains "SEG_VERIFY_FAILED not renamed to"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 116 | contains "SQ_NAS_SLOW writing held the card up"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\noise_share.py | 23 | contains "import noise_reg as r"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\noise_share.py | 183 | contains "c.FED.update(meta=meta, arrays=arrays, amp_idx=idx, n2=kind =="
C32 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\noise_reg.py | 93 | contains "b.n2_perturb = n2_perturb"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\noise_reg.py | 72 | contains "not recompute_n2(meta, arrays, amp_idx, out)"
C34 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_63_share_job.txt | regex ^SHARE_SAME shards 8 kinds [12]$ | exactly 6
C35 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP34_SHARED_QUEUE_RECORD_20261212_r2.md | 13 | contains "写 NAS 的新程序也还没有在真实显卡上跑过"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_66_share_job.txt | 10 | contains "NAS_READBACK2 differing_shards 0 ledgers_equal True"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_69_cert.txt | 3 | contains "6444 MiB own production_s08.py certificate_part"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_69_cert.txt | 6 | contains "21079 MiB, 11032 MiB"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S34_PROJECTION_01.txt | 23 | contains "END both 12-14 09:33 (139 alone it would be 12-15 00:54); shared segments 139 42, 133 38; disk 139 755 GB, 133 249 GB, straight to the NAS 431 GB"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S34_PROJECTION_01.txt | 47 | contains "END both 12-14 10:23 (139 alone it would be 12-15 01:44)"
C41 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_34_NO_YIELD_241_133_139.md | 55 | contains "请把 139 曲线段里还没开始的部分，在 133 上也接着领"
C42 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_35_MTR_WOMD_NOISE_ARITH_AND_ORDER.md | 45 | contains "N2 的 0.01 m，三颗，先 07、再 06、再 08"
C43 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_35_MTR_WOMD_NOISE_ARITH_AND_ORDER.md | 48 | contains "前四项都排完，才开始第 5 项"
C44 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP34_SHARED_QUEUE_RECORD_20261212_r2.md | 33 | contains "您只点了曲线段"
C45 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\noise_share.py | 8 | contains "The running ledger is in LEDGER_DIR on the local disk"
C46 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\watch_share_r1.sh | 1 | contains "On the PC: from 08:10 on 12-13 reads the new queue of both hosts once every two hours, at most six times"
C47 | output | T5\cl1023_gate_mtr_womd_supp34_shared_queue\EST_133_WITH_DENSE08_01.txt | regex ^CASE block 1 dense_h 20\.4: dense ends 12-13 23:39, 133 joins the shared rows 12-14 09:19 | exactly 1
C48 | output | T5\cl1023_gate_mtr_womd_supp34_shared_queue\EST_133_WITH_DENSE08_01.txt | regex ^ASSUMED dense start 12-13 03:15, dense hours 20\.4 to 28\.4, 139 not slowed, certificate part ends as projected$ | exactly 1
C49 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\SERVER_WORK_TO_1229_20261211.md | 34 | contains "每颗含 O 51.3 h、不含 O 50.0 h"
C50 | line | T5\cl1021_handoff_keyan_8\LEDGER_SNAPSHOT_20261211_1530_20261212_1739.txt | 138 | contains "闸 V 改容差这条路关闭"
C51 | line | T5\cl1021_handoff_keyan_8\LEDGER_SNAPSHOT_20261211_1530_20261212_1739.txt | 72 | contains "撤回 139 准备与 118 的 DenseTNT 测试"
C52 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP34_SHARED_QUEUE_RECORD_20261212_r2.md | 56 | contains "没有计入别的用户负载的变化"
C53 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_63_share_job.txt | 54 | contains "SHARE_QUEUE_REHEARSAL_FAIL"
C54 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_64_share_job.txt | regex ^SHARE_QUEUE_REHEARSAL_ALL_PASS$ | exactly 1
C55 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_64_share_job.txt | regex ^SHARE_QUEUE_REHEARSAL_ALL_PASS$ | exactly 1
C56 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\start_share_r1.sh | 10 | contains "the first run of the queue rehearsal lacked the read-back file in Q2, Q4, Q13"
N01 | nocode | 统筹的判断、裁定、取舍与约定；没有做的事和没有核的事的说明
```
