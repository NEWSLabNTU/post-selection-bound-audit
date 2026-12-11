# CL242 WOMD 训练只读状态（241）

执行方：Claude Code。审查方派发，2026-11-17。照 CL232（REPORT_CL232 ef1b23c1…）的做法与只读规则，只是不再读 CL231。

## 规则

- 先 `nvidia-smi`；SSH 用 `-o BatchMode=yes`，每次调用经 `phase_b/ssh_log.py` 登记。与正在运行的 CL240 会话并行使用 SSH 是允许的：两边都只开自己的连接，互不干扰；不要读写 `/home/thsxw/cl131/cl240_placebo/`。
- 只读文件和进程状态：不写入、不发信号、不改任何文件；不动 `nvidia-cuda-mps-server` 及其他用户的进程；不读任何评估分片；不连 243。不使用多代理编排。

## 只做这些

1. 照 `cl213_womd_training/restart_eta_current.sh` 读 `/home/thsxw/womd_training/cl213/restart_v2` 下 womd-s20261006-v2、womd-s20261007-v2 的 epoch、global_step、batch_idx 与读取时间。
2. 每颗：job PID 与 entry PID 是否仍在（PID 来源同 CL232）；`job/terminal.json` 是否存在；`RUN_LINEAGE.jsonl` 的 checkpoint 条数与最后一条的 epoch。
3. 用本次读数与 CL232 的 19:00 读数（20261006：step 175640；20261007：step 182572）算这段时间的平均步速，按总步数 380100 估计剩余时间与预计结束时间。另隔约 10 分钟再读一次，给出短时步速。
4. 第三颗（20261008）是否已经启动；若已启动，报告其身份、GPU 与当前进度。
5. `df -h /home /mnt/evo`，与 CL232 的两次读数（/mnt/evo 可用 315G、310G）并列。
6. 读取时的 `nvidia-smi` 全文。

## 回报

任何一项不清楚或发现异常（进程消失、出现 terminal、步速骤降、OOM 痕迹、/mnt/evo 可用空间低于 200G），只报告，不处理，不重启。报告用中文，写到 `cl242_womd_status_read/REPORT_CL242.md`，附 SHA256 清单。
