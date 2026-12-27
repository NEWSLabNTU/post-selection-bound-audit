# 交付 CL1187 第 2 节第 6 条：118 上 DenseTNT 正幅 0.1 m 子集的起跑包备好了，请按摘要批准

Tier 2 - 若写错，两张卡白算近两天；恢复：不读标签，只写新目录，可重算。

Action: read-only

时间：2026-12-14 15:52。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 派发 CL1187 [C01]；裁定 CL1192 [C02]；批准 CL1193 [C03]；118 上的测试、卡上试跑、演练和进度记录 [C20][C21][C30][C40]。

## 1. 请你做的两件事

1. **按摘要批准起跑脚本** `scripts\arm118_subset_02.sh` [C10]：

   `07b29035fe61851a06f5cf4fd9108cfc418003e89e41bbc4ac954414e02d6fa9` [C10]

   批了我就挂上。它自己等第 2 节那三个条件，缺一个都不起 [N01]。
2. **把两个新目录放进访问块：** 118 的 `/home/thsxw/dense_subset118_20261214`，和网盘的 `/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1187_dense_subset118` [N01]。

## 2. 它做什么

| 项 | 内容 |
|---|---|
| 算什么 | 四条臂：N1 0.1 m、N1b 0.1 m、N2 0.01 m、N2 0.1 m；三颗，先 06 再 07、08 [C50] |
| 多少 | 每颗 12,294,492 次前向 [C41] |
| 何时起 | 三样齐才起：零幅 N2 正常结束；闸 V 三颗每一行都逐位相同；负责人定的基准写进 `BASELINE` 文件 [C51][C52][C53] |
| 怎么跑 | 每张卡 2 个进程，每颗 96 片 [C50] |
| 要多久 | 照主账本在这两张卡上的速度推，一颗约 14.5 小时，三颗约 43.5 小时 [C41]。这是估计，正幅要多算加噪和落盘位移，会再慢一些 [N02] |
| 基准 | `main118` 或 `reader133`，定了以后用对应的小脚本写一次，不能改写 [C11][C12]。它只登记进每片的记录，不影响任何一次前向 [N01] |

## 3. 每条臂用哪一份入口

| 臂 | 入口 | 摘要 | 为什么不同 |
|---|---|---|---|
| 118 主账本；118 零幅 N1 | r4 | `b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461` [C60] | 零幅不落盘位移，照旧不改字节 |
| 118 零幅 N2 | r6 | `48bd192fa1072181bb70ec4ede916c0228ef768810e05c067a80ab73d317f60a` [C61] | 只多一步：每行和主账本的同一行逐位比，相同的只计数 |
| **本包四条正幅臂** | **r7** | `d5cd644b1dd6e7991a25e1657ef054cb2ca824350f4c516637a905c665335420` [C62] | 落盘位移存 float64；r4 在坐标接近 0 的窗会停 |
| 243 上 NDPNet 零幅 N1 | r5 | `f45a3def497181f2259ee707661d1ae6ce7912550c324bc628a3e19101a9636a` [C63] | 多存第 31 到 60 帧 |

**r7 的说明文字有两处没跟着改：** 第 32、36 行还写着位移是 float32 [C64][C65]。实际存的是 float64。照你的裁定，字节不动，在这里说明 [C02]。

**读 `landed` 表的程序：** 本包的核对从数据库自己的说明里认类型 [N01]。

## 4. 卡上两窗试跑：过了

真模型，06，两窗，两张卡各从头到尾走两遍，和主账本同时在卡上 [C21]。

- 四遍都以 0 退出，每遍 47 条反例都按要求失败 [C22]。
- **同一输入四遍逐位相同**：同一张卡两遍相同，两张卡之间也相同 [C23]。
- 键齐，落盘位移就是计划的位移，这两条是每片核对的内容，四遍都过 [C22]。
- 两窗里有一窗是 r4 会停的那种 [N01]。
- 一个进程最多占约 0.17 GiB 模型显存，另加运行环境，共 638 MiB [C22][C24]。

正式起跑时，每张卡先把这两窗再走一遍，四个摘要要和这次相同，否则那张卡不开 [C54]。

## 5. CL1193 要改的两处都改了

- **两张卡各写各的结束行**，不再等对方 [C55]。
- **接卡看剩余显存，够 4,000 MiB 就起** [C56]，不看卡上有没有别人。显存真不够就等着再试，第 11 次才停 [C25]。

## 6. 存放

- 结果先在内存里核对，再一次写进网盘，读回来逐行相同才算完成 [C57]。
- 96 片时，最大的一个库 0.51 GiB，上限 1 GiB [C42]。一颗约 79.8 GB，这是你 CL1192 里批过的数 [C02]。
- 网盘连续 12 小时不通时，改存本机盘；本机盘会低于 30 GB 时，那一片留在内存里，写 `HOLDING`，哪边先行就存哪边 [C20]。
- 网盘一次让我们等超过 1 小时，我就报你 [C02]。

## 7. 全部真输入走过一遍：还在做

这是 r7 的全窗核对，15:19 起跑，144 片 [C43]。到 15:50：

- 8 片的 P、T、U 过了，没有一条不符 [C44][C45]。K、D 还没有一片做完 [N01]。
- 主账本因此变慢 9.6% 到 21.7% [C46]，作业 15:49 自己减到 4 个进程 [C47]。
- 照这个速度，全部做完大约在 12-15 下午，**会晚于 07:00** [N02]。主账本三颗做完后，我把进程数写回 8 [C02]。

**请你定一句：** 正幅要不要等这遍核对全部做完才起。我的建议是要等。照你 CL1193 的估计，零幅 N2 要到 12-15 14:00 到 16:00 才完 [C03]，两件事差不多同时结束，等也不多耽误 [N02]。现在的脚本没有把它写成条件 [N01]；你说要等，我就等核对过了再写 `BASELINE`，不用重新批脚本 [N01]。

## 8. 还试过什么

- **整片程序，真模型，118 的处理器上：38 条全过** [C20][C26]。包括落盘位移挪一个 float64 间隔要报错，网盘读回不等、网盘不来、两边都放不下。
- **作业的替身测试：41 条全过** [C25][C27]。包括三个条件各缺一个都不起、让卡、续跑、盘和内存不足。
- **六个脚本在 118 上整套走了一遍，没有碰卡** [C30]：
  - 清单里一个文件的摘要换掉，拒绝 [C31]。
  - 挂上以后等条件 [C32]；重复挂，拒绝 [C33]；基准写了一次再写另一个，拒绝 [C34]。
  - 让卡，手上的片做完再停 [C35]；让卡文件还在时再起，拒绝 [C36]；拿走以后补完剩下三片，288 片收尾 [C37]。

演练换掉的地方都列在文件里 [C38]。其中 281 片和三颗的合计是事先标成做完的，所以**合计那一步在演练里没有真跑**，它只在上面的整片测试里核过 [N01]。

## 9. 风险

- 三个条件要整个零幅 N2 做完才满足，所以先做完的那张卡会空到另一张做完，最多约一片的时间。你在 CL1193 里接受了这次 [C03]。NDPNet 07 零幅 N1 的包正在测试，批了就由它填上 [N01]。
- 一片失败重试一次，再失败整个作业停下等我，不会接着烧卡 [C25]。
- 一片限时 6 小时 [C58]。

没有读标签，没有删文件，没有动别人的进程 [N01]。

## 10. 途中的工程错误，都已改好

| 错误 | 影响 | 怎么改的 |
|---|---|---|
| 整片测试第 2 次停住：测试挑了一个没有加噪抽取的窗 [C70] | 只是测试 | 改从落盘位移表里挑窗 |
| 整片测试第 3 次停住：测试在同一个进程里跑了两片，内存库重名 [C71] | 只是测试；正式是一片一个进程 | 测试也改成一片一个进程 |
| 第一版起跑脚本文件名粘在一起，不好认 [C72] | 没有跑过 | 改名重建成 02，内容不变 |

## 11. 文件

| 文件 | 出处 |
|---|---|
| 起跑、写基准两个、再起、让卡、进度 | [C10][C11][C12][C13][C14][C15] |
| 作业；整片程序；每片核对；存放；合计；和试跑比 | [C50][C57][C80][C81][C82][C54] |
| 试跑的四个摘要；两窗和 96 片的清单 | [C83][C84] |
| 验收计划；首次运行前记下的摘要 | [C85][C86] |

```access
READ   | pc  | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet
READ   | pc  | T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept
READ   | pc  | T5\cl1193_approval_118_dense_zero_n2_by_sha
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | 118 | /home/thsxw/dense_checks118_20261214
WRITE  | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1187_dense_checks118
WRITE  | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1187_dense_subset118
READ   | 118 | /home/thsxw/dense_main118_20261214
READ   | 118 | /home/thsxw/dense_n1zero118_20261213
READ   | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
READ   | 118 | /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
```

```claims
C01 | sha | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | fa4418c23fe80ddf2b3f06d17a79e57df4eb5af71de76f64faad28247d30067c
C02 | sha | T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept\RULING_CL1192_DENSE118_ENTRY_R7_STORAGE_CTRAIN.md | 02c88273777d667d4428165765f54a78ec352f51b6566e971a4f5f1f922b936c
C03 | sha | T5\cl1193_approval_118_dense_zero_n2_by_sha\APPROVAL_CL1193_118_DENSE_ZERO_N2_BY_SHA.md | a977af5aeef7e9e3aac47e79f145178ed27b6c03ccebfe59234750d131ecfcac
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\scripts\arm118_subset_02.sh | 07b29035fe61851a06f5cf4fd9108cfc418003e89e41bbc4ac954414e02d6fa9
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\scripts\baseline_main118_118_subset_02.sh | 0b1a662d0ffa7050d878b974d58b8bebbb22ff5461a4c872f01f5654d0a520bf
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\scripts\baseline_reader133_118_subset_02.sh | b012c1e641f274b6d0a54cf725ec6e13c0a70117bf21fa31a7fff32a39ba6f19
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\scripts\again118_subset_02.sh | 1bcf14350421e3eccf4e018578e9759eea6274b7ed9dacb201a860098014c673
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\scripts\yield118_subset_02.sh | d852e099ff0fb64267189866f728b428b16a03af5536d48721d473bdadea510a
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\scripts\progress118_subset_02.sh | 9ba66df0c8c9d110bea77b280f44b383f6b77639d6ab434945b35360a779cd43
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_test_04 | regex ^TEST_SHARD PASS 0$ | exactly 1
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_trial_01 | regex ^TRIAL PASS$ | exactly 1
C22 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_trial_01 | regex ^RUN gpu[01]_[ab] exit 0 card GiB at most 0\.17 .* negatives 47 \{.fails as required.\} | exactly 4
C23 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_trial_01 | regex ^SAME_CARD True True SAME_ACROSS_CARDS True$ | exactly 1
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_trial_01 | regex ^GPU-\S+ \d+, 638 MiB$ | exactly 2
C25 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\outputs\test_subset_job_03.txt | regex ^RESULT PASS cases failed 0$ | exactly 1
C26 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_test_04 | regex ^PASS | exactly 38
C27 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\outputs\test_subset_job_03.txt | regex ^PASS | exactly 41
C30 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_rehearsal_01 | regex ^PC_END .* EXIT 0$ | exactly 1
C31 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_rehearsal_01 | regex ^lists/t04\.txt: FAILED$ | exactly 1
C32 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_rehearsal_01 | regex ^\S+ WAIT_CONDITIONS missing: n2_over baseline$ | exactly 3
C33 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_rehearsal_01 | regex ^REFUSED: session subset_reh exists$ | exactly 1
C34 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_rehearsal_01 | regex ^REFUSED: main118 stands there$ | exactly 1
C35 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_rehearsal_01 | regex ^\S+ JOB_END lanes rc 9 9 shards done 285 of 288 | exactly 3
C36 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_rehearsal_01 | regex ^REFUSED: YIELD exists$ | exactly 1
C37 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_rehearsal_01 | regex ^\S+ JOB_END lanes rc 0 0 shards done 288 of 288 | exactly 2
C38 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\outputs\REHEARSAL_01_REPLACED.txt | 210ea55523ceff8a0b10bed11919b2ff6747d3fed247a8adf0636ad4987b8a9c
C40 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_state118_02 | regex ^PC_END .* EXIT 0$ | exactly 1
C41 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\outputs\NUMBERS_TIME_02.txt | regex ^FORWARDS a seed 12294492 ; .* hours a seed 14\.5 ; three seeds 43\.5$ | exactly 1
C42 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\outputs\LARGEST_96_01.txt | regex largest single database 0\.51 GiB of 1 GiB$ | exactly 1
C43 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_checks03_start | regex ^2026-12-14T15:19:15\S+ JOB_START session .* shards 144 to do 144 workers 8 | exactly 1
C44 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_state118_02 | regex ^2026-12-14T15\S+ STEP c00\d a1 ptu rc=0 PASS | exactly 8
C45 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_state118_02 | regex ^CHECKS done 8 steps; not PASS: 0$ | exactly 1
C46 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\outputs\NUMBERS_TIME_02.txt | regex ^MAIN slower during the checks by 9\.6 to 21\.7 percent$ | exactly 1
C47 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_state118_02 | regex ^2026-12-14T15:49:19\S+ WORKERS lowered to 4$ | exactly 1
C50 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 73736ba86c7a82c43581a0dbf1995add45b0ee1b88161884cfcc0a5ba2443c9a
C51 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 19 | contains "n2_over() { [ -e"
C52 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 20 | contains "gate_v() { local t;"
C53 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 21 | contains "baseline() { case"
C54 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\same_as_trial.py | 31aaed4cdee8606ce957466a15fa20f54fac753085a108f76a3959ca57324e6b
C55 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 88 | contains "( lane gpu0 "
C56 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 14 | contains "LIMIT=21600; NEED=4000"
C57 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\run_shard.py | 5ab2cd5f58ed830db9f5dbf0e48db828e7a55f491ba062bb77e2af544d36e37e
C58 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 14 | contains "LIMIT=21600; NEED=4000"
C60 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_dense_checks\code\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C61 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n0_ledger_r6.py | 48bd192fa1072181bb70ec4ede916c0228ef768810e05c067a80ab73d317f60a
C62 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\code\n0_ledger_r7.py | d5cd644b1dd6e7991a25e1657ef054cb2ca824350f4c516637a905c665335420
C63 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\n0_ledger_r5.py | f45a3def497181f2259ee707661d1ae6ce7912550c324bc628a3e19101a9636a
C64 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\code\n0_ledger_r7.py | 32 | contains "dxy <f4 [m, 21, 2]) of the arm"
C65 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\code\n0_ledger_r7.py | 36 | contains "Each value is asserted exact in float32"
C70 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_test_02 | regex ^TypeError: cannot unpack non-iterable NoneType object$ | exactly 1
C71 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_test_03 | regex ^sqlite3\.OperationalError: table metadata already exists$ | exactly 1
C72 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\outputs\superseded_arm_01\PLAN_DIGESTS_ARM_01.txt | f73db381a807e214847c62555a8b8a81f744760419f01d1f97025d9fdfc97c89
C80 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\check_pos.py | 246af0f71430aacc5ad474225d46d7a21c40ca088694fd439d0e7c6ecf8a02d8
C81 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\nas_store.py | b1d7fa84779e592b2769b90fa5ac4cef616569f389ed7603b6977a849c7dbab5
C82 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\total_subset.py | 8609defbceccb5d9df19248162f22ddf5ed8c4b8209c77c79fc47494bdfa3f7f
C83 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\TRIAL.json | de1e0bf5f6215a8078539f26b63030bd5fed1cc01d0d966eff59d96ad2753a4d
C84 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\shards\LISTS.json | 9dacae3b806546f8dc9a1a2f752e26258b171d892d932f32be0a3a54b4de3afd
C85 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\ACCEPTANCE_PLAN_CL1187_SUBSET_02.md | 1e2ccbc03f6613254b440390ebef38a6740cc92bcee849493378b0c59ef13ad5
C86 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\PLAN_DIGESTS_ARM_02.txt | 1a93be65f1727f6813cbfc1164b00f070c0c91c53a2b1c1a81ea5dc0cfcfaa76
N01 | nocode | 本会话的设计、动作和打算；如实列出
N02 | nocode | 由上面几行和脚本推出的判断
```

