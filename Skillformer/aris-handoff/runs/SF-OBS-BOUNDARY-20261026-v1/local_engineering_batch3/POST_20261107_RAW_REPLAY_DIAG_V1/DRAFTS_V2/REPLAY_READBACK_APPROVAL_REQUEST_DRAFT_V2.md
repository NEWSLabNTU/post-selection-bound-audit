# Raw 定点重放 v2 readback 批准草案

状态为 DRAFT。独立授权 launch 后，使用实际 launch plan SHA 和已登记 marker 重新绑定。

- 条目为 `a4_raw_replay_readback_20261107_v2` 的 ATTEMPT1，目标为 `a4_raw_replay_task_20261107_v2`。用 gate v13、runner v13 单次只读回传，动作 120 s，封套 16 MiB。
- 核验控制、状态、终态、watchdog、stderr 和 GPU 证据。仅在目标请求声明 `diag_replay` 时可回传 `replay/diag.json`（64 KiB）和 `replay/steps.jsonl`（两份合计 8 MiB）。原字节入证并校验 SHA。四种复现结果均为诊断，包含 `INCOMPLETE`。
- 先全锁 init 再 open，单次 runner 后先 close，再验收、登记。已认证终态且独立扫描命中、不可读、未知均为 0 才可 reconcile 释放该任务占用。保留 `read2-final-20261105-hold`。

最终授权原文须覆盖以下两句，绑定最终 SHA、独立交付复审与当次运行事实。

> read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
>
> read replay/diag.json and replay/steps.jsonl as optional raw diagnostic bytes (8 MiB combined)
