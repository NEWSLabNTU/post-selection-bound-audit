# CL116 补充：停止 241 上的传输（改向 139）

## 依据
用户裁定 `RULINGS_2026-11-10_0017_redirect_to_139.md`（`24d63df553e6b7807d5949a00e7bff24dc21e495973ab7a2d870540b1d66071e`）：数据主体改放 139，241 `/mnt/evo` 只保留已拷完的部分（环境、4 个小件、根目录 0001）做读盘瓶颈测试。其余一切仍按 CL116 原 PROMPT（`91b89f44…`）、r2（`00d6659d…`）与低空间保护补充（`6b710b5e…`）。

## 绑定文件（禁止修改）
工作目录：`D:\Codex\2026-10-23\task-5\cl116_transfer_243_to_241\`
- `tool_stop\stop_241.sh`  SHA256 `2e220b36ca50db6ac234d9b688b5ae15a7ac4a849a202cbb15201862f3e59771`
- `tool_stop\run_stop.py`  SHA256 `fe8a3a9b5c3810b8d81562d49531ff93d4338d0047157137fef4d3ff20767b68`

## 工具做什么
`python tool_stop\run_stop.py stop`（只允许一次；`evidence\stop\` 已存在则拒绝；超时 180 秒）：对 241 一次 SSH，送入 `stop_241.sh`：
1. 打印 `nvidia-smi` 摘要。
2. 预检，任一不满足即 `STOP` 且不发任何信号：`cl116_transfer/` 存在；`STATUS` 为 `RUNNING`；PID 1115032 存在、属于本账号（uid）、进程组 1115032、命令行为 `bash /mnt/evo/thsxw/cl116_transfer/job.sh`。
3. 在事件日志记录停止请求与当前项；对进程组 1115032 发一次 SIGTERM（只包括我们的 `job.sh`、它的 rsync 和连 243 的 ssh）；5 秒后列出该进程组残余进程（预期为空，若有残余只列出，不升级为 SIGKILL）；写 `STATUS=STOPPED_BY_USER incomplete=<当前项>`。
4. 列出已完成的项、当前未完成项的目录、各目标目录大小与 `/mnt/evo` df；再等 65 秒，确认低空间保护读到新状态后自行退出。
- 不删除任何文件。未完成项（预计为 `train-s02-batch-0002-autobot-full`）的部分文件保留，rsync `--partial` 可能以 `0.h5` 原名保留截断文件——**它不是完整数据，任何后续使用都不得把它当作完整根目录**。

## 用户授权的边界
唯一的信号操作是对我们自己的进程组 1115032 发一次 SIGTERM。不授权对其他进程、其他用户、243 上的任何进程发信号；不授权删除或移动任何文件。

## 审查方本地测试（假任务进程组 + 真实保护脚本，替换路径）
预检通过后进程组（`job.sh` 及其子进程）全部结束，残余为空；`STATUS` 写为 `STOPPED_BY_USER`；保护在下一次检查时记录 `GUARD exit` 并退出；第二次运行因 `STATUS` 不是 `RUNNING` 而 `STOP`；PID 不匹配时 `STOP`。

## 步骤
0. 请用户确认 VPN 已连接。
1. 核对两个绑定文件 SHA256，不一致 → 停止报告。
2. 运行一次 `python tool_stop\run_stop.py stop`。在 `REPORT_CL116.md` 追加"停止（改向 139）"一节，原文摘录：rc 与结束标记、预检（`status_before`、`job:`、`current_item`）、残余进程列表、停止后的 `STATUS`、已完成项列表、未完成项目录列表、目标目录大小、df、`GUARD` 末两行与 guard 进程是否仍在。出现 `STOP` 则原文报告并停止。
3. 重写 `SHA256SUMS_CL116.txt`。

批准语句：「批准 CL116 停止 241 传输」
