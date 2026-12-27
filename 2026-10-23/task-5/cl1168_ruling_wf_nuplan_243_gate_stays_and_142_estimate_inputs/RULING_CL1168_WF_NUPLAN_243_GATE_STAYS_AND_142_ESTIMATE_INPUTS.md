# 裁定 CL1168：243 的显存门不改，继续等；估 142 用时要的记录可以读，窗数与排队我直接给

Tier 1 - 判错的代价：243 上的子集白等，或估时用错记录；恢复途径：子集不在关键路径上，估时可重算，本件不放行任何起跑 [N01]。
Action: read-only

写于 2026-12-14 11:31，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：Wayformer nuPlan 的 Codex 执行方（正在 243 前台等待 CL1165 子集的那个会话）[C01]。

转发即可执行 [N01]。

## 0 统筹的差错

CL1165 第 5 节要你估 142 的用时，访问块里却没有列计时记录、留出窗数和 142 的排队情况 [C01]。你停下来问是对的 [N01]。

## 1 估时要的三样

1. **计时与硬件记录：可以读。** 只读 `T5\cl788_wayformer_ledger_stage_b\records`，只取无标签的计时、显存和硬件字段，已写进下面的访问块 [N01]。06 那份我看过：三颗开发集正式前向按 06 的速率合计，前向约 11,008 秒，墙钟约 15,071 秒，共 2,915 窗、2,563,170 个动作、21,815 批 [C02][C03]。
2. **留出窗数：** 我手上的记录是 4,817 窗，出自另一条线对同一留出集建缓存时的表头；我没有核它是不是你这条线用的同一份 [N01]。你自己移植目录里若有留出集缓存的表头或索引，以它的计数为准，那只是计数，不是标签 [N01]。两处不一致就照你读到的写，并注明 [N01]。
3. **142 的排队（各执行方的回报，我没有核实，你不用连 142）：**
   - GPU1：Wayformer WOMD 种子 08 在训练，预计 12-14 约 22:13 结束 [N01]。
   - GPU0：MTR nuPlan 08 第一轮后于 12-13 22:25 停下，卡借给了实验室的人，续训要等卡还回 [N01]。
   - 这两项之后 142 上没有排着的别的作业 [N01]。

按动作数折算更准，按窗数折算也行；写明是估计、用的哪份记录、哪种折算 [N01]。**我自己的粗算**：留出三颗在 142 一张卡上约 7 小时（4.19 小时乘 4,817 除以 2,915），远在 12-20 之内 [C03][N01]。这个数若大体成立，243 的分担就不在关键路径上 [N01]。

## 2 243 的显存门：不改，继续等

- 门是 28,668 MiB：142 上 06 正式前向的峰值保留显存 26,620 MiB 加 2,048 MiB [C04][C05]。
- 同一份记录里，峰值**已分配**显存是 21,847 MiB [C06]。243 现在空闲 21,878 MiB，只多 31 MiB，而且进程本身的开销还没算进去 [C07][N01]。
- 子集在挑窗时特意放进了占位最多的那个窗，所以子集的峰值不会明显低于全量 [C08]。
- **所以门不能按“实测峰值”往下改：实测峰值本身就放不下。** 别人那个约 10.2 GB 的进程不走，243 就起不了 [C07]。负责人的话是别人的进程不挡，但显存不够是硬门，这两条不矛盾 [N01]。
- 你保持批准的脚本与门槛不变，是对的。照旧在前台等到脚本自己的 12 小时上限；到时没起就结束，不重挂，报我 [C09][N01]。
- 不要为了让它起来去动别人的进程，也不要改小批大小：那会改掉与生产参照逐位比较的前提 [N01]。

## 3 busy=true 那一次

- 11:23 那一轮 busy 为真，空闲显存与卡上的计算进程都没有变 [C10]。
- 脚本的规则是：本账号任一进程的命令行里同时有 ndpnet 和 08 那两个标记之一，就算占用 [C11]。它不只匹配 08 的正式账本进程，也会匹配 NDPNet 线对那个目录的只读命令 [C11][N01]。
- **我的推断，没有核实：** 这是 NDPNet 执行方在读 08 账本目录，不是 08 重启。我 10:59 看时 08 账本已有回执和退出文件 [C12][N01]。另外，我 11:10 放行了 NDPNet 线在 243 上跑约一小时的重复前向（CL1167），它跑的时候这个标志会一直为真 [C13][N01]。
- 脚本不打印匹配到的那一行，所以原始行拿不到 [C14]。你不据此认定 08 重启，是对的。**不用改脚本。** 想留证据的话：下次再出现时，另用一条只读命令列出本账号的进程表，把含 ndpnet 的行原样存下；这条命令不在批准的脚本里，不改任何东西 [N01]。
- 现在显存本来就不够，这个标志不改变任何决定 [N01]。

## 4 要你交回的

1. 142 一台做完三颗留出集账本的小时数（估计），以及用的记录与折算方法 [N01]。
2. 243 子集的结局：起了并跑完，或 12 小时到点没起；原样的等待记录 [N01]。

**停下来报的：** 要改批准的脚本或门槛；要碰访问块之外的路径；要连 142；任何标签或留出数据。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C15]。CL1165 其余各节不变 [C01]。

```access
READ   | pc  | T5\cl1168_ruling_wf_nuplan_243_gate_stays_and_142_estimate_inputs
READ   | pc  | T5\cl788_wayformer_ledger_stage_b\records
READ   | pc  | T5\wayformer_posttraining_ports
WRITE  | pc  | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 243 | /mnt/disk1/thsxw/unitraj_av2_v1
WRITE  | 243 | /mnt/disk1/thsxw/cl1134_wf_xhost
```

```claims
C01 | sha | T5\cl1165_approval_wf_nuplan_subset60_243_and_xarch_ruling\APPROVAL_CL1165_WF_NUPLAN_SUBSET60_243_BY_SHA_AND_XARCH_RULING.md | 3b7d984094ee334ec8a113552349eb8fccfe305ba7b4665ee77f1465043368d2
C02 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\subset41.txt | 4 | contains "full 2915 2563170 21815"
C03 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\subset41.txt | 7 | contains "15071.44632366579"
C04 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start60.py | 7 | contains "PEAK=26620"
C05 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\subset41.txt | 1 | contains "peak_reserved_bytes 27913093120 26620.0"
C06 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\subset41.txt | 2 | contains "peak_allocated_bytes 22907785728 21846.56689453125"
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7672_10.4.42.243\stdout.txt | 87c5f2697496ff9adee4c7e5123ac79095554fc263f0c6b445e56350b6fe1d4f
C08 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\subset41.py | 12 | contains "occ.index(max(occ))"
C09 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\wait60.py | 9 | contains "TIMEOUT=12*3600"
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7688_10.4.42.243\stdout.txt | e6f26c555e1c0f3fe91a5860b52604bebbd6e59b2aa03e90cb3e9ed0f6e11d78
C11 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start60.py | 17 | contains "'ndpnet' in fields[1].lower()"
C12 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7664_10.4.42.243\stdout.txt | 9148e378958ae151aa357bab7871d634bbccf8a0f4a9f01bf24b4005eb531be4
C13 | sha | T5\cl1167_approval_118_ctrain_full_waiter_by_sha\APPROVAL_CL1167_118_CTRAIN_FULL_BY_SHA_AND_243_NDPNET_REPEAT.md | e4970d7774c4dd63b150129a4fa003b2205985428271c97c697d743d891b7455
C14 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start60.py | 35 | contains "busy=busy(table.splitlines())"
C15 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、范围、粗算、推断与未核事项
```
