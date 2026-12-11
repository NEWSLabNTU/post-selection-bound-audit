# 旧 raw 单次只读回读批准文本草案

状态为 DRAFT，待 Claude 复审和用户单独批准。原任务为 `a4_raw_task_20261106_v1` ATTEMPT1，历史计划 SHA-256 为 `083274ee60af3280e0490419b93d843fe53e4c4b943593b521520eac52c7258a`。新回读条目为 `a4_raw_legacy_readback_20261106_v1` ATTEMPT1。草案 plan SHA-256 为 `6ed49e5ea9cf29e8d3349ecc91b99bb61e1aef074b08cc52ce2a704c8c403fd1`。

## 待用户签发的原文

我批准用 gate v9 和 runner v9 对上述旧 raw 原根目录执行一次 legacy readback。最终 plan 仅由该草案切换 status，最终 SHA 与本批准、请求文件、Claude 复审 PASS 回复、VPN 证据和时钟证据一并绑定。我明确批准以下进程识别范围。

`read /proc/<pid>/environ for all same-account processes; retain only task matches and counts`

允许读取本账号全部进程的 `/proc/<pid>/environ`，并使用 uid、stat 和同时匹配原任务根目录的 HOME/TMPDIR 认证进程。只保留命中项的身份和统计。回读仅限原任务的 stdout/stderr 各 1 MiB、两份 GPU 已有观测各 16 KiB、三个任务控制各 64 KiB，以及 completion 存在性核对。总回传上限 64 MiB，plan 动作时限 120 s，含原门禁和 wire 传输开销的远端回读时限 431 s。仅开一条 SSH，过程只读，无信号、无训练、无 GPU 查询。无自动重连、重试或清理。

## 签发时填写

- 最终 plan SHA、请求 SHA、复审 PASS 文件及 SHA、审批截止和按时钟偏差换算的服务器截止。
- 最新无参数 rasdial 方法证据及 NEWSLAB442、有效时钟证据、本机保持唤醒、K 互斥已释放、用户担保的占用窗口及静默时长。按现场事实填写 running 和五项共存字段。现有 `read2-final-20261105-hold` 继续有效。
- 全锁 init 后 open，只对已批准的 runner 命令按原方法申请提权。runner 返回后先 close，再验收并 record-result。只有 completion 缺失、最后一行匹配旧 bounded_call 失败、独立进程扫描三项全零，才以 `FAILED_CONFIRMED_BY_READBACK` reconcile，仅解除旧 task 占用。原 `FAILED_NO_RETRY` 与历史证据继续保留，无法取得的退出码、时刻、包校验留空。未决或传输失败时保留占用并交用户。
