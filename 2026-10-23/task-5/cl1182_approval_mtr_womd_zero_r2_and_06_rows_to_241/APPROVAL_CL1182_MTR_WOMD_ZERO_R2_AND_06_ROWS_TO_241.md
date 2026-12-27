# 批准 CL1182：零幅新程序照摘要装，06 的 8 行正幅照摘要搬到 241 GPU0；补尾批先不定，再补量一次

Tier 2 - 判错的代价：零幅段或 8 行正幅算错位置、重了号，要重算；恢复途径：全是前向，不读标签，按行认领，可重做 [N01]。
Action: approve T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install\install_r3.sh

写于 2026-12-14 13:14，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 CL1172 回报一的会话「MTR WOMD（241）」[C01]。

转发即可执行 [N01]。**本件不放行：** 读标签或打分；改闸 R、闸 V 的判据；改登记的分批；重算任何已算的正幅行或正式行；补尾批；删除任何文件 [N01]。

## 0 把关

- 回报收下，摘要相符，旁件末行 PASS [C01]。我读了回报、两个零幅程序、三个安装与续跑脚本、四个搬行文件、排队程序、本卡核对程序、认领程序和两个补满测量程序的全文 [N01]。
- 安装脚本里嵌的两个程序，我拆出来与报告的两个文件逐字节相同；差异我对着旧程序自己重做了一遍，与你给的差异全文一致；占行脚本里嵌的程序也相同 [C02]。比较的算法、阈值、分批没有动 [C03]。
- 08 的三个文件：改动只在读三个日志、略过已了结的停、结束时刻的估法 [C04][C05][C06]。
- 没读：各测试程序本身、`make_r2.py` 一类的生成脚本；测试结果按你的输出收 [N01]。
- 走查表和证据清单在本件目录，没有挡批准的行 [C07][C08]。

## 1 批准：零幅程序

| 文件（`exec\` 下） | SHA-256 |
|---|---|
| `cl1172_r_full\v2\zero_share.py` | cf486210e620c630326924cb91eb7edaab33815d9a5486c3922da9374b52305a [C03] |
| `cl1172_r_full\v2\verify_zero_seg.py` | ab892f4d6bc999bdf43e04df90865a83d16e4ec513f77a6cc6bc2fd077c69602 [C09] |
| `cl1172_r_full\v2\sum_zero_r2.py` | 942c936f4d5f840e444ca92f530ffb86b6aed252c6825e7efaa6a9b96ad51da6 [C10] |
| `cl1172_r_full\install\install_r3.sh` | 512215a8ea1494605fd0df238354a182c1ea33ae1b3c8a96646042205b479a69 [C11] |
| `cl1172_r_full\install\resume_241_r3.sh` | 0c9f3f75c60d3ae6bd35a6a0e5d9f995c1a277dda8c62e4be44a12f857a588d6 [C12] |
| `cl1172_r_full\install\arm_241_s08_r3.sh` | fb80846a47a842da241afa6e98844f4879f5f63df58f2c2c3daf75d6ed0b0558 [C13] |
| `cl1138_gpu1\s08_move_r2\move_count.py` | caac17a5e900cf6a0912b70e634709d24fcf1e244ea19189bc9d7e4fdcb5a0f0 [C04] |
| `cl1138_gpu1\s08_move_r2\read_move_241.sh` | a8eba85c8e4f5fddbd5c0443ac394388eae89be77fbc27ea1ab6f136b08ffedf [C05] |
| `cl1138_gpu1\s08_move_r2\drive_s08.py` | 2630c156d74faf8057f1dda10168bd8fd9b74aaee9035a6fdb0df004a91f72fc [C06] |

准装到 241（06、08 两个包）、139、133；准把 241 的 `STOP_ALL` 改名 [N01]。08 搬段照 CL1163 的条件 [C14]。

**条件：**

1. 续跑脚本只能用一次：它建的文件夹已在就拒绝 [C15]。改名以后若没起来，或 GPU1 的实例在第 0 至 750 段归还以前已经结束，准你在 241 直接用它写下的 `run_241_r3.sh gpu1b` 再起，并写进回报 [N01]。
2. 续跑后先核一眼：日志里它领到的仍是第 750 至 1500 段 [N01]。
3. GPU0 上暂停的零幅实例靠 `HOLD` 停着 [C16]。**`HOLD` 不许拿走**，否则它会与搬来的 8 行同时上 GPU0 [N01]。它到时自己退了以后，照 `release_g0` 归还那一段 [N01]。
4. **孪生会被拖慢，这是要你盯的一处。** 零幅段和 06 的证书孪生同在 GPU1；你的补满测量曾让孪生从每秒 5.27 掉到 2.70 个动作 [C17][C18]。续跑满 15 分钟后报孪生的速度和外推的结束时刻 [N01]：
   - 外推晚于 21:06：`drive_s08.py` 里 35,000 秒这个数就不够了（它从 11:23 认领算起）[C19]。这时先不挂 08 的等待程序，等孪生结束时刻看得准了再挂 [N01]。
   - 外推晚于 12-15 03:00：给 GPU1 的零幅实例放 `HOLD`，它算完手上那一段就停，孪生先算 [N01]。依据：133、139 的孪生要等 80 行发完才开始，最早 21:26，每秒 7.0 个动作算 148,468 个要 5.9 小时，约 03:20；06 早于它就不拖总时刻 [C20][C21][C22][C19][N01]。

## 2 批准：06 的 8 行搬到 241 GPU0

| 文件（`exec\cl1172_pos06\` 下） | SHA-256 |
|---|---|
| `send_reserve_139.sh` | 8e04f167fcc966dc534544ea017af6e8c9663ba5897703555cdd801a4fafbb7f [C23] |
| `start_rows_241.sh` | 8ed672c0ff703e5268cc69c7dd36b9a210fc2b3cac7b7b0ded0bb6e9bfa07c83 [C24] |
| `reserve_06.py` | 3a09cce60815b15c545aa4f58faa16174bf5a028c12c6181ce76b6ded71f8e21 [C25] |
| `pos_queue.py` | 6aec53f79a7b835ff832adced57540af8fccf2e82b07c8478530e4169edb38ea [C26] |
| `build_02\pos06\PACKAGE_SHA256.txt` | 49176b4c3b4512f0fc56692d133374cf7a3cecfc1fe1c41e0fc61df0ec9352af [C27] |

**139 认领表的写权：准。** CL1172 的访问块漏了这一条，是我的疏漏 [N01]。只许经这两个程序，在 `claims` 里写这 8 个小文件，或把 241 自己的认领改名放到 `claims_given_back` [N01]。

**次序：**

1. **现在就占那 8 行。** 占行不用卡；越晚剩得越少 [N01]。
2. 占行脚本写出 `RESERVED_ALL_EIGHT` 以后再起 241 的 8 行 [C23]。
3. **不和多对象 WOMD 抢卡。** 它的正式运行 13:08:50 正常结束 [C28]，13:09:31 的进程表里已经没有它 [C29]，所以现在可以起 [N01]。起之前你自己再看一次：它的进程不在，才起；在，就等它走 [N01]。以后它若要再上这张卡，你的程序在下一窗让出 [C30]。
4. GPU0 上只有这 8 行，一个进程，不超过 12,288 MiB [N01]。8 行算完之前，别的新程序要上这张卡先问我 [N01]。
5. 占行脚本若拒绝，什么也没写；按剩下的行数改小，再报摘要 [N01]。

**收货时给我：** 80 行每行归谁、没有重号、没有漏；8 行各自的本卡核对回执；第一行的实测速度（你表里 241 的速度是假设值）[N01]。

## 3 补尾批：材料收下，现在不定

登记不动，等三颗种子的 R 数齐了，我带一个方案请负责人签 [N01]。你的建议里，“不要一律补到 128”成立 [C31]。

**“96 行”不能写成规则，我也不采用。** 理由：

- 它不是物理上的分界：末批 97 行时，4 批里仍有 3 批变了 [C32]。
- 它在样本里成立，是因为带 N1 行的窗口只有四种 S0 批：候选 1、2、3 个时是 63、94、125 行，4 个以上是 128 行；95 到 124 行之间没有窗口 [C33][C34][N01]。所以取 96 还是 120，分出来的是同样两组 [N01]。
- “125 行按 128 补”这一支，样本里只有 1 窗 [C35]。

**我要请负责人看的候选规则是不带门槛的这一条：N1、N1b 的末批，补满到“本窗 S0 那一批的行数”（63、94、125 或 128）** [N01]。道理是让两边在同样大小的批里算，差别就没有来处 [N01]。63、94、125 这三种补法还没有量过 [N01]。

**请补量（不读标签，不改任何已存结果，准你写好直接跑，跑完把程序和输出报我）** [N01]：

1. 全部 307 个候选不多于 3 个、又有 N1 行的窗口 [C36]，按 S0 那批的行数补满：零幅是否与 S0 逐位相同；四条正幅臂的末批行，换同批的其他行、换位置，是否逐位不变 [N01]。
2. 同一批窗口再给两个对照：照登记不补；补到 128 [N01]。
3. 放在 06 的孪生算完之后，或 GPU0 的 8 行算完之后；不与它们同时跑 [N01]。

**还有两点先记下，不动手：** 正式账本和 N2 的末批同样有差，样本里最大 5.2 与 6.2 mm [C37][C38]；动作不多于 128 个的窗口只有一批，动作与 S0 同在一批，没有这个问题，所以真要补时只算 128 个以上的 2,940 窗，比你表里的上限少 [C39][N01]。那 2 个例外窗口请在补量时一并查：是不是同批有效车辆总数在起作用 [C40][N01]。

**停下来报的：** V 不过；Top-1 变了；要改判据、阈值或分批；要重做已算的行；要读标签；要碰访问块之外的路径；要删文件；任何脚本报拒绝而第 1、2 节没有写怎么办。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C41]。

```access
READ   | pc  | T5\cl1182_approval_mtr_womd_zero_r2_and_06_rows_to_241
READ   | pc  | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md
READ   | pc  | T5\cl829_mtr_formal_training_entry
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1
READ   | 139 | /mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212
WRITE  | 139 | /mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212/claims
WRITE  | 139 | /mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212/claims_given_back
WRITE  | 139 | /mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg
WRITE  | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_noise_zero_20261214/pkg
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_delivery\REPORT_CL1172_01_ZERO_R2_ROWS_AND_PADDING_20261214.md | 218d3062e757c22659bf7a51e6ff4d97d62496ab0da58d2928248c8d147c7d5d
C02 | sha | T5\cl1182_approval_mtr_womd_zero_r2_and_06_rows_to_241\CHECK_CL1182_01.txt | f59d6129f3bf591a500352646367856d56d23a491795af1f08fa2307dfd89ad6
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v2\zero_share.py | cf486210e620c630326924cb91eb7edaab33815d9a5486c3922da9374b52305a
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move_r2\move_count.py | caac17a5e900cf6a0912b70e634709d24fcf1e244ea19189bc9d7e4fdcb5a0f0
C05 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move_r2\read_move_241.sh | a8eba85c8e4f5fddbd5c0443ac394388eae89be77fbc27ea1ab6f136b08ffedf
C06 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move_r2\drive_s08.py | 2630c156d74faf8057f1dda10168bd8fd9b74aaee9035a6fdb0df004a91f72fc
C07 | sha | T5\cl1182_approval_mtr_womd_zero_r2_and_06_rows_to_241\WALK_CL1182_MTR_WOMD_ZERO_R2_AND_ROWS_241.md | f2b93d8c0c2cef3e77ee7acb5e31019035d32d060dcbfc1210109725767ae464
C08 | sha | T5\cl1182_approval_mtr_womd_zero_r2_and_06_rows_to_241\EVIDENCE_CL1182_MTR_WOMD_ZERO_R2_AND_ROWS_241.md | 20425fd91e8784e63534aae2186d900ea6fd70ecaf957d65c65e8d975e128319
C09 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v2\verify_zero_seg.py | ab892f4d6bc999bdf43e04df90865a83d16e4ec513f77a6cc6bc2fd077c69602
C10 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v2\sum_zero_r2.py | 942c936f4d5f840e444ca92f530ffb86b6aed252c6825e7efaa6a9b96ad51da6
C11 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install\install_r3.sh | 512215a8ea1494605fd0df238354a182c1ea33ae1b3c8a96646042205b479a69
C12 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install\resume_241_r3.sh | 0c9f3f75c60d3ae6bd35a6a0e5d9f995c1a277dda8c62e4be44a12f857a588d6
C13 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install\arm_241_s08_r3.sh | fb80846a47a842da241afa6e98844f4879f5f63df58f2c2c3daf75d6ed0b0558
C14 | sha | T5\cl1163_approval_mtr_womd_s08_move_241_and_nas_copy\APPROVAL_CL1163_MTR_WOMD_S08_MOVE_241_AND_NAS_COPY_BY_SHA.md | e7f7494a2ad86b227c234359f941cf54be7f73dccce96f1ede956e01eaacf282
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install\resume_241_r3.sh | 10 | contains "[ ! -e $N ]"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\w_241_1214_1302.txt | 7 | contains "ZQ_HOLD paused by the file HOLD"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\LOOK_241_03.txt | 5 | contains "6824 actions, 2.70 per s"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\LOOK_241_03.txt | 6 | contains "2531 actions, 5.27 per s"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move_r2\drive_s08.py | 19 | contains "7.0 measured 11:30 alone on the card"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\zero_queue.py | 2 | contains "table (seeds 07 and 08) and start after the 80 shared noise rows"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\PLAN_ROWS_R4_01.txt | 1 | contains "8 rows 12-14 21:26"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\LOOK_241_03.txt | 2 | contains "12512 of 148468"
C23 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\send_reserve_139.sh | 8e04f167fcc966dc534544ea017af6e8c9663ba5897703555cdd801a4fafbb7f
C24 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\start_rows_241.sh | 8ed672c0ff703e5268cc69c7dd36b9a210fc2b3cac7b7b0ded0bb6e9bfa07c83
C25 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\reserve_06.py | 3a09cce60815b15c545aa4f58faa16174bf5a028c12c6181ce76b6ded71f8e21
C26 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\pos_queue.py | 6aec53f79a7b835ff832adced57540af8fccf2e82b07c8478530e4169edb38ea
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\build_02\pos06\PACKAGE_SHA256.txt | 49176b4c3b4512f0fc56692d133374cf7a3cecfc1fe1c41e0fc61df0ec9352af
C28 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7831_10.4.42.241\stdout.txt | 38 | contains "FILE ev/EXIT ea320390106466de7c33ddac8d4f26a45c8983820546a55933189a90898782d2"
C29 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7832_10.4.42.241\stdout.txt | 4 | contains "own processes listed above, if any"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\pos_queue.py | 37 | contains "stopping at the next window"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_03.txt | 1 | contains "filled to 128 the six modes would differ from S0 in 5"
C32 | line | T5\cl1182_approval_mtr_womd_zero_r2_and_06_rows_to_241\CHECK_CL1182_01.txt | 179 | contains "tail 97 [4, 1, 0.0020236968994140625]"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\pad_tail.py | 118 | contains "nv + (nv - 1) * L"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\pad_tail.py | 123 | contains "assert nv == 32"
C35 | line | T5\cl1182_approval_mtr_womd_zero_r2_and_06_rows_to_241\CHECK_CL1182_01.txt | 53 | contains "S0 batch 125 [1, 1, 0.0]"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_01.txt | 15 | contains "windows_with_n1_and_first_formal_batch_below_128": 307"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_02.txt | 3 | contains "largest six modes 0.005203 m"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_02.txt | 4 | contains "largest six modes 0.006157 m"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_02.txt | 5 | contains "windows of more than 128 actions in one seed: 2940"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_02.txt | 6 | contains "not the same with other companions 2"
C41 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、范围、约束、推断、倾向与未读未核事项
```
