# MTR nuPlan 留出接标签｜走查补项和易失证据

Tier 3 - 首次读标签的中断经过可能无法复原，错误地把续跑当作未读会造成额外读取 [N01]。
Action: none

供负责人和主线总表（二）核对。按三份终稿和第三版源码差异静态审阅。未上站，未读标签，未发布执行令。以下只补现有步骤和留证说明 [C11][C12][C13][C14][C16][C20][N01]。

## 一、走查里漏掉的步骤

1. 第五节 A、B。终端断开或没有 EXIT.json，先确认原进程已经退出，再分首次运行和副本续跑。续跑读的是副本，本次目录可同时没有 h5_opening 和副本。若中途再断，仍以第一次成功封存的目录和原封条为源，指定新输出目录，沿用同一 POLICY。不能据本次目录缺事件转入 A。见 join_mtr.py 第 591–639、696–708、851–855 行 [C11][C14][C16][C20][C24]。
2. 第五节 A、C。若按原权限可从头运行，变更输出目录时同时另设启动日志、配置目录和 access_log，按同一生成程序更新配置摘要，保留历次目录。只改启动命令末尾的输出目录不会改配置内的访问记录路径。情形 C 仍以负责人当次批准为限。见配置生成程序第 46–55 行和读取器第 145–199 行 [C11][C15][C24][C27]。
3. 第五节 D。退出码 4 可能来自正式分数已经写出后的一次异常。对照 problems.jsonl、正式及两账的 SCORES 和 RESULTS、supplement/INDEX.json 的实际完成项与缺项，再判哪些量齐。仅见 scores 目录或 results_written 非空不能判全部完成。三段拆分所需的动作标记、动作键和逐窗补充项要核第 20 步各窗写出及 missing。见 join_mtr.py 第 743–770、786、851–855 行和 join_o.py 第 124–157 行 [C11][C12][C14][C16][C19][C20]。
4. 设计页读后核收。仅 S、双方出手、仅修正三个掩码的并集为至少一方出手的窗。双方不动者另计，贡献零，仍进全窗分母。逐窗按原标记认定归属，互斥与合计相符不能检出整列互换 [C13][C19][C21]。
5. 设计页装批判读。原预测 4 要求 S−N6 点值为正，且 S−N6、S−CG(F0) 两项各自的车日带与聚类带上端均严格小于 Δ_MTR。只核符号和是否含零会漏过上端跨 Δ 的情形。对照已有两账读数时一并列出，预测的正式判定仍用正式账。原 after_join 仅核主终点，维持既定范围 [C13][C22][C25][C26]。

## 二、读后可能拿不回的证据

- h5_opening 先于真正打开，能标识尝试。读取器逐窗累加计数，外层在整批返回并尝试封存之后才抄出计数。中途失败时访问记录可为零，进程被杀还可能没有收尾。保留首次目录的 events.jsonl、原访问记录、启动日志、EXIT.json 与 problems.jsonl 中实际存在的部分。缺失时只能报告读到哪一步有凭据，不能回填成功打开的精确时刻或中断前实际已读窗数。见读取器第 282–290 行、join_mtr.py 第 706–719、795 行 [C11][C12][C14][C15][C16][C20]。
- 副本封存失败时，成功写出的正式统计仍可保留。若依赖目标的补表同时漏写，只有汇总或标量误差就无法重建所需逐帧目标。证据页中靠副本续算的承诺以副本与封条完整为条件。两类结果分别记，不据此增加读取权限 [C11][C12][C14][C20][C21][N01]。

```claims
C11 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\fixed_rank_0102\WALK_MTR_NUPLAN_HELDOUT_JOIN_20270102_FINAL.md | a4facc9384870d06878aa17c913b41a8e4a8ef3feeda5af9c2044ebb866b0295
C12 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\fixed_rank_0102\EVIDENCE_MTR_NUPLAN_HELDOUT_JOIN_20270102_FINAL.md | 9d5fd614e05b43d2e84dd531dd314b17be86b65c06be6c86b3a0e73b27d9c22b
C13 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\fixed_rank_0102\DESIGN_MTR_NUPLAN_HELDOUT_JOIN_20270102_FINAL_PRIVATE.md | 38c10b24a81280afd023fde065450d602f39595a5aad5cb078311c5a4f7f67f3
C14 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\CC_NODE_A_MTR_JOIN_DIFF_r3_vs_r2_8c3caa77_20270101.patch | b53ea2724a39b8e83a5ae563089c58f0d75e63bfc5fd3b81bfedd730897c350c
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r2\code\ho7b_join_reader.py | e0839712c4903cbac6d68dc09974bba038a839ebfdcc3b022b518279926f99b5
C16 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\CC_NODE_A_REVIEW_AND_POLICY_r3_review2.md | 98be08fa5e2cae2e6b74576e9397968199f1d2207f9373ea7b8d6aa043060719
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r2\code\core_n.py | f1e2427a0702977caefd5c36726b02a6519c64313c4eb8dbb907205a8161feb0
C20 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\CC_NODE_A_MTR_JOIN_DIFF_vs_repo_a25d0f06_20270101.patch | a2862739cba0c3237f3bbf6d5b0b49e9906aa79ccf39af42905dbb847e71b954
C21 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md | 44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5
C22 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\REGISTRATION_MTR_NUPLAN_FOUR_PREDICTIONS_20270101_r2.md | 3fca8cb5891d1457a07282af65668bb0fcf8fb91eef934e49062b52a87c5aa67
C24 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\fixed_rank_0102\cc_NODE_A_make_request_20270102.py | 4f495bd94b0e5cece143fdd58edb80e60b972a437638844e9630ef85b187520a
C25 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\fixed_rank_0102\cc_NODE_A_bound_p5_20270102.py | 8dec01cfa4f207044a4e219dd2631fdc71725056dca3bea5fc47fa0db09cd689
C26 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\fixed_rank_0102\DISPATCH_CC_NODE_A_MTR_PREP_CONSOLIDATED_20270102.md | c8a4455599e467066a95388936d8951a1bfc64407f8a92aa8d722c4fa01fa257
C27 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\fixed_rank_0102\GATE_CC_NODE_A_MTR_PREP_AND_LAUNCH_TEXT_20270102.md | edb186e741a3d5890d736f3059f9c83cb3f950663b0972ed668fdfbbeb9ac25d
N01 | nocode | 私下审阅三份终稿，仅限步骤和易失证据。未操作服务器，不构成运行批准。
```
