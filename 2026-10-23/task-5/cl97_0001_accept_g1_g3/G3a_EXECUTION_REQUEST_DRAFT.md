# G3a 执行申请（草稿，未批准）：第 0001 批残留验收一次启动与有界观察

状态：DRAFT。须在 G1 报告审阅后才能提出。批准行：`批准 CL v0.97：G3a 残留验收启动`。

## 绑定

- runner `run_g3a_start.py` 907380fccb456ecbecfefa04def6952defc039b5edd1cd5906ea37267c7de39a；公共部分 `runner_common_cl97.py` f57be496935d271b536ecf389de470912cb40b9ff58fe51724b27f298fa9661b
- 最终 stdin f50b32615e3ec7644ac221f4ac4a08f729d82511f4f6b9ee59b83b815f1fdb16（116,963 B）
- wrapper `wait_wrapper_g3a.py` 696bc011ff81b129164dca481dfd7294d654942764e0244b2e44543743b17f22
- 已部署配置 629c34730bef8e2bc186ffc88a54b88fee7f13ccd1be55d2b19dfd01e8daeea2
- 范围：token 675f6a5dba724b13a7c382cb01884083，现有第 0001 批产物根的一次 `accept_residual`。runner 要求 G1 证据记录 `deployed_ok`。

## 一次 SSH 内做什么（等待上限 7,200 s，含启动前检查，不含等待验收）

1. `nvidia-smi`、身份、时钟、`boot_id`；背景项与 linger、`logind.conf` 只登记。
2. 启动前重读：已部署配置与基底配置；回执；`checker_plan`；树（前后各一次）；`0.h5` 只 stat；账本行；隔离账本；`statvfs`；`acceptance`；代码；绑定输入；进程扫描两次（第二次紧贴启动）；本进程不持有产物引用。
3. 判定分三栏：工具原判定 / 按点名风险例外的评估 / 是否允许继续。
4. 允许时启动一次，观察最多 120 s，记录稳定身份或已取得的退出记录，然后返回。

## 启动判定（附言 76a7d1be 第 2、3 点）

- 两道阶段闸必须为 True；free、生产账本 inflight、各阶段输入完整一致。
- free − 生产账本 inflight ≥ 4,000,000,000,000 B。这只是**未扣除未知 external 的部分余量检查**，不是磁盘闸。
- `isolation_read_view_confirmed`、`gate_realtime`、`gate_completion`、`four_gates_passed` 只允许因 external 视图缺口而未知。
- 本会话 sshd 缺口按附言第 3 点判定，两次扫描各判一次。
- 其他任何 False 或 Unknown 都不启动。原始结果保留，不写「四闸通过」。

## 退出码的含义

**退出 0 只表示取得启动回执，不代表验收完成。** 120 s 内没有退出，也不等于通过前置检查。

退出 1（发送或接收结果不明）算已尝试，不得再次启动。退出 6 是启动判定不过；退出 7 是已尝试但没有可用回执。

## 随申请披露

**沿用计划 §1：**

1. 控制目录没有运行中聚合硬上限。
2. RLIMIT_FSIZE 只覆盖外壳内进程，且只限单个文件。
3. 启动前空间检查只是快照，不能宣称运行期间始终保有 4 TB。
4. 共享盘其他写入不受这次预检约束。
5. 不增加监控中止、kill 或清理权限。
6. B-3 只作执行先例，不作写入上界证明。

**沿用 external 例外：** external 总量未证，两道完整磁盘闸与四闸总体仍未知。WRITE 的 -9 原因未定，外壳参数与 WRITE 相同，这一风险照实保留。

**本次新增：**

- **新增写入：** `TOKEN/`、launcher 目录、`launch_spec.json`、`wait_wrapper.py`、`wrapper.log`、`started.json`、`exit_record.json`，详见 `READ_WRITE_LIST_CL97.md`。这些没有总量上界，运行后只登记实际字节。
- **脱离是工具保证，存活不是。** wrapper 和驱动留在 SSH 的 session scope，外壳在 `user@` 下。logind 策略或 `user@` 停止可能杀掉它们，本地无法验证（`TOOL_NOTES.md` §4 第 1 条）。G3a 只登记 linger 和 `logind.conf`，不作判据。
- **wrapper 不是监控。** 它不限时、不转发信号、不重启。wrapper 自己被杀时驱动继续运行，但没有退出记录，G3b 只能报未知。
- **不设 14 小时远端定时器。** 外壳自身的限时规则不变。
- **扫描范围有限。** 工具只读本账号；驱动还会读其他账号的 cmdline，可能因此 REFUSED。

## 启动后

结果只由另批的 G3b 读取。G3a 不等验收完成。不重连、不发信号、不清理、不重试。CL94 D0 须等验收正常完成并取回证据，或另有处置裁定。
