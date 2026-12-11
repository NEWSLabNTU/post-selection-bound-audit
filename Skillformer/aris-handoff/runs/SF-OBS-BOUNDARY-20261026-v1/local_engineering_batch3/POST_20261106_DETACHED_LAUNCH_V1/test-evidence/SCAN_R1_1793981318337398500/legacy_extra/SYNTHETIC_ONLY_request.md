# 旧 raw 单次只读回读批准文本草案 V2

状态为 DRAFT，待 Claude 复审和用户另行批准。新条目 `a4_raw_legacy_readback_20261106_v2` ATTEMPT1，只引用原 `a4_raw_task_20261106_v1` ATTEMPT1 和原 plan SHA-256 `083274ee60af3280e0490419b93d843fe53e4c4b943593b521520eac52c7258a`。本草案 plan SHA-256 为 `b9387d7eecf72f4db2f062e0d68d84b1e73957a0ec86fa09b428da2bdbd5113a`。首次回读的 UNRESOLVED 和原 task 的 FAILED_NO_RETRY 保留。

## 待签发的单次批准

我批准用 gate v10 和 runner v10 对原 raw 根目录执行上述新条目的一次 legacy readback。进程识别范围为以下原文。

`read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes`

使用 UID、stat 和同时匹配原 task 根目录的 HOME/TMPDIR 来识别进程。environ 不可读时，只有复核 stat 身份后且 comm 不以 python 开头才排除。不可读的 python 或身份未确认仍阻止终态认证。回读不发送信号，只检查原根目录下两份日志、两份既有 GPU 观测、三个任务控制和 completion 存在性，逐文件上限沿用 V1。总回传 64 MiB，plan 动作时限 120 s。无训练、GPU 查询、自动重试、重连或清理。

## 门禁与收尾

- 另存最终 plan，只将 status 切换为 READY。填写当前网络预检、有效时钟、授权截止、现场共存、静默、唤醒和互斥确认。将新计划、本文、Claude PASS、用户批准原文和证据 SHA 一起绑定。
- 全锁 init 后 open。只对已批准 runner 命令申请提权。返回后先 close，再验收和 record-result。只在 completion 缺失、stderr 末行为旧 bounded_call 失败、扫描的命中/不可读/未知三项均为零时 reconcile，且仅解除旧 task 的占用。UNRESOLVED 或传输失败交用户，`read2-final-20261105-hold` 保持有效。
