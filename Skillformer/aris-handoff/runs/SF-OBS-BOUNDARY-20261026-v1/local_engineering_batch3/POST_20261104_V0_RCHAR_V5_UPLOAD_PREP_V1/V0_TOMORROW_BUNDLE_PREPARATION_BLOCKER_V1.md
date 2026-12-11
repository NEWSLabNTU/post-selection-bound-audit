# 明早 V0 bundle 准备阻塞报告 v1

## 结论

未生成 bundle。阻塞不是时间窗口、1 MiB 上限或新 rchar 公式，而是现有 preparer v6 所依赖的正式 builder v2 拒绝把 `FAILED_PRESERVED` 父日志放入计划。为保留失败历史和 retry 审批链，本轮 fail-closed，没有改账本、没有把失败状态伪装成 `NOT_STARTED`。

## 七个强制前缀的当前状态

权威输入为 V0 ledger revision 134，SHA-256 `ce45322bb618f1d179919578a97e2f0a5c34827d9049fff7ed26c335128fb92e`。

1. `2021.07.22.17.54.22_veh-17` — `FAILED_PRESERVED`
2. `2021.07.23.00.10.00_veh-47` — `NOT_STARTED`
3. `2021.07.23.01.57.53_veh-47` — `NOT_STARTED`
4. `2021.07.23.15.59.40_veh-47` — `NOT_STARTED`
5. `2021.07.23.17.30.53_veh-47` — `NOT_STARTED`
6. `2021.07.23.21.07.18_veh-47` — `NOT_STARTED`
7. `2021.08.19.14.06.23_veh-45` — `NOT_STARTED`

`formal_scaleout_batch_builder_v2.py:117-118` 明确要求计划中每个父日志的账本状态都等于 `NOT_STARTED`。`formal_extraction_ledger_v2.py` 虽支持 `FAILED_PRESERVED → RUNNING`，但要求固定 SHA 的显式 retry approval；当前 preparer/builder 尚无把该 retry pin 写入计划和 worker 请求的通路。

## 已固定但尚未落成 bundle 的时间参数

- start deadline: `2026-11-04T12:00:00+08:00`
- next mainline action: `2026-11-04T14:00:00+08:00`
- cutoff: `2026-11-04T11:55:00+08:00`
- policy expiry: `2026-11-04T12:45:00+08:00`
- clock: wk1103b；用户说明有效至 `2026-11-04 19:14`

在 retry 计划机制明确前，没有运行 preparer v6，因此也没有虚构 1 MiB 能容纳的最终父日志数、规划读盘量或耗时。

## 需要用户决定的最小下一步

建议另出版本化 preparer/builder（以及必要的 verifier/static 检查），只允许一个由固定 SHA retry approval 绑定的 `FAILED_PRESERVED` 父日志进入计划，其余父日志仍必须是 `NOT_STARTED`；原失败 attempt 和账本历史不改。该工具属于二级，需真实入口测试和 Claude 一次复审。若不采纳，则只能把重跑父日志拆成单独 retry 流程，无法满足“七个必跑父日志开头”的既定要求。

本报告不重新开放 rchar ×1.1 决定，也不请求放宽任何资源门槛。
