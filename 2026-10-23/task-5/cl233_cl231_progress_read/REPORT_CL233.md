# CL233 CL231 进度只读（241）

读取时间：2026-11-16 19:08:01（第 1 次，ssh_log #274）、19:13:04（第 2 次，ssh_log #276），UTC+08。#275 不是本任务的调用（ssh_log 编号与其他会话共用）。
两次都先运行 `nvidia-smi`；SSH 经 `ssh_log.py`（`-o BatchMode=yes`）。只读文件和进程状态：未写远端、未发信号，未碰 `nvidia-cuda-mps-server` 及其他进程，未连 243，未读标签、结果或输出 CSV 的内容，未读 own.stdout，未使用多代理编排。
为取得文件修改时间，另对 own.timing.json 和 own.stderr 各运行了一次 `ls -l --time-style=full-iso`。

## 结论

- **own.timing.json 不存在**（`No such file or directory`），所以无法给出“timing.json 最后一个阶段”的名称、elapsed_s 和修改时间。
- 699474 两次读取时都在，状态均为 `RNl`。两次读取间隔 303 s（墙钟），累计 CPU 时间 TIME 从 03:15:30 增加到 03:18:59，**差值 +209 s**。
- 事实判断：仍在推进。own.stderr 最后一行阶段（`system 20261008 H_cv`，19480.7 s）的写入时间是 19:01:10，此后两次读取的 CPU 时间仍在增加。

## 1. `cat /home/thsxw/cl131/policy_real_cl231/logs/own.timing.json`（#274，原样）

```
ls: cannot access '/home/thsxw/cl131/policy_real_cl231/logs/own.timing.json': No such file or directory
cat: /home/thsxw/cl131/policy_real_cl231/logs/own.timing.json: No such file or directory
```

（stdout 部分为空，只有 `<EOF>` 标记。）

## 2. `tail -n 30 /home/thsxw/cl131/policy_real_cl231/logs/own.stderr`（#274，原样）

文件信息：`-rw-r--r-- 1 thsxw users 968 2026-11-16 19:01:10.518847770 +0800`

```
[cl162] features loaded                                       50.9 s  maxrss 2331668 kB
[cl162] labels opened (synthetic)                             51.5 s  maxrss 2331668 kB
[cl162] system 20261006 H_cv                                  51.7 s  maxrss 2331668 kB
[cl162] system 20261006 G_direct                            3885.4 s  maxrss 5318180 kB
[cl162] system 20261006 P_del                               6086.5 s  maxrss 5318180 kB
[cl162] system 20261006 G_rank                             10226.8 s  maxrss 5387940 kB
[cl162] system 20261007 H_cv                               10226.9 s  maxrss 5387940 kB
[cl162] system 20261007 G_direct                           12461.5 s  maxrss 5402564 kB
[cl162] system 20261007 P_del                              14748.2 s  maxrss 5402564 kB
[cl162] system 20261007 G_rank                             19480.5 s  maxrss 5402564 kB
[cl162] system 20261008 H_cv                               19480.7 s  maxrss 5402564 kB
```

文件共 11 行，不足 30 行，以上为全文。

## 3. `ps -o pid,stat,etime,time,%cpu,args -p 699474`（原样）

第 1 次（#274，2026-11-16T19:08:01+08:00）：
```
    PID STAT     ELAPSED     TIME %CPU COMMAND
 699474 RNl     05:31:32 03:15:30 58.9 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -m cl162.run_pipeline --matched /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/inputs/development_v2_matched_recordings.csv --stat-inference /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/inputs/stat_inference.py --features /home/thsxw/cl131/policy_pipeline_v1_0/features --labels /home/thsxw/cl131/cl183_seed1/table_real --threads 4 --device cuda --delta 3.1852250056378315 --out /home/thsxw/cl131/policy_real_cl231/runs/own --timing /home/thsxw/cl131/policy_real_cl231/logs/own.timing.json
```

第 2 次（#276，2026-11-16T19:13:04+08:00）：
```
    PID STAT     ELAPSED     TIME %CPU COMMAND
 699474 RNl     05:36:35 03:18:59 59.1 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -m cl162.run_pipeline --matched /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/inputs/development_v2_matched_recordings.csv --stat-inference /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/inputs/stat_inference.py --features /home/thsxw/cl131/policy_pipeline_v1_0/features --labels /home/thsxw/cl131/cl183_seed1/table_real --threads 4 --device cuda --delta 3.1852250056378315 --out /home/thsxw/cl131/policy_real_cl231/runs/own --timing /home/thsxw/cl131/policy_real_cl231/logs/own.timing.json
```

| 项 | 第 1 次 | 第 2 次 | 差值 |
|---|---|---|---|
| 读取时间 | 19:08:01 | 19:13:04 | 303 s |
| ELAPSED | 05:31:32 | 05:36:35 | 303 s |
| TIME（累计 CPU） | 03:15:30 | 03:18:59 | **+209 s** |
| STAT | RNl | RNl | — |

699474 两次都在，所以没有执行 driver.status / run.rc 的备用读取。

## 4. 最后阶段

- timing.json：不存在，没有阶段名称、elapsed_s 或修改时间可报。
- 补充（取自第 2 项 own.stderr 原文，不是 timing.json）：最后一行为 `system 20261008 H_cv`，19480.7 s；own.stderr 的修改时间为 2026-11-16 19:01:10.518847770 +0800。

## 5. 事实判断

仍在推进：own.stderr 最后一个阶段行写于 19:01:10，之后 19:08:01 至 19:13:04 之间，699474 的累计 CPU 时间增加了 209 s。

## 文件

- `read1.sh` / `read2.sh`：两次读取所用的远端脚本
- `read1.txt` / `read2.txt`：远端 stdout 原文；`read1.err` / `read2.err`：远端 stderr 原文
- `SHA256SUMS_CL233.txt`：上述文件和本报告的 SHA256
