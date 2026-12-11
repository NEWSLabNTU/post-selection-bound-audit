# T8 时钟短路径链本地测试执行记录 v1

状态：`PASS_LOCAL_ONLY / CLAUDE_REREVIEW_PENDING / NOT_AUTHORIZED`。

- 解释器：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`，
  Python 3.9.13，`-I -B`；
- 语法检查：5 个文件通过；
- 正式测试：`test_clock_t8_short_root_v1.py`，exit `0`；
- preparer v4 真实 CLI 在真实根
  `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/CLOCK_GENERIC_V1/`
  创建 `scaleout_clock_remeasure_t8test1`；
- 负例：错作业名、错用户原文 SHA、错另一主线回复 SHA、running=false 却带共存字段，
  四项均 exit `2`，均未创建 attempt；
- 正例：真实 gate v6 init/open、真实 runner v7，只有最终 shell=false 的 `ssh.exe`
  `subprocess.Popen` 被替换，确实到达该边界；随后用 policy 副本 close；
- 实际最长路径 186 字符；把完整运行可能生成的 `clock_measurement.json` 等文件计入后，
  最长 187 字符，严格小于 240；
- 测试实例整体移到
  `D:\Codex\Skillformer\test-evidence\CLOCK_T8_SHORT_ROOT_V1_ATTEMPT1` 保留；
- 移动后真实 `CLOCK_GENERIC_V1` 根为空；
- `TEST_RESULT.json` SHA-256：
  `7bbced70963128da78d51e9bef386956dd22e9ba826dda26e6081904365d2a7a`；
- 真实 policy 前后 SHA-256 均为
  `e6c2f256e06bf7f33c66f5830a9bfbceaa89e6cf2ad90f844bc5efeb28bfa1f3`；
- 未创建网络进程、未连接服务器、未读真实数据、未使用 GPU。

本记录只证明本地路径、绑定和拒绝路径；不构成 Claude PASS、真实条目初始化或服务器授权。
