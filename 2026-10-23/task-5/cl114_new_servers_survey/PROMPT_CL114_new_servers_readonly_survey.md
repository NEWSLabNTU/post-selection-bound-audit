# CL114：三台新 RTX 5090 服务器只读检查

## 目的
实验室允许使用全部 5090 服务器。在决定训练分配和数据搬运之前，先对三台新服务器各做一次只读检查：GPU 占用、磁盘类型与空间、CPU/内存、网络、已有工具。本任务只读，不搬数据、不配环境、不训练。

## 已就绪（用户已完成，执行端不重做）
- 用户本人已把本机公钥加入三台服务器，并已接受三台的主机指纹（已写入本机 known_hosts）。
- 用户已验证 `ssh -o BatchMode=yes thsxw@<host> hostname` 三台均返回：newslab-server133、newslab-server139、newslab-server-241。

## 绑定文件（禁止修改）
工作目录：`D:\Codex\2026-10-23\task-5\cl114_new_servers_survey\`
- `tool\remote_survey.sh`  SHA256 `44643b91492f2d5c67f202f698590881e8931948a66b100f2cfd7a2457a38077`
- `tool\run_survey.py`     SHA256 `657dc1864f8f04163c0bdcc21b5eeec8379075ca4b3d9f1f6adff8c9cd34560d`

runner 行为：先校验 remote_survey.sh 的 SHA256，不一致则退出码 2；新建 `evidence\`（已存在则报错退出，保证只运行一次）；对 10.4.42.133、10.4.42.139、10.4.42.241 依次各执行一次 `ssh -o BatchMode=yes -o StrictHostKeyChecking=yes ... thsxw@<host> "bash --noprofile --norc -s"`，脚本经 stdin 传入，单台超时 300 秒；保存每台 stdout/stderr 及 `run_record.json`。

## 允许的操作（仅此四项）
1. 在本机计算上述两个文件的 SHA256 并与本文件给定值比对。
2. 在工作目录下运行一次：`python tool\run_survey.py`
3. 读取 `evidence\` 中的输出。
4. 在工作目录下新建 `REPORT_CL114.md` 和 `SHA256SUMS_CL114.txt`。

## 禁止
- 修改、复制改写或替换 `tool\` 下任何文件。任何工具改动（即使只是为了重试）都必须先停止并报告，经用户批准后才可进行。
- 除 runner 内的三次 SSH 外，任何其他 SSH/SCP/SFTP 连接，包括连接 10.4.42.243。
- 重试任何一台主机（rc 非 0、超时、无结束标记，都只记录不重试）。
- 在任何服务器上写入、安装、使用 sudo、发送信号或改动任何进程。
- 读取、调用或复用本机已有密钥之外的任何认证状态；不处理任何密码。
- 在报告中写任何"预期/预告"的 SHA 或输出；只写实测值。

## 步骤
0. 先请用户在本会话中确认：VPN 已连接。未确认不得运行。
1. 校验两个绑定文件的 SHA256。任一不一致 → 停止并报告，不运行。
2. 运行 `python tool\run_survey.py` 一次，记录终端输出。
3. 写 `REPORT_CL114.md`（中文），每台主机一节，只摘录原始输出，不推断；输出中找不到的项写"输出中没有"：
   - 运行结果：rc、是否有 `=== end` 结束标记、stderr 是否非空（原文摘录前 20 行）。
   - GPU：数量、型号、driver 版本、CUDA 版本、每张卡显存已用/总量与利用率；计算进程列表（PID、进程名、显存、所属用户）。
   - CPU 核数与型号、内存总量/可用、loadavg、IO pressure。
   - 块设备：名称、大小、ROTA（1=机械盘，0=SSD/NVMe）、型号。
   - 文件系统：挂载点、类型、总量、可用、使用率；home 所在文件系统与 home 用量。
   - `/mnt` 等目录：所有者、权限、本账号是否可写。
   - 网卡速度与状态、IPv4。
   - 是否有 conda / python3 版本 / nvcc / rsync / sshfs / fusermount / tmux / screen。
   - CPU 占用前列进程（原样表格）。
   最后一节"三台对照表"：每台一行，列出 GPU 数、当前 GPU 计算进程数与已用显存、可写的最大数据盘（挂载点、类型、可用空间、ROTA）、内存、网卡速度。
4. 写 `SHA256SUMS_CL114.txt`，覆盖 `evidence\` 下全部文件和 `REPORT_CL114.md`。

## 停止条件（停止并报告，不自行处理）
- 绑定文件 SHA 不一致。
- runner 因 `evidence\` 已存在而退出。
- 本机找不到 `ssh` 或 `python`。
- 任何需要修改工具或额外连接才能继续的情况。

## 交付
回复中给出：两个绑定文件的实测 SHA256；runner 终端输出原文；每台 rc 与结束标记；`REPORT_CL114.md` 与 `SHA256SUMS_CL114.txt` 的 SHA256；以及"三台对照表"原文。

批准语句：「批准 CL114：三台新服务器只读检查」
