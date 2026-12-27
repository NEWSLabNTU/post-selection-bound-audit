# 补充 02（CL1134）：三颗检查点从 142 只读取回；剩下各步的前置条件一次补齐；118 改成有条件的一段

Tier 1 - 判错的代价：比对用了与账本头不符的权重、配置或代码，结果不能回答“留出前向能不能换机器”；恢复途径：本件是准备工作，不占卡、不读标签，可重做；起跑仍要我按摘要批准 [N01]。
Action: run T5\cl471_wayformer_training\remote\ssh142.py

写于 2026-12-14 00:06，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 CL1139 停报的会话（Wayformer nuPlan 执行）[C01]。本件是派发 CL1134 与补充 01 的补充 [C02][C03]。

转发即可执行 [N01]。本件不含占卡运行、挂等待程序、读标签或留出、在 142 上写任何东西、删任何东西的授权 [N01]。

## 0 我的错

- 三颗末轮检查点只在 142 上有记录 [C04][C05][C06]。我在 CL1134 里把 142 整机列为禁止，又没有查检查点在哪里 [C02]。你的停报成立 [C01]。
- 我没有按数字核过 118 放不放得下 [N01]。
- 这是今晚第三次因为我的派发缺前置条件让执行方停下。这一次我把剩下各步逐条走了一遍，结果在第 1 节；仍有我核不到的，列在第 3 节 [N01]。

## 1 各步的前置条件

| 需要什么 | 在哪里，怎么取 | 判据 |
|---|---|---|
| 三颗第 150 轮检查点 | 142，路径照训练记录里的三行 [C04][C05][C06]，已列进访问块。只读，nice 19，一次读完；那块盘上还有训练在跑。取回的路线你定 | 每份的 SHA-256 等于账本身份表里该颗的检查点摘要 [C07] |
| 连 142 的工具 | `T5\cl471_wayformer_training\remote\ssh142.py`，你这条线做 CL1120 时用过同一台 [C08][C09]。记录写它自己的目录 | 无 |
| 前向配置、源码、前向实现 | 先从已授权的 241 运行目录和本线在 PC 上的目录取 [C02] | 在目标机上实际使用的那几份，按账本头的算法算出的三个摘要，等于身份表里该颗的配置、源码、代码摘要 [C07]。有一个对不上就不起跑，报是哪一个、差在哪份文件；不去 142 的生产根里找 |
| 开发集缓存 | 241，已在访问块 [C02] | 缓存索引摘要等于身份表 [C07] |
| 参照账本 | 241，已在访问块 [C02]。不必整份搬到目标机：可以在 241 上用 CPU 只读地算出每窗的摘要表，搬摘要表；子集那一段和逐位不同的窗再搬数值 | CL1134 的 Y-2、Y-3 不变 [C02] |
| 243 的环境与 UniTraj | 243 上已有一套，本件放开只读 [N01]。它是不是生产时的版本我没核 | 写出 243 上实际用的解释器与各库版本；与账本头或生产记录里的不同，就在你的写入目录里另装一套，并写明 |
| 243 的卡 | 你盘点时卡上有我们的 NDPNet 08 和两个别的账号的进程 [C01] | 起跑条件改为：我们的 NDPNet 08 进程已不在，且空闲显存不少于你实测的需要。别的账号的进程不挡，起跑时记下来。这是我定的排卡办法 [N01] |
| 243 的盘 | 数据盘可用约 2.97 TB [C01] | 够 |
| 241 的写入目录 | 已在访问块 [C02] | 写之前看所在盘空间，读数写进交付 |
| 传输路线 | 241 到 243 以前的记录是不能直连，PC 昨晚用的是手机热点；两点我都没有重核 [N01] | 路线你定并实测；经 PC 中转的大件尽量靠上面“搬摘要表”的办法减掉 |

第 3 到 6 条（子集、三个脚本、验收计划、演练）我没有找到别的外部前置条件 [C02]。

## 2 118 改成有条件的一段

- 118 是两张 RTX 4090，与 241、243 的卡不同型号 [C01]。它的结果是第三种硬件上的读数，不是 CL1134 的主要问题 [N01]。
- **DenseTNT 零幅作业结束之前：** 照补充 01，118 上一个字节都不写 [C03]。
- **作业结束之后：** 只放缓存、检查点、环境三样，参照用摘要表。放得下并留有你写明的余量就做，脚本与 243 用同一套；放不下就不做，照实报。118 上不清理、不删除任何东西 [N01]。
- 118 这一段的等待程序同样要我按摘要批准 [C02]。

## 3 我没核到的

- 现在从这台 PC 到 142 通不通 [N01]。
- 账本头里配置、源码、代码三个摘要各自是对哪些文件、按什么次序算的：这要读你这条线的生产程序，我没有读 [N01]。
- 缓存与三份账本各占多少字节；你报的合计是 62,758,206,217 字节 [C01]。

**停下来报的** 照 CL1134 [C02]，另加：142 上那三份文件不在或摘要不符。

```access
READ   | pc  | T5\cl1141_supp02_cl1134_checkpoints_142_and_all_preconditions
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
READ   | pc  | T5\cl471_wayformer_training\remote\known_hosts_142
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
WRITE  | pc  | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\*
READ   | 142 | /tmp3/thsxw_wf/train/formal-s20261006-v1/checkpoints/epoch=150-bddd2883f92674868.ckpt
READ   | 142 | /tmp3/thsxw_wf/train/formal-s20261007-v1/checkpoints/epoch=150-b0f892601a67d454b.ckpt
READ   | 142 | /tmp3/thsxw_wf/train/formal-s20261008-v1/checkpoints/epoch=150-b38af0583069d4375.ckpt
READ   | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/env
READ   | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/repos/UniTraj
```

说明 [N01]：CL1134 与补充 01 的访问块里对 142 的整机禁止，对上面三个文件不再适用；142 的其余路径仍然禁止。访问块检查工具把本件与那两份放在一起检查时，会就这三个文件报六条冲突；那正是本件要改的地方，本件单独检查为零条。

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1139_118_SURVEY_243_SOURCE_STOP.md | 5e630c5ebda9a33cea97cd22824a9aba5e1f0a4a31452de6a833afe7b5fe20d3
C02 | sha | T5\cl1134_dispatch_wf_nuplan_xhost_step2_118_243\DISPATCH_CL1134_WF_NUPLAN_XHOST_STEP2_PREP_243_118.md | c70d04a9fcdf07e39e81936d0d49a43ca46482235342bbd805433d48a8235c1b
C03 | sha | T5\cl1139_supp_cl1134_route_118_and_243_first\SUPP01_CL1134_ROUTE_118_AND_243_FIRST.md | 0d7188bdd5d064e5b0df8894020dfa3e695a1beba1b473d0d11f99be46b60dd9
C04 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\raw.txt | 35 | contains "/tmp3/thsxw_wf/train/formal-s20261006-v1/checkpoints/epoch=150-bddd2883f92674868.ckpt"
C05 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\raw.txt | 38 | contains "/tmp3/thsxw_wf/train/formal-s20261007-v1/checkpoints/epoch=150-b0f892601a67d454b.ckpt"
C06 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\raw.txt | 41 | contains "/tmp3/thsxw_wf/train/formal-s20261008-v1/checkpoints/epoch=150-b38af0583069d4375.ckpt"
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\STEP1_FORMAL_LEDGER_IDENTITY_A01.tsv | 84bf45e3fc3afb7d2ead2cf377bcaf07903c6c9f1dce167c89da093fc6492579
C08 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C09 | line | T5\cl1120_dispatch_wf_census_rosters_142_and_autobot_export\DISPATCH_CL1120_WF_CENSUS_ROSTERS_142_AND_AUTOBOT_EXPORT.md | 19 | contains "142 上 11 个文件，只读"
N01 | nocode | 统筹的决定、要求、范围、约束、未核事项与阅读说明
```