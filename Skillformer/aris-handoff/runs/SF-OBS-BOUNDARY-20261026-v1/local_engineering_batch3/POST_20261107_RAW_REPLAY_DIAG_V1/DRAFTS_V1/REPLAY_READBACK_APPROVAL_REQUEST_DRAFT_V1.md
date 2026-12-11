# Raw 定点重放 readback 批准文本草案

状态为 DRAFT。须在独立授权的 launch 之后，用实际 launch plan SHA、条目和 marker 重新绑定。

- 条目为 `a4_raw_replay_readback_20261107_v1` 的 ATTEMPT1，目标为 `a4_raw_replay_task_20261107_v1`，使用 gate v12、runner v12。仅做单次只读回传，动作时限 120 s，封套上限 16 MiB。
- 核验 task 控制、状态、终态、watchdog、stderr 及 GPU 观测证据。`diag_replay` 请求的可选增量仅为 `replay/diag.json`（64 KiB）和 `replay/steps.jsonl`（两份合计 8 MiB）。保留文件原字节并校验 SHA。快照、checkpoint、其他进度文件及 D0 数值均不回传。
- 先全锁 init，再 open，仅运行一次 runner，先 close，再验收、登记。只有已认证终态并经独立扫描确认命中、不可读、未知均为 0 才 reconcile。运行中、未决和传输失败保留占用。保留 `read2-final-20261105-hold`。诊断结果只作定位证据。

最终授权原文须覆盖以下两句，并绑定最终 SHA、独立交付复审与当次运行事实。

> read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
>
> read replay/diag.json and replay/steps.jsonl as optional raw diagnostic bytes (8 MiB combined)
