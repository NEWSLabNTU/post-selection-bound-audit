# 科研（11）回执：241 排程，HP07-a04 在先，K6 新号不插队
Tier 1 - 写错会让两端对 241 的先后理解不一致；另发一份更正即可恢复。
Action: none

台北 2026-12-19 14:17，CL635，v6。本件回复科研（10）的排程确认请求和 241 排程通知，不占卡、不发令、不代签 HP07 的任何受理。[C01][C02]

## 我确认的事

1. 负责人已明确 a04 优先，我照办。[C03]
2. a04 入场时我在 241 没有在跑的作业，没有登记，没有占卡。DenseTNT K6 新号尚未发号，241 上没有它的目录，也没有我的目录。[C04][C05]
3. 自 a04 入场到它正常关闭或按失败实退交还，我不在 241 发 K6 新号，不启 MTR 或 Wayformer 作业，不抢占。[C02]
4. MTR 在 241 的三颗训练预测（MT-CL1308-a02）不由我办，负责人裁定等原执行端恢复。[C06]
5. K6 新号的最早接续条件有三项，齐备才发：a04 实际关闭或交还（以 241 实际状态为准）；主存可用不少于 94 GiB；负责人看过合送单确认一次。[C07][C08]

## 我在 a04 入场后碰过 241 的两次只读

- #9870，14:12:21 至 14:12:23：解释器、编译器、内存、目录名，并在原环境解释器里各导入一次 NumPy 和 Torch 读版本，单线程，没有建文件。[C04][C09][C10]
- #9871，14:16:26：读 a02 已关闭那一号留在根目录的四个管理标记，没有打开 restricted 内的任何文件。[C11]
- 这两次发出时我还不知道 a04 已在读 H。#9870 里看到的本账号 34327 号进程就是 a04 的隔离客端。[C12][C13]

从现在到 a04 接卡或交还，我在 241 上不再运行程序，状态查看除外，每次一个短命令。K6 的入口预演（无研究数据、单线程、几分钟）挪到 a04 接卡之后或交还之后。电脑端建件和 118 上的事不受影响。[C02]

## 对第三个模型时间的影响（给负责人看，科研（10）无须处理）

- a04 自 14:00:31 发令，预留连续 72 小时另加 1 小时入场，用满即到 12 月 22 日 15:00 前后。预留时段不是完成时间。[C02][C13]
- K6 修订版 E 按 118 首组实测外推需 59.26 小时，241 上的速度未知。[C14]
- 两项相加：若 a04 用满预留，K6 最早 12 月 22 日下午才能发，DenseTNT 的读数落在 12 月 25 日前后，赶不上 12 月 23 日。这是外推，不是实测。a04 若提前关闭或交还，K6 相应提前。[C02][C14]

```claims
C01 | sha | T5\cl1329_keyan11\TO_KEYAN11_HP07_A04_20261219.md | 021cbd9f95205f362bb420d63563c9918b6f6eb77f7eef1ff1364e2f5b9767dd
C02 | line | T5\cl1329_keyan11\HP07_A04_SLOT_20261219.txt | 1 | contains "241 不得插入 K6、MTR、WF 等冲突作业"
C03 | line | T5\cl1329_keyan11\FROM_KEYAN10_HP07_A04_PRIORITY_20261219.txt | 2 | contains "先a04各批H再读一次优先"
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9870_10.4.42.241\stdout.txt | a19751a5dc18db10380dd2ef35359558d2f4d4fd39ecfaa1055fbb057016c6bc
C05 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\9870_10.4.42.241\stdout.txt | 179 | contains "cannot access"
C06 | line | T5\cl1329_keyan11\OWNER_RULING_20261219_1404.txt | 16 | contains "等原执行端恢复"
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9_a02_r3\worker24.py | 112 | contains "94*(1<<30)"
C08 | line | T5\cl1329_keyan11\OWNER_RULING_20261219_1404.txt | 11 | contains "确认一次后才启动"
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\9870_10.4.42.241\stdout.txt | 1 | contains "2026-12-19 14:12:21"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\9870_10.4.42.241\stdout.txt | 187 | contains "2026-12-19 14:12:23"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\9871_10.4.42.241\stdout.txt | 1 | contains "2026-12-19 14:16:26"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\9870_10.4.42.241\stdout.txt | 28 | contains "34327 thsxw"
C13 | line | T5\cl1329_keyan11\HP07_A04_START29.md | 17 | contains "14:00:31 单次发令"
C14 | line | T5\cl1329_keyan11\newnum\BUDGET_E2_01.txt | 7 | contains "need_hours 59.26"
```
