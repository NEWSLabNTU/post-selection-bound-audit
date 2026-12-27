# 裁定 CL1151：Wayformer nuPlan 跨机核对在 243 上 X-1 未过，停得对；先做逐文件诊断，判据现在定死；中转方案改为有上限

Tier 1 - 判错的代价：在与生产不同的库文件上做逐位比对，结果解释不了，或把不同的环境当成相同；恢复途径：全程不读标签与留出，诊断和前向都可重做 [N01]。
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

写于 2026-12-14 00:49，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 243 备料停报的会话（Wayformer nuPlan 执行）[C01]。

SUPERSEDED-OK ssh_log.py 同目录的 ssh_log_cl447_s15.py 是已退役的副本，连接照用原件 [C02]

转发即可执行 [N01]。**本件不批准：** 占卡、挂等待程序、起跑；读标签或留出；改动 243 上共用的环境；删除任何文件 [N01]。三个脚本我这次没有读，也没有批准：它们的 X-1 判定要随本件改，改完的字节再交我 [C03][C04][C05]。

## 0 我的判断

- **停得对，不回填历史摘要放行** [C01]。
- **现有证据定不了影响。** 差异表给的是每个包安装记录整份文件的摘要 [C06]。整份不同，可能只是入口脚本的首行路径、可编辑安装的路径文件、字节码行这类不参与计算的条目，也可能是参与前向的库文件不同。两种情形的处置相反，所以先看到逐行差异再定 [N01]。
- **绑定的 15 个包里没有 CUDA 运行库**（我从差异表的包名读出）[C06]。卡上的数值还取决于它们，诊断里一并报版本。

## 1 性质

| 编号 | 性质 | 保护什么 | 必须失败的情形 [C07] |
|---|---|---|---|
| W-1 | 12 个不同的包，各出一张逐行差异表：生产记录与 243 记录里摘要不同的行、只在一侧有的行，按文件种类归类（共享库、Python 源文件、字节码、入口脚本、包元数据、其他）[N01] | 知道差异落在哪里 [C06] | 把一侧记录里一个共享库的摘要改一位，差异表里出现这一行 [N01] |
| W-2 | 进程实际加载的文件的身份：用装载模型并做一次 CPU 前向的进程，列出它加载的全部模块文件与映射的共享库；属于这 15 个包的，逐个算摘要，与生产记录里同一文件的摘要比 [N01] | 真正执行的代码与生产逐文件相同 [N01] | 把生产记录里一个已加载文件的摘要改一位，报不同 [N01] |
| W-3 | 两侧 CUDA 运行库各包（cuDNN、cuBLAS 等）的版本与安装记录摘要；生产侧没有留记录就写没有 [N01] | 卡上数值差异出现时能定位 [N01] | 无 [N01] |

## 2 判据现在定死，看到结果后不改

- **W-2 全同：** 我把 X-1 改写为“实际加载的文件逐个与生产相同”，并在跨机记录里披露：243 的源码摘要与正式账本的不同、不同在哪几类未加载的条目 [N01]。X-1 是我在派发里写的条件，这是我改自己的条件，不是放宽登记的量。**放行仍以无标签逐位数值比对为准** [N01]。你据此改起跑脚本里的 X-1 判定，再交三个脚本的新摘要。
- **W-2 有任何一个已加载文件不同：** 不改判据。在 243 工作根下另建任务私有环境，装到这些包的安装记录与生产逐份相同为止，再按原 X-1 重核。共用环境不动 [N01]。
- **W-2 做不出来**（例如生产记录里没有逐文件摘要）：照实报，停下 [N01]。

## 3 中转方案

- **子集两遍都逐位相同，全量照原计划**：差异窗逐字节补取 [C01]。
- **子集有任何一位不同：全量照跑，但不做大批补取。** 负责人的规矩是逐位通过才能分担；不逐位时要的是差异的分布，不需要把全部原数组搬过 PC [N01]。全量输出留在 243；用已放在 243 的逐窗摘要数出不同的窗数；数值只按事先固定的规则抽样补取 [C01]。
- **PC 用量上限 60 GB**，从本件之后新增的中转文件算起；到线即停止新增，缺的窗照实计数，不宣告通过 [N01]。这个数是我按你报的 PC 余量约 154 GB 留的，不是测出来的 [C01]。
- 抽样规则、上限和到线后的行为写进等待程序与计划，随脚本一起交 [N01]。

## 4 另请答一件

243 那张卡的显存总量是多少。你的起跑门是 28,668 MiB [C01]；如果总量不到这个数，等待程序永远不会起，请直接写明并给出依据重定 [N01]。

## 5 我读了什么，没读什么

- 读了：停报正文全文；差异表全部 16 行 [C01][C06]。
- 没读：三个脚本、验收计划、SSH 底单、37 条本机检查的输出 [C03][C04][C05]。脚本要改，改完我逐行读后按摘要批准 [N01]。
- 243 与 241 的现场是你的报告，我没有核实 [N01]。

**停下来报的：** W-2 做不出来；要改共用环境；要碰访问块之外的路径。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C08]。

```access
READ   | pc  | T5\cl1151_ruling_wf_nuplan_243_env_identity_and_relay
READ   | pc  | T5\wayformer_posttraining_ports
WRITE  | pc  | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\*
READ   | pc  | T5\cl471_wayformer_training
READ   | pc  | T5\cl788_wayformer_ledger_stage_b
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 243 | /mnt/disk1/thsxw/unitraj_av2_v1
WRITE  | 243 | /mnt/disk1/thsxw/cl1134_wf_xhost
```

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1141_CL1143_243_PREP_BLOCKED_r2.md | be80a7c0a505fe9ae6da469ba8178e238f70baacbe01c82bf075a1e17da4dbbb
C02 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\compare41.py | ef591273b1ee5fa2f33973e3d426501221c786bd002169ad90f725340c562e8f
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start41.py | aef55d5f99e5de20a3f169ed839a5028fd5158867a701d71a85fec8ddeb41b1c
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\wait41.py | 68a27ab896ba947bb6ed32d627e59fa830e3dd9c84eb31d399477b8fa55f405a
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\RECORD41.tsv | c1e509c5f2728f8b2628f6576fd6033d97afb714476db52ec55028a715d74a51
C07 | plan | CL1151.W-1:W-3
C08 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、范围、约束、未核事项与阅读说明
```