# tools04 与首批 8 D0 runtime v3 本地准备报告

状态：`LOCAL_PREPARED / BOUNDARY_TEST_PASS / PENDING_CLAUDE_REVIEW / REAL_POLICY_NOT_INITIALIZED`。

完成时间早于用户要求的 `2026-11-01 22:45+08:00`。本轮没有连接服务器，没有读取真实数据、mini、数组、GPU 或 T7 文件，也没有修改真实 `execution_policy.json`。

## 1. tools03 释放与事实记录

`tools03-t7-coexist-hold` 此前未释放，已按用户决定登记实际恢复时刻 `2026-11-01T22:08:06.0211570+08:00`。tools03 attempt1 保持 FAILED：等待满 1,800 秒，60 个样本全超限，load1 范围 `39.73–222.20`。服务器清单为 32 个逻辑核，固定门槛 load1 `<=24` 约等于 75%；用户决定不改门槛。

## 2. rcharv4tools04 有限差异

- `control_upload.sh` SHA `875854d3e54d4ed1d6c0f46f143747e4d418269d57d86e80698e60e2445ad101`，与 tools03 逐字节相同；
- 8 个服务器文件、文件 SHA、目标目录 `scaleout_rchar_v4_v2` 全部不变；
- plan 只把 batch_id `rcharv4tools03` 改为 `rcharv4tools04`，新 SHA `f270cce22b38b423342b7a2d3f7df370124df9bbf4eb790dc8ed106b616c32bf`；
- manifest 只改 batch_id、plan 路径和 plan SHA，新 SHA `56ba84e79a861d4b9b9eb8cb486be9c8b81f75bd6a3f3ca756e30a9879378ad8`；
- 新请求 SHA `8773f9c52df7f7568e8a1bfb83811d8580956d74c72b8f167b44727ef74af436`；全锁 init 草案 SHA `fea6f0edc76db073712380c856e6cb176f4ebf34262cf279574f93859b3dc6d9`。

请求固定：任何 SSH 不早于 23:00；上传须在 23:20 前验收 PASS，否则首批不启动且 bundle 永不使用。硬门槛和 1,800/1,920/1,980 秒等待／超时不变。

## 3. 首批 runtime v3

用 `batch_sources_v3` SHA `e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`、当前时钟 `88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03`、D0 ledger revision 8 `b894caf4a47a36676eb0302b42b9717fa65d81689713b600425450022e0aad24` 生成 `full_d0_batch02_runtime_v3`。8 个固定父日志及顺序与上一 bundle 相同，当前账本均为 NOT_STARTED。

- plan SHA `e591054e0811b4356c50c1276ec426b8eff57de2baee337edebe1ffdd3502e5f`；
- control script / manifest SHA `109e24a773df422da718f7495dc2e39a9f5e496a609cff50108081b753cd81ac` / `d199b796d5d7e3361f1173e8bbbaec72c7e18639f327b668ad5b9882f688c325`；
- driver v13 / worker v13 SHA `630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9` / `0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0`；
- 请求 SHA `349285438a8f48fc827514439c6ad6e7e2f95138d99bc1a80523bd1042c9f2fb`；全锁 init 草案 SHA `18c45025b07feed4650a4858239a8a1b75013f127d9c7c0f5fa4070deb854856`。

真实 driver 校验得 `cutoff=2026-11-01T23:37:00+08:00`。单父日志最大本机 SSH 上限为 3,000 秒，因此最后一个在 cutoff 前实际启动的父日志严格早于 00:27 返回，早于下一主线时刻 00:30 三分钟。预计物理读合计 `5,808,724,062 B`；无额外 gate 等待时规划 `1,862 s`（31 分 02 秒），不是上界，也不保证 8 个都完成。

持续高负载时，父日志等待 1,800 秒或到 cutoff 后按既定链路停止并保留 FAILED_PRESERVED 证据；该路径不得读 DB/地图或启动提取，整批停止，重跑另批。所有门槛未改。

## 4. 真实边界测试

正式完成的是 v4 测试，SHA `14d7bee9753067c5e436572cb77f6c9f7fe03ad5c5b2cce74dfdaa8a8091c4c2`，Windows Python 3.9、`-I -B`、exit 0：

- tools04：真实 gate v9、真实 runner v3、tools04 固定 plan/manifest 到 control-upload `ssh.exe` 创建前，只替换最终 `Popen`，`shell=False`，远端/本机 timeout 为 1,920/1,980 秒；结果 SHA `7ea64257561c1f7a8504046f1ea8863e967b11b659f08130002dad5dfdd468d4`；
- 首批：真实 plan、真实时钟通过真实 driver v13 `validate_plan`；8/8 的 `worker_argv → worker_request(path,SHA) → extraction_argv` 中 `CUDA_VISIBLE_DEVICES=` 恰好一次且值为空；用权威 ledger 的副本进入真实 runner v3 / real `run_batch`，只在首个 worker SSH `Popen` 替换；结果 SHA `2c9a3d58f067bbf93c4f11be3a9b969fe4f323593c053c2ccdeadaf7950e26d9`。

v1/v2 的调用工具在约 30 秒观察窗口内没有返回 stdout/exit code，但其本地子进程随后完成并留下 PASS JSON；由于调用层当时未取得退出码，它们保留为补充证据，不作为正式封套。v3 的 detached helper 没有实际启动。v4 用可持续 PTY 完成同一真实 60 秒冷却链路，并在同一会话中明确取得 exit 0，因此作为正式证据。

测试前后真实 policy SHA 均为 `3c5598a92c713dc55b6982782641b835137e0eecc2636501f869d6d141f02794`；权威 ledger revision 8 SHA 未变。Claude PASS 前不得初始化任何真实条目。
