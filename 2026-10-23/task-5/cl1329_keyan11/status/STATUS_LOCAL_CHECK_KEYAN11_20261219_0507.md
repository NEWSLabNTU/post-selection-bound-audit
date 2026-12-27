# 科研（11）｜一次性本机只读核查状态记录（2026-12-19 05:07）
Tier 0 - 只读状态记录，写错会让人按不符的现场状态安排 HP07 或 MTR 接续；重读一次原记录即可纠正。
Action: none

科研（11），Claude Code。2026-12-19 05:09，台北时间。CL635，v6。依据负责人 12 月 18 日批准的第 4 项执行，执行后该项失效，不含任何签发权。[C01]

本次只读了 241 五份状态和 139 一份样本。没有发令、登记、受理、安装，没有停任何进程，没有设新的定时。[C02][C07]

**结论：K6 a02 已判停并退出回收；MTR 06 的 C 已完算并验证；HP07 的主存和净盘达标，显存字节够，但 GPU0 上有另一账号的作业，开件条件不满足。**[C09]

## 一、K6 a02（241，记录 #9820，05:07:41 读）

| 项目 | 读数 |
|---|---|
| 状态 | closed；待办为空；终端故障记录不存在 [C02] |
| 决定 | stop，12-19 02:05:50；预算记录同为 stop，不放行 [C02][C09] |
| 退出 | rc 0，12-19 02:05:55 [C02][C09] |
| 四项核对 | returned_match、budget_match、quote_match、seconds_match 均为 True，time_ok True，released True [C02][C09] |
| 秒数 | I 615.419642186 秒；G 51,848.730612328 秒，合 14.4024 小时 [C02][C09] |
| 估算与上限 | 记录内估算 6,929,621 秒，合 1,924.89 小时，重算相同；上限 172,800 秒 [C09] |

## 二、MTR 06（241，记录 #9821、#9822、#9824）

| 项目 | 读数 |
|---|---|
| C 是否完算 | 是。窗口 5,858 / 5,858，动作 3,150,786 / 3,150,786，连续提交 5,858 [C03][C09] |
| 运行日志 | C_END 12-19 02:00:22；C_VERIFIED 12-19 02:09:02，这是日志最后一行 [C03][C06] |
| 进程 | 已不存在，登记的进程号查不到 [C04] |
| EXIT | 日志里有一行 `EXIT 0`，日期是 12-15 19:44:16，早于 C 段开始；C_VERIFIED 之后没有新的 EXIT 行 [C06][C09] |

C 段自身的退出码，这几份记录里读不到，标为未知。原执行端收表时会核。[C06]

## 三、HP07 现场条件（241，记录 #9822、#9823、#9824）

| 条件 | 读数 | 下限 | 是否达标 |
|---|---|---|---|
| 主存 MemAvailable | 122,585,661,440 B，合 114.17 GiB | 107,045,211,160 B | 达标，余量 15,540,450,280 B，合 14.47 GiB [C04][C09] |
| GPU0 空闲显存 | 28,581,036,032 B（空闲 27,257 MiB，已用 4,893 MiB，占用率 99 %） | 19,327,352,833 B | 字节数够 [C04][C09] |
| GPU0 是否为空 | 不空，有 1 个计算进程 | 须为空 | **不达标** [C06][C09] |
| /home 净盘 | 1,268,888,612,864 B，合 1,181.74 GiB，可写 | 2 GiB | 达标 [C04][C09] |
| 四个行政冲突标记 | `.code`、`.coord`、`.slot24`、`pair` 均为 false | 均为 false | 达标 [C04] |

GPU0 上的进程：PID 537247，账号显示为 waynech+，解释器在 `/mnt/evo/waynecheng191/` 下，命令 `swin-t/r46_calib.py alloc_pass`，父进程 `run_queue_r46.sh 0 g0`，12-19 05:04:12 启动，占 4,870 MiB。不是本账号的作业，没有碰。[C06][C09]

本账号在 241 上现有 2 个进程，是 WF-O-CL1307-a01 的 tmux 和它的 python；默认 tmux 没有服务在跑；没有 HP07 受理端或 HP07 进程。[C05][C09]

## 四、MTR 07（139，样本 k11c005）

| 项目 | 读数 |
|---|---|
| 进度 | 主机时钟 12-19 05:04:29：窗口 3,774 / 5,858，动作 2,090,695 / 3,150,786，剩 1,060,091 [C07][C09] |
| 速度 | 与样本 k11c007 相隔 12,489 秒，完成 158,397 个动作，每秒 12.6826 个 [C07][C08][C09] |
| C 完算时点 | 约 12-20 04:17（主机时钟）。这是按上面速度线性外推的估计，不是实测 [C09] |

## 五、工具说明

- `derive_r3.py` 读的是运行中的 K6 和 MTR 06 才有的字段，这两项已结束，它以 KeyError 停下，没有写出任何文件。我按同样算式另写了 `derive_r4.py`，输出在 `DERIVED_20261219_0508_r4.txt`。[C09][C10]
- 定时任务列的是四份 241 脚本。因为 GPU0 显示有占用，我多跑了一份自己的只读脚本 `s241_gpu_01.sh`（记录 #9824），用来看占用者是谁，同样不写、不发信号。[C06][C11]

```claims
C01 | sha | T5\cl1329_keyan11\OWNER_20261218_2315.txt | 6b3fff5a196ff482cbab980d89391504683be7becb08bbb988473aabd0957e2c
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9820_10.4.42.241\stdout.txt | b675386dfbb1ed6c18c7884bb0347506241f16a85a5f13108029bdd50cdaaaa7
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9821_10.4.42.241\stdout.txt | 02ba5d6fb21080c862fdd50e1d376ea5f2450ef3a29940db14cdd73d94e52d55
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9822_10.4.42.241\stdout.txt | 3c0f092dc5fab17207a5311495ca5e0f9f0b62500d23a88d2ec5e9af850e9d1d
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9823_10.4.42.241\stdout.txt | 08bd8b555389096f78ea51a0a5d5f6634b2eabcf6d35ee1bf3a3d863e74e2461
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9824_10.4.42.241\stdout.txt | 348e9e37e80fde8a580180b88b84355fbb8f95d5ceb022e9abef9cc4890105b1
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\k11c005_139.out | 13e396d4bd1479d83567fcf0d248da6a7bde877eeb97d98f0e114afee50aa8b1
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\k11c007_139.out | 97d0774c8081f54d9a28e907ba075c26ebb98907f34bc0a6bf1ea596c5bde716
C09 | sha | T5\cl1329_keyan11\status\DERIVED_20261219_0508_r4.txt | 9d5580902afcb1467caa99ebddf0262e15a096ab43101bce8a659731ecc5dba3
C10 | sha | T5\cl1329_keyan11\next29\derive_r4.py | ad1710e37740c0e26da92c52b8451377560f1eeeef887f40d9e048b502dc14a5
C11 | sha | T5\cl1329_keyan11\status\s241_gpu_01.sh | a1b2ece2eaab6a91f6e52ff39012cba3702ff6154525c874eaba842200c77917
```
