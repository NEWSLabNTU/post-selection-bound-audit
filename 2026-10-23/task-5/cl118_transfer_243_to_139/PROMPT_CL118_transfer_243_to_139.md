# CL118：243 → 139 训练数据与环境传输

## 目的
按用户裁定 `cl116_transfer_243_to_241\RULINGS_2026-11-10_0017_redirect_to_139.md`（`24d63df553e6b7807d5949a00e7bff24dc21e495973ab7a2d870540b1d66071e`），把 seed 1 正式训练所用的数据与环境完整放到 139 的 `/mnt/wd`（机械盘，CL114 时可用 3.1T）。只做传输与校验，不改写环境路径、不配置、不训练。

## 与 CL116 的关系
工具由 CL116 r2（`PROMPT_CL116_r2_launch_fix.md` `00d6659d…`，已在 241 上实际运行过）派生，逐项拉取同样的 25 项、同样的 40 个 SHA 校验（`expected_h5.sha256` 与 CL116 逐字相同，`5c3b7347…`，来源 `cl107_formal_v3\evidence\formal\attempt_01\PAYLOAD.json` `e222075394798db547fcc7301914707e7dce61118f5cd9d7c99dc925828601af`）。与 CL116 r2 的差异只有：
1. 主机与路径：10.4.42.139，`/mnt/wd/thsxw/unitraj_av2_v1/`、运行目录 `/mnt/wd/thsxw/cl118_transfer/`。
2. 后台任务在每一项开始前检查 `/mnt/wd` 可用空间，低于 150,000,000,000 字节即写 `STATUS=FAILED` 并停止（不再需要单独的保护进程）。
其余逻辑逐字相同：预检（`/mnt/wd/thsxw` 不得已存在、密钥存在、可用 ≥ 591 GB、`ssh -n` 连通 243）；`nohup setsid` 后台；`rsync -a --partial`，任一项失败即停、不重试、不清理；全部完成后 `sha256sum -c`，40/40 OK 才写 `DONE`。

## 前置条件（执行前都要满足）
- CL116 的 241 传输已停止（`PROMPT_CL116_stop.md` 已执行，`STATUS=STOPPED_BY_USER`）。避免两路同时读 243 的磁盘。
- 用户已在 139 上配好拉取密钥 `~/.ssh/id_pull243`（243 端限定 `from="10.4.42.139"`），并验证 139 上 `ssh -o BatchMode=yes -i ~/.ssh/id_pull243 thsxw@10.4.42.243 hostname` 返回 `newslab-server243`、243 指纹已核对。

## 绑定文件（禁止修改）
工作目录：`D:\Codex\2026-10-23\task-5\cl118_transfer_243_to_139\`
- `tool\launch_139.sh`      SHA256 `8287a525d8fc2e0642cd9204dc3ed301517dc36299092594ccb4de04d103dc68`
- `tool\status_139.sh`      SHA256 `d09d273f691a774885b9df0a6d02e3dde88db62b58d21168f1227db6a2f748c0`
- `tool\run_cl118.py`       SHA256 `c4881d3825bcef1d0c8195acfec39cefcdcbb1d05563cfeeafeefd695a837339`
- `tool\expected_h5.sha256` SHA256 `5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db`（参考副本，runner 不读取）

runner：`python tool\run_cl118.py launch` 只允许一次（`evidence\launch\` 已存在则拒绝）；`python tool\run_cl118.py status K` 每次写 `evidence\status_K\`，须用户逐次批准。

## 已知影响
- 243：139 发起的 `rsync --server` 以 thsxw 身份只读约 491 GB，不写入；会拖慢 seed 1（用户已裁定不限速）。
- 139：只在 `/mnt/wd/thsxw/` 下写入，约 491 GB。139 的 logind 是否在 SSH 断开后清理进程未核实；状态读取若见 `RUNNING` 但无进程，停止并报告，不自行重启。

## 允许的操作
1. 本机核对四个绑定文件的 SHA256。
2. 用户发出启动批准且前置条件确认后，运行一次 `python tool\run_cl118.py launch`。
3. 每次收到「批准 CL118 状态读取 #K」后，运行一次 `python tool\run_cl118.py status K`。
4. 读取 `evidence\`；新建或追加 `REPORT_CL118.md` 与 `SHA256SUMS_CL118.txt`。

## 禁止
- 修改、改写或替换 `tool\` 下任何文件；任何工具改动都必须先停止报告并经批准。
- 未经逐次批准的任何 SSH；重复 launch；重试；自行重启后台任务。
- 在任何服务器上删除、移动、清理文件，发送信号或终止任何进程（包括 139 上的传输任务和 243 上的 seed 1）。
- 读取、调用或复用本机已有密钥之外的认证状态；处理任何密码。
- 在报告中写"预期/预告"的 SHA 或输出；只写实测值。

## 步骤
0. 请用户在本会话确认三项：VPN 已连接；CL116 停止已完成；139 拉取密钥已配好并验证。任一未确认不得运行。
1. 核对四个绑定文件 SHA256，不一致 → 停止报告。
2. 运行 `python tool\run_cl118.py launch`。在 `REPORT_CL118.md` 写"启动"一节，原文摘录：rc 与结束标记、GPU 摘要、预检（df、avail/need 行）、`243 reachable` 行、远端打印的两个文件 SHA256、`launched_pid`、10 秒后的进程列表、`STATUS` 与事件日志。出现 `STOP` 则原文报告并停止。
3. 之后每次「批准 CL118 状态读取 #K」，运行 `status K`，追加"状态读取 #K"一节：`STATUS`、事件日志的 `BEGIN/END/VERIFY/STOP/DONE` 行、进程列表、当前项目录列表、各根目录已拷字节、`/mnt/wd` 可用字节、rsync 日志末尾错误行（若有）、`verify.txt`（若存在）。只摘录，不估算剩余时间。
4. 每次更新后重写 `SHA256SUMS_CL118.txt`，覆盖 `evidence\` 全部文件、报告与本文件。

## 停止条件
- 绑定文件 SHA 不一致；`evidence\launch\` 已存在；本机找不到 `ssh` 或 `python`；前置条件未确认。
- 启动输出含 `STOP`、rc 非 0、无结束标记或超时。
- 状态读取显示 `STATUS=FAILED`，或 `RUNNING` 但没有 `job.sh`/`rsync` 进程。

启动批准语句：「批准 CL118：243→139 数据与环境传输（启动）」
状态读取批准语句：「批准 CL118 状态读取 #K」
