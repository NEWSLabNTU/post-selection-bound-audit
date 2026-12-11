# REPORT_CL115：迁移准备只读读取（243 与 241）

## 执行记录

- PROMPT `PROMPT_CL115_port_prep_readonly.md` SHA256 实测：`fc4becd41f2bc55644f280c92261d378c23a6533cc95ed179cb4fec1b8ed5cac`（与批准消息一致）
- 背景裁定 `RULINGS_2026-11-09_2202_new_servers.md` SHA256 实测：`ae6430d8e460049bd411adc1a0db82c48a549e58433f84196a786666804271e0`（与 PROMPT 一致）
- 用户在本会话中确认步骤 0 两项：VPN 已连接；与 243 相关的其他 SSH／项目会话、tmux 和空闲终端已处理。
- 绑定文件 SHA256 实测（均与 PROMPT 一致）：
  - `tool\remote_survey_243.sh`：`e9e11765817f39765dad6994d519b88bb70b155c8e698aebe54719725235141b`
  - `tool\remote_survey_241.sh`：`e7f17255b04e3d2832b6383b803e62d613c53c5a8bb7f2e54d8501ca9e4b9562`
  - `tool\run_survey.py`：`e59c0aa51f2a3ca883364295869fa26550237cb5bbb55c20a399cbab0ecd2fd9`
- 运行前 `evidence\` 不存在（`Test-Path` = False）；`ssh` = `C:\Windows\System32\OpenSSH\ssh.exe`，`python` = `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`。
- 运行 `python tool\run_survey.py` 一次，终端输出原文：

```
10.4.42.243: rc=0 end_marker=True
10.4.42.241: rc=0 end_marker=True
```

  进程退出码：0。
- SSH 连接共 2 次，均由 runner 发起；无重试；无其他连接；未向任何已有终端发送输入。

---

## 10.4.42.243（newslab-server243）

### 运行结果
- rc：0（`run_record.json`）
- `=== end` 结束标记：有（stdout 第 227 行；`completed_marker: true`）
- stderr：空（`10.4.42.243.stderr.txt` 0 字节）
- 本机时间（run_record）：start `2026-11-09T22:06:55+08:00`，end `2026-11-09T22:15:06+08:00`
- 服务器输出时间：`2026-11-09T22:04:13+08:00`；`up 4 days,  4:31,  6 users,  load average: 10.33, 11.98, 13.24`

### nvidia-smi 摘要
- 头部：`Driver Version: 580.105.08     CUDA Version: 13.0`
- GPU 0 RTX 5090：`29815MiB /  32607MiB`，`0%`（P1，147W / 600W）
- 计算进程（gpu_compute_apps 原文）：

```
pid, process_name, used_gpu_memory [MiB]
3510478, /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python, 10228 MiB
3958937, /mnt/disk1/teacup1117/envs/minddrive/bin/python, 6744 MiB
304276, /mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/bin/python, 6918 MiB
351474, /mnt/disk1/teacup1117/carla/CARLA_0.9.15/CarlaUE4/Binaries/Linux/CarlaUE4-Linux-Shipping, 5794 MiB
```

- nvidia-smi 进程表另有 `2283 G /usr/lib/xorg/Xorg 4MiB`；351474 类型为 `C+G`。
- 进程所属用户：输出中没有。

### /mnt/disk1 的 df（原文）
```
Filesystem          1B-blocks          Used     Available Use% Mounted on
/dev/sda1      15873632428032 9000529580032 6713077075968  58% /mnt/disk1
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        15T  8.2T  6.2T  58% /mnt/disk1
```

### data 顶层（原文）
```
total 36
drwxr-xr-x  9 thsxw users 4096 Nov  6 18:36 .
drwxr-xr-x 16 thsxw users 4096 Oct 24 11:36 ..
drwxr-xr-x  3 thsxw users 4096 Oct 22 22:04 cache
drwxr-xr-x  3 thsxw users 4096 Oct 17 00:07 converted
drwxr-xr-x  4 thsxw users 4096 Oct 21 21:01 extracted
drwxr-xr-x 26 thsxw users 4096 Oct 30 23:52 h5
drwxr-xr-x 22 thsxw users 4096 Nov  7 20:44 h5_trainorder
drwxr-xr-x  3 thsxw users 4096 Oct 16 21:24 raw
drwxr-xr-x  9 thsxw users 4096 Oct 24 01:38 scenarionet
```

### 20 个根目录（目录均位于 `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/`）

输出中 20 行全部存在，无 MISSING 标记。

| # | 目录名 | apparent 字节 | allocated 字节 | 文件数 |
|---|---|---:|---:|---:|
| 1 | train-s02-batch-0001-autobot-full | 10,756,517,963 | 10,756,526,080 | 2 |
| 2 | train-s02-batch-0002-autobot-full | 25,432,609,735 | 25,432,616,960 | 2 |
| 3 | train-s02-batch-0003-autobot-full-r2 | 25,365,146,051 | 25,365,155,840 | 2 |
| 4 | train-s02-batch-0004-autobot-full | 23,117,447,086 | 23,117,455,360 | 2 |
| 5 | train-s02-batch-0005-autobot-full | 23,382,779,254 | 23,382,786,048 | 2 |
| 6 | train-s02-batch-0006-autobot-full-r2 | 28,371,771,695 | 28,371,779,584 | 2 |
| 7 | train-s02-batch-0007-autobot-full | 25,958,161,657 | 25,958,170,624 | 2 |
| 8 | train-s02-batch-0008-autobot-full | 22,905,286,082 | 22,905,294,848 | 2 |
| 9 | train-s02-batch-0009-autobot-full | 24,198,595,603 | 24,198,602,752 | 2 |
| 10 | train-s02-batch-0010-autobot-full | 23,990,835,962 | 23,990,845,440 | 2 |
| 11 | train-s02-batch-0011-autobot-full | 23,800,245,542 | 23,800,254,464 | 2 |
| 12 | train-s02-batch-0012-autobot-full | 23,871,191,285 | 23,871,201,280 | 2 |
| 13 | train-s02-batch-0013-autobot-full | 23,149,345,779 | 23,149,350,912 | 2 |
| 14 | train-s02-batch-0014-autobot-full | 24,158,132,578 | 24,158,142,464 | 2 |
| 15 | train-s02-batch-0015-autobot-full | 29,847,071,750 | 29,847,076,864 | 2 |
| 16 | train-s02-batch-0016-autobot-full | 21,455,094,419 | 21,455,101,952 | 2 |
| 17 | train-s02-batch-0017-autobot-full | 29,031,788,573 | 29,031,796,736 | 2 |
| 18 | train-s02-batch-0018-autobot-full | 25,748,577,348 | 25,748,590,592 | 2 |
| 19 | train-s02-batch-0019-autobot-full | 25,360,021,879 | 25,360,031,744 | 2 |
| 20 | train-s02-batch-0020-autobot-full | 21,454,840,497 | 21,454,852,096 | 2 |
| | **合计（本机加法）** | **481,355,460,738** | **481,355,632,640** | **40** |

### 每个根目录的文件清单

`h5_trainorder_file_listing` 节输出 20 个 `ls` 块，块内不打印目录名。下表按输出顺序列出第 n 块的文件名与大小（原值）；"核对"列为本机算术：第 n 块两文件字节之和 + 4096 与上表第 n 行 apparent 字节比较，20 块全部相等。

| 块 n | total | 0.h5 字节 | 0.h5 时间 | file_list.pkl 字节 | file_list.pkl 时间 | 两文件和 + 4096 = 第 n 行 apparent |
|---|---|---:|---|---:|---|---|
| 1 | 10504424 | 10,747,758,300 | 2026-11-06T23:22 | 8,755,567 | 2026-11-06T23:22 | 相等 |
| 2 | 24836544 | 25,413,617,154 | 2026-11-07T00:12 | 18,988,485 | 2026-11-07T00:12 | 相等 |
| 3 | 24770664 | 25,346,840,595 | 2026-11-07T02:31 | 18,301,360 | 2026-11-07T02:31 | 相等 |
| 4 | 22575644 | 23,100,894,060 | 2026-11-07T03:04 | 16,548,930 | 2026-11-07T03:05 | 相等 |
| 5 | 22834756 | 23,364,606,944 | 2026-11-07T03:49 | 18,168,214 | 2026-11-07T03:49 | 相等 |
| 6 | 27706820 | 28,349,098,794 | 2026-11-07T05:08 | 22,668,805 | 2026-11-07T05:08 | 相等 |
| 7 | 25349780 | 25,938,982,576 | 2026-11-06T20:45 | 19,174,985 | 2026-11-06T20:45 | 相等 |
| 8 | 22368456 | 22,889,648,729 | 2026-11-07T06:24 | 15,633,257 | 2026-11-07T06:24 | 相等 |
| 9 | 23631452 | 24,180,906,233 | 2026-11-07T07:02 | 17,685,274 | 2026-11-07T07:02 | 相等 |
| 10 | 23428564 | 23,972,397,626 | 2026-11-07T07:44 | 18,434,240 | 2026-11-07T07:44 | 相等 |
| 11 | 23242440 | 23,783,647,788 | 2026-11-07T08:30 | 16,593,658 | 2026-11-07T08:30 | 相等 |
| 12 | 23311724 | 23,853,818,289 | 2026-11-07T09:01 | 17,368,900 | 2026-11-07T09:01 | 相等 |
| 13 | 22606792 | 23,132,929,116 | 2026-11-07T10:05 | 16,412,567 | 2026-11-07T10:05 | 相等 |
| 14 | 23591940 | 24,140,683,565 | 2026-11-07T11:11 | 17,444,917 | 2026-11-07T11:11 | 相等 |
| 15 | 29147540 | 29,823,630,983 | 2026-11-07T12:22 | 23,436,671 | 2026-11-07T12:22 | 相等 |
| 16 | 20952252 | 21,440,997,817 | 2026-11-07T13:41 | 14,092,506 | 2026-11-07T13:41 | 相等 |
| 17 | 28351368 | 29,008,005,853 | 2026-11-07T15:23 | 23,778,624 | 2026-11-07T15:23 | 相等 |
| 18 | 25145112 | 25,728,438,760 | 2026-11-07T18:29 | 20,134,492 | 2026-11-07T18:29 | 相等 |
| 19 | 24765660 | 25,340,712,874 | 2026-11-07T19:59 | 19,304,909 | 2026-11-07T19:59 | 相等 |
| 20 | 20952008 | 21,435,556,341 | 2026-11-07T20:52 | 19,280,060 | 2026-11-07T20:52 | 相等 |

每块另有 `.`（`drwxr-xr-x  2 thsxw users 4096`）与 `..`（`drwxr-xr-x 22 thsxw users 4096 2026-11-07T20:44`）两行；所有文件权限 `-rw-r--r--  1 thsxw users`。完整原文见 `evidence\10.4.42.243.stdout.txt` 第 80–180 行。

### h5_trainorder 总量（两行原文）
```
481355464834	/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder
481355636736	/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder
```
输出未标明两行分别是哪种度量。本机算术：第一行 − 20 根 apparent 合计 = 4,096；第二行 − 20 根 allocated 合计 = 4,096。

### env_sizes（原文）
```
/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3 19G files=171405
/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128 8.7G files=64319
/mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive 210M files=1645
/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet 35M files=203
/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch 263M files=338
/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3 154M files=26
```

### conda_tools（原文）
```
ls: cannot access '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/bin/conda-pack': No such file or directory
ls: cannot access '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/conda-pack': No such file or directory
-rwxr-xr-x 1 thsxw users 547 Oct 16 17:05 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/bin/conda
convert_nuplan
unitraj_cu128
/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/pkgs/conda-package-handling-2.6.0-pyh5ded981_0
/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/pkgs/conda-package-handling-2.6.0-pyh5ded981_0.conda
/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/pkgs/conda-package-streaming-0.13.0-pyhd8ed1ab_0
/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/pkgs/conda-package-streaming-0.13.0-pyhd8ed1ab_0.conda
```
（两个 `conda-pack` 路径均为 No such file or directory；以上 `ls` 错误行出现在 stdout 中，stderr 文件为 0 字节。）

### python 版本目录（env_python_version_file 原文）
```
python3.1
python3.10
```

### .pth 文件（site_pth_files，逐个原文）

1. `/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/__editable__.metadrive_simulator-0.4.3.pth`
```
import __editable___metadrive_simulator_0_4_3_finder; __editable___metadrive_simulator_0_4_3_finder.install()
```

2. `/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/__editable__.scenarionet-0.0.1.pth`
```
import __editable___scenarionet_0_0_1_finder; __editable___scenarionet_0_0_1_finder.install()
```

3. `/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/_cuda_bindings_redirector.pth`
```
# SPDX-FileCopyrightText: Copyright (c) 2025 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: LicenseRef-NVIDIA-SOFTWARE-LICENSE

import _cuda_bindings_redirector

```

4. `/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/distutils-precedence.pth`
```
import os; var = 'SETUPTOOLS_USE_DISTUTILS'; enabled = os.environ.get(var, 'local') == 'local'; enabled and __import__('_distutils_hack').add_shim(); 
```

以上 4 个 `.pth` 中均没有绝对路径文本。两个 `__editable__` 的 `.pth` 只导入 `__editable___*_finder` 模块；这两个 finder 文件的内容输出中没有。

### rsync
`rsync  version 3.2.7  protocol version 31`

---

## 10.4.42.241（newslab-server-241）

### 运行结果
- rc：0（`run_record.json`）
- `=== end` 结束标记：有（stdout 第 103 行；`completed_marker: true`）
- stderr：空（`10.4.42.241.stderr.txt` 0 字节）
- 本机时间（run_record）：start `2026-11-09T22:15:06+08:00`，end `2026-11-09T22:16:39+08:00`
- 服务器输出时间：`2026-11-09T22:15:06+08:00`；`up 53 days,  5:16, 10 users,  load average: 23.95, 19.31, 22.03`

### nvidia-smi 摘要
- 头部：`KMD Version: 610.57.04     CUDA UMD Version: 13.3`
- GPU 0（00000000:02:00.0）：`30313MiB /  32607MiB`，`99%`（P1，600W / 600W）
- GPU 1（00000000:04:00.0）：`26298MiB /  32607MiB`，`0%`（P1，64W / 600W）
- 计算进程（gpu_compute_apps 原文）：

```
gpu_uuid, pid, process_name, used_gpu_memory [MiB]
GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 4014117, /mnt/evo/waynecheng191/env/WC/bin/python, 5512 MiB
GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 4015569, VLLM::Worker_TP0, 24768 MiB
GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581, 4015776, VLLM::Worker_TP1, 24768 MiB
GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581, 16982, /home/user/hw4-work/.venv/bin/python, 1498 MiB
```

- nvidia-smi 进程表：GPU 0 为 Xorg（1698，G，4MiB）、4014117、4015569；GPU 1 为 Xorg（1698，G，4MiB）、16982、4015776。
- 进程所属用户：输出中没有。

### /mnt/evo 的 df 与 `ls -ld /mnt/evo/thsxw`（原文）
```
Filesystem         1B-blocks          Used    Available Use% Mounted on
/dev/nvme1n1p1 1967846068224 1244559360000 703265955840  64% /mnt/evo
Filesystem      Size  Used Avail Use% Mounted on
/dev/nvme1n1p1  1.8T  1.2T  655G  64% /mnt/evo
ls: cannot access '/mnt/evo/thsxw': No such file or directory
```

### /mnt/evo 顶层列表（原文）
```
total 20
drwxrwxrwt  5 root          users 4096 Nov  7 22:24 .
drwxr-xr-x  5 root          root  4096 Jul 31 17:03 ..
drwxr-xr-x  3 aeon          users 4096 Nov  8 02:05 aeon
drwxr-xr-x  7 tkyen         users 4096 Oct 16 14:53 tkyen
drwxr-xr-x 17 waynecheng191 users 4096 Nov  6 21:58 waynecheng191
```

### miniconda（原文）
```
drwxr-xr-x 18 thsxw users 4096 Oct 10 16:16 /home/thsxw/miniconda3
8.1G	/home/thsxw/miniconda3
conda 26.7.1
wayformer
```
- `ls -ld`：`drwxr-xr-x 18 thsxw users 4096 Oct 10 16:16 /home/thsxw/miniconda3`
- 大小：`8.1G`
- conda 版本：`conda 26.7.1`
- envs 列表：`wayformer`

### envs_detail（原文）
```
--- /home/thsxw/miniconda3
Python 3.14.7
conda-site.pth
distutils-precedence.pth
--- /home/thsxw/miniconda3/envs/wayformer
Python 3.9.25
distutils-precedence.pth
lightning_utilities-0.15.2.dist-info
numpy-2.0.2.dist-info
pytorch_lightning-2.6.0.dist-info
scipy-1.13.1.dist-info
torch-2.7.1+cu128.dist-info
torchvision-0.22.1+cu128.dist-info
```

### home 顶层列表（原文）
```
total 193400
drwx------ 10 thsxw users      4096 Nov  5 10:45 .
drwxr-xr-x 18 root  root       4096 Oct 26 15:24 ..
drwxr-xr-x  2 thsxw users      4096 Oct 10 16:27 .anaconda
-rw-------  1 thsxw users      3110 Nov  5 17:43 .bash_history
-rw-------  1 thsxw users       220 Oct  7 16:22 .bash_logout
-rw-------  1 thsxw users      4250 Oct 10 16:16 .bashrc
drwx------  7 thsxw users      4096 Oct 10 16:41 .cache
drwxr-xr-x  3 thsxw users      4096 Oct 10 16:28 .conda
-rw-r--r--  1 thsxw users        45 Oct 10 16:17 .condarc
drwx------  4 thsxw users      4096 Oct 10 16:41 .config
drwx------  3 thsxw users      4096 Oct  7 16:22 .nv
-rw-------  1 thsxw users       807 Oct  7 16:22 .profile
drwx------  2 thsxw users      4096 Nov  9 21:46 .ssh
-rw-r--r--  1 thsxw users 197973354 Aug 29 02:39 Miniconda3-latest-Linux-x86_64.sh
drwxr-xr-x 18 thsxw users      4096 Oct 10 16:16 miniconda3
drwx------  3 thsxw users      4096 Oct  7 16:22 snap
```

### rsync
`rsync  version 3.2.7  protocol version 31`

---

## 迁移量汇总

只做加法，不估时间。

- 20 个根目录 apparent 字节合计（h5_trainorder_roots 第 2 列相加）：**481,355,460,738** 字节
  - （同节 allocated 字节合计：481,355,632,640；文件数合计：40）
- env_sizes 各项原值：

| 路径 | 大小 | 文件数 |
|---|---|---|
| /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3 | 19G | 171405 |
| /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128 | 8.7G | 64319 |
| /mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive | 210M | 1645 |
| /mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet | 35M | 203 |
| /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch | 263M | 338 |
| /mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3 | 154M | 26 |

  （第 2 行位于第 1 行目录之内，两者不可相加。）
- 241 `/mnt/evo` 可用字节（`df -B1` 的 Available 原值）：**703,265,955,840** 字节
