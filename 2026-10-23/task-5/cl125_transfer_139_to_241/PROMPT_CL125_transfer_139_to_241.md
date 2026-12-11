# CL125：训练数据 139 → 241 NVMe（/mnt/evo）＋ 241 正式启动工具（只准备）

执行方：Claude Code（本机）。全程自动执行，不中途停下来提问；需要用户裁定的写进报告"待裁定"。
工作目录：`D:\Codex\2026-10-23\task-5\cl125_transfer_139_to_241\`。本地只在这里新建文件，其他目录只读。

## 依据
- Jerry 11/10 回复（用户转述）：241 的 NVMe（/mnt/evo）可以用，这是给大家放资料的地方；"不过我们没有长期留存资料的保证，程式文件请留存GitHub"。没有为我们预留空间。
- 241 现状（CL123 的 `evidence\241_space\attempt_02_n87\`，11:3x 只读读取）：
  - `/mnt/evo` 可用 744,048,922,624 B；
  - `/home`（sdb1，机械盘）可用 5,567,605,673,984 B；
  - GPU1（`00000000:04:00.0`）空闲；GPU0 被他人占用；
  - `/mnt/evo/thsxw` 占 41,409,775,652 B，其中包括 CL116 留下的环境、代码、完整的根目录 0001，以及截断不可用的 0002 部分文件（20,720,058,368 B，见 `..\cl116_transfer_243_to_241\REPORT_CL116.md` 第 607 行）。
- 数据源：139 的 `/mnt/wd/thsxw/unitraj_av2_v1/`。CL118 已 DONE，`sha256sum -c` 40/40 OK（`..\cl123_seed2_139_prep\evidence\verify_139.txt`）。
- 要拷的量：根目录 0002–0020 共 470,598,864,951 B（按 `..\cl123_seed2_139_prep\evidence\h5_stat_139.txt` 计算）。
- 校验清单：`..\cl118_transfer_243_to_139\tool\expected_h5.sha256`（SHA256 `5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db`），40 行，覆盖 20 个根目录的 `0.h5` 与 `file_list.pkl`。
- 写法先例：CL118 的 `tool\launch_139.sh`（`8287a525…`）、`tool\status_139.sh`（`d09d273f…`）、`tool\run_cl118.py`（`c4881d38…`）。复制到本目录再改，保留 diff。

## 前提：241 → 139 的拉取密钥（用户本人配置）
- 241 上应有 `~/.ssh/id_pull139`。139 端 `authorized_keys` 限定 `from="10.4.42.241"`，禁止转发与 pty。
- 预检时在 241 上执行 `ssh -n -o BatchMode=yes -o StrictHostKeyChecking=yes -i ~/.ssh/id_pull139 thsxw@10.4.42.139 hostname`，必须返回 `newslab-server139`。
- 预检不通过就 STOP 并报告。**不要改用 243 作源**（会与 seed 1 争 243 的机械盘），也不要自己创建或修改任何密钥与 `authorized_keys`。

## A 部分：传输（自动执行到底）
1. **工具**：一个工具对应一次 SSH、一个一次性 evidence 目录，SHA 写死在 runner 里，与 CL118 的写法相同。远端脚本里每个可能读 stdin 的子命令都要 `-n` 或 `< /dev/null`。本地先用"会读空 stdin 的假 ssh"测到结束标记，再做一个反向对照：去掉一处 `< /dev/null` 后，脚本应该到不了结束标记。
2. **241 预检**（任一不满足就打印 STOP 并退出，不创建任何东西）：
   - 先运行 `nvidia-smi`；
   - `/mnt/evo/thsxw/cl125_transfer` 不得已存在；
   - 密钥连通测试通过；
   - 通过同一密钥只读确认 139 的 `cl118_transfer/STATUS` 为 `DONE`，且 `verify.txt` 为 40 行 OK；
   - `/mnt/evo` 可用空间 ≥ 470,598,864,951 + 100,000,000,000 B；
   - 根目录 0003–0020 在 241 上都还不存在。0002 允许存在，它是我们自己的截断文件，rsync 会以临时文件写完后替换它。
3. **后台 job**：用 `nohup setsid` 启动，stdin 接 `/dev/null`，rsync 前加 `nice -n 19 ionice -c3`。
   - 按 CL118 `ITEMS` 中 0002–0020 这 19 项的原名逐项拉取（注意 `-r2` 后缀：0003、0006）。命令为 `rsync -a --partial --stats -e "ssh -i ~/.ssh/id_pull139 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10"`，源为 `thsxw@10.4.42.139:/mnt/wd/thsxw/unitraj_av2_v1/<rel>/`，目标为 `/mnt/evo/thsxw/unitraj_av2_v1/<rel>/`。
   - 每项开始前检查 `/mnt/evo` 的可用空间：必须 ≥ 该项大小 + 100,000,000,000 B（给其他用户留至少 100 GB），否则写 `STATUS=FAILED` 并停止。
   - 任一项失败就停止，不重试、不清理。
   - 全部完成后，在 241 上对 `expected_h5.sha256` 的 40 行做 `sha256sum -c`（包括 CL116 已有的根目录 0001），40/40 OK 才写 `DONE`。之后再记录 40 个文件的 `stat -c '%s %Y %n'`，存为 `h5_stat_241.txt`。
4. **只允许写这些位置**：241 的 `/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/` 下这 19 个根目录，以及 `/mnt/evo/thsxw/cl125_transfer/`（含第 6 步的 `bench/`）。139 只作为 rsync 的发送端，只读。不动 241 上的环境、代码、根目录 0001、CL117 沙盒，也不动 139 上的任何东西。除第 6 步的 B2 外不用 GPU。
5. **轮询**：启动后每 20 分钟只读查一次状态（STATUS、events、进程、`df`、rsync 日志末尾）。出现以下任一情况就停止轮询并写报告：DONE、FAILED、`RUNNING` 但没有 job/rsync 进程，或启动后超过 8 小时。不要重启 job，也不要处理失败。

6. **D2 代价实测（DONE 之后、轮询结束时做，一次性）**：CL123 只在 139 的机械盘上测过两种顺序，241 NVMe 上种子 2 自己的顺序还没测过。
   - 在 241 上只读根目录 0001，输出只写到 `/mnt/evo/thsxw/cl125_transfer/bench/`。用 `..\cl123_seed2_139_prep\` 里的 `bench_139.py` 与 `speed_139.py`（按 CL123 交付清单核对 SHA）复制改出 241 版，只改路径与 GPU bus，保留 diff。
   - 种子 2 的顺序取 CL123 S4 诊断的 manifest（`5728b4bc…`，路径见 CL123 报告第 4 节）。
   - B1（只用 CPU）：`seq_4proc`、`rand_4proc` 各 N=4096，每种模式前先 evict，并用 `fincore` 确认缓存为 0 页；前后记录 `/proc/pressure/io`。
   - B2（GPU）：只在 GPU1 空闲（已用显存 < 1000 MiB 且没有计算进程）时做，ABBA 共四次，每次 124 步，`file` 与 `seed2` 两种顺序，每次前先 evict。GPU1 不空闲就跳过 B2，不等待。
   - 报告只写实测值；按 5,515 步/epoch 换算 100 个 epoch 的时长，标【估计】。

## B 部分：241 正式启动工具（本地，只准备，不运行）
- 先等 CL123 的 `..\cl123_seed2_139_prep\DELIVERY_MANIFEST_CL123.sha256` 出现，并按它核对 CL123 的交付物。在此之前只做 A 部分；等待超过 3 小时就记录，然后基于当时的文件继续，并写明所用文件的 SHA。
- 把 `..\cl123_seed2_139_prep\formal_139\` 复制为 `formal_241\` 再修改，保留 diff，测试照 CL123 原样改写：
  - **主机**：10.4.42.241；数据根为 `/mnt/evo/thsxw/unitraj_av2_v1`。
  - **输出目录**：放在 241 的 `/home/thsxw/...` 机械盘上，不放在 evo 上，这样 evo 上的数据即使被清理，checkpoint 和日志也不会丢。目录名不得含 `dev`、`val`、`validation` 路径段。本地预算的配额与剩余空间下限针对输出所在的盘，给出依据。
  - **GPU**：运行时选空闲卡（已用显存 < 1000 MiB 且没有计算进程），先 GPU1（`00000000:04:00.0`），再 GPU0（`00000000:02:00.0`）；都不空闲就 STOP。
  - **H5 完整性**：以 A 部分的 241 `verify.txt` 40/40 OK，以及 `h5_stat_241.txt` 中大小与 mtime 一致为准，启动时不重算 SHA；入口自身的核对照常保留。
  - **三项裁定**（`data_order_seed`、`cpu_numerics_env`、GPU）由命令行参数给出，缺一项就拒绝。种子固定为 20261007。CL123 发现 rev11 对种子 20261007 要求 `first_seed_lineage_sha256`；照 CL123 formal_139 的处理方式绑定 seed 1 的 lineage，并在报告中写明出处。
  - **本地测试**：会读空 stdin 的假 ssh 能到结束标记，并做反向对照；三项裁定缺任一项时拒绝；目标目录已存在、GPU 忙、空间不足时都拒绝。

## 交付
- `REPORT_CL125.md`：
  - 输入核对；
  - 预检原文；
  - 启动原文（PID、10 秒后的进程列表）；
  - 每次轮询摘录；
  - verify 结果；
  - 241 上写入的路径与大小；
  - B 部分的改动与测试结果；
  - 待裁定事项。
- 另交：`DECISIONS.md`、`tool\`、`formal_241\`、evidence 目录、`SHA256SUMS_CL125.txt`。

## 边界
- 用户的通用约束全部有效：先 `nvidia-smi`；不 kill 或修改他人进程，不动 `nvidia-cuda-mps-server`；不用 sudo；不往 `/home` 放大型数据（`/home` 上只放输出目录，B 部分也只是准备）；只删自己创建的文件；不装驱动或 CUDA；不向已有终端输入；不下载完整数据集到这里列出的位置以外。
- 不碰 243 上的 seed 1，本任务不连接 243。不启动任何训练。只用于本次的 241 → 139 密钥由用户配置，不读取、复用其他认证。
