# 补充 CL1017-13：08 证书 B 段不必在 12-13 01:00 交卡；与 DenseTNT 08 同卡并跑，第一小时按 60% 规则决定是否让出 [C01]

Tier 1 - 判错的代价是两本主账本同卡互相拖慢，或 B 段无谓地早停；恢复途径：B 段在窗口边界停、剩下的交 139，可续跑，不读标签 [N01]。
Action: run [C02]

写于 2026-12-11 23:38，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\DELIVERY_CL1017_07_STEP1_ZERO_20261211.md` 的会话 [C01]（「MTR WOMD（241）」）。

## 1 改了什么（负责人 23:36 同意）[C03]

- **交卡改了。** 补充 07 第 3 节要你在 12-13 01:00 前让出 133 GPU0 [C04]，这一条取消。DenseTNT 08 的权重一到，它就与你的 B 段同卡开跑，不等你离卡 [N01]。
- **B 段的大小。** 不再按 01:00 截止来定。你按 139 与 133 两边的实测速度分 A、B 两段，目标是两段差不多同时跑完 [N01]。
- **噪声。** 照补充 07：第三步一开始，就不再起新段 [C04]。若 B 段已跑完而 DenseTNT 08 还没来，可以续起噪声段。但 DenseTNT 08 开跑后不再起新段 [N01]。

## 2 DenseTNT 08 开跑后第一小时

- 沿用负责人 12-07 的同卡规则：每边保持单独跑时速度的 60% 以上，就继续并跑 [C05]。
- 你的那一边：B 段单独在 133 上的速度，取 DenseTNT 开跑前最近一小时的读数；DenseTNT 开跑一小时后再读一次，算出比值 [N01]。
- DenseTNT 的那一边：它会把比值写在 133 上的 `/var/tmp/thsxw_dense08_root_20261211/RATE_1H.json` [C06]。你只读这个文件，不碰它的目录里别的东西 [N01]。
- **判：**
  - 两个比值都不低于 0.6：继续并跑。
  - 任一个低于 0.6：B 段在下一个窗口边界停下，剩下的窗口交 139 接着跑 [N01]。
  - DenseTNT 的文件开跑后 90 分钟还没出现：照“任一低于 0.6”办，并报告 [N01]。
- 读数与判断交给我 [N01]。

## 3 不变

- 补充 07、08、10 的其余内容不变，包括根分区的空间规则 [C07]。
- 不碰别人的进程，不碰 DenseTNT 的进程 [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DISPATCH_133_DENSE07_CONCURRENCY_TRIAL.md
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\DELIVERY_CL1017_07_STEP1_ZERO_20261211.md | 0cb57f26977cf28952f254c92b1b83d2bfda484b979037ea06b038eab25aad7c
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\zero_launch_133_r1.sh | 71232a47279e07020c7ee4ca98a189c0841300efc03b99c933e6f8e5d8b53c45
C03 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_2336_CORUN.md | 5 | contains "回复原文：同意"
C04 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_07_MTR_133_GAP.md | 5656e0af18949b1495e6f09c34115371eb563885c9cff687e1741e23efd5a856
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DISPATCH_133_DENSE07_CONCURRENCY_TRIAL.md | 10 | contains "no less than 60 % of the single-ledger speed"
C06 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_12_DENSE08_CORUN_MTR.md | 20 | contains "RATE_1H.json"
C07 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_10_MTR_133_ROOT_SPACE.md | 31a60e9b9ece57dae5ac26683d674acb8a7974abfde3fd2443d12f20a157fbe4
N01 | nocode | 统筹对 MTR 08 证书 B 段与 DenseTNT 08 同卡并跑的安排
```
