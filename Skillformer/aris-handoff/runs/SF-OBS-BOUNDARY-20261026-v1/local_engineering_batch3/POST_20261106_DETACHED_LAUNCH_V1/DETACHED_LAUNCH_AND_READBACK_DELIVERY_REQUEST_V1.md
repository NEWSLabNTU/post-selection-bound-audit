# C 脱离式 launch 与 readback 交付复审请求 V1

## 审查依据

- 采用 V3 `db1dbc4158a2f63dcfe349bb5a8626842481ae2e303016e35644387b9a7d466d`、V3.1 `4551d642612ed0a69af613735a12a458bd0ab9dd00897069c9a173c2cb5f0f05` 和 V3.2 `b6a23288f367f3dd442543bffd033455a61471094992fe419afcfb6aa3aa22fa`。
- Fresh Codex 设计审查 PASS，0 blocking。审查者 `/root/raw_detached_design_v3_2_review`，独立新会话，派发 GPT-6-Astra/high，实际 served model 未独立核验。相对 Claude 设计作者为 cross-family，相对 Codex 实现为 same-family provisional。原件为 `FRESH_CODEX_DETACHED_LAUNCH_DESIGN_REVIEW_V3_2.md`，SHA-256 `4ad946dbd14b1a077575a261ee7d15e340e7094f3af9e6e4e4a3a5edc1bb8730`。
- Claude 对 B 的原复审 PASS。原件 `../POST_20261106_RAW_DIVERGENCE_V1/CLAUDE_RAW_DIVERGENCE_B_REVIEW_V1.md`，SHA-256 `523a65284f9065007496cb54029a4a13c75275db45b97798c6c6daa111781526`。

## 实现与审查重点

1. `a4_action_common_v8.py`、`a4_action_gate_v8.py`、`a4_action_runner_v8.py` 提供各自审批、一次传输的 launch 和 readback，保留 upload。请核查在途占用从 open 起锁住其他 task，close 只关闭传输，随后必须 record-result。readback 传输成功时可登记 `READBACK_PASS`，但只有认证终态且本次复扫全零，才允许 reconcile 释放对应 task 的远端占用。`RUNNING_BY_READBACK` 需要以 pid/starttime 认证 stage 和监督进程仍在。单有孤儿或 watchdog 时返回 `UNRESOLVED`。
2. `a4_detached_remote_v1.py`、`a4_detached_supervisor_v1.py`、`a4_detached_process_v1.py` 使用一个 monotonic origin。监督清场、watchdog TERM/KILL 和回执写入都有剩余时限。watchdog 的回执由限时辅助进程写入，辅助进程也经持有的 pidfd 复核身份和 marker 后才能接收终止信号。验证 `NOT_NEEDED`、`CLEARED`、`UNVERIFIED` 及故障时的保守判定。请核查远端 launch 的 pidfd 实际调用前检、信号顺序、watchdog 自我例外、SSH bootstrap 的部署行为 与授权截止时间。
3. `a4_detached_accept_v1.py`、`a4_detached_training_accept_v1.py` 区分传输与任务结果。成功沿用 completion 链、两份 GPU 证据和 E2 白名单。失败保留 task stderr 原字节和已存在的许可证据。旧 raw 从其 runner/remote v6 的 HOME/TMPDIR 判断归属，缺失的退出码、时间和包校验留空。历史 `FAILED_NO_RETRY` 和原传输证据保持原样。若旧任务有 completion 但缺乏可认证的同步完成证据，保持 `UNRESOLVED`。
4. `a4_remote_stage_v7.py`、`formal_calibration_run_v5.py`、`formal_training_boundary_v6.py` 把 B 限定在显式批准的 diagnostic raw。保留实际导入的 boundary v5 SHA，并绑定 boundary v6、run v6 和 s6 v3。codec producer 按原记录验收，共用文件逐个对 SHA。真实 loader 的 `scope["data"]` 和 `scope["hashes"]` 原样传入。请确认诊断成功不能解锁 output_only 或参与 U。

## 本地测试

- Windows `test-evidence/C32_1793979192723731200/SUMMARY.json`，SHA-256 `e86a690eab67f8e2aa8393afea5f9a847391e98670afa454beb86707721786cd`。真实 v8 gate、runner 和 stage v7 preflight，使用 policy 副本，在 SSH Popen 注入。覆盖 launch、丢包、显存拒绝、在途互斥、readback 未决与运行中、终态释放、失败结构、篡改拒绝、标准和诊断 preflight、缺诊断声明拒绝、诊断不解锁 output_only。
- WSL `test-evidence/WSL_C32_1793979330257363729.json`，SHA-256 `65da3aa6844cfcb9f6b4e5e919e0a0eab6a1fbe04c8b706022b3c9051456622c`。用真实 Linux pidfd、setsid、GNU timeout 和 multiprocessing spawn 验证启动端因 GNU timeout 返回 124 后任务仍在，孤儿 marker 命中，清场期间新后代命中，watchdog 自我例外，TERM→KILL、child_hard、过慢的回执写入、启动前增加 0.35 s 延迟后仍在 origin 后 24.027 s 观测到 TERM、未知身份或不可读使清场失败。独立回读实测孤儿仍活时 `UNRESOLVED`、清除后 `WATCHDOG_KILLED`、旧 raw 条件满足时 `FAILED_CONFIRMED_BY_READBACK`。未强制内核复用数字 PID。验证了目标在最后一次身份检查后退出时真实 pidfd 返回 ESRCH，并验证存活的其他进程和 starttime 不匹配的目标都未收到信号。
- `DETACHED_LAUNCH_AND_READBACK_MANIFEST_V1.json` 列出源码、设计、验收证据和受保护文件的 SHA。早期合成证据保留，复审以本次列出的两份为准。

## 审批边界

这次没有服务器连接、远端文件读取、真实任务或 GPU 动作。真实 policy、预注册和合同 SHA 与开始时一致。旧 raw 在真实 policy 中仍为 `FAILED_NO_RETRY`。`read2-final-20261105-hold` 仍在，科学参数和 U 未改。

每次真实 readback 需要另行批准。批准必须明确包含同账号所有进程的 `/proc/<pid>/environ` 读取范围，工具只保留命中身份和统计。诊断中间进度文件未加入 V2 的白名单。若要回传这些文件，需要另定范围。生产 Linux/Python 的 pidfd 可用性和远端执行时延未实测，launch 保留 pidfd 前检。

请由 Claude 独立给出 PASS 或 BLOCK，区分 blocking 与 non-blocking，并记录审查者身份、模型家族和会话是否 fresh。复审结果不授权服务器动作。
