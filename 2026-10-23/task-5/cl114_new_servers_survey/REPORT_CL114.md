# REPORT_CL114：三台新 RTX 5090 服务器只读检查

## 执行记录

- PROMPT `PROMPT_CL114_new_servers_readonly_survey.md` SHA256 实测：`e99ee99e398ce09ef0918981c8bf7502db2b5243f8d85f1b6c5761854266965b`（与批准消息一致）
- 用户在本会话中确认：VPN 已连接。
- 绑定文件 SHA256 实测：
  - `tool\remote_survey.sh`：`44643b91492f2d5c67f202f698590881e8931948a66b100f2cfd7a2457a38077`（一致）
  - `tool\run_survey.py`：`657dc1864f8f04163c0bdcc21b5eeec8379075ca4b3d9f1f6adff8c9cd34560d`（一致）
- 运行前 `evidence\` 不存在（`Test-Path` = False）；`ssh` = `C:\Windows\System32\OpenSSH\ssh.exe`，`python` = `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`。
- 运行 `python tool\run_survey.py` 一次，终端输出原文：

```
10.4.42.133: rc=0 end_marker=True
10.4.42.139: rc=0 end_marker=True
10.4.42.241: rc=0 end_marker=True
```

  进程退出码：0。
- SSH 连接共 3 次，均为 runner 内发起；无重试；未连接 10.4.42.243；无其他 SSH/SCP/SFTP。
- `run_record.json` 中 `script_sha256` = `44643b91492f2d5c67f202f698590881e8931948a66b100f2cfd7a2457a38077`。

以下各节只摘录 `evidence\` 原始输出。`mem` 节的数值输出中未标单位，原样照抄。

---

## 10.4.42.133（newslab-server133）

### 运行结果
- rc：0（`run_record.json`）
- `=== end` 结束标记：有（stdout 第 177 行；`completed_marker: true`）
- stderr：空（`10.4.42.133.stderr.txt` 0 字节）
- 本机时间（run_record）：start `2026-11-09T21:54:15+08:00`，end `2026-11-09T21:54:18+08:00`
- 服务器输出时间：`2026-11-09T21:49:30+08:00`；`up 91 days, 11:14, 16 users`
- 系统：`Ubuntu 22.04.5 LTS`，内核 `6.8.0-136-generic`
- 账号：`uid=1000090(thsxw) gid=1000001(users) groups=1000001(users),1000004(wayside),1000006(undergraduate)`

### GPU
- 数量：1
- 型号：NVIDIA GeForce RTX 5090
- Driver Version：590.48.01；CUDA Version：13.1
- 显存已用/总量与利用率：GPU 0 `4111 MiB / 32607 MiB`，`0 %`（P8，9W / 600W）
- nvidia-smi 进程表（原文）：

```
|    0   N/A  N/A            1997      G   /usr/lib/xorg/Xorg                        4MiB |
|    0   N/A  N/A          859012      C   ...unch_container/component_node        526MiB |
|    0   N/A  N/A         2403903    C+G   ...Linux/CarlaUE4-Linux-Shipping       3461MiB |
```

- 计算进程（gpu_compute_apps + gpu_owner_of_compute_pids）：

| PID | 进程名 | 显存 | 用户 | ELAPSED |
|---|---|---|---|---|
| 2403903 | /mnt/p5plus/aeon/carla/CARLA_0.9.16/CarlaUE4/Binaries/Linux/CarlaUE4-Linux-Shipping | 3461 MiB | aeon | 4-11:41:47 |
| 859012 | /home/aeon/.local/lib/python3.10/site-packages/play_launch/dist/humble/lib/play_launch_container/component_node | 526 MiB | aeon | 4-07:16:18 |

### CPU / 内存 / 负载 / IO
- CPU：`32`；`Model name: AMD Ryzen 9 9950X 16-Core Processor`；`Thread(s) per core: 2`；`Socket(s): 1`
- 内存（原文）：

```
               total        used        free      shared  buff/cache   available
Mem:              60          22           1           0          36          37
Swap:             32          21          10
```

- loadavg：`41.67 24.97 20.42 50/10324 2673651`
- IO pressure：

```
some avg10=0.00 avg60=3.55 avg300=3.81 total=383376616505
full avg10=0.00 avg60=1.92 avg300=1.95 total=337964041069
```

### 块设备（非 loop；loop0–loop31 共 31 个 loop 设备，ROTA 均为 0，略）
| 名称 | 大小 | ROTA | 型号 |
|---|---|---|---|
| sda | 5.5T | 1 | TOSHIBA HDWG760UZSVA |
| zram0 | 30.2G | 0 | （空） |
| nvme1n1 | 931.5G | 0 | CT1000P5PSSD8 |
| nvme0n1 | 1.8T | 0 | CT2000P3PSSD8 |

### 文件系统
| 设备 | 类型 | 总量 | 已用 | 可用 | 使用率 | 挂载点 |
|---|---|---|---|---|---|---|
| /dev/nvme0n1p2 | ext4 | 1.8T | 1.6T | 160G | 91% | / |
| efivarfs | efivarfs | 128K | 24K | 100K | 20% | /sys/firmware/efi/efivars |
| /dev/nvme0n1p1 | vfat | 511M | 6.1M | 505M | 2% | /boot/efi |
| /dev/sda1 | ext4 | 5.5T | 5.4T | 35G | 100% | /home |
| /dev/nvme1n1p1 | ext4 | 916G | 589G | 318G | 65% | /mnt/p5plus |

- home：`HOME=/home/thsxw`，所在文件系统 `/dev/sda1 ext4 5.5T 5.4T 35G 100% /home`
- home 用量：输出为 `3.2M	/home/thsxw`，其后一行 `du skipped/timeout`（原文照录）

### /mnt 目录
| 目录 | 所有者 | 权限 | 本账号可写 |
|---|---|---|---|
| /mnt/matterport3d | root | 755 | no |
| /mnt/nas | root | 755 | no |
| /mnt/newslab_nas | root | 755 | no |
| /mnt/p5plus | root | 1777 | yes |
| /mnt/toshiba | root | 755 | no |

### 网络
| 网卡 | speed | state | IPv4 |
|---|---|---|---|
| docker0 | 10000 | up | 172.17.0.1/16 |
| enp7s0 | 1000 | up | 10.4.42.133/24 |
| lo | （空） | unknown | 127.0.0.1/8 |
| tailscale0 | -1 | unknown | 输出中没有 |
| vcan0 | （空） | unknown | 输出中没有 |
| veth5963018 | 10000 | up | 输出中没有 |
| veth73212b3 | 10000 | up | 输出中没有 |
| vethf772413 | 10000 | up | 输出中没有 |

### 工具
- conda：输出中没有
- python3：`/usr/bin/python3`，`Python 3.10.12`
- nvcc：输出中没有
- rsync：`/usr/bin/rsync`；sshfs：`/usr/bin/sshfs`；fusermount：`/usr/bin/fusermount`；tmux：`/usr/bin/tmux`；screen：`/usr/bin/screen`

### CPU 占用前列进程（原样）
```
USER         PID %CPU %MEM     ELAPSED COMMAND
aeon     2674409  127  0.0       00:01 python3
aeon     2403903  111  0.5  4-11:41:48 CarlaUE4-Linux-
aeon     2666298  105  0.1       00:02 python3
aeon     2667650 97.5  0.1       00:02 python3
aeon     2639256 93.0  0.1       00:06 python3
aeon     2678195 89.0  0.0       00:01 python3
aeon     2655017 84.5  0.0       00:04 python3
aeon     2678338 78.0  0.0       00:01 python3
aeon     2679441 75.0  0.3       00:01 rustc
aeon     2679173 73.0  0.0       00:01 python3
thsxw    2668325 56.0  0.0       00:02 desktop-launch
aeon     2857154 49.6  2.0       42:29 sccache
aeon     3504285 22.8  0.0  2-21:39:17 htop
aeon     1473501 19.9  0.1 85-09:26:28 gnome-shell
```

---

## 10.4.42.139（newslab-server139）

### 运行结果
- rc：0（`run_record.json`）
- `=== end` 结束标记：有（stdout 第 167 行；`completed_marker: true`）
- stderr：空（`10.4.42.139.stderr.txt` 0 字节）
- 本机时间（run_record）：start `2026-11-09T21:54:18+08:00`，end `2026-11-09T21:54:22+08:00`
- 服务器输出时间：`2026-11-09T21:51:38+08:00`；`up 91 days, 11:13, 13 users`
- 系统：`Ubuntu 22.04.5 LTS`，内核 `6.8.0-136-generic`
- 账号：`uid=1000090(thsxw) gid=1000001(users) groups=1000001(users),1000004(wayside),1000006(undergraduate)`

### GPU
- 数量：1
- 型号：NVIDIA GeForce RTX 5090
- Driver Version：580.105.08；CUDA Version：13.0
- 显存已用/总量与利用率：GPU 0 `4 MiB / 32607 MiB`，`0 %`（P8，6W / 600W）
- nvidia-smi 进程表：`No running processes found`
- 计算进程：gpu_compute_apps 仅表头，无行；gpu_owner_of_compute_pids 为空。

### CPU / 内存 / 负载 / IO
- CPU：`32`；`Model name: AMD Ryzen 9 9950X 16-Core Processor`；`Thread(s) per core: 2`；`Socket(s): 1`
- 内存（原文）：

```
               total        used        free      shared  buff/cache   available
Mem:              60          10           8           0          41          49
Swap:             47          14          33
```

- loadavg：`14.75 42.62 53.72 4/4327 359076`
- IO pressure：

```
some avg10=41.64 avg60=47.32 avg300=66.45 total=1009287266898
full avg10=39.95 avg60=43.22 avg300=60.05 total=904944875851
```

### 块设备（非 loop；loop0–loop32 中列出 32 个 loop 设备，ROTA 均为 0，略）
| 名称 | 大小 | ROTA | 型号 |
|---|---|---|---|
| sda | 5.5T | 1 | WDC WD60PURZ-85ZUFY1 |
| sdb | 5.5T | 1 | WDC WD60PURZ-85ZUFY1 |
| zram0 | 16G | 0 | （空） |
| nvme0n1 | 1.8T | 0 | CT2000P3PSSD8 |

### 文件系统
| 设备 | 类型 | 总量 | 已用 | 可用 | 使用率 | 挂载点 |
|---|---|---|---|---|---|---|
| /dev/nvme0n1p2 | ext4 | 1.8T | 1.3T | 485G | 73% | / |
| efivarfs | efivarfs | 128K | 23K | 101K | 19% | /sys/firmware/efi/efivars |
| /dev/nvme0n1p1 | vfat | 511M | 6.1M | 505M | 2% | /boot/efi |
| /dev/sda1 | ext4 | 5.5T | 5.2T | 243G | 96% | /home |
| /dev/sdb1 | ext4 | 5.5T | 2.4T | 3.1T | 44% | /mnt/wd |

- home：`HOME=/home/thsxw`，所在文件系统 `/dev/sda1 ext4 5.5T 5.2T 243G 96% /home`
- home 用量：`3.1M	/home/thsxw`

### /mnt 目录
| 目录 | 所有者 | 权限 | 本账号可写 |
|---|---|---|---|
| /mnt/wd | root | 1777 | yes |

### 网络
| 网卡 | speed | state | IPv4 |
|---|---|---|---|
| docker0 | 10000 | up | 172.17.0.1/16 |
| enp7s0 | 1000 | up | 10.4.42.139/24 |
| lo | （空） | unknown | 127.0.0.1/8 |
| tailscale0 | -1 | unknown | 输出中没有 |
| tap0 | 10000 | down | 192.168.10.1/24 |
| veth8b754ff | 10000 | up | 输出中没有 |

### 工具
- conda：输出中没有
- python3：`/usr/bin/python3`，`Python 3.10.12`
- nvcc：`/usr/bin/nvcc`（版本：输出中没有）
- rsync：`/usr/bin/rsync`；sshfs：`/usr/bin/sshfs`；fusermount：`/usr/bin/fusermount`；tmux：`/usr/bin/tmux`；screen：`/usr/bin/screen`

### CPU 占用前列进程（原样）
```
USER         PID %CPU %MEM     ELAPSED COMMAND
aeon     1936391 98.7  0.1 59-09:54:40 FVP_BaseR_AEMv8
aeon     1176075 28.5  0.1 29-16:55:31 gnome-shell
aeon     4069881 27.4  1.6    02:57:06 sccache
thsxw     359004 26.0  0.0       00:03 user-session-he
allen08+ 3694900  6.2  0.0 78-20:01:30 gnome-shell
LeeMeng   271799  2.1  1.4       05:08 python
root      358378  1.9  0.1       00:42 apt-get
allan11+ 1425937  1.8  0.0 71-05:07:36 nvtop
thsxw     358993  1.6  0.0       00:03 systemd
tracg135 1781361  1.2  0.6  8-08:14:53 claude
allan11+    3726  0.9  0.0 91-10:52:36 gnome-shell
aeon      892046  0.9  0.6  3-12:40:56 claude
thsxw     359003  0.6  0.0       00:03 pulseaudio
aeon      891822  0.6  0.5  3-12:41:00 claude
```

---

## 10.4.42.241（newslab-server-241）

### 运行结果
- rc：0（`run_record.json`）
- `=== end` 结束标记：有（stdout 第 198 行；`completed_marker: true`）
- stderr：空（`10.4.42.241.stderr.txt` 0 字节）
- 本机时间（run_record）：start `2026-11-09T21:54:22+08:00`，end `2026-11-09T21:54:57+08:00`
- 服务器输出时间：`2026-11-09T21:54:23+08:00`；`up 53 days,  4:56, 10 users`
- 系统：`Ubuntu 22.04.5 LTS`，内核 `6.8.0-138-generic`
- 账号：`uid=1000090(thsxw) gid=1000001(users) groups=1000001(users),1000004(wayside),1000006(undergraduate)`

### GPU
- 数量：2
- 型号：NVIDIA GeForce RTX 5090（两张）
- 驱动/CUDA：nvidia-smi 头部原文为 `KMD Version: 610.57.04     CUDA UMD Version: 13.3`；gpu_query 的 driver_version 为 `610.57.04`
- 显存已用/总量与利用率：
  - GPU 0（Bus 00000000:02:00.0）：`9906 MiB / 32607 MiB`，`99 %`（P1，580W / 600W，60% 风扇，70C）
  - GPU 1（Bus 00000000:04:00.0）：`19 MiB / 32607 MiB`，`0 %`（P8，21W / 600W）
- nvidia-smi 进程表：GPU 0 有 Xorg（G，4MiB）+ 9 个 C 进程；GPU 1 仅 Xorg（PID 1698，G，4MiB）。
- 计算进程（gpu_compute_apps，全部为 GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f；用户取自 gpu_owner_of_compute_pids，ps 截断原样）：

| PID | 进程名 | 显存 | 用户 | ELAPSED |
|---|---|---|---|---|
| 3146344 | /mnt/evo/waynecheng191/env/WC/bin/python | 4876 MiB | waynech+ | 18:42 |
| 3979968 | /home/user/hw4-work/.venv/bin/python | 620 MiB | tracg135 | 00:05 |
| 3979962 | /home/user/hw4-work/.venv/bin/python | 620 MiB | tracg135 | 00:05 |
| 3979959 | /home/user/hw4-work/.venv/bin/python | 620 MiB | tracg135 | 00:05 |
| 3979965 | /home/user/hw4-work/.venv/bin/python | 620 MiB | tracg135 | 00:05 |
| 3979966 | /home/user/hw4-work/.venv/bin/python | 620 MiB | tracg135 | 00:05 |
| 3979963 | /home/user/hw4-work/.venv/bin/python | 620 MiB | tracg135 | 00:05 |
| 3979967 | /home/user/hw4-work/.venv/bin/python | 620 MiB | tracg135 | 00:05 |
| 3979964 | /home/user/hw4-work/.venv/bin/python | 620 MiB | tracg135 | 00:05 |

- GPU 1 上的计算进程：gpu_compute_apps 中没有 GPU 1 的行。（gpu_compute_apps 不含 GPU 1 的 UUID，故 GPU 1 的 UUID 输出中没有。）

### CPU / 内存 / 负载 / IO
- CPU：`24`；`Model name: Intel(R) Core(TM) Ultra 7 270K Plus`；`Thread(s) per core: 1`；`Socket(s): 24`（原文照录）
- 内存（原文）：

```
               total        used        free      shared  buff/cache   available
Mem:             125          53          14           2          56          67
Swap:              0           0           0
```

- loadavg：`7.28 19.58 35.05 10/2480 3980166`
- IO pressure：

```
some avg10=45.03 avg60=45.65 avg300=39.64 total=883272525466
full avg10=36.45 avg60=39.98 avg300=29.69 total=583478622371
```

### 块设备（非 loop；loop0–loop26 共 27 个 loop 设备，ROTA 均为 0，略）
| 名称 | 大小 | ROTA | 型号 |
|---|---|---|---|
| sda | 5.5T | 1 | TOSHIBA HDWG760UZSVA |
| sdb | 7.3T | 1 | ST8000VN002-2ZM188 |
| nvme0n1 | 1.8T | 0 | CT2000T710SSD8 |
| nvme1n1 | 1.8T | 0 | Samsung SSD 970 EVO Plus 2TB |

### 文件系统
| 设备 | 类型 | 总量 | 已用 | 可用 | 使用率 | 挂载点 |
|---|---|---|---|---|---|---|
| /dev/nvme0n1p2 | ext4 | 1.8T | 728G | 1013G | 42% | / |
| efivarfs | efivarfs | 256K | 197K | 55K | 79% | /sys/firmware/efi/efivars |
| /dev/nvme0n1p1 | vfat | 476M | 6.1M | 469M | 2% | /boot/efi |
| /dev/nvme1n1p1 | ext4 | 1.8T | 1.2T | 664G | 64% | /mnt/evo |
| /dev/sdb1 | ext4 | 7.3T | 3.1T | 4.2T | 43% | /home |
| /dev/sda1 | ext4 | 5.5T | 2.5T | 2.9T | 47% | /mnt/toshiba |

- home：`HOME=/home/thsxw`，所在文件系统 `/dev/sdb1 ext4 7.3T 3.1T 4.2T 43% /home`
- home 用量：`9.6G	/home/thsxw`

### /mnt 目录
| 目录 | 所有者 | 权限 | 本账号可写 |
|---|---|---|---|
| /mnt/evo | root | 1777 | yes |
| /mnt/old241home | root | 755 | no |
| /mnt/toshiba | root | 755 | no |

### 网络
| 网卡 | speed | state | IPv4 |
|---|---|---|---|
| docker0 | 10000 | up | 172.17.0.1/16 |
| enp129s0 | 1000 | up | 10.4.42.241/24 |
| lo | （空） | unknown | 127.0.0.1/8 |
| veth1f3af65 | 10000 | up | 输出中没有 |
| vethb651063 | 10000 | up | 输出中没有 |
| wlp131s0f0 | （空） | down | 输出中没有 |

### 工具
- conda：python_conda 节有一行 `/home/thsxw/miniconda3`（conda 可执行文件路径与版本：输出中没有）
- python3：`/usr/bin/python3`，`Python 3.10.12`
- nvcc：`/usr/bin/nvcc`（版本：输出中没有）
- rsync：`/usr/bin/rsync`；sshfs：`/usr/bin/sshfs`；fusermount：`/usr/bin/fusermount`；tmux：`/usr/bin/tmux`；screen：`/usr/bin/screen`

### CPU 占用前列进程（原样）
```
USER         PID %CPU %MEM     ELAPSED COMMAND
waynech+ 3146344  181  9.5       19:16 python
tracg135 3979959 94.2  1.9       00:39 python
tracg135 3979963 94.1  1.9       00:39 python
tracg135 3979964 94.0  1.9       00:39 python
tracg135 3979962 93.9  1.9       00:39 python
tracg135 3979966 82.5  1.9       00:39 python
tracg135 3979968 78.4  1.9       00:39 python
tracg135 3979967 76.5  1.9       00:39 python
tracg135 3979965 71.1  1.9       00:39 python
aeon     3538702 50.2  1.0    01:24:26 sccache
aeon     3508069 14.1  0.2 26-09:48:52 gnome-shell
1001     2939400  4.0  0.0       23:17 sccache
root         192  3.2  0.0 53-04:56:49 kcompactd0
allan11+ 3566786  2.8  0.0  7-04:44:24 nvtop
```

---

## 三台对照表

说明："可写的最大数据盘"只取 mnt_dirs 节中 `writable_by_me=yes` 的目录（ROTA 按挂载设备名对应 disks 节）；home 所在文件系统另列一栏，其可写性不在 mnt_dirs 检查范围内。所有值为单次快照（各台采集时刻见上文）。内存为 free 输出 total / available，未标单位。网卡速度为 IPv4 为 10.4.42.x 的网卡的 speed 原值。

| 主机 | GPU 数 | GPU 计算进程数 / 已用显存 | 可写的最大数据盘（挂载点, 类型, 可用, ROTA） | home 文件系统（可用, 使用率, ROTA） | 内存 total / available | 网卡速度 |
|---|---|---|---|---|---|---|
| 10.4.42.133 newslab-server133 | 1 | 2（均为 aeon）/ GPU0 4111 MiB of 32607，0 % | /mnt/p5plus, ext4, 318G, 0（nvme1n1 CT1000P5PSSD8） | /dev/sda1 /home: 35G, 100%, 1 | 60 / 37 | enp7s0 1000 |
| 10.4.42.139 newslab-server139 | 1 | 0 / GPU0 4 MiB of 32607，0 % | /mnt/wd, ext4, 3.1T, 1（sdb WDC WD60PURZ-85ZUFY1） | /dev/sda1 /home: 243G, 96%, 1 | 60 / 49 | enp7s0 1000 |
| 10.4.42.241 newslab-server-241 | 2 | GPU0：9（waynech+ 1，tracg135 8）/ 9906 MiB，99 %；GPU1：0 / 19 MiB，0 % | /mnt/evo, ext4, 664G, 0（nvme1n1 Samsung SSD 970 EVO Plus 2TB） | /dev/sdb1 /home: 4.2T, 43%, 1 | 125 / 67（Swap 0） | enp129s0 1000 |
