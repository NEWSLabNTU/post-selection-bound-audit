# Raw 定点重放 v2 launch 批准草案

状态为 DRAFT。条目为 `a4_raw_replay_task_20261107_v2` 的 ATTEMPT1，使用 gate v13、runner v13 和 stage v9。

- 前置条件为 D0/V0 角色和 codec-1 的已有认证、源诊断 raw 已认定 FAILED 并释放自身占用、v2 静态包的 44 项上传 SHA 及源快照证明已登记 PASS。
- 用 `derive_raw_replay_binding_v1.py` 复验保存的 upload 回执，按字段派生 DRAFT 请求、投影、spec、launch 和 readback。变化清单列出快照 SHA 及回执字段，以及由此导出的 SHA 和本地 pin 路径。随后按独立任务批准生成 READY、授权投影和最终计划。gate 要求请求中的快照证明与已登记上传回执完全一致。
- 从第 14,400 步快照重放第 14,401–14,676 步。输入及 targets 限于指定 D0 行。完整性校验读取 D0 record-ID 索引、相关父日志的 timing 及排除元数据，并散列所触及的完整 `.npy` 文件。codec-1 只核验前置控制与来源元数据。
- 总时限 3600 s，握手 300 s，GPU cap 7168 MiB，启动与 post-load 空闲至少 9216 MiB。诊断文件合计最多 8 MiB，launch 封套最多 2 MiB。重放只写 `replay/diag.json`、`replay/steps.jsonl` 和门禁证据。
- 在 a 中用当步更新前权重做 eval FP32/FP64 对照，顺序为 a（含 c）、b、d。对照路径未达健康样例阈值时登记 `PRECISION_PATH_INVALID`。结果只供诊断，禁止重试、写入 U 或解锁 output_only。
- VPN、时钟、共存、静默窗口及投影有效期依照 v13。先全锁 init 再 open，runner 仅运行一次，返回后先 close 再验收、登记。保留 `read2-final-20261105-hold`。

最终授权原文须覆盖以下三句，绑定最终 SHA、独立交付复审与当次运行事实。

> read only the pinned raw replay snapshot and selected D0 training rows; diagnostic replay only, no retry
>
> read D0 identity and timing metadata and hash complete touched D0 store files for integrity
>
> read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
