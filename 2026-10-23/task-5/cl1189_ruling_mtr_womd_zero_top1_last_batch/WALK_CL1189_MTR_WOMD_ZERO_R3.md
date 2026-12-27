# 走查表 CL1189：零幅程序换成 v3，06 在 241 续跑，08、139、133 换装

Tier 2 - 判错的代价：零幅段算完才发现停法写错，要重核或重算；恢复途径：全是前向，不读标签，按行认领，可重做 [N01]。
Action: none

写于 2026-12-14 14:14，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

只写与 CL1182 走查表不同的步；其余步骤照那一份 [C01]。这条路上没有不退还的东西：不读标签、不删文件、不发信号 [C02]。服务器现场是执行方的读数，我没有连接 [N01]。

| 步 | 哪一处 | 读什么 | 留给下一步 | 会失败的情形 | 后果 | 走过没有 |
|---|---|---|---|---|---|---|
| 1 安装 | `install_r4.sh` 第 14 至 16 行一段 [C03][C04] | 现装的包照 R3 清单核；有没有程序在用 | v2 两个程序另存，v3 用原名 [C05] | 包不符、已装过、在用 | 拒绝，旧程序不动 | 电脑上 12 例（执行方）[C06]；嵌的两个程序我拆出来与 v3 文件逐字节相同 [C07] |
| 2 续跑 | `resume_241_r4.sh` 的 resume 一支 [C08] | `STOP_ALL` 原文、停线那一窗的末批行数、V 的结果 | `STOP_ALL` 改名，不删 [C09] | 停因不是这一次、V 没过、原实例还在 | 拒绝，什么也没改 | 同上 [C06] |
| 3 接着算 | `zero_share.py` 的已完成清单 [C10] | 已有分片的摘要 | 从下一窗接着写 | 分片与账本行不符 | 拒绝 | 电脑上 6 例（执行方）[C11]；真实段上续过一次，是 13:26 那次 [C12] |
| 4 每窗判停 | `zero_share.py` 的停线那一行 [C13] | V；满批里 Top-1 变的行数 | 末批的只写进检查行 | V 不过、满批 Top-1 变 | 停，写停因 | 电脑上各有一例（执行方）[C14] |
| 5 段的核验 | `verify_zero_seg.py` [C15] | 存下的分片 | 每窗一行，满批、末批分开计 [C16] | V 不过、满批 Top-1 变 | 段不过，停 | 同上 [C14] |
| 6 08 的等待程序 | `arm_241_s08_r4.sh` [C17] | 08 包的 R4 清单摘要 | tmux 会话 | 清单不符、已挂过 | 拒绝 | 没有走过；与上一版只差清单名和摘要 [C18] |

**满批与 S0 是不是一样大：** 是，凡有满批的窗都是。N1 行数是候选数的 31 倍，动作数再多 32 个；行数到 128 的窗，动作数一定超过 128，所以 S0 那批也是 128 行 [N01]。停住的那一段里，有满批的 175 窗，S0 那批小于 128 的是 0 窗 [C19]。候选不多于 3 个的窗只有一批，程序把它当末批，不会误停 [N01]。

**程序看不到的一种：** 末批恰好 128 行。这时末批与 S0 那批同样大，差异没有已知的来处，程序却只记不停 [N01]。一颗种子有 N1 行的窗 3,247 个，末批小于 128 行的 3,245 个，所以只有 2 窗 [C20][N01]。由裁定第 3 节的收货核对补上，不改程序 [N01]。

**没有走过的：** 第 6 步，以及 139、133 上的换装。后面没有不退还的东西，不挡批准 [N01]。

```claims
C01 | sha | T5\cl1182_approval_mtr_womd_zero_r2_and_06_rows_to_241\WALK_CL1182_MTR_WOMD_ZERO_R2_AND_ROWS_241.md | f2b93d8c0c2cef3e77ee7acb5e31019035d32d060dcbfc1210109725767ae464
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install4\install_r4.sh | 3 | contains "Starts nothing, no signal, no labels."
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install4\install_r4.sh | 14 | contains "echo OLD_PACKAGE_OK"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install4\install_r4.sh | 15 | contains "REFUSED in use"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install4\install_r4.sh | 480 | contains "cp -p zero_share.py zero_share_v2_cf486210.py; mv -f zero_share.py.r4tmp zero_share.py"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\records3\TEST_INSTALL4_PC_01.txt | 21 | contains "TEST_INSTALL_PC 12 of 12"
C07 | output | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch\CHECK_CL1189_01.txt | regex EMBEDDED .* equals the v3 file: True | exactly 2
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install4\resume_241_r4.sh | 10 | contains "STOP_ALL is the Top-1 of the last batch of window 1078, V passed"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install4\resume_241_r4.sh | 21 | contains "STOP_ALL_20261214_TOP1_LAST_BATCH_lifted"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\zero_share.py | 258 | contains "if complete(item):"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\records3\TEST_RESUME_PC_02.txt | 65 | contains "TEST_RESUME_PC ALL_PASS 6 of 6"
C12 | output | T5\cl829_mtr_formal_training_entry\exec\cl1186_run\records\READ_MOVE_01.txt | regex ZQ_gpu1b 2026-12-14T13:26:12.0800 ZQ_CLAIMED 1 zero 06 750 1500 | exactly 1
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\zero_share.py | 290 | contains "full_batches_top1_differs"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\records3\TEST_ZERO_R3_PC_03.txt | 44 | contains "TEST_ZERO_R2_PC ALL_PASS 43 of 43"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\verify_zero_seg.py | 214 | contains "full_batches_top1_differs"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\verify_zero_seg.py | 142 | contains "last_batch_top1_differs"
C17 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install4\arm_241_s08_r4.sh | ddf48b68105108cfa1a744fd2519cd899e94cc2ddb2e7e6e52f2f562f0f454ce
C18 | output | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch\CHECK_CL1189_01.txt | regex SCRIPT DIFF arm_241_s08 r3 to r4, without the embedded text: 4 lines | exactly 1
C19 | output | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch\CHECK_CL1189_01.txt | regex RECOUNT windows with more than 128 N1 rows 175 of these with a first formal batch below 128 actions: 0 | exactly 1
C20 | output | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_01.txt | regex "n1_last_batches": 3245, .*"windows_with_n1": 3247 | exactly 1
N01 | nocode | 统筹的判断、范围、推断与未读未核事项
```
