# CL116 补充：241 `/mnt/evo` 低空间保护

## 为什么加
状态读取 #1、#2 显示 `/mnt/evo` 的可用空间下降得比我们写入得快（启动后共少 83.9 GB，我们只写了 6.5 GB；#1→#2 期间他人写入约 12.2 GB / 31.75 分钟）。CL116 的后台任务只在启动时检查过一次空间，运行中没有保护（审查方设计遗漏）。若共享盘被写满，我们的 rsync 会失败，同时其他用户在那段时间的写入也会失败。本补充只加一个只针对我们自己任务的保护，不改动正在运行的传输任务。

## 效力
其余一切仍按 `PROMPT_CL116_transfer_243_to_241.md`（`91b89f44…`）与 `PROMPT_CL116_r2_launch_fix.md`（`00d6659d…`）执行。状态读取方式不变（`tool_r2\run_cl116.py status K`，每次单独批准）。

## 绑定文件（禁止修改）
工作目录：`D:\Codex\2026-10-23\task-5\cl116_transfer_243_to_241\`
- `tool_guard\guard_install_241.sh`  SHA256 `2d0b5bfde90c8a6085266f2b419b29e74cbc5748fc49ce6edec9adf853fb2aad`
- `tool_guard\run_guard.py`          SHA256 `d9422aadb092dc9440abe5422e83ab7f95bd903018857bc39e8f85380a3d1161`

## 工具做什么
`python tool_guard\run_guard.py guard`（只允许一次；`evidence\guard\` 已存在则拒绝）：对 241 一次 SSH，送入 `guard_install_241.sh`：
1. 打印 `nvidia-smi` 摘要。
2. 预检，任一不满足即 `STOP`：`/mnt/evo/thsxw/cl116_transfer/` 存在；`guard.sh` 尚未安装；PID 1115032 存在、属于本账号（按 uid 比对）、进程组号为 1115032、命令行为 `bash /mnt/evo/thsxw/cl116_transfer/job.sh`；`STATUS` 为 `RUNNING`。
3. 在 `cl116_transfer/` 下写入 `guard.sh`，打印其 SHA256，用 `nohup setsid` 后台启动，3 秒后打印进程与事件日志末尾。
4. 后台 `guard.sh`：每 60 秒检查一次。`STATUS` 不是 `RUNNING`（完成或失败）→ 记录后退出。`/mnt/evo` 可用空间 < 50,000,000,000 字节时：
   - 若事件日志已有 `VERIFY begin`（我们已不再写入）→ 只记录，不暂停，退出；
   - 否则再次确认 PID 1115032 仍是我们的 `job.sh` 后，对进程组 1115032 发 SIGTERM（只包括我们的 `job.sh`、它的 rsync 和连 243 的 ssh），5 秒后写 `STATUS=PAUSED_LOW_SPACE avail=…` 并退出；确认不通过则只记录、不动作。
   - 每 30 分钟在事件日志写一行 `GUARD ok avail=…`，状态读取时可以看到它还活着。
   - 已拷贝的数据保留（rsync `--partial`）。暂停后的续传另行批准，不自动进行。

## 用户授权的边界
本批准授权的唯一信号操作是：在上述条件全部满足时，由 `guard.sh` 对我们自己的传输进程组 1115032 发一次 SIGTERM。不授权对任何其他进程、其他用户、243 上的任何进程发信号；不授权删除任何文件。

## 审查方本地测试（假任务进程，替换路径与阈值）
低于阈值 → 只终止假任务进程组并写 `PAUSED_LOW_SPACE`；已安装时再次安装 → `STOP`；空间充足后 `STATUS` 变为 `DONE` → 保护退出；`VERIFY begin` 之后低于阈值 → 不暂停；PID 不匹配 → `STOP`。

## 步骤
0. 请用户确认 VPN 已连接。
1. 核对两个绑定文件 SHA256，不一致 → 停止报告。
2. 运行一次 `python tool_guard\run_guard.py guard`。在 `REPORT_CL116.md` 追加"低空间保护"一节，原文摘录：rc 与结束标记、预检输出（`job:` 行、`status=` 行、df）、远端打印的 `guard.sh` SHA256、`guard_pid`、进程列表、事件日志末尾。出现 `STOP` 则原文报告并停止。
3. 重写 `SHA256SUMS_CL116.txt`，覆盖 `evidence\` 全部文件、报告与本文件。

批准语句：「批准 CL116 低空间保护（阈值 50 GB）」
