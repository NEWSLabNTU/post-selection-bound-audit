# 统筹复核：留出线7b 的盲终拟合启动前包与第 5、6、7、8、12 项（科研（3））

Tier 1 - 判错的代价是盲终拟合在 241 上久等不能启动，或启动后白花开发集读取；恢复途径是签署前按本表改 WALK 与放行单 [N01]。
Action: none
写于 2026-12-06 01:13，会话「科研（3）」。被核：包清单 [C01]，设计页 [C02]、WALK [C03]、EVIDENCE [C04]、未签放行单 [C05]。

## 1 结论

包的结构可用：失败分类照冻结代码（第 247 行起记 FAILED [C06]），重启照 11-21 00:49 裁定，没有另立新规则。签署前要改一处：W5 写“绑定的 GPU 上有别的计算进程就等到空闲”，这一条在规格里没有出处，而 241 的两块卡长期有他人与 MTR 训练占用，照写可能等上数日。建议改为显存规则（第 3 节）。另建议一次跨家族终审，只看 W12 一段，与 W0 至 W2 并行，不占时间。

## 2 核对表

| 项 | 依据 | 结果 |
|---|---|---|
| 包清单 | 本机 sha256sum -c [C01] | 9 个文件全部 OK |
| 真值阶段的分界 | worker.py 第 247 行 [C06] | 自此起任何停止记 FAILED；之前为 REFUSED，与 WALK 第 3 节一致 |
| W12 一段 | worker.py 第 257、261 行 [C08][C09] | 读解锁并核摘要、check_split、核 H5 字节摘要，再构造真实读取器；读取器类在名字含受保护词的模块里，本统筹与留出线都未打开 |
| GPU 空闲条件 | 规格 v0.2 检索 GPU、idle、exclusive [C07] | 规格无此要求；W5 为本线新加 |
| 第 8 项尺寸 | 草稿所列 | 留出 H5 按 55 锚点演练字节线性外推到 4860 锚点，算术成立；账本按逐系统上界外推，属推断 |
| P1 现状 | Wayformer 06 打分目录 | 截至本记录时只有三份脚本，没有回执 |

## 3 建议的改动（统筹意见，待负责人定）

W5 改为：绑定的 GPU 剩余显存不少于 W1 替身演练实测峰值加余量，且没有 MPS；记录同卡的其他进程。理由：拟合代码的确定性由绑定的运行设置保证，同卡共存影响速度不影响结果；显存不足会在真值阶段之后以 FAILED 结束，所以门槛按实测峰值定。负责人 11-10 对共卡正式训练用过同类规则。

跨家族终审：只审 W12 一段与它调用的读取器源码，需负责人准许终审方打开那一个源码文件（代码，不含标签）。

```claims
C01 | sha | T5\cl972_heldout7b_blindfit_prelaunch\SHA256SUMS_CL972_PACKAGE.txt | 619b12d2945010dabd58df8aedff3cf2982e431d2584d316e37a74f753bca0c2
C02 | sha | T5\cl972_heldout7b_blindfit_prelaunch\DESIGN_BLINDFIT_REAL_20261206.md | 0f4a1d8e535e8475cca14ef21c0940bf95a9d33c8e85c83c5e8d05705bc26ae2
C03 | sha | T5\cl972_heldout7b_blindfit_prelaunch\WALK_BLINDFIT_REAL_20261206.md | 200112f106447da9cd97dbf7010fd5d0c13fbc1ff752a3fea62bbc1eb87b31f6
C04 | sha | T5\cl972_heldout7b_blindfit_prelaunch\EVIDENCE_BLINDFIT_REAL_20261206.md | 56d9d2408c9276d1b62ef32737545316e34130d0e47d38db2f0353146c386642
C05 | sha | T5\cl972_heldout7b_blindfit_prelaunch\RELEASE_SHEET_BLINDFIT_REAL_UNSIGNED.md | 2be68458a108569f45f66610d9dfcc573b8ab7b9c1b38f5872676cdd3ac34e01
C06 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 247 | contains "truth phase (from here every stop is FAILED)"
C07 | sha | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 032201e7e82d70e27cc6e5dc94ecb1335199d2fc0821520760307448984eb252
C08 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 257 | contains "CM.check_split('dev', 'scoring', unlock)"
C09 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 261 | contains "TR.RealTruth("
N01 | nocode | 等级与恢复途径的说明
```
