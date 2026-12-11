# Raw 定点重放 launch 批准文本草案

状态为 DRAFT。供独立复审及后续逐项授权。

- 条目为 `a4_raw_replay_task_20261107_v1` 的 ATTEMPT1。仅使用 gate v12、runner v12 与 stage v8。
- 前置条件为 D0/V0 角色和 codec-1 已有认证、源诊断 raw 已认定 FAILED 并释放自身占用、`a4_raw_replay_bundle_20261107_v1` 的 42 项上传 SHA 全部一致。还需独立授权取得源快照的真实 SHA，随后重绑请求、spec、任务投影、最终 plan 和批准 JSON。服务器路径固定为 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_raw_diag_task_20261106_v2/progress/last_validation_state.pt`。当前 SHA 为 null。
- 仅从第 14,400 步快照重放第 14,401–14,676 步。训练输入及 targets 限于指定 D0 行。完整性校验读取 D0 record-ID 索引、相关父日志的 timing 及排除元数据，并按现有清单散列所触及的完整 `.npy` 文件。先前 codec-1 只校验已批准的控制与来源元数据。数组读取限于 D0，不打开 codec 权重、V0/A/B 数值、DB 或地图。
- 总时限 3600 s，握手上限 300 s，GPU cap 7168 MiB，启动与 post-load 检查需要空闲至少 9216 MiB。诊断文件合计最多 8 MiB，launch 封套最多 2 MiB。只生成 `replay/diag.json`、`replay/steps.jsonl` 和既有门禁证据，不保存模型、优化器或验证快照。
- VPN、时钟、共存字段、静默窗口、投影有效期及启动前置条件依照 v12。先全锁 init 再 open，仅一次 runner，返回后先 close 再验收并登记。显存不足、未确认启动或传输异常按现有 gate 状态处理。禁止重试、清理和自动重连。
- 模式按 a、c、b、d 优先顺序，在同一授权尝试内运行。复现结论无论为哪一类都不得重跑；诊断永远不计入 U 或解锁 output_only。保留 `read2-final-20261105-hold`。

最终授权原文须覆盖以下三句，并绑定最终 SHA、独立交付复审与当次运行事实。

> read only the pinned raw replay snapshot and selected D0 training rows; diagnostic replay only, no retry
>
> read D0 identity and timing metadata and hash complete touched D0 store files for integrity
>
> read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
