# -*- coding: utf-8 -*-
r1=open('read1.txt',encoding='utf-8').read();r2=open('read2.txt',encoding='utf-8').read()
smi1=r1.split('=== DF')[0].rstrip();smi2=r2.split('=== DF')[0].rstrip()
df1=r1.split('=== DF\n')[1].split('=== ETA')[0].rstrip();df2=r2.split('=== DF\n')[1].split('=== ETA')[0].rstrip()
cl=r2.split('=== CL231\n')[1].split('total 40')[0].rstrip()
md=f"""# CL232 WOMD 训练只读状态（241）

读取时间：2026-11-16 18:50:01–18:50:05（第 1 次，ssh_log #272）、19:00:12–19:00:18（第 2 次，ssh_log #273），UTC+08。
两次均先跑 `nvidia-smi`；SSH 经 `ssh_log.py`（`-o BatchMode=yes`）。只读文件、`/proc`、`ps` 与 `stat`；未写入远端、未发信号、未动 `nvidia-cuda-mps-server` 及其他用户进程；未读评估分片，未连 243。

## 结论

- 两颗都在跑：job/entry 进程均在，`job/terminal.json` 均不存在，console.log 中 out of memory / Traceback / error / nan 计数均为 0。
- **疑似降速，只报告未处理**：20261006 在 10 分钟窗口内为 1.263 步/秒，比自启动以来的平均速度 2.031 低 38%，也比 13:36 后的均速 1.743 低。按整 epoch 计，近期最慢的是第 35 epoch（2910 s，约 1.31 步/秒），这次窗口比它还慢。窗口内 GPU0 利用率 100%、功耗 563 W，同卡还有其他用户进程 711014 和 sf_server 1081557。20261007 窗口速度 1.501 步/秒，窗口里有一次 epoch 48 checkpoint 写入（18:58:45），第 2 次读取时它的 entry 进程状态为 `D`（单次采样）。
- 13:36 起 GPU1 多了 CL231 的进程 PID 699474（`cl162.run_pipeline`，13:36:28 启动，与 driver.status 的 `start own` 同时；仅凭启动时间对应，未读 driver.pid 核对）。CL231 的 `run.rc` 不存在。
- 19:00 的读数里，GPU1 出现了另一用户的新进程 4189194（waynecheng191，2762 MiB）。

## 1. 进度（restart_eta_current.sh 原样运行）

| 种子 | 读取时间 | epoch | global_step | batch_idx |
|---|---|---|---|---|
| 20261006 | 18:50:03.121 | 47 | 174870 | 23 |
| 20261007 | 18:50:03.157 | 48 | 181657 | 3009 |
| 20261006 | 19:00:12.703 | 47 | 175640 | 793 |
| 20261007 | 19:00:12.704 | 49 | 182572 | 123 |

epoch 编号核对：global_step = (epoch−1)×3801 + batch_idx + 1，所以 step_log 的 epoch 从 1 开始计。lineage 中 checkpoint 的 epoch 字段 = 已完成的 epoch 数（例如 epoch 46 对应 step 174846 = 46×3801）。

## 2. 进程、终态与 lineage

PID 来源：`restart_v2/womd-s*-v2/launch.json` 只登记了 `job_pid`。entry PID 未在 launch 里登记，这里取的是 job 的子进程（`ps --ppid <job_pid>`，命令为本颗 `train_entry.py`）。它与 CL213 重开报告表及 `status_*_initial.json` 记录的 entry PID 一致，并非猜测，但来源不是 launch.json。

| 种子 | job PID（launch.json） | 在否 | entry PID（job 子进程） | 在否 | terminal.json | checkpoint 条数 / 最后 epoch（18:50） | （19:00） |
|---|---|---|---|---|---|---|---|
| 20261006 | 834705 | 在 | 835080（GPU0，10258 MiB） | 在，`Rsl` | 不存在 | 46 / 46 | 46 / 46 |
| 20261007 | 1108259 | 在 | 1108797（GPU1，10258 MiB） | 在；18:50 为 `Rsl`，19:00 为 `Dsl` | 不存在 | 47 / 47 | 48 / 48 |

lineage 行种类只有 run_start 和 checkpoint_complete。最新 checkpoint SHA：20261006 epoch 46 为 aa5ac8526f664caa011a31d6f6c654c602fe40b6a65304d60985e42f43749a2c；20261007 epoch 47 为 4fe070103cd38b984463dec6f69cd387c89266e79c039d98e9ada3d9d41b985f（18:50 读；19:00 已有 epoch 48，SHA 未读取）。

## 3. 步速与剩余时间（总步数 380100）

**10 分钟间隔（主要估计）**

| 种子 | 间隔 | 步数 | 步/秒 | 剩余步 | 剩余时间 | 预计结束 |
|---|---|---|---|---|---|---|
| 20261006 | 609.58 s | 770 | 1.2632 | 204460 | 44.96 h | 11-18 15:57 |
| 20261007 | 609.55 s | 915 | 1.5011 | 197528 | 36.55 h | 11-18 07:33 |

**两个时段的平均步速**：step_log 每行只有 batch_idx/epoch/global_step/indices_count/loss/lr/scheduler，**没有时间戳**；run_events.jsonl 和 console.log 中也没有带 step 的时间行。因此这项不能按 step_log 计算。

下面是**替代估计**，仅供参考：以 checkpoint 文件的 mtime（epoch 边界，只做 stat）作为时间点，在相邻 checkpoint 之间按线性插值求 11:36 和 13:36 时的 step。

| 种子 | 11:36 处 step | 13:36 处 step | 11:36–13:36 | 13:36–19:00 | 按 13:36 后均速估计结束 | 自启动均速 / 估计结束 |
|---|---|---|---|---|---|---|
| 20261006 | ≈130528 | ≈141730 | 1.556 步/秒 | 1.743 步/秒 | 32.6 h，11-18 03:35 | 2.031，11-17 22:57 |
| 20261007 | ≈132436 | ≈143819 | 1.581 步/秒 | 1.992 步/秒 | 27.5 h，11-17 22:32 | 2.119，11-17 20:53 |

近期每个 epoch 的耗时（秒，按 checkpoint mtime 差）：
- 20261006 的 e33–e46：1873、2038、2910、2407、2155、2494、2322、1981、1988、1931、1827、2154、2344、2487
- 20261007 的 e35–e48：2268、2672、2370、2149、2127、2291、1850、1682、1603、1436、1516、2353、2047、2105
- 前 3 个 epoch 约 1380–1690 s/epoch，后期明显变慢、波动大。

10 分钟样本受 epoch 边界写 checkpoint 和同卡负载的影响，三种估计相差 8–17 小时，整体结束时间区间约在 11-17 21 时到 11-18 16 时之间。

## 4. CL231 driver.status / run.rc（原文）

```
{cl}
```

`driver.status` 的 SHA256 为 cbaeb91b8cb874a86d0ce657423e02bd5299145d2a945fefe02142b46364b940（18:50 读取）；19:00 时的 mtime 未变（13:36:29.561）。`run.rc` 不存在，即 CL231 尚无退出码。

## 5. 磁盘与 nvidia-smi

18:50：
```
{df1}
```
19:00：
```
{df2}
```
/mnt/evo 的可用空间在 10 分钟内从 315G 降到 310G（83%）。

### nvidia-smi（第 1 次读取开头）
```
{smi1}
```

### nvidia-smi（第 2 次读取开头）
```
{smi2}
```

每次读取末尾还各跑了一次 nvidia-smi（18:50:05、19:00:18），原文见 read1.txt / read2.txt。18:50:05 那次在 GPU1 上多出一条 component_node 3806734（524 MiB，另一用户进程）。

## 文件

- `read_status.sh`、`read_status2.sh`：远端只读脚本
- `read1.txt`、`read2.txt`：远端原始输出（ssh_log #272、#273）
- `calc.py`：步速计算；`make_report.py`：生成本报告
"""
open('REPORT_CL232.md','w',encoding='utf-8',newline='\n').write(md)
