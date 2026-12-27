# 停下报告：C-train 的 NDPNet 卡上核对没过，我没有起它的全量；原因已查清，续跑包等你按摘要批准

Tier 1 - 若写错，118 的 GPU1 会白跑约 70 分钟，得到的 NDPNet 表不能用；恢复：同目录重跑，不读标签。

Action: read-only

时间：2026-12-14 12:29。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 批准 CL1167 [C01]；上一份交付 [C02]；118 的运行记录。

## 1. 结论

- **C-train 12:09:09 续跑。DenseTNT 的卡上核对过了，全量在跑**，12:28:14 时三颗各做完 60 片，共 100 片 [C10][C11][C12]。
- **NDPNet 的卡上核对 12:14:04 没过，三颗都没过，这条线自己停了**，没有做全量 [C13][C14]。GPU1 从那时起空着 [C15]。
- **卡上算得对，错的是我选的参照。** 我拿处理器的结果去核对，而 NDPNet 在处理器和显卡上会挑不同的地图邻居 [C20][C21]。
- **请批准续跑包**（第 3 节）。改了一行，门槛没有动 [C30]。批下来后 NDPNet 约 70 分钟 [C16]，再算六张表。

## 2. 为什么不过

NDPNet 给每个地图多边形找 200 m 以内的邻居，最多取 300 个。超过 300 个时，处理器和显卡的程序各按自己的顺序取，取到的不是同一批。

| 查了什么 | 读数 | 出处 |
|---|---|---|
| 66 条记录里，找邻居碰到 300 上限的 | 14 条 | [C20] |
| 卡和处理器差超过 0.1 mm 的 | 14 条，就是上面那 14 条 | [C20][C21] |
| 五处找邻居里哪一处会碰上限 | 只有地图编码器那一处，最多 653 个 | [C22] |
| 让处理器照显卡的顺序取，再比 | 三颗最大差 0.086 mm，首选全同，没有一条超过 0.1 mm | [C23] |

训练和正式账本都在显卡上跑，所以显卡的取法才是这个模型实际用的 [N02]。

**一件要你知道的事**：这一片里有 21% 的记录，NDPNet 只看到部分地图邻居 [C24]。训练和正式账本也是这样，不用改。但以后谁拿 NDPNet 的处理器结果当参照，都会碰到同样的不符。我只量了这一片的 66 条，别的片没量 [N01]。

**以前的小样**：CL1148 的 NDPNet 小样表是用处理器算的，用的是另一种取法，不能当正式表的预演读数。没有人打开过它们的数值 [N01]。DenseTNT 不受影响，三颗在卡上和处理器上都对得上 [C11]。

## 3. 请批准

改法：用显卡的取法在处理器上重做那 66 条，放进新文件夹 `trial_05`，NDPNet 的卡上核对改读它。**门槛还是首选至少 64 条相同、首选轨迹至少 63 条在 1 cm 以内** [C31]。

| 测了什么 | 结果 | 出处 |
|---|---|---|
| 卡上 12:14 那批记录对新参照 | 三颗都是 66 条首选相同、66 条在 1 cm 以内 | [C25] |
| 同一批对旧参照 | 三颗都拒绝 | [C26] |
| 同一批对新参照里别的种子 | 三颗都拒绝 | [C27] |
| 改过的作业脚本，整套电脑替身 | 28 种情形都过，其中一种专看每个模型读哪份参照 | [C28][C29] |

| 文件 | SHA-256 |
|---|---|
| 续跑脚本 `cl1148_ctrain\scripts\arm118_full_04.sh` | 1373bd6cb9f0c2661f7c20badaf11756525bd7debe6f1c568fd1d6b71d58312a [C32] |
| 作业 `cl1148_ctrain\code_07\full_job.sh`（比你批过的多一行） | 6ca64401d9fb117364a20cff4a09dc8696800901f77fa4bc8f743aacf2ca45cc [C30] |
| 做参照的程序 `cl1148_ctrain\code_07\cpu_reference.py` | 218b3b7bf3b306a54713090eb037c5e188c1beefbe8f6c4e0e5e6bce9c628b16 [C33] |
| 做参照的记录，里面有四个参照文件的摘要 | f8142c34eba751e419e7044cb2a87d964d75b6af0907f8f36c312d7d3ad00213 [C34] |

多的那一行是：`[ "$M" = ndpnet ] && TRIAL=trial_05` [C35]。等待程序和其他程序没有动。续跑脚本在这几种情形会拒绝：DenseTNT 没有正常结束、NDPNet 全量文件夹里已有文件、任何一个摘要不符 [C36]。

## 4. 和 118 下一项的先后

上一份交付里的 DenseTNT 主账本包 `arm118_main_03.sh` 也在等你批准 [C02]。**请两个一起批，我先起 C-train 续跑，再挂主账本。** 那样 GPU0 几分钟后就接上主账本，GPU1 等 NDPNet 完了再接。反过来挂，主账本会立刻占住 GPU1，NDPNet 就要等它让卡，最多约 69 分钟 [N02]。

## 5. 说明

- 续跑脚本 03 在 12:09:09 起，用的是 CL1167 里“工程问题自己修了接着做”；这次卡上核对不过，是 CL1167 写明要停下报你的情形，所以改好以后没有自己续跑 [C01][N01]。
- 上一份交付第 1 节写“写这份时还没有续跑，两张卡空着”，那是 12:07 的状态，现在以本件为准 [C02]。
- 118 上这次新写的：`trial_05`、`diag/code_07`、`tmp_diag`，都在 `cl1148_ctrain` 目录里。没有删任何东西，没有用卡做诊断 [N01]。
- 243 的 NDPNet 重复前向照常在跑：06 第一遍 12:06:11 做完，退出码 0，5,858 窗 [C40]。
- 没有打开任何一张表的数值，没有读标签 [N01]。

```access
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ   | pc  | T5\cl1167_approval_118_ctrain_full_waiter_by_sha
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 118 | /home/thsxw/cl1148_ctrain
WRITE  | 118 | /mnt/renegade/thsxw/cl1148_ctrain
```

```claims
C01 | sha | T5\cl1167_approval_118_ctrain_full_waiter_by_sha\APPROVAL_CL1167_118_CTRAIN_FULL_BY_SHA_AND_243_NDPNET_REPEAT.md | e4970d7774c4dd63b150129a4fa003b2205985428271c97c697d743d891b7455
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_delivery\DELIVERY_CL1167_118_NEXT_CTRAIN_243_20261214.md | 2ac480fa6618cebd3efd17202512494d0ec978788d672c754416fbda80588612
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_resumed_full_03 | regex ^2026-12-14T12:09:09\+08:00 WAIT_START resume | exactly 1
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_startcheck_read_01 | regex ^START_CHECK densetnt \d+ PASS records 66 same_choice 66 within_1cm 6[56]$ | exactly 3
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_progress_01 | regex ^densetnt \d+ roots 60 of 100$ | exactly 3
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_wait_start_01 | regex ^2026-12-14T12:14:04\+08:00 STEP_EXIT start_check_ndpnet 1 | exactly 1
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_startcheck_read_01 | regex ^START_CHECK ndpnet \d+ FAIL | exactly 3
C15 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_progress_01 | regex ^1, GPU-911e7491-9515-5b40-860a-2a3e24c60be8, 24 MiB, 0 %$ | exactly 1
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_stop01\NUMBERS_01.txt | regex ^NDPNET .* together 72$ | exactly 1
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_diag_07 | regex ^records where a search meets its cap 14 \[6, 11, 14, 29, 30, 32, 35, 36, 45, 48, 50, 55, 57, 59\]$ | exactly 1
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_diag_07 | regex ^records where card and CPU differ by more than 1e-4 m 14 \[6, 11, 14, 29, 30, 32, 35, 36, 45, 48, 50, 55, 57, 59\]$ | exactly 1
C22 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_ref_05 | regex ^SEARCH NDPNet_map_encoder.py:143 calls 198 calls over the cap 42 most points within reach 653 cap 300$ | exactly 1
C23 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_diag_07 | regex ^CPU with the first ones in index order against the card \d+ largest difference m [48]\.\d+e-05 over 1e-4 0 over 1e-2 0 same first choice 66 of 66 | exactly 3
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_stop01\NUMBERS_01.txt | regex ^SHARE records_at_cap 14 of 66 percent 21\.2$ | exactly 1
C25 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_ref_05 | regex ^START_CHECK ndpnet \d+ PASS records 66 same_choice 66 within_1cm 66$ | exactly 3
C26 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_ref_05 | regex ^START_CHECK ndpnet \d+ FAIL records 66 same_choice 6[356] within_1cm 5[678]$ | exactly 3
C27 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_ref_05 | regex ^START_CHECK ndpnet \d+ FAIL records 66 same_choice \d+ within_1cm 0$ | exactly 3
C28 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\outputs\TEST_WAIT_FULL_04.txt | regex ^PASS \w+ | exactly 28
C29 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\outputs\TEST_WAIT_FULL_04.txt | regex ^RESULT PASS cases failed 0$ | exactly 1
C31 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\start_check.py | 15 | contains "n == 66 and same >= 64 and near >= 63"
C35 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code_07\full_job.sh | 23 | contains "= ndpnet ] && TRIAL=trial_05"
C36 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\scripts\arm118_full_04.sh | regex REFUSED: | exactly 3
C40 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7762_10.4.42.243\stdout.txt | regex ^2026-12-14T12:06:11\+08:00 RUN_END a_20261006_p1_t1 rc=0 N0_RESULT ..S0_0.: ..rows.: 5858, | exactly 1
C30 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code_07\full_job.sh | 6ca64401d9fb117364a20cff4a09dc8696800901f77fa4bc8f743aacf2ca45cc
C32 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\scripts\arm118_full_04.sh | 1373bd6cb9f0c2661f7c20badaf11756525bd7debe6f1c568fd1d6b71d58312a
C33 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code_07\cpu_reference.py | 218b3b7bf3b306a54713090eb037c5e188c1beefbe8f6c4e0e5e6bce9c628b16
C34 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_ref_05 | f8142c34eba751e419e7044cb2a87d964d75b6af0907f8f36c312d7d3ad00213
N01 | nocode | 本会话这次的动作和状态；如实列出
N02 | nocode | 由上面几行实测和作业条件推出的判断、建议和估计
```

