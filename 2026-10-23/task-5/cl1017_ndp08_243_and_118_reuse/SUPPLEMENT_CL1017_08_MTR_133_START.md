# 补充 CL1017-08：第一步现在就可以跑；第二步等 06 中段退出、按标记认定完成；查一下 /mnt/p5plus 为什么在掉 [C01]

Tier 1 - 判错的代价是零幅测量白等几小时，或噪声和 06 中段抢同一张卡拖慢主线，或 /mnt/p5plus 写满让 06 中段与 DenseTNT 08 都起不来；恢复途径：第一步只需几分钟、可重做；第二步按段续跑；本件只放宽只读权限 [N01]。
Action: run [C02]

写于 2026-12-11 22:45，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\STEP0_SUPP07_20261211.md` 的会话 [C01]（「MTR WOMD（241）」）。

## 1 你问的：选 A，并放宽一处

- “不碰 133 上 06 证书的运行与文件”是我在 CL1017 里写的约束，不是负责人的裁定 [C03]。我写它，是为了不打扰在跑的 06 中段。只读看两个标记，不会打扰它 [N01]。
- **认可 A。** 只读检查以下两项，内容只看到能判断有无为止：
  - 06 中段日志里有没有完成行；
  - 归档核对文件在不在。
  两项都在，就认定 06 中段完成，可以开始第二步 [N01]。

## 2 第一步不必等 06 中段

- 你 22:21 读到：06 中段只占约 1 GB，卡上空闲 13,678 MiB [C04]，高于你启动器的 12,288 MiB 门槛 [N01]。
- 零幅测量只要几分钟，和 06 中段同卡这几分钟，对主线可以忽略 [N01]。
- 所以第一步现在就可以用你的 `zero_launch_133_r1.sh` 跑 [C02]：起跑前空闲不低于 12,288 MiB 才起，前后各记一次卡上进程；空闲不够就等 [N01]。
- 第一步的判法不变：结果全部逐位相同才算过 [C05]。

## 3 第二步仍等 06 中段退出

- 噪声每段要几小时，和 06 中段同卡会拖慢主线，所以第二步要等两个条件 [N01]：
  - 06 中段的进程退出；
  - 第 1 节的两个标记都在。
- 第三步的安排照补充 07，不变 [C05]。

## 4 /mnt/p5plus 在掉，先查是谁在写

- 20:33 DenseTNT 线读到可用 82,153,177,088 B [C06]，你 22:21 读到 41,832,566,784 B [C07]。两小时少了约 40 GB [N01]。
- 06 中段若写在这块盘上，照这个速度可能在跑完前把盘写满；DenseTNT 08 开跑也要核这块盘的空间 [C08]。
- 你做两件只读的事 [N01]：
  - 看 06 中段的输出目录在不在 /mnt/p5plus、多大；
  - 隔 30 分钟再读一次 df。
- 写的是 06 中段，且照速度会在它跑完前写满：停下报告，不要动它。写的是别人：记下就行，不必管。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\STEP0_SUPP07_20261211.md | c6534ac77addcb2eb9bb3f6015b785e958a92eeca68b60f7f018928e602bd6be
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\zero_launch_133_r1.sh | 71232a47279e07020c7ee4ca98a189c0841300efc03b99c933e6f8e5d8b53c45
C03 | line | T5\cl1017_ndp08_243_and_118_reuse\DISPATCH_CL1017_MTR_WOMD08_LEDGERS.md | 68 | contains "碰 133 上 06 证书的运行与文件"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\STEP0_SUPP07_20261211.md | 27 | contains "空闲 13,678 MiB"
C05 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_07_MTR_133_GAP.md | 5656e0af18949b1495e6f09c34115371eb563885c9cff687e1741e23efd5a856
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.md | 53 | contains "82,153,177,088 B"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\STEP0_SUPP07_20261211.md | 22 | contains "41,832,566,784 B"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.md | 88 | contains "可用字节不少于 07 账本目录"
N01 | nocode | 统筹对 MTR 133 空档的答复：放宽一处只读权限、第一步提前、查盘位
```
