# Task A：统一资格实现与训练候选普查

本目录是 2026-10-23 Task A 的最终最小复现包与交接入口。训练/ego 资格模块为 `training-ego-eligibility-v1.0.1`；完成全量普查的可恢复 runner 为 `v1.0.2`。两者版本职责不同：runner 版本描述逐 recording 原子落盘、恢复和最终聚合，不改变资格模块或冻结配置。

当前入口：

- `HANDOFF.json`：机器可读最终状态，当前为 `PILOT_READY_FULL_READY`；
- `code/eligibility_v1_0_1.py`：训练目标入口与 ego `[-2,+3]` 评估入口；
- `code/scan_training_candidates_v1_0_2.py`：最终使用的只读、单进程、逐 recording 可恢复 runner；
- `config/eligibility_config_v1_0_1.json`：实际资格配置和源版本绑定；
- `outputs/full_v1_0_2_final/`：564/564 全量结果、八个 Cap500 精确名单、排除明细和 `SHA256SUMS.txt`；
- `outputs/pilot/`：历史成本分层 pilot 与交给 E 的 32 锚点清单；
- `docs/PRODUCTION_CALL_AUDIT.md`：生产调用链与两模型资格等价核查；
- `docs/ERRATUM_2026-10-23_AT_LEAST_ONE_TARGET.md`：V1.2 §2.2 新增名单条件及量化影响。

版本与历史状态：

- `code/scan_training_candidates_v1_0_1.py`、旧 PID `4001057` 和早期“`outputs/full/` 尚无全量结果”的描述只用于 2026-10-23 切换历史；
- `outputs/full/` 现在仅保存切换证据与状态指针，不是最终数据目录；
- v1.0.2 导入旧运行原子进度确认的 25 个完整 recording，并完整重算 1 个未确认完成的 recording；最终资格 namespace 为 `db89c983ac701106b9b94917571a9bd2b68e015efc81fdb63e9a737488ed130b`；
- namespace 相同只证明缓存记录绑定到相同资格模块、配置、窗口和源版本身份，不等同于重新证明资格计算正确。

安全边界：未读取 confirmation/sealed20 轨迹或收益；未启动训练或全量转换；未恢复旧标签转换；未使用 GPU；未写 H5；未自行选择 `s*`。

