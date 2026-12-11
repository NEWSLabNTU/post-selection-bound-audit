# 子任务 C：生产入口与薄批次控制 v1.2

场景转换仍复用 `code/production_entry.py`；v1.2 只新增 `code/thin_batch_control.py`、批次 RPC client、机器计划模板和 fail-closed 门控。本轮只完成本机实现及两个隔离合成测试，没有连接服务器或生产账本。

## 生产顺序

1. D 将本包部署到项目内新目录，并先执行用户规定的服务器 preflight。
2. 启动唯一调度器：`python production_entry.py --config production.json serve`。
3. 为完整任务根预占。场景阶段示例：`... reserve --task-id dev-scenes-v1 --stage scenes --component scenarios_summary_mapping_runtime --output-root <project-owned-new-root> --bytes <registered-estimate>`。
4. 用返回 token 调用 `convert-scenarios`；`--runtime-root` 必须严格为 `<output>/.runtime`，因此 TMP、cache、日志和索引都落在同一预占树内。每个 `--list` 必须同时给文件 SHA-256；可同时传 A、B 两份名单。入口按名单原顺序处理并拒绝跨名单重复 `(recording_id, actual_anchor_timestamp_us)`，不筛选训练目标，也不跨 shard/场景拼接。
5. H5 writer 使用 `LedgerBackedWriterSession`：每个原生 chunk 前 `before_chunk(expected_bytes)`，完成后 `checkpoint()`；需要更多额度时先显式 `request_extension()`，成功后才能继续；结束 `commit()`，异常 `hold()`。

## 接入的已验收语义

- 81 帧：`NuPlanScenario` 使用名单登记的原生 start token、闭区间端点 `+1 us`、`extraction_offset=0`、`subsample_ratio=0.5`，并验证 frame 20 是登记的真实 anchor。
- 速度：直接加载验收 V3 的 `anchor_backward_velocity_adapter.py`，按 SDK 实际时间戳做因果后向差分。
- 摘要：物化前调用 `ScenarioDescription.update_summaries`，再执行 `sanity_check`。
- 目标：转换入口没有 target/agent filter；目标筛选只留给下游 UniTraj 预处理。
- 资源：CPU-only、内部数值线程为 1；默认场景 writer 和 H5 writer 并发都为 1。提高并发前必须把 A、D 与 H5 writer 的负载合并审查。

## 停止语义

项目预算或磁盘闸拒绝时，不派发或授权新写入。超过预占会返回 `EXTENSION_REQUIRED`，绝不自动扩大。异常任务进入 `HELD`，预占和已写残留继续计数；本实现没有自动删除、自动释放或隐式恢复路径。

生产端到端启动还依赖 A、B 的 `HANDOFF.json` 及名单路径/哈希；本任务不伪造其就绪状态。真实 dev 仅由 D 启动。

## v1.2 批次边界

- 每批输出必须是以 batch ID 命名的唯一末级目录；沿用入口生成独立 `scenarios/`、`dataset_mapping.pkl`、`dataset_summary.pkl` 和 `production_manifest.json`。
- 批次登记绑定计划、名单、转换/读取配置、代码、抽样和估算配置哈希。
- 只有 `COMMITTED + gate PASS + 同哈希` 的重复登记返回原回执；charge 表以 batch ID 唯一约束保证不重复计费。
- `RUNNING`、`PARTIAL`、gate `FAIL`、哈希冲突均拒绝重放；恢复不在 v1.2 范围。失败产物保留并计费。
- 下一批必须消费上批绑定的 PASS，重新读取空间，并要求实时 ledger 在途为零；旧、超时或已经消费的 PASS 拒绝。
- 初始 worker 为 1，内部线程 1，最高 4；只允许批次边界逐级 `1→2→4`。没有主会话确认就保持当前档继续，不阻塞下一批。
- 首批人工批准默认 `false`，本包不能自动进入任何生产批次。

实际机器计划、批次规模和名单由 D 生成并填入 `config/MACHINE_PLAN_TEMPLATE.json`。主会话审完计划、规模和 D 的两个服务器极小测试结果后，才可决定是否授权第一次生产账本写入。
