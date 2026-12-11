# v1.2 要求对应表

| 要求 | 实现/证据 |
|---|---|
| 每批唯一末级目录与独立 mapping/summary/manifest | `validate_binding()` 强制 output leaf 等于 batch ID；复用 v1.1 converter 的批次输出布局 |
| 名单与配置哈希绑定 | `binding_sha256` 覆盖计划、名单、转换/读取配置、代码、抽样及估算配置 SHA-256 |
| 幂等且不重复计费 | `register()` 仅对 `COMMITTED/PASS` 同绑定返回原回执；`charges.batch_id` 主键；case 01 证明 charge_count=1 |
| 其余状态拒绝 | `BATCH_HASH_CONFLICT` / `BATCH_STATE_REJECTED`；case 02 覆盖哈希冲突和 PARTIAL 重放 |
| 提交与门控分离 | `state` 与 `gate_state` 独立列；commit 后为 `COMMITTED/PENDING` |
| 失败产物保留计费 | `retain_partial()` 与 gate FAIL 都保留 charge；case 02 验证 |
| 门控 fail closed | `evaluate_gate()` 对缺证据、超时、脚本异常、身份/目标/判定不匹配返回 FAIL |
| PASS 完整绑定 | `batch-pass-receipt-v1` 绑定 batch、manifest、gate/commit 版本摘要、committed/in-flight、剩余名单和估算配置 |
| 批次屏障 in-flight=0 | commit 和 gate 双重检查；下一批还要求 live ledger in-flight=0 |
| 下一批 fresh 空间/不复用旧 PASS | controller 自行现读 df，对照 fresh evidence；`admissions.previous_batch_id` 唯一；case 02 覆盖过期和复用 |
| 并发 1→2→4 | 计划模板与 `confirm_promotion()`；未确认时 `admit_next()` 保持当前档 |
| 首批默认未批准 | 计划模板 `approved=false`；`mark_running()` 对首批要求批准记录 |
| 身份比对脚本先证明报错 | case 02 以 CLI 分别删除一条、重复一条，均 exit 2 并输出对应错误 |
| E 真实预处理抽样接口 | `schemas/e_preprocess_check_interface.schema.json`；仅计划样本 |
| E v0.7 预算与 s*=2 | `MACHINE_PLAN_TEMPLATE.json`、`UPSTREAM_BINDINGS.json` |
| 本轮无生产动作 | 最终测试 `production_ledger_touched=false`、`production_endpoint_touched=false`、`server_touched=false` |
