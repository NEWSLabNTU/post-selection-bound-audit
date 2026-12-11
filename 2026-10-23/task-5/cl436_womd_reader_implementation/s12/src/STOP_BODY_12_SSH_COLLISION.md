# CL436 补充 12 停止报告：ssh 包装器撞号，及第 4 点的测量提案

2026-11-23（UTC+08:00）。依据：CL536 裁定（`0a267b58fb5a260dcfb5c0083c3e3837c91fb98bd50beb7d28e5627a41f90665`）第 4 点；核对纪律 v3 第 8 条；适用说明 02 第 2 版 C 节。相对路径以 `cl436_womd_reader_implementation\` 为根。

## 0 结论

- **内存探针的演练没有发送。** 发送前只读查空间的那一次（`s12\remote\r16_space_before_rss.sh`），ssh 包装器在建日志目录时报错退出。按它的源码，报错在启动 ssh 之前，所以没有空间读数。我没有重发。
- **已批准的两次正式规模运行给不出 CL536 第 4 点要的逐点读数。** 原因在第 3 节。要这个数，得另批一次测量。
- **请裁定两件事：** Q1 原样重发并做演练；Q2 演练通过后做一次正式规模的逐点测量。
- 两个序列照常运行，我没有发任何信号。00:36:34 的只读状态：dev33 前 13 步返回码均为 0，第 14 步在跑；dev32 仍在 `formal_cohort`；六个 DONE、STOP 标记都不存在。这些是远端读数，输出尚未取回核对。

## 1 第一次输出与原因

第一次输出见附一。标准输出记录 `s12\records\SSH_r16_space_before_rss.txt` 为 0 字节。

| 事实 | 依据 |
|---|---|
| 日志编号取“现有目录数 + 1”，随后 `mkdir` 不容许已存在，也不重试 | `cl131_post_seed2_tools\phase_b\ssh_log.py:41-42`（`a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2`） |
| 启动 ssh 在第 48 行，报错在第 42 行 | 同一文件；附一的回溯 |
| 1793 号目录已被另一次调用建立 | 报错原文；只看了目录名与修改时间，没有打开 |

- **推断：** 两次调用同时数到 1792，对方先建了 1793。对方是哪个会话我不知道。
- **为什么停：** 包装器是各任务共用的发送工具，这一次又是演练发送前的检查。说明 02 B 节是否涵盖它，我拿不准，按 C 节停下问。我没有改、也没有复制包装器。

**我自己的一处错：** r16 与状态读取 r14 写在同一条命令里，中间没有失败即停，所以 r16 报错之后 r14 仍被发了一次（`#1794`，只读，`s12\records\SSH_r14b_state_before_rss.txt`）。今后每次远端调用单独成一条命令。

## 2 Q1：原样重发，再演练

建议批准下面三步，顺序固定，任何一步不符即停：

1. 原样重发 r16 一次，记录另存新名。判据：`/home` 可用不少于 200,000,000,000 字节；`/mnt/evo` 不少于 78,000,000,000 字节；MemAvailable 不少于 68,719,476,736 字节（与 T2 相同）；两个目标目录不存在。
2. 发送 `r15b_rehearse_rss.sh` 一次。它只新建 `tests_s12_rss` 与 `t33rss_large600`，在前台跑一颗种子，用已存的 600 场景替身，不留进程、不发信号。
3. 用 `x04_judge_rss_rehearsal.py` 判一次：返回码 0；各检查点次数与预期相等；每个读数不超过限值；`ARM_GAINS.csv`、`PROJECTION_SIGN.json` 与不带探针的运行逐字节相同；`SEED_AGGREGATES.json` 的 arms 一块相等。

| 文件 | SHA-256 |
|---|---|
| `s12\remote\r16_space_before_rss.sh` | `e56cc9b809a29fefb0b859148e95872d3198df52f0ac0d0c7caf61d465f2f110` |
| `s12\remote\r15b_rehearse_rss.sh` | `1b8b3a4427b7ebfae9a33323b84ac6de2317f929fdd8c72a8a2adb764721081e` |
| `s12\tests\m_rss12.py`（探针） | `470ef5b4d52bf0457c821ff74c857a61c37aa3daf08c50e8d5704fb2a2ecb90b` |
| `s12\tests\m_rss12_compare.py` | `ed2fbded6c2c553f2cc319d8560158deea3c22dd3be8877431aa74acebec7a36` |
| `s12\check\x04_judge_rss_rehearsal.py` | `c38e63d7fff65c04f2bf5300c06d4efbdb591c5e95a87049effb0c256db578fe` |

演练的命令行，工作目录 `/home/thsxw/cl436_womd_reader/dev_33`，环境同第 4 节：

```
nice -n 19 ionice -c2 -n7 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl436_womd_reader/tests_s12_rss/m_rss12.py --out /home/thsxw/cl436_womd_reader/t33rss_large600/rss.jsonl --skip-noise-run -- --config /home/thsxw/cl436_womd_reader/t33/runs/large600/config.json --mode standin --root /home/thsxw/cl436_womd_reader/t33rss_large600/run seed 20261006
```

**请一并定一条口径：** 以后同一种撞号（回溯止于第 42 行、没有启动 ssh）可否原样重发一次、两次都留记录，而不必每次停下问。此前已获你同意的 15 分钟轮询本来就会在下一轮再发，我没有动它。

## 3 为什么现有两次运行给不出逐点读数

- `cl298_core.py:61-65` 读的是 VmRSS（限值 `RSS_LIMIT_GB = 12.0`，按 KiB/1048576 算，即 12 GiB），按标签存进 `chk['rss_gb']`。同一标签后值覆盖前值。
- `womdr/arms.py:151` 写产物时丢掉 `rss_gb`，`arms.py:115` 的日志函数是空的。
- T2 的计时包装只在整个 `arms.run` 前后各记一次，另有每 20 ms 的采样，对不上行号。

没有第 4 节那次测量时，第一次正式读数到了我能报的只有：

| 能报 | 含义 | 不能说 |
|---|---|---|
| `arms.run` 结束时的 VmHWM | 各可达检查点共同的一个上界 | 各点各是多少、哪一点最大 |
| 该阶段内采样的最大 VmRSS | 阶段内的观测值 | 与检查点的对应 |
| 种子进程返回码 0 | 读到的每一次都不超过 12 GiB（超过即抛出，种子不会完成） | 离限值多远 |

八个点在读取器里（`workers=1`）的次数，读自代码：

| 行 | 177 | 233 | 263 | 269 | 271 | 304 | 378 | 441 |
|---|---|---|---|---|---|---|---|---|
| 次数 | 1 | 1 | 0（只在多进程分支） | 可换场景数 ÷ 500，向下取整 | 1 | 1 | 30 | 1 |

## 4 Q2：一次正式规模的逐点测量

补充 12 只许“补一次”正式规模确认，所以这一次要你批准。演练没有通过就不做。

- **内容：** dev33，T2 的正式规模替身队列，只跑种子 20261006。探针在内存里包住 `rss_check`：先记行号、VmRSS、VmHWM，再调原函数，限值与停止行为不变。`noise.run` 不跑（它在 arms 之后，它的 `prepare` 照跑）。不改包内任何文件。
- **时机：** `t33s/DONE` 出现之后。这样不与两次已批准的测量重叠，dev33 单独跑出来的预算不受影响，你的答复也没有时间压力。第一次正式读数到时，我先照第 3 节报上界。
- **启动前：** 第 2 节第 1 步的三个阈值再查一次。地址空间上限 48 GiB，与 T2 相同。
- **判据：** 同一份 x04，参照是 dev33 那次正式运行的同名产物。
- **耗时：** 我估计约 40 分钟，未实测。

命令行，工作目录 `/home/thsxw/cl436_womd_reader/dev_33`：

```
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export TMPDIR=/home/thsxw/cl436_womd_reader/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=/home/thsxw/cl436_womd_reader/dev_33:/home/thsxw/cl436_womd_reader/dev_33/cl298:/home/thsxw/cl436_womd_reader/dev_33/frozen:/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
( ulimit -v 50331648; exec nice -n 19 ionice -c2 -n7 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl436_womd_reader/tests_s12_rss/m_rss12.py --out /home/thsxw/cl436_womd_reader/t33rss_formal/rss.jsonl --skip-noise-run -- --config /home/thsxw/cl436_womd_reader/t33s/cohorts/formal/config.json --mode standin --root /home/thsxw/cl436_womd_reader/t33rss_formal/run seed 20261006 ) < /dev/null
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/cl436_womd_reader/tests_s12_rss/m_rss12_compare.py /home/thsxw/cl436_womd_reader/t33s/runs/formal/run/seed/20261006/SEED_AGGREGATES.json /home/thsxw/cl436_womd_reader/t33rss_formal/run/seed/20261006/SEED_AGGREGATES.json
```

进程命令行只含本任务自己的路径与模块名（说明 02 补充 01 第 2 点）。外层只有一个脱离终端的 bash 脚本，内容就是上面几行加摘要与产物比较，发送前先报它的 SHA。若某个读数超过 12 GiB：停下报告，不动冻结核心。

**它仍然不说明：** 真实预测与真实提供者下的内存。队列是替身，只有场景数、L、占用数与动作数不少于真实账本。

## 5 本段其它需要列出的

- `r15_rehearse_rss.sh`（`e25a63994e287b059c5bad95c3281ed1c992953d6f910134a0faadae2c060b20`）作废，从未发送：它含内联比较代码（违第 10 条），并用 `timeout` 包住进程（到时会发信号）。发现于发送之前，由 r15b 取代。差异 `s12\records\D07_r15_vs_r15b.diff`，探针与比较的项目不变。
- 一条本地只读 `grep` 返回 2：我写了两个不在 `s12\tests` 里的文件名（`tlib.py`、`m_run.py`，它们在补充 10、11 的目录）。只影响那次读代码。
- 未交付的仍欠：报告 12 及其全部附件；真实提供者驱动的设计第 3 版（按 CL536 第 2 点改写，并写出完整命令行）。
- 本报告不请求冻结，不请求任何真值访问。
