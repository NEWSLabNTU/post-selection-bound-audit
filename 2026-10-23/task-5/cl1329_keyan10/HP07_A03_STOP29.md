# HP07-a03 再次锁停，未取得配对数字
Tier 1 - 未获三颗 CPU 通过凭据，不能当作配对完成或交还。
Action: none

台北 2026-12-19，CL635，v6。此件更新启动回执。**本号未越过三颗 CPU 验收，241 GPU0 未接卡。** 13:31:34 独立查收，客端退出 80，调度外层退出 1。无 cpu.closed、无三颗租约、无正常结算或关闭。GPU0 无计算进程，空闲 32,135 MiB。#9860 的退出零只代表状态查询成功。[C01][C02][C03]

## 顺序 [C02][C04]

06 于 13:16:51，07 于 13:25:34 分别留下子端故障记录。H 账最后写入于 13:30:36，父进程故障记录在 13:30:37，原号随后写入 stop。13:30:38 外层结束。程序依次建立三颗输入和子进程后按序接收，第一颗提前失败与父端延后发现相容。08 只有等待状态，不能补签通过。[C02][C04]

## 故障定位 [C04][C07][C08][C09]

原保管端 13:33:43 核实，06、07 均在 policy.py 第 74 行触发 ValueError，子进程各退出 81。该行对可替换窗比较历史 picks 与重建 path，再比较历史 predicted_gain_mm 与重建 gain。stamp 核类型、形状和内容字节。条件合写且短路，现有记录不能区分哪一项不符、是否两项都不符、误差大小或原因。不能认定选择改变，也不能归为舍入。08 在清理时收到信号 9，没有独立核验结论。父端 transport.py 第 21 行在收取所需长度前读到空字节，时间晚于两子端失败。[C04][C07][C08][C09]

H 计次链实核 24,104 对 CONSUME、OK，错误零，未写 CLOSED。两个子进程的 CPU 历史复核异常与成员读取成功可以同时成立。a02 当时没有子端定位，不能据此倒签同因。保留三号原件及失败证据，不放宽判据、不重读、不重发。GPU 当前空闲不代表原订单已正常交还，本号无接卡或出数时间。[C01][C02][C04][C05][C06][C07]

```claims
C01 | sha | T5\cl1329_keyan10\HP07_A03_START29_r2.md | 72cd44cf1498b4f3dc1864be8260a0ad54c8bf29aec2ea115a1f876d4768e9a9
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9860_10.4.42.241\stdout.txt | 7ab652fda577ba0d1744f371142aa5e778cb6736491f194eb4137a176ba1c8e0
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9860_10.4.42.241\meta.json | 5cec74fcc8c7b0c7b980b9325aced4f39810f399af2d5cffc559cb3f99931541
C04 | sha | T5\cl1329_keyan10\a03\hp29\bound24_r2.zip | 78d9ae1b477bcd1f8f5418cf71207983836ad58f56e9e13f1a9660c1310c1fa0
C05 | sha | T5\cl1329_keyan10\HP07_RECOVERY29_r2.md | 8bd4ff08abfe401317041dfeaae37e09fd894fded067753b81a742c33e86241e
C06 | sha | T5\cl1329_keyan10\a03\OWNER.txt | 44e0f4332cb846279ab2f1fbd63cfe89f9bbbf0f3def79365bfbf892c60cf3da
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9861_10.4.42.241\stdout.txt | d0398d02d12951516e60a25f0c583ea8608729d283b5cbfb89c6ed885a987abe
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9861_10.4.42.241\meta.json | 9b50a33251d3f07e734d360d7abdfce6d87d472b9f6bcb909cdafe255b28e001
C09 | sha | T5\cl1329_hp_origin\a03\admin03.sh | c2988bc8d98012378c2257272e2ef38d8dabf039b9c429eb3973495f21b5ce5d
```
