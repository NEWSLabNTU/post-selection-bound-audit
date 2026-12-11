# REPORT_CL118：243 → 139 训练数据与环境传输

## 执行前核对

- PROMPT `PROMPT_CL118_transfer_243_to_139.md` SHA256 实测：`e21af601859d72824e38b0e35ae04d62b3414873dcbac6d5186fc85a30774552`（与批准消息一致）
- 用户批准语句：「批准 CL118：243→139 数据与环境传输（启动）」
- 绑定文件 SHA256 实测（均与 PROMPT 一致）：
  - `tool\launch_139.sh`：`8287a525d8fc2e0642cd9204dc3ed301517dc36299092594ccb4de04d103dc68`
  - `tool\status_139.sh`：`d09d273f691a774885b9df0a6d02e3dde88db62b58d21168f1227db6a2f748c0`
  - `tool\run_cl118.py`：`c4881d3825bcef1d0c8195acfec39cefcdcbb1d05563cfeeafeefd695a837339`
  - `tool\expected_h5.sha256`：`5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db`
- 执行方未修改 `tool\` 下任何文件。
- 用户在本会话中确认步骤 0 三项：VPN 已连接；CL116 停止已完成；139 拉取密钥已配好并验证。
  - CL116 停止的实测依据：`cl116_transfer_243_to_241\REPORT_CL116.md`（`5e92a9e8ef72e49a1b63bb1d0b222be0253e7bcc1d56dbfcde3ec5839227120b`）"停止（改向 139）"一节，`STATUS=STOPPED_BY_USER`，进程组 1115032 无残余进程。
- 运行前 `evidence\launch\` 不存在（`Test-Path` = False）；`ssh` = `C:\Windows\System32\OpenSSH\ssh.exe`，`python` = `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`。

---

## 启动

- 命令：`python tool\run_cl118.py launch`，运行一次。
- runner 终端输出原文：

```
10.4.42.139 launch: rc=0 end_marker=True
```

  进程退出码：0。
- SSH 连接：1 次（对 10.4.42.139，由 runner 发起）。无重试。

### rc 与结束标记
- rc：0（`evidence\launch\run_record.json`）
- 结束标记：有（stdout 末行 `=== end`；`completed_marker: true`）
- stderr：空（`evidence\launch\stderr.txt` 0 字节）
- 本机时间（run_record）：start `2026-11-10T00:26:29+08:00`，end `2026-11-10T00:26:40+08:00`
- 服务器输出时间：`2026-11-10T00:23:48+08:00`（`newslab-server139`）
- `run_record.json` 中 `script_sha256` = `8287a525d8fc2e0642cd9204dc3ed301517dc36299092594ccb4de04d103dc68`

### GPU 摘要（原文）
```
index, memory.used [MiB], memory.total [MiB], utilization.gpu [%]
0, 2 MiB, 32607 MiB, 0 %
```

### 预检（原文）
```
Filesystem         1B-blocks          Used     Available Use% Mounted on
/dev/sdb1      5952693100544 2556067213312 3336597377024  44% /mnt/wd
avail=3336597377024 need=591000000000
243 reachable with key
```
- `STOP` 行：输出中没有（包括 `/mnt/wd/thsxw` 已存在类的 STOP）。

### 远端打印的两个文件 SHA256（原文）
```
5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db  /mnt/wd/thsxw/cl118_transfer/expected_h5.sha256
10ebc60373fad146474553696c1aac62e70a72f307c6004de2df13752bd332d3  /mnt/wd/thsxw/cl118_transfer/job.sh
```
- 远端 `expected_h5.sha256` 的 SHA256 与本机 `tool\expected_h5.sha256` 实测值相同（`5c3b7347…57db`）。
- `job.sh` 的 SHA256：本机无对应文件可比，只记录远端实测值。

### launched_pid
`launched_pid=1865359`

### 10 秒后的进程列表（原文）
```
1865359 1865359 1865359       00:10 Ss   bash /mnt/wd/thsxw/cl118_transfer/job.sh
1865371 1865359 1865359       00:10 S    rsync -a --partial --stats -e ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10 thsxw@10.4.42.243:/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/ /mnt/wd/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/
1865372 1865359 1865359       00:10 S    ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10 -l thsxw 10.4.42.243 rsync --server --sender -logDtpre.iLsfxCIvu . /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/
1865388 1865359 1865359       00:03 S    rsync -a --partial --stats -e ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10 thsxw@10.4.42.243:/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/ /mnt/wd/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/
```

### STATUS 与事件日志（原文）
```
RUNNING
2026-11-10T00:23:49+08:00 START pid=1865359
2026-11-10T00:23:49+08:00 BEGIN env/miniforge3/envs/unitraj_cu128
```

### 小结（只陈述实测）
- 预检全部通过（无 `STOP`），后台任务已启动：`launched_pid=1865359`；10 秒后 `job.sh` 与第一项（`env/miniforge3/envs/unitraj_cu128`）的 rsync 进程在列，`STATUS` 为 `RUNNING`。
- `/mnt/wd` 启动时 Available：3,336,597,377,024 字节。
- 后台任务在本次 SSH 断开后是否仍在运行：本次输出无法判断，需状态读取（须用户批准「批准 CL118 状态读取 #1」）。

---

## 状态读取 #1

### 批准与运行
- 用户批准语句：「批准 CL118 状态读取 #1」
- 运行前核对：`tool\run_cl118.py` `c4881d3825bcef1d0c8195acfec39cefcdcbb1d05563cfeeafeefd695a837339`、`tool\status_139.sh` `d09d273f691a774885b9df0a6d02e3dde88db62b58d21168f1227db6a2f748c0`（与 PROMPT 一致）；运行前 `evidence\` 下只有 `launch`。
- 命令：`python tool\run_cl118.py status 1`，运行一次。runner 终端输出原文：

```
10.4.42.139 status_01: rc=0 end_marker=True
```

  进程退出码：0。输出目录为 `evidence\status_01\`。
- SSH 连接：1 次（对 10.4.42.139，由 runner 发起）。无重试。
- rc：0；结束标记：有（`completed_marker: true`）；stderr：空（0 字节）。
- 本机时间（run_record）：start `2026-11-10T00:40:17+08:00`，end `2026-11-10T00:40:17+08:00`；服务器输出时间 `2026-11-10T00:37:36+08:00`。

### GPU（原文）
```
index, memory.used [MiB], memory.total [MiB], utilization.gpu [%]
0, 2 MiB, 32607 MiB, 0 %
gpu_uuid, pid, process_name, used_gpu_memory [MiB]
```
- 计算进程：无（表头之后没有行）。

### STATUS
```
RUNNING
```

### 事件日志（原文）
```
2026-11-10T00:23:49+08:00 START pid=1865359
2026-11-10T00:23:49+08:00 BEGIN env/miniforge3/envs/unitraj_cu128
```
- `END`／`VERIFY`／`STOP`／`DONE` 行：输出中没有。

### 进程列表（job_procs 原文）
```
1865359 1865359       13:47 Ss   bash /mnt/wd/thsxw/cl118_transfer/job.sh
1865371 1865359       13:47 S    rsync -a --partial --stats -e ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10 thsxw@10.4.42.243:/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/ /mnt/wd/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/
1865372 1865359       13:47 S    ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10 -l thsxw 10.4.42.243 rsync --server --sender -logDtpre.iLsfxCIvu . /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/
1865388 1865359       13:40 S    rsync -a --partial --stats -e ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10 thsxw@10.4.42.243:/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/ /mnt/wd/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/
```
- 与启动时的进程列表 PID 相同（1865359、1865371、1865372、1865388）。

### 当前项目录列表（current_item_listing 原文）
```
last_begin=env/miniforge3/envs/unitraj_cu128
total 44
drwxr-xr-x 11 thsxw users 4096 Oct 16 17:05 .
drwxr-xr-x  3 thsxw users 4096 Nov 10 00:23 ..
drwxr-xr-x  2 thsxw users 4096 Oct 16 19:40 bin
drwxr-xr-x  2 thsxw users 4096 Oct 16 17:05 compiler_compat
drwxr-xr-x  2 thsxw users 4096 Oct 16 17:22 conda-meta
drwxr-xr-x  3 thsxw users 4096 Oct 16 17:05 etc
drwxr-xr-x  9 thsxw users 4096 Oct 16 17:05 include
drwxr-xr-x 15 thsxw users 4096 Oct 16 17:05 lib
drwx------  2 thsxw users 4096 Nov 10 00:23 share
drwx------  2 thsxw users 4096 Nov 10 00:23 ssl
drwx------  2 thsxw users 4096 Nov 10 00:23 x86_64-conda-linux-gnu
```

### 已拷贝字节（dest_sizes 原文）
```
1140891084	/mnt/wd/thsxw/unitraj_av2_v1/env
```
- 20 个 `data/h5_trainorder/<根>` 的已拷贝字节：输出中没有（dest_sizes 只有 `env` 一行）。

### /mnt/wd 可用字节（wd_df 原文）
```
Filesystem         1B-blocks          Used     Available Use% Mounted on
/dev/sdb1      5952693100544 2557261336576 3335403253760  44% /mnt/wd
```
- Available：3,335,403,253,760 字节（启动预检时 3,336,597,377,024，差 1,194,123,264 字节）。

### rsync 日志末尾与 job 输出末尾
- `rsync_log_tail`：空（无错误行）。
- `job_out_tail`：空。

### verify
```
verify.txt not present
```

### 小结（只陈述实测）
- `STATUS=RUNNING`，`job.sh`（1865359）与 rsync 进程在列，ELAPSED 13:47；后台任务在启动 SSH 断开后仍在运行；未触发停止条件。
- 当前项仍为第一项 `env/miniforge3/envs/unitraj_cu128`，`/mnt/wd/thsxw/unitraj_av2_v1/env` 为 1,140,891,084 字节。