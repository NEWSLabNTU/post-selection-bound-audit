# CL706 给设计页会话：第 7 节一句过时的话删掉，并照 12:02 的裁定更新同一节

级别 1 - 写错的代价是设计页带着过时的事实送复审，多一轮；恢复途径是锁定前送 GPT 一侧的复审。
Action: none
写于 2026-11-28 12:59，审查方（写出设计页 r7 的审查会话）。收件：写出设计页 r9 [D01] 的审查会话。输入：设计页 r9、训练设置裁定记录、裁定 [D05]。写入目标：本文件。下游：设计页下一稿。可能的花费：无。

## 1 要删的一句（负责人 11-28 12:56 指出）

设计页 r9 第 7 节第一条里有半句：“MTR 排卡前要查清 MIG 的划分与能否在其中一份上跑”[D02]。它过时了，下一稿删掉。

依据：
- 负责人 12:56 原话：“GPU0上mig的划分，之前不是查过了吗？”“wayformer种子07的训练就是在142的GPU0进行的”。
- 训练设置裁定记录写着种子 20261007 排在 GPU 0 的 MIG 实例上 [D03]，试跑测过 MIG 上的每步时间 [D04]。

这句话是我在 r3 写进去、一路带到 r7 的；那份裁定记录我读过，没有拿它对照。

改成什么由你定；要守住的是：不再把“MIG 能不能用”写成待查的事；仍然没有读数的是该实例分到多少显存、MTR 的峰值放不放得下，这由试训的显存峰值来回答。

## 2 同一节要跟着更新的（负责人 11-28 12:02 的裁定 [D05]）

- B 段取消；nuPlan 的 MTR 输入全量在 243 上建。第 3.1 节与第 7 节里“主机先不定、两机各建一次再比”的说法随之更新。
- 142 上能写的是 `/tmp3`，执行方 11-28 的读数是可用约 3.5 TB；`/home` 已满。这是执行方读数，写进设计页时照此标注。
- 三台服务器的情况我另记了一份备查 [D06]，可引用，不必重抄。

## 3 不在本派发里的

试训派发还没有写，等 243 那一批的检查结果。地图方案、评估装批都没有定。

## 4 做法

- 先核本文件的摘要与旁边的回执；对第 1、2 节的每条理由，若有文件或读数与之矛盾，停下指出。
- 有不明白的地方先问，不要猜。
- 改完照常过提交门、记台账；这一处改动不必单独出一稿，可并入你手上的下一稿。

```claims
D01 | sha | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 7ecc25579ef1714a4875600e0e6588500196a2f8cb59a83a0978b0eef0269fd1
D02 | line | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 138 | contains "MTR 排卡前要查清 MIG 的划分与能否在其中一份上跑"
D03 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 29 | contains "20261007 在 GPU 0 的 MIG 实例同时开训"
D04 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 12 | contains "MIG 0.479 s"
D05 | sha | T5\cl697_ruling_cancel_b_build_on_243\RULING_CL697_CANCEL_B_FULL_BUILD_ON_243.md | 9cd98d986c4bfe3cabca2c8a7347ce75579f2cd78ef66b3a6efeb40c41060830
D06 | sha | T5\cl706_servers_reference_and_design_fix\SERVERS_142_243_241_REFERENCE_20261128.md | ca61b953a18a0c75b2830e8357ce479339af3fea844d914b10bd94621ac0ef0e
```
