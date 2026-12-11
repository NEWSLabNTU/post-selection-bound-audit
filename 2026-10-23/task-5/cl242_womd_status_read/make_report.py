# -*- coding: utf-8 -*-
r1=open('read1.txt',encoding='utf-8').read();r2=open('read2.txt',encoding='utf-8').read()
smi=lambda r:r.split('=== DF')[0].rstrip()
smiend=lambda r:r.split('=== nvidia-smi end\n')[1].split('[ssh_log]')[0].rstrip()
df=lambda r:r.split('=== DF\n')[1].split('=== ETA')[0].rstrip()
md=f"""# CL242 WOMD 训练只读状态（241）

依据：`PROMPT_CL242_womd_status_read.md`，SHA256 2f8cd879e2f3905be114a47c75ed5d5a3ff37708061e16614645774ba158ba7f（已核对相符）。做法与只读规则同 CL232（REPORT_CL232 ef1b23c1…），不读 CL231。

读取时间（UTC+08）：
- 第 1 次：2026-11-17 11:52:17–11:52:20，ssh_log #316
- 第 2 次：12:02:21–12:02:23，ssh_log #318

两次均先跑 `nvidia-smi`，SSH 经 `phase_b/ssh_log.py`（`-o BatchMode=yes`）。只读文件、`/proc`、`ps` 和 checkpoint 的 `stat`：未写远端、未发信号，未动 `nvidia-cuda-mps-server` 及其他用户进程；未读评估分片，未连 243，未碰 `/home/thsxw/cl131/cl240_placebo/`，未用多代理编排。ssh_log 编号中间的 #317 属于并行会话。

## 结论

- 两颗都在跑：job/entry 进程均在，`job/terminal.json` 均不存在；console.log 中 out of memory / Traceback / error / nan / killed 计数均为 0。
- 没有步速骤降：10 分钟短时步速（2.116、2.494 步/秒）都高于 CL232 19:00 以来的平均步速（1.739、1.892 步/秒）。
- 预计结束：20261007 约 11-18 00:00，20261006 约 11-18 03:39（按 CL232 19:00 以来的平均步速）。
- 第三颗 20261008 尚未启动：目录存在，但没有 `launch.json` 和 `job/terminal.json`。调度器 PID 2877717 仍在，`formal_launches_current.json` 和 `formal_schedule_stop.json` 都不存在。
- /mnt/evo 可用 463G → 453G，高于 200G 的门限。
- 需要留意但不判为异常：两次读取时两颗的 entry 进程状态都是 `Dsl`（不可中断等待，多为 I/O），两颗的 nvidia-smi 瞬时利用率波动很大（GPU1 在 4%–28% 之间）。但两颗的 step 都在稳定推进，短时步速也不低，所以只记录、不判为异常。

## 1. 进度（restart_eta_current.sh 原样运行）

| 种子 | 读取时间 | epoch | global_step | batch_idx |
|---|---|---|---|---|
| 20261006 | 11:52:17.733 | 74 | 281001 | 3527 |
| 20261007 | 11:52:17.734 | 79 | 297073 | 594 |
| 20261006 | 12:02:22.066 | 75 | 282280 | 1005 |
| 20261007 | 12:02:22.066 | 79 | 298580 | 2101 |

epoch 编号含义同 CL232：step_log 的 epoch 从 1 开始计；lineage 中 checkpoint 的 epoch 字段 = 已完成的 epoch 数。

## 2. 进程、终态与 lineage

PID 来源同 CL232：job PID 取自 `restart_v2/womd-s*-v2/launch.json`；entry PID 取自 job 的子进程（`ps --ppid`，命令为本颗 `train_entry.py`，config SHA 与 CL213 记录一致）。

| 种子 | job PID | 在否 | entry PID | 在否（状态） | terminal.json | checkpoint 条数 / 最后 epoch（11:52） | （12:02） |
|---|---|---|---|---|---|---|---|
| 20261006 | 834705 | 在 | 835080（GPU0） | 在（Dsl / Dsl） | 不存在 | 73 / 73 | 74 / 74 |
| 20261007 | 1108259 | 在 | 1108797（GPU1） | 在（Dsl / Dsl） | 不存在 | 78 / 78 | 78 / 78 |

最新 checkpoint 的 SHA256：
- 20261006 epoch 74：d4984822aebffff07c6ee2177952cdd5d299a6ca2e32ae514de15462b8002913
- 20261007 epoch 78：dac961055eb78a80d36edb397fd7ef8e31f8a83099f446255d30703eac033ef9

lineage 行种类只有 run_start 和 checkpoint_complete。

## 3. 步速与剩余时间（总步数 380100）

**长时段：CL232 19:00 读数 → 本次第 2 次读数**

| 种子 | 起点（CL232 19:00:12） | 终点（12:02:22） | 间隔 | 步数 | 平均步/秒 | 剩余步 | 剩余时间 | 预计结束 |
|---|---|---|---|---|---|---|---|---|
| 20261006 | 175640 | 282280 | 61329.4 s | 106640 | 1.7388 | 97820 | 15.63 h | 11-18 03:39 |
| 20261007 | 182572 | 298580 | 61329.4 s | 116008 | 1.8916 | 81520 | 11.97 h | 11-18 00:00 |

如果终点改用第 1 次读数，结果为：20261006 1.7351 步/秒，约 11-18 03:44 结束；20261007 1.8856 步/秒，约 11-18 00:06 结束。

**短时：11:52 → 12:02**

| 种子 | 间隔 | 步数 | 步/秒 | 按此速度剩余 / 结束 |
|---|---|---|---|---|
| 20261006 | 604.33 s | 1279 | 2.1164 | 12.84 h，11-18 00:52 |
| 20261007 | 604.33 s | 1507 | 2.4937 | 9.08 h，11-17 21:07 |

20261006 的这 10 分钟里写了一次 epoch 74 的 checkpoint（11:55）；20261007 的窗口内没有 epoch 边界。

近期每个 epoch 的耗时（秒，按 checkpoint mtime 差，只作参考）：
- 20261006 的 e64–e74：1815、2136、1858、1657、1888、1733、1662、1729、1688、2163、2538。其中 e74 是近期最慢的一个，但随后的短时步速已回升。
- 20261007 的 e68–e78：1879、2048、1587、1696、1746、1567、1378、1553、1448、1889、2267。

## 4. 第三颗 20261008

还没有启动。`restart_v2/womd-s20261008-v2/` 目录存在（准备阶段生成），但没有 `launch.json`，也没有 `job/terminal.json`；`formal_launches_current.json` 不存在。调度器 `formal_scheduler.py`（PID 2877717）仍在运行，`formal_schedule_stop.json` 不存在。

按 `formal_scheduler.py` 的逻辑：先有一颗以 `completed_finished` 结束，第三颗才会接到那颗所在的卡上，并且仍需该卡空闲至少 12288 MiB。调度器每 3600 s 轮询一次。按上面的估计，最早约在 11-18 00:00 后由 GPU1 接续，实际启动可能再晚最多约 1 小时。这是按代码推断的，未经验证。

## 5. 磁盘

| 读取 | /home 可用 | /mnt/evo 可用 | /mnt/evo 已用 |
|---|---|---|---|
| CL232 18:50 | 5.4T | 315G | 83% |
| CL232 19:00 | 5.4T | 310G | 83% |
| CL242 11:52 | 5.4T | 463G | 75% |
| CL242 12:02 | 5.4T | 453G | 76% |

11:52 原文：
```
{df(r1)}
```
12:02 原文：
```
{df(r2)}
```

/mnt/evo 自 CL232 后多出约 150G 可用空间，原因不在本次只读范围内。但 10 分钟内又少了 10G，下降较快，建议后续读取继续关注。

## 6. nvidia-smi 全文

### 第 1 次读取开头（11:52:17）
```
{smi(r1)}
```

### 第 1 次读取末尾（11:52:20）
```
{smiend(r1)}
```

### 第 2 次读取开头（12:02:21）
```
{smi(r2)}
```

### 第 2 次读取末尾（12:02:23）
```
{smiend(r2)}
```

与 CL232 相比：GPU0 上 sf_server 的 PID 由 1081557 变为 3258871（7384 MiB）；711014、699474、2533295、4189194 等进程都已不在卡上。GPU1 只剩 20261007 的 entry 一个计算进程。

## 文件

- `read_status.sh`：远端只读脚本，两次读取共用
- `read1.txt`、`read2.txt`：远端原始输出（ssh_log #316、#318）
- `calc.py`：步速计算；`make_report.py`：生成本报告
- `SHA256SUMS_CL242.txt`：SHA256 清单
"""
open('REPORT_CL242.md','w',encoding='utf-8',newline='\n').write(md)
