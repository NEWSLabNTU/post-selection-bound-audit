# 核定记录：盲终拟合 W5 显存门槛 7,449 MiB

Tier 2 - 门槛写低，真实运行可能在真值阶段之后因显存不足记一次 FAILED（按 11-21 00:49 裁定重启并计数）；写高只是多等。恢复途径是按本记录的复算重定门槛，在负责人签署之前改已填放行单。
Action: none
统筹「科研（3）」记于 2026-12-06 10:12，skills 发布 `T5\cl635_skills_release_active` [C01]。所核的是「留出线7b」的把关记录 [C02]、余量重算 [C03]、WALK 增补 01 [C04] 与已填放行单 [C05]。

## 1 结论

核定 W5 门槛为 GPU 0 剩余显存不少于 7,449 MiB。附一个条件：CL975 终审第 4 问如果指出真实读取器使 worker 的显存峰值高于替身运行，就按终审给的增量重定门槛，再请负责人签。

## 2 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 原始采样 | W1 采样表 [C06] | 摘要与重算记录第 1 行相同 [C07]；我用自己的脚本从这份表重算下面各项 |
| worker 峰值 | 采样表 worker 列 | 768 MiB，与重算记录一致 [C08] |
| 没有记录的采样 | 采样表 | 734 笔，全部在 worker 第一次占卡之前；两次采样的最大间隔不到 2 秒 |
| 同卡其他占用的范围 | 整卡已用量减 worker | 5,349 至 12,030 MiB，与重算记录一致 [C09] |
| 3 小时窗口内的最大上涨 | 同一列，滑动窗口 | 6,681 MiB，与重算记录一致 [C10] |
| 门槛 | 峰值加余量 | 7,449 MiB [C11]；余量取法照增补 01 [C04] |
| W1 期间最低剩余显存 | 总量减整卡已用量 | 19,809 MiB，高于门槛 |
| 绑定与放行单 | 三份绑定文件 [C12][C13][C14] | 摘要与已填放行单一致；三份都是 real 模式、规范根、cuda:0、RTX 5090，H5 与解锁摘要等于 realbind 里的固定值 |

## 3 理由

worker 约 19 分钟达到峰值，此后到发布槽一直是同一个值，说明分配集中在拟合阶段，之后不再新要显存。3 小时窗口比 worker 实际分配显存的时段长得多，所以这个余量偏保守。重算记录还给了拟合时长窗口内的最大上涨 6,327 MiB [C15]：同卡另一用户换进程，几分钟内就涨了这么多，所以用短窗口也省不了多少。门槛高的代价只是等待。

局限：只有一次 W1、一段 3 小时的同卡负载。

```claims
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C02 | sha | T5\cl977_heldout7b_blindfit_w0_w2\GATE_CL977_DELIVERY.md | b86da7be70e11e86bee51154a6d4370b385d3520ae056e457c13a42c29c0d32a
C03 | sha | T5\cl977_heldout7b_blindfit_w0_w2\W5_MARGIN_FROM_W1.txt | 4c0f4f2e86d690f3a48987a0c4a8e8596454188d449553ce737244faf4689b5e
C04 | sha | T5\cl972_heldout7b_blindfit_prelaunch\WALK_BLINDFIT_REAL_20261206_ADDENDUM_01_W5.md | 8a64384e666da334af25f1b6ec874fdddb39746d36881712fb5ff4ea68ac8774
C05 | sha | T5\cl972_heldout7b_blindfit_prelaunch\RELEASE_SHEET_BLINDFIT_REAL_FILLED.md | 20d25a2627a44276f430234ea0dce150c2233e9acca82254c31758c5fd5666fa
C06 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\w1_gpu_samples.csv | 578328c90e8918fb3711af8d7fb7dbc955f2ed70bcf6e26ad2109bf442f7458f
C07 | line | T5\cl977_heldout7b_blindfit_w0_w2\W5_MARGIN_FROM_W1.txt | 1 | contains "578328c90e8918fb3711af8d7fb7dbc955f2ed70bcf6e26ad2109bf442f7458f"
C08 | line | T5\cl977_heldout7b_blindfit_w0_w2\W5_MARGIN_FROM_W1.txt | 4 | contains "worker_peak_mib=768"
C09 | line | T5\cl977_heldout7b_blindfit_w0_w2\W5_MARGIN_FROM_W1.txt | 8 | contains "other_mib_min=5349 other_mib_max=12030"
C10 | line | T5\cl977_heldout7b_blindfit_w0_w2\W5_MARGIN_FROM_W1.txt | 9 | contains "other_max_rise_mib_window_10800s=6681"
C11 | line | T5\cl977_heldout7b_blindfit_w0_w2\W5_MARGIN_FROM_W1.txt | 13 | contains "threshold_free_mib=7449"
C12 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261006.json | 531d979e3bd1db1237e79e8848a20e32d92047a7c80892a423b2a2e5f0c0cf41
C13 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261007.json | 491c64b7bec57b2ee2738d686bdc6ece71544fa0b3d58ebfc06f43b1735c1bc0
C14 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261008.json | 1dba6297a08bbdf20d8c292bb363e640a3a8b6359c2a8e8c7f01dcd960a145ca
C15 | line | T5\cl977_heldout7b_blindfit_w0_w2\W5_MARGIN_FROM_W1.txt | 10 | contains "other_max_rise_mib_window_fit_s=6327"
```
