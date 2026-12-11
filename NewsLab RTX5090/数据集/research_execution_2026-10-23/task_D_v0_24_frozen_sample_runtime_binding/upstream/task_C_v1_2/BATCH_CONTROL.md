# 薄批次控制接口

`thin_batch_control.py` 是独立单写者服务，只写自己的 batch-control SQLite，不打开生产预算账本，也不启动转换。worker/协调脚本通过 `batch_client.py` 的 Unix socket 请求操作。

## 生命周期

1. `register(binding)`：新 batch ID 登记并绑定全部哈希。默认状态 `REGISTERED/PENDING`、worker=1、首批未批准。
2. `approve_first_batch`：仅用于 ordinal 1；必须绑定主会话明确批准记录的 SHA-256。本轮机器计划仍为未批准。
3. `mark_running`：首批需要批准；后续批次需要上批 PASS、fresh df/live-ledger 证据和一次性 boundary admission。
4. `commit`：批次屏障要求 in-flight=0；提交记录摘要不含心跳或时间日志，并插入唯一 charge。
5. `evaluate_gate`：缺证据、异常、超时、身份不闭合、目标 ID 不匹配或判定不是 PASS 均落成 gate `FAIL`。失败不撤销 charge。
6. `admit_next`：PASS receipt 只能消费一次；服务自行现读 df，并要求客户端的 fresh df 与实测相同、live ledger in-flight=0、4 TB 底线成立。

## 幂等与拒绝

- 同 ID、同绑定、`COMMITTED/PASS`：返回原 pass/commit 回执，`new_charge_applied=false`。
- 同 ID 不同绑定：`BATCH_HASH_CONFLICT`。
- 其余已存在状态：`BATCH_STATE_REJECTED`。
- 已消费或未绑定的 PASS：`STALE_OR_REUSED_PASS_REJECTED`。
- `PARTIAL`：残留 charge 保留，不能重放或隐式恢复。

## 门控证据

PASS 绑定 batch ID、artifact manifest SHA-256、gate 版本、commit 记录版本/摘要、各阶段 committed bytes、零 in-flight、剩余名单 SHA-256 和 E v0.7 估算配置 SHA-256。

全批便宜检查只读取身份及发布索引，不读取 confirmation/sealed20 轨迹或收益。真实 UniTraj 预处理检查只针对机器计划预登记样本；D 调用 E 的 checker 并按 `schemas/e_preprocess_check_interface.schema.json` 返回结果。

## 并发

`confirm_promotion` 只接受已经 `COMMITTED/PASS` 的边界，并只允许 `1→2` 或 `2→4`。没有确认记录时，下一批即使请求更高档也保持当前档运行。
