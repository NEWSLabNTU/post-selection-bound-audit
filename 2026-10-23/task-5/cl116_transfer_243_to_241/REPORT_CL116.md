# REPORT_CL116：243 → 241 训练数据与环境传输

## 执行前核对

- PROMPT `PROMPT_CL116_transfer_243_to_241.md` SHA256 实测：`91b89f44219d5d570175344670dcc0dc2373b33d65081580c421e447b3901eb0`（与批准消息一致）
- 绑定文件 SHA256 实测（均与 PROMPT 一致）：
  - `tool\launch_241.sh`：`23aabd6e44e501ce958bf30a8aa3cd2ed644cd1dca5a659f87855ad5a2c40b6a`
  - `tool\status_241.sh`：`c8c7cef4c57d1f511ecd10d64e2b128e2aaaf5ab38b7c8bf0792a277b7cabe34`
  - `tool\run_cl116.py`：`2934aa799cf151a8dc467841fc6b6748ed025601d7ce4c78917c3717f4448a8e`
  - `tool\expected_h5.sha256`：`5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db`
- 用户在本会话中确认：VPN 已连接。
- 运行前 `evidence\launch\` 不存在（`Test-Path` = False）；`ssh` = `C:\Windows\System32\OpenSSH\ssh.exe`，`python` = `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`。

---

## 启动

- 命令：`python tool\run_cl116.py launch`，运行一次。
- runner 终端输出原文：

```
10.4.42.241 launch: rc=0 end_marker=False
```

  进程退出码：0。
- SSH 连接：1 次（对 10.4.42.241，由 runner 发起）。无重试。

### rc 与结束标记
- rc：0（`evidence\launch\run_record.json`）
- 结束标记：**无**（`completed_marker: false`）
- stderr：空（`evidence\launch\stderr.txt` 0 字节）
- 本机时间（run_record）：start `2026-11-09T22:29:18+08:00`，end `2026-11-09T22:29:19+08:00`
- `run_record.json` 中 `script_sha256` = `23aabd6e44e501ce958bf30a8aa3cd2ed644cd1dca5a659f87855ad5a2c40b6a`

### stdout 全文（`evidence\launch\stdout.txt`，396 字节）
```
=== gpu (checked first)
index, memory.used [MiB], memory.total [MiB], utilization.gpu [%]
0, 29721 MiB, 32607 MiB, 99 %
1, 26268 MiB, 32607 MiB, 13 %
=== host
newslab-server-241
2026-11-09T22:29:18+08:00
=== precheck
Filesystem         1B-blocks          Used    Available Use% Mounted on
/dev/nvme1n1p1 1967846068224 1245553250304 702272065536  64% /mnt/evo
avail=702272065536 need=591000000000
```

### 按 PROMPT 步骤 2 逐项
| 项 | 实测 |
|---|---|
| rc 与结束标记 | rc 0；结束标记无 |
| GPU 摘要 | GPU 0：29721 MiB / 32607 MiB，99 %；GPU 1：26268 MiB / 32607 MiB，13 % |
| 预检 df | `/dev/nvme1n1p1 1967846068224 1245553250304 702272065536  64% /mnt/evo` |
| avail/need 行 | `avail=702272065536 need=591000000000` |
| `243 reachable` 行 | 输出中没有 |
| 远端打印的两个文件 SHA256 | 输出中没有 |
| `launched_pid` | 输出中没有 |
| 10 秒后的进程列表 | 输出中没有 |
| `STATUS` 与事件日志 | 输出中没有 |
| `STOP` 行 | 输出中没有 |

### 结论（只陈述实测）
- stdout 在 `avail=702272065536 need=591000000000` 一行之后结束，没有结束标记；SSH rc 为 0，整次连接本机计时约 1 秒。
- 触发 PROMPT 停止条件"启动输出……无结束标记"。已停止，未做任何后续连接。
- 241 上是否创建了 `/mnt/evo/thsxw/`、是否启动了后台任务：本次输出中没有相关内容，无法判断。

---

## 启动 r2

### 依据与执行前核对
- 补充 PROMPT `PROMPT_CL116_r2_launch_fix.md` SHA256 实测：`00d6659dfbe6686720c9cc16d3bf14d7466f110107909d0445d59bc186cfe2c5`（与批准消息一致）
- r2 绑定文件 SHA256 实测（均与 r2 PROMPT 一致）：
  - `tool_r2\launch_241.sh`：`bd639b4040a9d9cb3951c209f0d57a1e42a5fdff8caabb70ef7ffee9011e0565`
  - `tool_r2\status_241.sh`：`c8c7cef4c57d1f511ecd10d64e2b128e2aaaf5ab38b7c8bf0792a277b7cabe34`
  - `tool_r2\run_cl116.py`：`5317ed788255a49e410626a4059fecca7d79edfdb3f593d92e3f263dfbfda494`
  - `tool_r2\expected_h5.sha256`：`5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db`
- 执行方未修改 `tool\` 或 `tool_r2\` 下任何文件。
- 用户在本会话中确认：VPN 已连接。
- 运行前 `evidence\launch_02\` 不存在（`Test-Path` = False）。

### 运行
- 命令：`python tool_r2\run_cl116.py launch`，运行一次。
- runner 终端输出原文：

```
10.4.42.241 launch_02: rc=0 end_marker=True
```

  进程退出码：0。
- SSH 连接：1 次（对 10.4.42.241，由 runner 发起）。无重试。

### rc 与结束标记
- rc：0（`evidence\launch_02\run_record.json`）
- 结束标记：有（stdout 末行 `=== end`；`completed_marker: true`）
- stderr：空（`evidence\launch_02\stderr.txt` 0 字节）
- 本机时间（run_record）：start `2026-11-09T22:33:39+08:00`，end `2026-11-09T22:33:52+08:00`
- `run_record.json` 中 `script_sha256` = `bd639b4040a9d9cb3951c209f0d57a1e42a5fdff8caabb70ef7ffee9011e0565`

### GPU 摘要（原文）
```
index, memory.used [MiB], memory.total [MiB], utilization.gpu [%]
0, 24796 MiB, 32607 MiB, 0 %
1, 24795 MiB, 32607 MiB, 0 %
```
- 服务器输出时间：`2026-11-09T22:33:40+08:00`（`newslab-server-241`）

### 预检输出（原文）
```
Filesystem         1B-blocks          Used    Available Use% Mounted on
/dev/nvme1n1p1 1967846068224 1247008403456 700816912384  65% /mnt/evo
avail=700816912384 need=591000000000
243 reachable with key
```
- `STOP` 行：输出中没有（包括 `/mnt/evo/thsxw already exists`）。

### 远端打印的两个文件 SHA256（原文）
```
5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db  /mnt/evo/thsxw/cl116_transfer/expected_h5.sha256
f10ef03db32c21a96c5e865686ac5d891403d120bf8ec231f69fe7b1d1964220  /mnt/evo/thsxw/cl116_transfer/job.sh
```
- 远端 `expected_h5.sha256` 的 SHA256 与本机 `tool_r2\expected_h5.sha256` 实测值相同（`5c3b7347…57db`）。
- `job.sh` 的 SHA256：本机无对应文件可比，只记录远端实测值。

### launched_pid
`launched_pid=1115032`

### 10 秒后的进程列表（原文）
```
1115032 1115032 1115032       00:10 Ss   bash /mnt/evo/thsxw/cl116_transfer/job.sh
1115040 1115032 1115032       00:10 S    rsync -a --partial --stats -e ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10 thsxw@10.4.42.243:/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/ /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/
1115041 1115032 1115032       00:10 S    ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10 -l thsxw 10.4.42.243 rsync --server --sender -logDtpre.iLsfxCIvu . /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/
1125422 1115032 1115032       00:00 S    rsync -a --partial --stats -e ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10 thsxw@10.4.42.243:/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/ /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/
```

### STATUS 与事件日志（原文）
```
RUNNING
2026-11-09T22:33:42+08:00 START pid=1115032
2026-11-09T22:33:42+08:00 BEGIN env/miniforge3/envs/unitraj_cu128
```

### 小结（只陈述实测）
- 预检全部通过（无 `STOP`），后台任务已启动：`launched_pid=1115032`；10 秒后 `job.sh` 与第一项（`env/miniforge3/envs/unitraj_cu128`）的 rsync 进程在列，`STATUS` 为 `RUNNING`。
- 后台任务在本次 SSH 断开后是否仍在运行：本次输出无法判断，需状态读取（须用户批准「批准 CL116 状态读取 #1」）。
---

## 状态读取 #1

### 批准与运行
- 用户批准语句：「批准 CL116 状态读取 #1」
- 运行前核对：`tool_r2\run_cl116.py` `5317ed788255a49e410626a4059fecca7d79edfdb3f593d92e3f263dfbfda494`、`tool_r2\status_241.sh` `c8c7cef4c57d1f511ecd10d64e2b128e2aaaf5ab38b7c8bf0792a277b7cabe34`（与 r2 PROMPT 一致）；运行前 `evidence\status_1\` 不存在。
- 命令：`python tool_r2\run_cl116.py status 1`，运行一次。runner 终端输出原文：

```
10.4.42.241 status_01: rc=0 end_marker=True
```

  进程退出码：0。输出目录为 `evidence\status_01\`。
- SSH 连接：1 次（对 10.4.42.241，由 runner 发起）。无重试。
- rc：0；结束标记：有（`completed_marker: true`）；stderr：空（0 字节）。
- 本机时间（run_record）：start `2026-11-09T22:49:02+08:00`，end `2026-11-09T22:49:04+08:00`；服务器输出时间 `2026-11-09T22:49:03+08:00`。

### GPU（原文）
```
index, memory.used [MiB], memory.total [MiB], utilization.gpu [%]
0, 4190 MiB, 32607 MiB, 99 %
1, 7355 MiB, 32607 MiB, 0 %
```
计算进程：GPU 0（`GPU-0b2c709a-…`）1 个，`/mnt/evo/waynecheng191/env/WC/bin/python` 4162 MiB；GPU 1（`GPU-3eb3c46a-…`）10 个，均为 `/home/user/hw4-work/.venv/bin/python`（950 MiB × 1，792 MiB × 9）。完整原文见 `evidence\status_01\stdout.txt`。

### STATUS
```
RUNNING
```

### 事件日志（原文）
```
2026-11-09T22:33:42+08:00 START pid=1115032
2026-11-09T22:33:42+08:00 BEGIN env/miniforge3/envs/unitraj_cu128
```
- `END`／`VERIFY`／`STOP`／`DONE` 行：输出中没有。

### 进程列表（job_procs 原文）
```
1115032 1115032       15:21 Ss   bash /mnt/evo/thsxw/cl116_transfer/job.sh
1115040 1115032       15:21 S    rsync -a --partial --stats -e ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10 thsxw@10.4.42.243:/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/ /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/
1115041 1115032       15:21 S    ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10 -l thsxw 10.4.42.243 rsync --server --sender -logDtpre.iLsfxCIvu . /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/
1125422 1115032       15:11 S    rsync -a --partial --stats -e ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10 thsxw@10.4.42.243:/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/ /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/
```
- 与启动 r2 时的进程列表 PID 相同（1115032、1115040、1115041、1125422）。

### 当前项目录列表（current_item_listing 原文）
```
last_begin=env/miniforge3/envs/unitraj_cu128
total 44
drwxr-xr-x 11 thsxw users 4096 Oct 16 17:05 .
drwxr-xr-x  3 thsxw users 4096 Nov  9 22:33 ..
drwxr-xr-x  2 thsxw users 4096 Oct 16 19:40 bin
drwxr-xr-x  2 thsxw users 4096 Oct 16 17:05 compiler_compat
drwxr-xr-x  2 thsxw users 4096 Oct 16 17:22 conda-meta
drwxr-xr-x  3 thsxw users 4096 Oct 16 17:05 etc
drwxr-xr-x  9 thsxw users 4096 Oct 16 17:05 include
drwxr-xr-x 15 thsxw users 4096 Oct 16 17:05 lib
drwx------  2 thsxw users 4096 Nov  9 22:33 share
drwx------  2 thsxw users 4096 Nov  9 22:33 ssl
drwx------  2 thsxw users 4096 Nov  9 22:33 x86_64-conda-linux-gnu
```

### 已拷贝字节（dest_sizes 原文）
```
998471865	/mnt/evo/thsxw/unitraj_av2_v1/env
```
- 20 个 `data/h5_trainorder/<根>` 的已拷贝字节：输出中没有（dest_sizes 只有 `env` 一行）。

### /mnt/evo 可用字节（evo_df 原文）
```
Filesystem         1B-blocks          Used    Available Use% Mounted on
/dev/nvme1n1p1 1967846068224 1313264500736 634560815104  68% /mnt/evo
```
- Available：634,560,815,104 字节。

### rsync 日志末尾与 job 输出末尾
- `rsync_log_tail`：空（无错误行）。
- `job_out_tail`：空。

### verify
```
verify.txt not present
```

### 小结（只陈述实测）
- `STATUS=RUNNING`，`job.sh`（1115032）与 rsync 进程在列，ELAPSED 15:21；未触发停止条件。
- 当前项仍为第一项 `env/miniforge3/envs/unitraj_cu128`，`/mnt/evo/thsxw/unitraj_av2_v1/env` 为 998,471,865 字节。
- 本机算术：`/mnt/evo` Available 从启动 r2 预检时的 700,816,912,384 降到 634,560,815,104，差 66,256,097,280 字节；同期 `env` 目标目录为 998,471,865 字节。
---

## 状态读取 #2

### 批准与运行
- 用户批准语句：「批准 CL116 状态读取 #2」
- 运行前核对：`tool_r2\run_cl116.py` `5317ed788255a49e410626a4059fecca7d79edfdb3f593d92e3f263dfbfda494`、`tool_r2\status_241.sh` `c8c7cef4c57d1f511ecd10d64e2b128e2aaaf5ab38b7c8bf0792a277b7cabe34`（与 r2 PROMPT 一致）；运行前 `evidence\status_02\` 不存在。
- 命令：`python tool_r2\run_cl116.py status 2`，运行一次。runner 终端输出原文：

```
10.4.42.241 status_02: rc=0 end_marker=True
```

  进程退出码：0。
- SSH 连接：1 次（对 10.4.42.241，由 runner 发起）。无重试。
- rc：0；结束标记：有（`completed_marker: true`）；stderr：空（0 字节）。
- 本机时间（run_record）：start `2026-11-09T23:20:47+08:00`，end `2026-11-09T23:20:49+08:00`；服务器输出时间 `2026-11-09T23:20:48+08:00`。

### GPU（原文）
```
index, memory.used [MiB], memory.total [MiB], utilization.gpu [%]
0, 2092 MiB, 32607 MiB, 16 %
1, 13472 MiB, 32607 MiB, 99 %
```
计算进程：GPU 0（`GPU-0b2c709a-…`）1 个，`/mnt/evo/waynecheng191/env/WC/bin/python` 2064 MiB；GPU 1（`GPU-3eb3c46a-…`）8 个，均为 `/home/user/hw4-work/.venv/bin/python`，各 1676 MiB。完整原文见 `evidence\status_02\stdout.txt`。

### STATUS
```
RUNNING
```

### 事件日志（原文）
```
2026-11-09T22:33:42+08:00 START pid=1115032
2026-11-09T22:33:42+08:00 BEGIN env/miniforge3/envs/unitraj_cu128
```
- `END`／`VERIFY`／`STOP`／`DONE` 行：输出中没有。

### 进程列表（job_procs 原文）
```
1115032 1115032       47:06 Ss   bash /mnt/evo/thsxw/cl116_transfer/job.sh
1115040 1115032       47:06 S    rsync -a --partial --stats -e ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10 thsxw@10.4.42.243:/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/ /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/
1115041 1115032       47:06 S    ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10 -l thsxw 10.4.42.243 rsync --server --sender -logDtpre.iLsfxCIvu . /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/
1125422 1115032       46:56 S    rsync -a --partial --stats -e ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10 thsxw@10.4.42.243:/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/ /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/
```
- PID 与启动 r2、状态读取 #1 相同。

### 当前项目录列表（current_item_listing 原文）
```
last_begin=env/miniforge3/envs/unitraj_cu128
total 44
drwxr-xr-x 11 thsxw users 4096 Oct 16 17:05 .
drwxr-xr-x  3 thsxw users 4096 Nov  9 22:33 ..
drwxr-xr-x  2 thsxw users 4096 Oct 16 19:40 bin
drwxr-xr-x  2 thsxw users 4096 Oct 16 17:05 compiler_compat
drwxr-xr-x  2 thsxw users 4096 Oct 16 17:22 conda-meta
drwxr-xr-x  3 thsxw users 4096 Oct 16 17:05 etc
drwxr-xr-x  9 thsxw users 4096 Oct 16 17:05 include
drwxr-xr-x 15 thsxw users 4096 Oct 16 17:05 lib
drwx------  2 thsxw users 4096 Nov  9 22:33 share
drwx------  2 thsxw users 4096 Nov  9 22:33 ssl
drwx------  2 thsxw users 4096 Nov  9 22:33 x86_64-conda-linux-gnu
```
- 与状态读取 #1 的列表逐行相同。

### 已拷贝字节（dest_sizes 原文）
```
6481296012	/mnt/evo/thsxw/unitraj_av2_v1/env
```
- 20 个 `data/h5_trainorder/<根>` 的已拷贝字节：输出中没有（dest_sizes 只有 `env` 一行）。

### /mnt/evo 可用字节（evo_df 原文）
```
Filesystem         1B-blocks          Used    Available Use% Mounted on
/dev/nvme1n1p1 1967846068224 1330942623744 616882692096  69% /mnt/evo
```
- Available：616,882,692,096 字节。

### rsync 日志末尾与 job 输出末尾
- `rsync_log_tail`：空（无错误行）。
- `job_out_tail`：空。

### verify
```
verify.txt not present
```

### 小结（只陈述实测与本机算术，不估算剩余时间）
- `STATUS=RUNNING`，`job.sh`（1115032）与 rsync 进程在列，ELAPSED 47:06；未触发停止条件。
- 当前项仍为第一项 `env/miniforge3/envs/unitraj_cu128`。
- `env` 目标目录：#1 时 998,471,865 字节 → #2 时 6,481,296,012 字节，差 5,482,824,147 字节（服务器时间 22:49:03 → 23:20:48）。
- `/mnt/evo` Available：启动 r2 预检 700,816,912,384 → #1 634,560,815,104 → #2 616,882,692,096；自启动起共减少 83,934,220,288 字节，同期 `env` 目标目录为 6,481,296,012 字节。
- 本机算术：#2 的 Available 616,882,692,096 − 20 个根目录 apparent 合计 481,355,460,738（CL115 实测）= 135,527,231,358 字节。
---

## 低空间保护

### 依据与执行前核对
- 补充 PROMPT `PROMPT_CL116_guard.md` SHA256 实测：`6b710b5ed1baf578c4616bba79a3786d4071adf0f326040395fb31e039692a60`（与批准消息一致）
- 用户批准语句：「批准 CL116 低空间保护（阈值 50 GB）」
- 绑定文件 SHA256 实测（均与 guard PROMPT 一致）：
  - `tool_guard\guard_install_241.sh`：`2d0b5bfde90c8a6085266f2b419b29e74cbc5748fc49ce6edec9adf853fb2aad`
  - `tool_guard\run_guard.py`：`d9422aadb092dc9440abe5422e83ab7f95bd903018857bc39e8f85380a3d1161`
- 执行方未修改 `tool\`、`tool_r2\`、`tool_guard\` 下任何文件。
- 用户在本会话中确认：VPN 已连接。
- 运行前 `evidence\guard\` 不存在（`Test-Path` = False）。

### 运行
- 命令：`python tool_guard\run_guard.py guard`，运行一次。runner 终端输出原文：

```
10.4.42.241 guard: rc=0 end_marker=True
```

  进程退出码：0。
- SSH 连接：1 次（对 10.4.42.241，由 runner 发起）。无重试。

### rc 与结束标记
- rc：0（`evidence\guard\run_record.json`）
- 结束标记：有（stdout 末行 `=== end`；`completed_marker: true`）
- stderr：空（`evidence\guard\stderr.txt` 0 字节）
- 本机时间（run_record）：start `2026-11-09T23:46:09+08:00`，end `2026-11-09T23:46:13+08:00`；服务器输出时间 `2026-11-09T23:46:09+08:00`
- `run_record.json` 中 `script_sha256` = `2d0b5bfde90c8a6085266f2b419b29e74cbc5748fc49ce6edec9adf853fb2aad`

### GPU 摘要（原文）
```
index, memory.used [MiB], memory.total [MiB], utilization.gpu [%]
0, 7471 MiB, 32607 MiB, 99 %
1, 7712 MiB, 32607 MiB, 99 %
```

### 预检输出（原文）
```
job: 1000090 1115032 bash /mnt/evo/thsxw/cl116_transfer/job.sh
status=RUNNING
Filesystem         1B-blocks          Used    Available Use% Mounted on
/dev/nvme1n1p1 1967846068224 1386100011008 561725304832  72% /mnt/evo
```
- `STOP` 行：输出中没有。

### 远端打印的 guard.sh SHA256（原文）
```
b4535541b5e5d1717b411f8770aa97f2043c9212b8968c0a9d4583b99e883116  /mnt/evo/thsxw/cl116_transfer/guard.sh
```
- 本机无对应文件可比，只记录远端实测值。

### guard_pid
`guard_pid=4126566`

### 进程列表（原文）
```
1115032 1115032    01:12:31 Ss   bash /mnt/evo/thsxw/cl116_transfer/job.sh
4126566 4126566       00:03 Ss   bash /mnt/evo/thsxw/cl116_transfer/guard.sh
```

### 事件日志末尾（原文）
```
2026-11-09T23:42:34+08:00 BEGIN data/h5_trainorder/train-s02-batch-0001-autobot-full
2026-11-09T23:46:09+08:00 GUARD start pid=4126566 thresh=50000000000
2026-11-09T23:46:09+08:00 GUARD ok avail=561725300736
```

### 小结（只陈述实测与本机算术）
- 预检通过（无 `STOP`）；`guard.sh` 已后台启动，`guard_pid=4126566`，阈值 `thresh=50000000000`；3 秒后 `job.sh`（1115032，ELAPSED 01:12:31）与 `guard.sh`（4126566）均在列。
- 传输任务 `STATUS=RUNNING`；事件日志末尾最近一项 `BEGIN` 为 `data/h5_trainorder/train-s02-batch-0001-autobot-full`（23:42:34）。末尾只含 3 行，此前各项的 `END` 行：本次输出中没有。
- `/mnt/evo` Available：状态读取 #2 的 616,882,692,096 → 本次 561,725,304,832，差 55,157,387,264 字节（服务器时间 23:20:48 → 23:46:09）。
- 保护尚未发出任何信号（事件日志中无暂停记录）。保护之后的状态须经状态读取（每次单独批准）查看。
---

## 状态读取 #3

### 批准与运行
- 用户批准语句：「批准 CL116 状态读取 #3」
- 运行前核对：`tool_r2\run_cl116.py` `5317ed788255a49e410626a4059fecca7d79edfdb3f593d92e3f263dfbfda494`、`tool_r2\status_241.sh` `c8c7cef4c57d1f511ecd10d64e2b128e2aaaf5ab38b7c8bf0792a277b7cabe34`（与 r2 PROMPT 一致）；运行前 `evidence\status_03\` 不存在。
- 命令：`python tool_r2\run_cl116.py status 3`，运行一次。runner 终端输出原文：

```
10.4.42.241 status_03: rc=0 end_marker=True
```

  进程退出码：0。
- SSH 连接：1 次（对 10.4.42.241，由 runner 发起）。无重试。
- rc：0；结束标记：有（`completed_marker: true`）；stderr：空（0 字节）。
- 本机时间（run_record）：start `2026-11-10T00:05:24+08:00`，end `2026-11-10T00:05:26+08:00`；服务器输出时间 `2026-11-10T00:05:25+08:00`。

### GPU（原文）
```
index, memory.used [MiB], memory.total [MiB], utilization.gpu [%]
0, 6842 MiB, 32607 MiB, 99 %
1, 19 MiB, 32607 MiB, 0 %
gpu_uuid, pid, process_name, used_gpu_memory [MiB]
GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 3391671, /mnt/evo/waynecheng191/env/WC/bin/python, 6814 MiB
```
- GPU 1（`GPU-3eb3c46a-…`）的计算进程：输出中没有。

### STATUS
```
RUNNING
```

### 事件日志（原文，全部）
```
2026-11-09T22:33:42+08:00 START pid=1115032
2026-11-09T22:33:42+08:00 BEGIN env/miniforge3/envs/unitraj_cu128
2026-11-09T23:38:53+08:00 END env/miniforge3/envs/unitraj_cu128 rc=0
2026-11-09T23:38:53+08:00 BEGIN repos/MetaDrive
2026-11-09T23:40:16+08:00 END repos/MetaDrive rc=0
2026-11-09T23:40:16+08:00 BEGIN repos/ScenarioNet
2026-11-09T23:40:37+08:00 END repos/ScenarioNet rc=0
2026-11-09T23:40:37+08:00 BEGIN isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
2026-11-09T23:42:00+08:00 END isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch rc=0
2026-11-09T23:42:00+08:00 BEGIN code/task_CL107_formal_v3
2026-11-09T23:42:34+08:00 END code/task_CL107_formal_v3 rc=0
2026-11-09T23:42:34+08:00 BEGIN data/h5_trainorder/train-s02-batch-0001-autobot-full
2026-11-09T23:46:09+08:00 GUARD start pid=4126566 thresh=50000000000
2026-11-09T23:46:09+08:00 GUARD ok avail=561725300736
2026-11-09T23:50:12+08:00 END data/h5_trainorder/train-s02-batch-0001-autobot-full rc=0
2026-11-09T23:50:12+08:00 BEGIN data/h5_trainorder/train-s02-batch-0002-autobot-full
```
- `END` 且 `rc=0`：6 项（5 个小件 + `train-s02-batch-0001-autobot-full`）。
- `VERIFY`／`STOP`／`DONE` 行：输出中没有。暂停记录（`PAUSED_LOW_SPACE`）：输出中没有。

### 进程列表（job_procs 原文）
```
  10980 1115032       15:13 S    rsync -a --partial --stats -e ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10 thsxw@10.4.42.243:/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full/ /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full/
  10981 1115032       15:13 S    ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10 -l thsxw 10.4.42.243 rsync --server --sender -logDtpre.iLsfxCIvu . /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full/
  10989 1115032       15:13 S    rsync -a --partial --stats -e ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10 thsxw@10.4.42.243:/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full/ /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full/
1115032 1115032    01:31:43 Ss   bash /mnt/evo/thsxw/cl116_transfer/job.sh
```
- `guard.sh`（PID 4126566）：本次 job_procs 中没有（所列进程的进程组号均为 1115032）；本次输出中关于保护的只有事件日志里 23:46:09 的两行 `GUARD`。

### 当前项目录列表（current_item_listing 原文）
```
last_begin=data/h5_trainorder/train-s02-batch-0002-autobot-full
total 9196556
drwxr-xr-x 2 thsxw users       4096 Nov  9 23:50 .
drwxr-xr-x 4 thsxw users       4096 Nov  9 23:50 ..
-rw------- 1 thsxw users 9417261056 Nov 10 00:05 .0.h5.M8f1Vh
```

### 已拷贝字节（dest_sizes 原文）
```
10756517963	/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full
9417527296	/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full
9157550339	/mnt/evo/thsxw/unitraj_av2_v1/env
251853328	/mnt/evo/thsxw/unitraj_av2_v1/repos
274733632	/mnt/evo/thsxw/unitraj_av2_v1/isolation
161557958	/mnt/evo/thsxw/unitraj_av2_v1/code
```

| 根目录 | 已拷贝字节（目标端） | CL115 源端 apparent 字节 | 状态（事件日志） |
|---|---:|---:|---|
| train-s02-batch-0001-autobot-full | 10,756,517,963 | 10,756,517,963 | END rc=0 |
| train-s02-batch-0002-autobot-full | 9,417,527,296 | 25,432,609,735 | 进行中（`.0.h5.M8f1Vh` 9,417,261,056） |
| 其余 18 个根目录 | 输出中没有 | — | 未开始 |

- 本机算术：dest_sizes 六行合计 30,019,740,516 字节。

### /mnt/evo 可用字节（evo_df 原文）
```
Filesystem         1B-blocks          Used    Available Use% Mounted on
/dev/nvme1n1p1 1967846068224 1403149176832 544676139008  73% /mnt/evo
```
- Available：544,676,139,008 字节。

### rsync 日志末尾
- 错误行：无。
- 末段为 `train-s02-batch-0001-autobot-full` 的统计（原文节选）：

```
Number of files: 3 (reg: 2, dir: 1)
Number of created files: 2 (reg: 2)
Number of deleted files: 0
Number of regular files transferred: 2
Total file size: 10,756,513,867 bytes
Total transferred file size: 10,756,513,867 bytes
Literal data: 10,756,513,867 bytes
Matched data: 0 bytes
...
sent 65 bytes  received 10,759,140,159 bytes  23,517,246.39 bytes/sec
total size is 10,756,513,867  speedup is 1.00
```
  完整末尾原文见 `evidence\status_03\stdout.txt`。
- `job_out_tail`：空。

### verify
```
verify.txt not present
```

### 小结（只陈述实测与本机算术，不估算剩余时间）
- `STATUS=RUNNING`，`job.sh`（1115032，ELAPSED 01:31:43）与 0002 的 rsync 进程在列；未触发停止条件。
- 5 个小件与根目录 0001 已 `END rc=0`；0001 目标端字节与 CL115 源端 apparent 字节相同（10,756,517,963）；rsync 统计 `Total file size: 10,756,513,867` 与 CL115 文件清单 0.h5 + file_list.pkl 之和相同。
- 当前项为根目录 0002，部分文件 `.0.h5.M8f1Vh` 9,417,261,056 字节。
- `/mnt/evo` Available：保护安装时 561,725,304,832 → 本次 544,676,139,008，差 17,049,165,824 字节；自启动 r2 起共减少 156,140,773,376 字节，同期我们的目标目录合计 30,019,740,516 字节。
- 保护：事件日志中有 `GUARD start` 与一行 `GUARD ok`（23:46:09），无暂停记录；`guard.sh` 进程本次输出中没有列出。
---

## 停止（改向 139）

### 依据与执行前核对
- 补充 PROMPT `PROMPT_CL116_stop.md` SHA256 实测：`e1d1926ab3ac427f33fa30c3d97c667bc68c53d57b8bfebc276f5cd7722fd6cc`（与批准消息一致）
- 用户裁定 `RULINGS_2026-11-10_0017_redirect_to_139.md` SHA256 实测：`24d63df553e6b7807d5949a00e7bff24dc21e495973ab7a2d870540b1d66071e`（与停止 PROMPT 一致）
- 用户批准语句：「批准 CL116 停止 241 传输」
- 绑定文件 SHA256 实测（均与停止 PROMPT 一致）：
  - `tool_stop\stop_241.sh`：`2e220b36ca50db6ac234d9b688b5ae15a7ac4a849a202cbb15201862f3e59771`
  - `tool_stop\run_stop.py`：`fe8a3a9b5c3810b8d81562d49531ff93d4338d0047157137fef4d3ff20767b68`
- 执行方未修改 `tool\`、`tool_r2\`、`tool_guard\`、`tool_stop\` 下任何文件。
- 用户在本会话中确认：VPN 已连接。
- 运行前 `evidence\stop\` 不存在（`Test-Path` = False）。

### 运行
- 命令：`python tool_stop\run_stop.py stop`，运行一次。runner 终端输出原文：

```
10.4.42.241 stop: rc=0 end_marker=True
```

  进程退出码：0。
- SSH 连接：1 次（对 10.4.42.241，由 runner 发起）。无重试。

### rc 与结束标记
- rc：0（`evidence\stop\run_record.json`）
- 结束标记：有（stdout 末行 `=== end`；`completed_marker: true`）
- stderr：空（`evidence\stop\stderr.txt` 0 字节）
- 本机时间（run_record）：start `2026-11-10T00:22:26+08:00`，end `2026-11-10T00:23:38+08:00`；服务器输出时间 `2026-11-10T00:22:27+08:00`
- `run_record.json` 中 `script_sha256` = `2e220b36ca50db6ac234d9b688b5ae15a7ac4a849a202cbb15201862f3e59771`

### GPU 摘要（原文）
```
index, memory.used [MiB], memory.total [MiB], utilization.gpu [%]
0, 7458 MiB, 32607 MiB, 98 %
1, 4848 MiB, 32607 MiB, 0 %
```

### 预检（原文）
```
status_before=RUNNING
job: 1000090 1115032 bash /mnt/evo/thsxw/cl116_transfer/job.sh
current_item=data/h5_trainorder/train-s02-batch-0002-autobot-full
```
- `STOP` 行：输出中没有。

### 残余进程与停止后的 STATUS（原文）
```
remaining processes in group 1115032 (expected none):
STOPPED_BY_USER incomplete=data/h5_trainorder/train-s02-batch-0002-autobot-full
```
- 进程组 1115032 的残余进程：无（标题行之后没有进程行）。
- 停止后 `STATUS`：`STOPPED_BY_USER incomplete=data/h5_trainorder/train-s02-batch-0002-autobot-full`

### 已完成项（END rc=0，原文）
```
2026-11-09T23:38:53+08:00 END env/miniforge3/envs/unitraj_cu128 rc=0
2026-11-09T23:40:16+08:00 END repos/MetaDrive rc=0
2026-11-09T23:40:37+08:00 END repos/ScenarioNet rc=0
2026-11-09T23:42:00+08:00 END isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch rc=0
2026-11-09T23:42:34+08:00 END code/task_CL107_formal_v3 rc=0
2026-11-09T23:50:12+08:00 END data/h5_trainorder/train-s02-batch-0001-autobot-full rc=0
```
- 共 6 项：环境、4 个小件、根目录 0001。

### 未完成项目录列表（原文）
```
total 20234444
drwxr-xr-x 2 thsxw users        4096 Nov 10 00:22 .
drwxr-xr-x 4 thsxw users        4096 Nov  9 23:50 ..
-rw-r--r-- 1 thsxw users 20720058368 Jan  1  1970 0.h5
```
- **`train-s02-batch-0002-autobot-full/0.h5` 是截断的部分文件，不是完整数据**：20,720,058,368 字节，CL115 源端 `0.h5` 为 25,413,617,154 字节（差 4,693,558,786 字节）；修改时间显示为 `Jan  1  1970`；该目录中没有 `file_list.pkl`。任何后续使用都不得把该目录当作完整根目录。

### 目标目录大小（原文）
```
10756517963	/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full
20720062464	/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full
9157550339	/mnt/evo/thsxw/unitraj_av2_v1/env
251853328	/mnt/evo/thsxw/unitraj_av2_v1/repos
274733632	/mnt/evo/thsxw/unitraj_av2_v1/isolation
161557958	/mnt/evo/thsxw/unitraj_av2_v1/code
```
- 本机算术：六行合计 41,322,275,684 字节（含 0002 的截断部分 20,720,062,464 字节）。

### /mnt/evo df（原文）
```
Filesystem         1B-blocks          Used    Available Use% Mounted on
/dev/nvme1n1p1 1967846068224 1425534291968 522291023872  74% /mnt/evo
```
- Available：522,291,023,872 字节（状态读取 #3 为 544,676,139,008，差 22,385,115,136 字节）。

### 低空间保护（GUARD 末两行原文与进程状态）
```
2026-11-10T00:16:10+08:00 GUARD ok avail=533409435648
2026-11-10T00:23:10+08:00 GUARD exit status=STOPPED_BY_USER incomplete=data/h5_trainorder/train-s02-batch-0002-autobot-full
guard.sh not running
```
- guard 进程：已不在（`guard.sh not running`）。

### 小结（只陈述实测）
- 对我们自己的进程组 1115032 发出一次 SIGTERM 后，该组无残余进程；`STATUS=STOPPED_BY_USER`，未完成项为根目录 0002。
- 241 `/mnt/evo/thsxw/unitraj_av2_v1/` 下保留：环境、4 个小件、完整的根目录 0001（10,756,517,963 字节，与源端 apparent 相同），以及根目录 0002 的截断部分文件（不可用）。
- 未删除、未移动任何文件；未对其他进程、其他用户或 243 发送信号。
- 低空间保护在 00:16:10 仍写过 `GUARD ok`，00:23:10 读到新状态后记录 `GUARD exit` 并退出。
- CL116 在 241 上的传输到此结束。数据改向 139 的拉取须另行批准。