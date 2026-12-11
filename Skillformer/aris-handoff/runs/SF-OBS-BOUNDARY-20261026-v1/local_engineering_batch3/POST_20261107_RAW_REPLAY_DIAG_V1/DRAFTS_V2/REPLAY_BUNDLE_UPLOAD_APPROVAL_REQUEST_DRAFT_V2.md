# Raw 定点重放 v2 静态包与快照认证批准草案

状态为 DRAFT。该动作须独立审批并先于 launch。

- 条目为 `a4_raw_replay_bundle_20261107_v2` 的 ATTEMPT1，唯一写入根为 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_raw_replay_bundle_20261107_v2`。
- 单次 runner v13 上传计划固定的 44 个文件并逐个验 SHA。在同一次 SSH 内且 44 项均已验收后，只读打开 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_raw_diag_task_20261106_v2/progress/last_validation_state.pt`，核对普通文件和 128 MiB 上限，读取 stat 的大小、mtime 纳秒值，流式计算 SHA-256。散列前后核对文件身份；回执的快照证明只含这三个值和固定路径。
- 动作 120 s，回传 2 MiB。上传 SHA 和快照证明均通过才登记 PASS。回执失败或快照变化按已有失败流程保留证据。
- 最终 plan、复审、VPN、时钟和本次用户确认须独立绑定。先全锁 init，再 open，单次 runner 后先 close 再验收、登记。保留 `read2-final-20261105-hold`。

最终授权原文须包含快照范围。

> stat and SHA-256 the fixed source raw validation snapshot after upload; read only
