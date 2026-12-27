# 补充 03（CL1134）：放开本线生产代码目录的只读；记下负责人对 243 的同意；118 那一段撤掉

Tier 1 - 判错的代价：摘要算法核错，比对用了与账本头不符的代码；恢复途径：本件只放开本机只读，可重做，起跑仍要我按摘要批准 [N01]。
Action: read-only

写于 2026-12-14 00:18，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：正在执行补充 02 的会话（Wayformer nuPlan 执行）[C01]。本件是派发 CL1134 及补充 01、02 的补充 [C02][C03][C01]。

转发即可执行 [N01]。本件不含占卡运行、挂等待程序、读标签或留出、删除任何东西的授权 [N01]。

## 1 生产代码目录：只读放开（我的遗漏）

- 我在补充 02 里写了“账本头三个摘要各对哪些文件算，要读你这条线的生产程序”，却没有把那个目录放进访问块 [C04]。
- 现在放开 `T5\cl788_wayformer_ledger_stage_b` 整个目录的本机只读：生产代码、无标签配置、版本与耗时记录都在这个范围里 [N01]。不写，不运行其中的程序，不凭它去连服务器 [N01]。
- 这个目录是你这条线自己的交付目录 [N01]。它的 `code` 子目录里有 `production_ledger_r6.py` [C05]。其余文件我只列了名字，没有读内容 [N01]。

## 2 243 的起跑条件：负责人已同意

补充 02 里“别的账号的进程不挡，起跑时记下来”是我定的 [C06]。负责人 12-14 00:08 回复同意 [C07]。条件本身不变：我们的 NDPNet 08 进程已不在，且空闲显存不少于你实测的需要 [C06]。

## 3 118 那一段：撤掉

- 补充 02 第 2 节整节作废，118 上不再为 CL1134 做任何事；已做的只读盘点记录照留 [C08]。
- 理由 [N01]：这次核对要回答的是留出前向能不能放到 241 以外的机器。243 与 241 同为 RTX 5090，是要答的那台。118 是 RTX 4090，盘也放不下整套 [C09]。我们自己的先例是 DenseTNT 在 118 与 133 之间 三颗的原生行没有一行逐位相同 [C10]。在 118 上再做一遍，大概率得到“不逐位相同”，而这个结果不改变任何安排。
- 备选是照补充 02 等作业结束后做一小段。我不选：占你的时间，答案对排卡没有用 [N01]。

**停下来报的**照 CL1134 与补充 02 [C02][C01]。

## 4 我读了什么，没读什么

- 读了：中转会话转述的你的进展（三颗检查点已取回并核对、九个实现文件摘要吻合、243 的 PyTorch 版本一致）。这是转述，我没有看到你的原始记录，未核 [N01]。
- 没读：`T5\cl788_wayformer_ledger_stage_b` 里各文件的内容 [N01]。

```access
READ   | pc  | T5\cl1143_supp03_cl1134_code_dir_owner_243_and_118_withdrawn
READ   | pc  | T5\cl788_wayformer_ledger_stage_b
```

```claims
C01 | sha | T5\cl1141_supp02_cl1134_checkpoints_142_and_all_preconditions\SUPP02_CL1134_CHECKPOINTS_142_AND_ALL_PRECONDITIONS.md | 699ab09e51423ba464a3c75bbd4361b45d083a53860c297bdadd53bd4f9f8d97
C02 | sha | T5\cl1134_dispatch_wf_nuplan_xhost_step2_118_243\DISPATCH_CL1134_WF_NUPLAN_XHOST_STEP2_PREP_243_118.md | c70d04a9fcdf07e39e81936d0d49a43ca46482235342bbd805433d48a8235c1b
C03 | sha | T5\cl1139_supp_cl1134_route_118_and_243_first\SUPP01_CL1134_ROUTE_118_AND_243_FIRST.md | 0d7188bdd5d064e5b0df8894020dfa3e695a1beba1b473d0d11f99be46b60dd9
C04 | line | T5\cl1141_supp02_cl1134_checkpoints_142_and_all_preconditions\SUPP02_CL1134_CHECKPOINTS_142_AND_ALL_PRECONDITIONS.md | 44 | contains "这要读你这条线的生产程序，我没有读"
C05 | sha | T5\cl788_wayformer_ledger_stage_b\code\production_ledger_r6.py | dcfb0157d67b7987fcac7b2269bc6ea279c29220bff9163b76a737eb34e627d9
C06 | line | T5\cl1141_supp02_cl1134_checkpoints_142_and_all_preconditions\SUPP02_CL1134_CHECKPOINTS_142_AND_ALL_PRECONDITIONS.md | 27 | contains "别的账号的进程不挡，起跑时记下来"
C07 | line | T5\cl1143_supp03_cl1134_code_dir_owner_243_and_118_withdrawn\USER_INSTRUCTION_20261214_0008_243_OTHERS_DO_NOT_BLOCK.md | 6 | contains "同意别人进程不挡"
C08 | line | T5\cl1141_supp02_cl1134_checkpoints_142_and_all_preconditions\SUPP02_CL1134_CHECKPOINTS_142_AND_ALL_PRECONDITIONS.md | 34 | contains "118 改成有条件的一段"
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1139_118_SURVEY_243_SOURCE_STOP.md | 5e630c5ebda9a33cea97cd22824a9aba5e1f0a4a31452de6a833afe7b5fe20d3
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1076_S0PRE118_20261213.md | 14 | contains "118 对 133：没有一行逐位相同"
N01 | nocode | 统筹的决定、要求、范围、理由、未核事项与阅读说明
```