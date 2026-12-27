# 裁定 CL1176：C-train 的 NDPNet 卡上核对没过，原因是参照选错；换参照，门限不动，过了就续跑

Tier 2 - 判错的代价：NDPNet 的三张 C-train 表用错的前向算出来；恢复途径：只读训练集，不读评估标签，不删任何文件，重跑约一小时 [N01]。
Action: approve T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\scripts\arm118_full_03.sh

写于 2026-12-14 12:24，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：「NDPNet和DenseTNT训练准备（2）」。接批准 CL1175 第 1 节 [C01]。

转发即可执行 [N01]。你还没有来问，我从你的运行记录里看到的。你 12:21 已经在用同一个办法重出参照 [C21]，和第 1 节的裁定一致；接着往下做，做过的不重做 [N01]。

## 1 裁定

**NDPNet 的卡上结果是对的，处理器那份参照不该拿来比。** 依据：

- 12:14:04 NDPNet 三颗都没过，DenseTNT 三颗都过 [C02][C03]。
- 66 条里，邻居搜索碰到上限的有 14 条，卡与处理器差超过 1e-4 m 的也正是这 14 条 [C04][C05]。
- 处理器改成“按序号取前 300 个”以后，三颗和卡的最大差都不到 1e-4 m，66 条首选全部相同 [C06][C07][C20]。
- 正式账本和训练都在卡上跑 [N01]，所以 C-train 也要用卡的取法，前向程序不改 [C08]。

这是换参照，不是放宽：首选至少 64 条相同、至少 63 条在 1 cm 以内，两个数都不动 [C09]。记录里要写明“参照是看到没过之后换的”，旧参照那次没过的输出留着 [N01]。

## 2 怎么续

1. 用“按序号取前 300 个”的处理器前向，重出 NDPNet 三颗的 66 条参照，写进新的小样文件夹。旧的 `trial_03` 不动 [N01]。
2. `start_check.py` 不改 [C09]，只把作业脚本里 NDPNet 的参照文件夹换成新的 [C10]。DenseTNT 的照旧。
3. 三颗都要过；`--other-seed` 那一例在新参照下仍然要判没过 [C09][N01]。
4. 以上都成立，就以批过的起跑脚本 [C11] 为底本出新的续跑脚本，直接起，不用等我。允许的差别只有三处：NDPNet 的参照文件夹、出参照的程序、随之变的摘要。`forward_train.py` 和建表的程序必须是批过的字节 [C08][N01]。
5. 有一颗在新参照下没过，或 `--other-seed` 一例也判过了，就停下报我 [N01]。

GPU1 的先后照 CL1175：C-train 先，主账本重写后。重写已经在 GPU1 上开始了的话，等 C-train 的续跑脚本备好再让卡，不要让卡空着等 [N01]。

## 3 对论文有用的两点

**一、这个上限不会混进我们的读数。** 我读了模型代码。五处搜索的上限都是 300 [C04]：

| 搜索 | 找的是什么 | 会不会碰到上限 | 依据 |
|---|---|---|---|
| 地图对地图，半径 200 米 | 地图折线 | 会 | [C12] |
| 地图对车、车对车，半径 25 米 | 每个时刻的车 | 不会：每窗至多 32 辆 | [C13][C14][C15] |
| 解码时地图对车、车对车，半径 200 米 | 车 | 不会：同上 | [C16][C17][C15] |

所以被截掉的只有地图折线，而且只由地图决定。同一个窗口里换车、删车、换次序，截掉的都一样 [N01]。这一条是读代码得出的，不是量出来的。请在下一份交付里用你的计数程序确认一次：五处搜索分开数，后四处的最大命中数都要低于 300 [N01]。

**二、要披露一句。** NDPNet 的输出与设备有关：地图密的场景里，处理器会留下另外 300 个邻居，这 66 条里首选轨迹因此差过 1 cm 的每颗有 8 到 10 条 [C18][C22][C23]。以后凡是 NDPNet 的数，都只用卡上的结果；换主机比对也只在卡与卡之间做 [N01]。

## 4 交回

随 C-train 的总交付一起 [N01]：新参照的生成程序和摘要、三颗核对的原始输出、`--other-seed` 一例的输出、第 3 节第一点的分开计数。

## 5 访问范围

不超出 CL1148、CL1167、CL1175 已经放行的目录。只写 118 上 `cl1148_ctrain` 的新文件，不删不覆盖旧文件 [N01]。检查纪律 v4 不变 [C19]。

```access
READ   | pc  | T5\cl1176_ruling_ndp_startcheck_baseline_index_order
READ   | pc  | T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ   | pc  | T5\cl635_skills_release_active
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 118 | /home/thsxw/cl1148_ctrain
WRITE  | 118 | /mnt/renegade/thsxw/cl1148_ctrain
READ   | 118 | /home/thsxw/cl820
READ   | 118 | /home/thsxw/ndpnet_womd_prep_20261202
```

```claims
C01 | sha | T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path\APPROVAL_CL1175_118_DENSE_MAIN_REWRITE_AND_CTRAIN_RESUME_BY_SHA.md | fc6d94226aa1e913df24b96b9a24d343d4641f46038710cc5df9530b07872723
C02 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_startcheck_read_01 | regex ^START_CHECK ndpnet 2026100[678] FAIL records 66 same_choice \d+ within_1cm \d+ | exactly 3
C03 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_startcheck_read_01 | regex ^START_CHECK densetnt 2026100[678] PASS records 66 same_choice 66 within_1cm 6[56] | exactly 3
C04 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_diag_07 | regex ^searches per forward 5 caps .300. | exactly 1
C05 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_diag_07 | regex ^same set True | exactly 1
C06 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_diag_07 | regex ^CPU with the first ones in index order against the card 20261006 largest difference m 8.56e-05 over 1e-4 0 over 1e-2 0 same first choice 66 of 66 | exactly 1
C07 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_diag_07 | regex ^CPU with the first ones in index order against the card 20261007 largest difference m 8.42e-05 over 1e-4 0 over 1e-2 0 same first choice 66 of 66 | exactly 1
C08 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\forward_train.py | 87a9f35515f90d329f48018acefa498823dbee174941bfb44decfb4079989810
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\start_check.py | 15 | contains "ok = n == 66 and same >= 64 and near >= 63"
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\full_job.sh | 8 | contains "TRIAL=trial_03"
C11 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\scripts\arm118_full_03.sh | c6336a8fefc13579d6a8e6b4a9454f4f511f93767012c011c0e224e8dfc98f3b
C12 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\modules\NDPNet_map_encoder.py | 143 | contains "radius_graph(x=pos_pl[:, :2], r=self.pl2pl_radius"
C13 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\modules\NDPNet_agent_encoder.py | 173 | contains "radius(x=pos_s[:, :2], y=pos_pl[:, :2], r=self.pl2a_radius"
C14 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\modules\NDPNet_agent_encoder.py | 183 | contains "radius_graph(x=pos_s[:, :2], r=self.a2a_radius"
C15 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\womd_data.py | 59 | contains "at most 31 unique neighbours"
C16 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\modules\NDPNet_decoder.py | 231 | contains "x=pos_m[:, :2]"
C17 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\modules\NDPNet_decoder.py | 251 | contains "x=pos_m[:, :2]"
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_diag_05 | 49 | contains "top mode over 1e-2 8"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_diag_05 | 51 | contains "top mode over 1e-2 10"
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_diag_05 | 53 | contains "top mode over 1e-2 9"
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_diag_07 | regex ^CPU with the first ones in index order against the card 20261008 largest difference m 4.28e-05 over 1e-4 0 over 1e-2 0 same first choice 66 of 66 | exactly 1
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code_07\cpu_reference.py | 218b3b7bf3b306a54713090eb037c5e188c1beefbe8f6c4e0e5e6bce9c628b16
C19 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、估计、推断与未核事项
```
