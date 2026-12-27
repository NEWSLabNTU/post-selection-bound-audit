# 交付 CL1187 第 3 节：118 上 NDPNet 07 零幅 N1 的起跑包备好了，请按摘要批准；附正幅入口 r8

Tier 2 - 若写错，两张卡白算几小时；恢复：零幅度，不读标签，只写新目录，可重算。

Action: read-only

时间：2026-12-14 17:51。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 派发 CL1187 [C01]；裁定 CL1192 [C02]；批准 CL1193 [C03]；118 上的测试、演练和 r8 比较的记录 [C20][C30][C72][C74]。

## 1. 请你做的两件事

1. **两个起跑脚本里批一个，按摘要。** 两个只差每张卡几个进程 [C10][C17]。

   | 脚本 | 卡 0 | 卡 1 | 要多久 |
   |---|---|---|---|
   | **`scripts\arm118_ndp07_02.sh`，我建议这个** | 1 个 | 2 个 | 9.6 到 15.2 小时 [C46] |
   | `scripts\arm118_ndp07_03.sh` | 1 个 | 1 个 | 12.0 到 14.0 小时 [C41] |

   `456de18e135cdb987393f6c2a07f06d062b9ee4364232161b26f4ea1192d2f97`（02）[C10]

   `f5452d8ce44365803a76a662baa8e14fd191b140aedea8378bf6e3c341896d4a`（03）[C17]

   批了我就挂上，它自己等零幅 N2 正常结束 [C51]。理由在第 2 节后面。
2. **访问块里加这些路径** [N01]：
   - 写：118 的 `/home/thsxw/ndp_n1zero118_20261214`，和网盘的 `/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1187_ndp_n1zero118`。
   - 读：118 的 `/home/thsxw/ndp_hours118_20261211`、`/home/thsxw/ndpnet_womd_prep_20261202`、`/home/thsxw/cl1147_118_abd/runs`。

## 2. 它做什么

| 项 | 内容 |
|---|---|
| 算什么 | NDPNet 07 的零幅 N1，48 片，每行留 60 帧 [C50][C60] |
| 何时起 | 零幅 N2 三颗都正常结束以后 [C51] |
| 怎么让卡 | 正幅作业要卡时不起新片，手上的片做完就停；正幅做完，自己接着做 [C52] |
| 怎么跑 | 每张卡几个进程写在一个小文件里，两张卡可以不同 [C50] |
| 存放 | 和正幅包一样：内存里核对过，再写网盘，读回来逐行相同才算完成 [C62][C63] |

**为什么建议 02。** 你定的是“用 243 测出来的数” [C01]，照字面是 1 个，也就是 03：243 上 2 个进程的速度是 1 个的 0.84 倍，3 个是 0.91 倍 [C40]。但三档量的时候，243 的卡上都有别人的作业，而且换过；118 的卡现在只有我们 [N01]。空卡上 2 个进程是快是慢，那组数看不出来 [N02]。

- 02 让两张卡同时用正式片量，做完几片就知道哪种快，不另外占卡 [N02]。
- 量错的代价小：2 个进程若和 243 上一样慢，这一臂最多多 1.2 小时 [C46][N02]。
- 量对的好处大：118 后面还有 07 的零幅 N2、08 的两条零幅臂和两颗的 0.1 m 子集，每卡 1 个进程约 158 小时；若 2 个进程能像 DenseTNT 那样快到 1.5 倍，约 105 小时 [C47]。

两头的时间差在折算口径：按每秒 34.7 次前向，或按每窗抽取次数加权 [C48]。都是估计；零幅 N2 或正幅中途要卡，就往后顺延 [N02]。

## 3. 每片核对什么

- **键、身份、数值：** 少一行、多一行、次序不同、换种子、换权重、换入口、非有限，都要报错 [C61]。
- **登记的闸 R：** 对 243 正式账本 07 的 S0，前 30 帧，1e-3 m，首选相同 [C61]。
- **附加，不是登记的判据：** 60 帧的同一读数，分开数 [C61]。
- **另列：** 对 118 自己那遍 S0 的前 30 帧 [C61]。

每张卡开头先走两窗，读数超限就不开全量 [C54]。正式片里有读数超限，记 `GATE_R_HIT`，作业接着跑，我当场报你 [C54]。

## 4. 试过什么

- **整片程序，真模型，118 的处理器上，两窗：全过** [C20]。
  - 库放在内存里和直接写盘，31 行逐位相同 [C21]。
  - 第 1 帧挪 2e-3 m，三个读数各加一；第 31 帧挪 2e-3 m，60 帧的读数加一，前 30 帧的不变 [C22][C23]。
  - 网盘读回不等、网盘不来、两边都放不下，都按要求处理 [C24]。
- **作业的替身测试：49 条全过** [C25][C26]。包括零幅 N2 没正常结束就不起、正幅在做时不起新片、让卡、续跑、盘和内存不足。两张卡进程数不同的三种写法各按写的数起 [C28]；没写或写错的六种、程序被改过的一种，都不起 [C29]。
- **02 那一套四个脚本在 118 上整套走了一遍，只用处理器，没有碰卡** [C30]：
  - 清单里一个文件的摘要换掉，拒绝 [C31]；重复挂，拒绝 [C32]。
  - 正幅要卡，停在片的边界 [C33]；正幅做完，接着做 [C34]。
  - 让卡，手上的片做完再停，剩 6 片 [C35]；让卡文件还在时再起，拒绝 [C36]；拿走以后补完，48 片收尾 [C37]。

03 没有单独演练：再起、让卡、进度三个脚本和 02 逐字节相同，起跑脚本只差进程数和包的文件名 [C66][C68]。演练换掉的地方都列在文件里 [C67]。其中 36 片和合计是事先标成做完的，合计只在整片测试里核过 [N01][C27]。

**没有试过的：** 这份程序没有在卡上跑过，因为 118 的卡上不许没有批准就跑 NDPNet [N01]。上一版入口 r4 带同一权重在 118 的卡上跑过 5,858 窗的 S0 [C42]；r5 多存第 31 到 60 帧，其余字节和 r4 相同，这在 243 那份包里核过 [C44]。所以每张卡开头那两窗就是第一次卡上试跑，不过就停 [C54]。

## 5. NDPNet 正幅的入口 r8

照 CL1192，和 r4 到 r7 同一处改动：落盘位移存 float64 [C02][C71]。

`29380a548a4afcb63d8ce16b4a5236594b84ea5ee3ea687acac70b38f29291ac` [C70]

- **差异全文** 在 `cl1192_r8_ndp\outputs\R8_DIFF.txt` [C71]。有差别的语句在两个函数里，一处是去掉转 float32，一处是库里的说明文字 [C71]。说明文字这次一并改对了。
- **和 r5 逐位比，118 的处理器，两窗：** 真模型的 N1 0.1 m、N1b 0.1 m、N2 0.01 m、N2 0.1 m，预测和第 31 到 60 帧都逐位相同，位移的数值也相同 [C73][C74]。N2 那两条真模型没有存第 31 到 60 帧，这一项由替身前向补上 [N01]。
- **r5 会停的那个窗**（`a4a6b297b2657406`）：r5 报“位移在 float32 里不精确”，r8 走完 [C75][C76]。
- 改一个字节、少一行、位移挪一个 float64 间隔，比较程序都数得出来 [C73][C74]。

r8 还没有走全部窗口。NDPNet 自己的全窗 P、T、U、K、D 会用它，排在 DenseTNT 的后面 [C01][N01]。

## 6. 风险

- 正幅如果紧接着零幅 N2 就起，这份包只有很短的空档，或者没有 [N02]。
- 一片失败重试一次，再失败整个作业停下等我 [C50]。一片限时 6 小时 [C53]。
- **243 的填空会和这份包重复算 07。** 243 的 06 零幅 N2 没批下来之前、做完以后，都照已批的次序做 07 的零幅 N1，这是 CL1187 第 4 节写明的填空 [C01]。我不改它，只是不让那张卡空着；243 真正的下一项是 06 的 0.1 m 子集，我接着备 [N01]。
- NDPNet 在卡上不逐位重复，所以这份结果和 243 的对照只能看差多少，不能逐位比 [C43]。

没有读标签，没有删文件，没有动别人的进程 [N01]。

## 7. 文件

| 文件 | 出处 |
|---|---|
| 起跑、再起、让卡、进度 | [C10][C11][C12][C13] |
| 作业；入口 r5；每片核对；整片程序；存放；合计 | [C50][C60][C61][C62][C63][C64] |
| 验收计划；首次运行前记下的摘要（02、03） | [C65][C66][C68] |
| r8；差异；比较程序；验收计划；两次运行前记下的摘要 | [C70][C71][C77][C78][C79][C80] |

```access
READ   | pc  | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet
READ   | pc  | T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept
READ   | pc  | T5\cl1193_approval_118_dense_zero_n2_by_sha
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | 118 | /home/thsxw/dense_checks118_20261214
WRITE  | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1187_dense_checks118
WRITE  | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1187_ndp_n1zero118
READ   | 118 | /home/thsxw/ndp_hours118_20261211
READ   | 118 | /home/thsxw/ndpnet_womd_prep_20261202
READ   | 118 | /home/thsxw/cl1147_118_abd
READ   | 118 | /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
```

```claims
C01 | sha | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | fa4418c23fe80ddf2b3f06d17a79e57df4eb5af71de76f64faad28247d30067c
C02 | sha | T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept\RULING_CL1192_DENSE118_ENTRY_R7_STORAGE_CTRAIN.md | 02c88273777d667d4428165765f54a78ec352f51b6566e971a4f5f1f922b936c
C03 | sha | T5\cl1193_approval_118_dense_zero_n2_by_sha\APPROVAL_CL1193_118_DENSE_ZERO_N2_BY_SHA.md | a977af5aeef7e9e3aac47e79f145178ed27b6c03ccebfe59234750d131ecfcac
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\scripts\arm118_ndp07_02.sh | 456de18e135cdb987393f6c2a07f06d062b9ee4364232161b26f4ea1192d2f97
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\scripts\again118_ndp07_02.sh | 002359cc83fc6f86b880ce4bf86c0cb8748e1414066e8d129d0cb9523979c3a9
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\scripts\yield118_ndp07_02.sh | caeff8b41db966d7846b44242e737442142870829912c8e6cc46b12352b226c1
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\scripts\progress118_ndp07_02.sh | 9a0a0cdd8a84338edb15afb0dc4c29322f4527ad21b6933f33a5cd9f793b85a6
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_ndp07_test_01 | regex ^TEST_NDP PASS 0$ | exactly 1
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_ndp07_test_01 | regex ^PASS 2_memory_rows_against_the_run_on_the_disk \{.rows.: 31, .bitwise_equal.: 31, | exactly 1
C22 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_ndp07_test_01 | regex ^PASS 8_frame_1_moved_2e-3_counts_in_all_three \(0, 1, 1, 1\)$ | exactly 1
C23 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_ndp07_test_01 | regex ^PASS 8b_frame_31_moved_2e-3_counts_over_60_frames_only \(0, 1, 0, 0\)$ | exactly 1
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_ndp07_test_01 | regex ^PASS 1[3456]_ | exactly 4
C25 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\outputs\test_ndp_job_02.txt | regex ^RESULT PASS cases failed 0$ | exactly 1
C26 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\outputs\test_ndp_job_02.txt | regex ^PASS | exactly 49
C28 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\outputs\test_ndp_job_02.txt | regex ^PASS 10b_[12]_on_card_0_and_[123]_on_card_1 | exactly 3
C29 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\outputs\test_ndp_job_02.txt | regex ^PASS 11_\w+_starts_nothing . observed \(25, \[\]\) | exactly 7
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\scripts\arm118_ndp07_03.sh | f5452d8ce44365803a76a662baa8e14fd191b140aedea8378bf6e3c341896d4a
C27 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_ndp07_test_01 | regex ^PASS 17_total \(0, 2996460, | exactly 1
C30 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_ndp07_rehearsal_04 | regex ^PC_END .* EXIT 0$ | exactly 1
C31 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_ndp07_rehearsal_04 | regex ^lists/s21\.txt: FAILED$ | exactly 1
C32 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_ndp07_rehearsal_04 | regex ^REFUSED: session ndp07_reh exists$ | exactly 1
C33 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_ndp07_rehearsal_04 | regex ^\S+ GIVES_WAY before 20261007_s\d\d$ | exactly 3
C34 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_ndp07_rehearsal_04 | regex ^\S+ GOES_ON with 20261007_s\d\d$ | exactly 4
C35 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_ndp07_rehearsal_04 | regex ^\S+ JOB_END lanes rc 9 9 shards done 42 of 48 | exactly 3
C36 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_ndp07_rehearsal_04 | regex ^REFUSED: YIELD exists$ | exactly 1
C37 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_ndp07_rehearsal_04 | regex ^\S+ JOB_END lanes rc 0 0 shards done 48 of 48 seeds read again 1 of 1 | exactly 2
C40 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\outputs\NUMBERS_TIME_NDP_01.txt | regex ^SPEED243 one 1\.1364 two 0\.9543 three 1\.038 two_over_one 0\.840 three_over_one 0\.913 chosen 1$ | exactly 1
C41 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\outputs\NUMBERS_TIME_NDP_01.txt | regex ^HOURS one_and_one | exactly 1
C46 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\outputs\NUMBERS_TIME_NDP_01.txt | regex ^HOURS one_and_two | exactly 1
C47 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\outputs\NUMBERS_TIME_NDP_01.txt | regex ^LATER on 118 after this arm | exactly 1
C48 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\outputs\NUMBERS_TIME_NDP_01.txt | regex ^ONE_PROCESS_118 hours | exactly 1
C42 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^A 20261007 rows 5858 | exactly 1
C43 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^A 2026100[678] rows 5858 bitwise_equal 0 | exactly 3
C44 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7830_10.4.42.243\stdout.txt | regex ^COMPARE_R4_R5 SAME .*N1_0.: 62, .*.bad.: \[\] | exactly 1
C50 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\ndp_job.sh | cd06588900edd0b2d9904ba9b43f02a839a8256a887b60304e20902971fba897
C51 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\ndp_job.sh | 19 | contains "n2_over() { [ -e"
C52 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\ndp_job.sh | 20 | contains "wanted() { [ -e"
C53 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\ndp_job.sh | 13 | contains "LIMIT=21600; NEED=4000"
C54 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\ndp_job.sh | 85 | contains "&& rc=40; log"
C60 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\n0_ledger_r5.py | f45a3def497181f2259ee707661d1ae6ce7912550c324bc628a3e19101a9636a
C61 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\check_ndp.py | 39850bd5e8406f2dddc1e731b91d02373fd875594ba2f03533701e9b4b51d9c0
C62 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\run_ndp.py | 8aaf073c857a0acedb5569e14529bdce30b3bd45376566fa763833f31005ebea
C63 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\nas_store.py | b1d7fa84779e592b2769b90fa5ac4cef616569f389ed7603b6977a849c7dbab5
C64 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\total_ndp.py | f5c6e511bf81a5ca84af3b2b99ec8aef81d3ed9e2cdbf14a11e442b51bfb491c
C65 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\ACCEPTANCE_PLAN_CL1187_NDP07_N1.md | dcb707bcf0d480281036835ed8163c04067f32775e4a581f2f79219be3298c43
C66 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\PLAN_DIGESTS_ARM_02.txt | 797e435e114634a911c42d92029da3afa503ebf970ad9a55f9ea33acd1b983d3
C68 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\PLAN_DIGESTS_ARM_03.txt | 82191baa907e42300c0e73e8d14addb42ef4916cf5bee8418f94885af6bfb947
C67 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\outputs\REHEARSAL_04_REPLACED.txt | 22afef7a6554fb4751bafc2fde6c3610b0049df2af6ec9351c47425eb87de9f6
C70 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1192_r8_ndp\code\n0_ledger_r8.py | 29380a548a4afcb63d8ce16b4a5236594b84ea5ee3ea687acac70b38f29291ac
C71 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1192_r8_ndp\outputs\R8_DIFF.txt | 69318d6540002c679925b3b7f1734672d2a55b9226d3608a093513e3cd2719b8
C72 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1192_r8_test_01 | regex ^PC_END .* EXIT 0$ | exactly 1
C73 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1192_r8_test_01 | regex ^COMPARE_R5_R8 SAME | exactly 3
C74 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1192_r8_test_02 | regex ^COMPARE_R5_R8 SAME .*.N1_0.1.: .*.N1b_0.1.: .*.bad.: \[\] | exactly 1
C75 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1192_r8_test_01 | regex ^ENTRY \S+_r5 exit 1 AssertionError: landed displacement not exact in float32$ | exactly 2
C76 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1192_r8_test_01 | regex ^ENTRY \w+_r8 exit 0 | exactly 5
C77 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1192_r8_ndp\code\compare_r5_r8.py | fe222068ef3b1f1a62c9a7c8156c5cc0739f87b43698a466d1e9db256a90607e
C78 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1192_r8_ndp\ACCEPTANCE_PLAN_CL1192_R8.md | 42468db16d3fa0ae86fdfa10dc26af677810769b62b337089836522daf82e866
C79 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1192_r8_ndp\PLAN_DIGESTS_01.txt | aa5d8e32ed96bc83c657b9b94db271e48c32fdf6f7033c6f1fda0da292440de9
C80 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1192_r8_ndp\PLAN_DIGESTS_02.txt | da52c52bde1683362d934236320ad655ea257ad0e4a85f9d4137913d638d18a9
N01 | nocode | 本会话的设计、动作和打算；如实列出
N02 | nocode | 由上面几行和脚本推出的判断
```

