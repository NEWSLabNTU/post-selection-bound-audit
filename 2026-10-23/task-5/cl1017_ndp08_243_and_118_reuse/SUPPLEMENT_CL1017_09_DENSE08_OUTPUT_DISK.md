# 补充 CL1017-09：133 的 /mnt/p5plus 正被别人写满，DenseTNT 08 主账本的输出改写到根分区 [C01]

Tier 1 - 判错的代价是 DenseTNT 08 主账本到点因空间不够起不来（主线读数），或者账本写到一半盘满；恢复途径：开跑前改目录、可重做，不读标签，前向代码不动 [N01]。
Action: run [C02]

写于 2026-12-11 22:57，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_06_DENSE_X118_MEASURE_20261211.md` 的会话 [C03]（「NDPNet 和 DenseTNT 训练准备（2）」）。

## 1 实况

- 133 的 /mnt/p5plus 可用空间：
  - 20:33 你读到 82,153,177,088 B [C04]；
  - MTR 线 22:48:45 读到 38,194,937,856 B [C05]。
- MTR 线按自己两次读数推断：约每小时少 8.1 GB，23:57 前后会低于你开跑核的 29,016,860,839 B [C06][C07]。
- MTR 线在 133 上写的东西都在根分区的 /var/tmp，不在这块盘 [C08]；它也判断写盘的不是它的 06 中段 [C06]。
- 根分区可用约 438 GB（MTR 线 22:21 读）[C09]。

## 2 做法

- 别人往共享盘写，我们管不了，所以不按门槛硬等，把依赖挪开 [N01]。
- 08 主账本的运行目录（`runtime/full_densetnt_20261008`）和它写的全部输出，改放到 133 根分区上的一个新目录 [N01]。
  - 你现在的开跑脚本把运行目录放在 /mnt/p5plus 下的 `$W/runtime/...`，并在那块盘上核空间 [C02]。
  - 改成在新目录所在的盘上核：可用空间不少于 07 账本目录的大小 [C02]。
- 输入、入口 `entry_s08`、动作表和权重的位置，你自己定 [N01]：
  - 可以留在原处只读；
  - 也可以一起挪。
- 回读工具改读新目录 [N01]。
- 前向代码、入口与数值都不改 [N01]。
- 这些是工程，自行处理，事后记录 [N01]。开跑条件、五项核对、首段进度和回读的做法照补充 02 第 3 节 [C10]，空间那一项改核新目录所在的盘。

## 3 交付

改完后交一次简短交付，内容 [N01]：

- 新目录路径、那块盘的可用字节；
- 改过的脚本的摘要；
- 一次对新目录的空跑核对，不占卡。

交付后照常等开跑条件。

```access
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 48bb061721f9fbb64682c31c5dacf3189bcc115c5ac9ac3c8eb582fdf6215fed
C02 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts\launch08_01.sh | 1f1b6e12bdb4b7f5a45427a6ea903631bcc5e6fa0029c85514d24343cf15fb2b
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_06_DENSE_X118_MEASURE_20261211.md | f43803d62b551181ef721b3b7c9bb954f80fe5420f5bc29cf3c74422293f7b33
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.md | 53 | contains "82,153,177,088 B"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\DELIVERY_CL1017_07_STEP1_ZERO_20261211.md | 65 | contains "38,194,937,856 B"
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\DELIVERY_CL1017_07_STEP1_ZERO_20261211.md | 0cb57f26977cf28952f254c92b1b83d2bfda484b979037ea06b038eab25aad7c
C07 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\DELIVERY_CL1017_07_STEP1_ZERO_20261211.md | 82 | contains "约 8.1 GB/h"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\DELIVERY_CL1017_07_STEP1_ZERO_20261211.md | 84 | contains "本线在这块盘上一个字节也没写"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\STEP0_SUPP07_20261211.md | 28 | contains "根分区（`/var/tmp` 所在）可用 438 GB"
C10 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 41 | contains "只换种子、权重和输出目录"
N01 | nocode | 统筹对 133 盘位的安排：把 DenseTNT 08 主账本的输出挪到根分区，其余照补充 02
```
