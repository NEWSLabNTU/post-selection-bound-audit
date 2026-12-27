# 批准 CL1179：C-train 的 NDPNet 续跑包按摘要批准；先续跑，再挂主账本，两件都不用再等我 [C01]

Tier 2 - 判错的代价：118 的 GPU1 白跑约 72 分钟，得到的 NDPNet 表不能用；恢复途径：只读训练集，不读评估标签，不删文件，同目录重跑 [N01]。
Action: approve T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\scripts\arm118_full_04.sh

写于 2026-12-14 12:32，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付停报 CL1167 的会话（NDPNet和DenseTNT训练准备（2））[C01]。

转发即可执行 [N01]。裁定 CL1176 是我看到你的停报之前写的，结论相同 [C02]。它第 2 节说的续跑做法由本件取代；第 3 节要你分开数的五处搜索，你已经数了，除地图那一处，另外四处最多 32 个，不用再做 [C03]。

## 1 批准的字节

| 文件 | SHA-256 |
|---|---|
| `cl1148_ctrain\scripts\arm118_full_04.sh` | 1373bd6cb9f0c2661f7c20badaf11756525bd7debe6f1c568fd1d6b71d58312a [C04] |
| `cl1148_ctrain\code_07\full_job.sh` | 6ca64401d9fb117364a20cff4a09dc8696800901f77fa4bc8f743aacf2ca45cc [C05] |
| `cl1148_ctrain\code_07\cpu_reference.py` | 218b3b7bf3b306a54713090eb037c5e188c1beefbe8f6c4e0e5e6bce9c628b16 [C06] |

我核了什么 [N01]：

- 续跑脚本全文读过。里面嵌的作业脚本我解出来求了摘要，就是上表第二行 [C04][C05]。
- 作业脚本对批过的那份只多一行：NDPNet 的核对改读 `trial_05` [C07]。门限没有动 [C08]。等待程序的字节没变 [C09]。
- 新参照：12:14 那批卡上记录三颗都是 66 条全过；对旧参照、对别的种子，三颗都判没过 [C10][C11][C12]。
- 走查表与证据清单 CL1167 仍适用，没有新的步骤 [C13][C14]。

## 2 次序（要紧）

1. DenseTNT 那条线结束后，立刻起 `arm118_full_04.sh`。它自己会核对上一次是不是照预想收的尾，不是就拒绝 [C04]。
2. 看到续跑起来，再挂主账本 `arm118_main_03.sh`。它已经在 12:13 的 CL1175 里按摘要批准 [C15][C16]。
3. **不要反过来。** 主账本的等待程序只看最后一次续跑之后的收尾行 [C17]。12:14 那次 NDPNet 的收尾行还在最后一次续跑之后，先挂主账本会立刻占住 GPU1，C-train 等 30 分钟就放弃，六张表也不会算 [C09][N01]。

主账本的其余条件照 CL1175 第 2、3 节 [C15]。

## 3 要写进总交付的

- “参照是看到没过之后换的”这一句，和旧参照那次的原始输出 [N01]。
- 披露：地图密的窗口，NDPNet 只取得到 300 个地图邻居。这一片 66 条里有 14 条 [C18]。你只量了一片，所以写成这一片的数，不外推 [N01]。
- 以后凡是 NDPNet 的数只用卡上的结果，换主机比对只在卡与卡之间做 [N01]。
- 以前在处理器上做的 NDPNet 小样表作废，不引用 [N01]。

## 4 这次核对证明了什么，没证明什么

负责人问：邻居截断会不会就是 NDPNet 不能逐位复现的来源，118 和 243 还能不能直接比 [N01]。

**证明了：**

- 118 卡上的权重、输入和算术是对的。处理器那边换了一段独立写的搜索程序，三颗和卡的最大差都不到 1e-4 m [C20]；换成别的种子就判没过 [C12]。
- 在这 66 条上，卡的取法就是按序号取前 300 个 [C20]。

**这次核对没证明，但已有别的数据回答：同一张卡上，截断不是不能逐位复现的来源。**

- 取错一批邻居时，碰上限的 14 条每一条都差 1e-4 m 以上，多数超过 1e-3 m，三颗都一样 [C21]。
- 118 同一张卡跑两遍，三颗各 5,858 窗，没有一窗超过 1e-3 m，最大差都不到 2.7e-5 m；同时没有一行逐位相同 [C22]。取的邻居如果会变，碰上限的窗就该出现上面那种大差。每一行都有小差，更像并行累加的次序不同 [N01]。这是推断：开发集里有多少窗碰上限还没数过 [N01]。

**没证明：**

1. **118 和 243 可以直接比。** 这次没有碰 243。等 243 的重复前向出来才能说 [N01]。
2. **别的片也对。** 找原因和验参照用的是同一批 66 条 [C18]。
3. **300 这个上限对模型合不合适。** 这是模型本身的设定，只披露，不改 [N01]。

所以补两项，都只用处理器、不读标签、不挡续跑 [N01]：

| 补什么 | 怎么做 | 怎么读 | 什么时候要 |
|---|---|---|---|
| 数开发集里碰上限的窗 | 5,858 窗只做地图那一处搜索，数命中超过 300 的窗。只用 A 那次已放行的只读输入 [C23] | 把 118 两遍之间、118 对 243、243 对它自己正式账本这三组差，按“碰上限”和“没碰”分开列。两边取的邻居不同，大差只会出在碰上限的窗；只是累加次序不同，两类窗都在 1e-5 m 上下 | 随 243 的交付 |
| 换一片没见过的 | 100 片按名字排序的最后一片，取前 66 条，三颗，用 `cpu_reference.py` 的取法，对全量里卡上的同一批 | 门限照旧：至少 64 条首选相同，至少 63 条在 1 cm 以内 [C08] | 三张 NDPNet 表绑定之前 |

第二项没过就停下报我，三张 NDPNet 表先不绑定 [N01]。

**停下来报的：** 续跑脚本拒绝；`trial_05` 的核对在卡上又没过；某张表的第二遍计算对不上；要碰访问块以外的路径；要删任何文件。工程问题自己修了接着做，逐次列出；只改自己的核对、产品不变、全部输入走过的，改完就续跑 [N01]。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C19]。

```access
READ   | pc  | T5\cl1179_approval_118_ctrain_ndp_resume_04_by_sha
READ   | pc  | T5\cl1176_ruling_ndp_startcheck_baseline_index_order
READ   | pc  | T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ   | pc  | T5\cl1161_approval_118_abd_waiter_by_sha
READ   | pc  | T5\cl635_skills_release_active
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 118 | /home/thsxw/cl1148_ctrain
WRITE  | 118 | /mnt/renegade/thsxw/cl1148_ctrain
READ   | 118 | /home/thsxw/cl820
READ   | 118 | /home/thsxw/cl1147_118_abd
READ   | 118 | /home/thsxw/ndpnet_womd_prep_20261202
READ   | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_stop01\STOP_CL1167_NDPNET_START_CHECK_20261214.md | 3d8411fd58cf1bfb01ef5a58b309b177a268abbdd184dd8537f15471b47299eb
C02 | sha | T5\cl1176_ruling_ndp_startcheck_baseline_index_order\RULING_CL1176_NDP_STARTCHECK_BASELINE.md | c77a2adaf3b6906f22c3a29b6d1ff6a236832e94b41ae9357ceaadf401405c0d
C03 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_ref_05 | regex ^SEARCH NDPNet_[a-z_]+.py:\d+ calls 198 calls over the cap 0 most points within reach 3[12] cap 300$ | exactly 4
C04 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\scripts\arm118_full_04.sh | 1373bd6cb9f0c2661f7c20badaf11756525bd7debe6f1c568fd1d6b71d58312a
C05 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code_07\full_job.sh | 6ca64401d9fb117364a20cff4a09dc8696800901f77fa4bc8f743aacf2ca45cc
C06 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code_07\cpu_reference.py | 218b3b7bf3b306a54713090eb037c5e188c1beefbe8f6c4e0e5e6bce9c628b16
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code_07\full_job.sh | 23 | contains "TRIAL=trial_05"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\start_check.py | 15 | contains "ok = n == 66 and same >= 64 and near >= 63"
C09 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\wait_full.sh | 609fae1980ee3dfc00d24672de3cad94ff73f8feadad2b0cac09b514502dec39
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_ref_05 | regex ^START_CHECK ndpnet \d+ PASS records 66 same_choice 66 within_1cm 66$ | exactly 3
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_ref_05 | regex ^START_CHECK ndpnet \d+ FAIL records 66 same_choice 6[356] within_1cm 5[678]$ | exactly 3
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_ref_05 | regex ^START_CHECK ndpnet \d+ FAIL records 66 same_choice \d+ within_1cm 0$ | exactly 3
C13 | sha | T5\cl1167_approval_118_ctrain_full_waiter_by_sha\WALK_CL1167_118_CTRAIN_FULL.md | 1af5c7f0b56b2d1dc70d7986a373790caffa93c4f35937da490176145c1260bd
C14 | sha | T5\cl1167_approval_118_ctrain_full_waiter_by_sha\EVIDENCE_CL1167_118_CTRAIN_FULL.md | f5e170dcd267c723296725830415edba93f218e135487358baf082942b8ca9c1
C15 | sha | T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path\APPROVAL_CL1175_118_DENSE_MAIN_REWRITE_AND_CTRAIN_RESUME_BY_SHA.md | fc6d94226aa1e913df24b96b9a24d343d4641f46038710cc5df9530b07872723
C16 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\scripts\arm118_main_03.sh | 83cd370299138542890c71e04d4efdafe15709463d7eba2101102ec709167c42
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 15 | contains "WAIT_START resume"
C18 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_diag_07 | regex ^records where a search meets its cap 14 | exactly 1
C19 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_diag_07 | regex ^CPU with the first ones in index order against the card \d+ largest difference m [48]\.\d+e-05 over 1e-4 0 over 1e-2 0 same first choice 66 of 66 | exactly 3
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_diag_05 | regex ^ndpnet \d+ all modes, 30 frames, m: .* records over 1e-4 14 over 1e-3 1[34] over 1e-2 1[02] | exactly 3
C22 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^A \d+ rows 5858 bitwise_equal 0 first_choice_differs 0 windows_over_1e-5 9\d windows_over_1e-3 0 max_xy_m 2\.\d+e-05 | exactly 3
C23 | sha | T5\cl1161_approval_118_abd_waiter_by_sha\APPROVAL_CL1161_118_ABD_WAITER_BY_SHA.md | 46ff11a02d863db0262d798c8062716543e03b99ac0f5cb88f326e031213e4b8
N01 | nocode | 统筹的决定、要求、估计、推断、阅读范围与未核事项
```
