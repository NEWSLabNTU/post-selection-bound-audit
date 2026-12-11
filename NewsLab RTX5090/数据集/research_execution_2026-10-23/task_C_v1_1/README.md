# 子任务 C：生产入口与跨阶段预算闸 v1.1

唯一入口是 `code/production_entry.py`。v1.1 是 HELD 失败任务关闭补丁；本包只完成实现和隔离合成测试，未修改服务器生产账本、运行中调度器或 D 进程。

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

## v1.1 HELD 关闭

v1.1 增加人工 `close-held`。它只接受 `HELD`，要求调用者重复给出 task ID 和输出根，检查对应 PID/start identity（若提供）已经退出，或对 v1.0 遗留未绑定 PID 的任务执行保守的 `/proc` 路径引用扫描；随后间隔 2 秒再次扫描并复测完整树的路径、尺寸、分配块和 mtime。任何进程引用或树变化都会拒绝。成功时将实际残留转为 committed artifact，只释放未用预占，不移动、删除、截断或改写文件。

当前服务器仍运行 v1.0 调度器，其 RPC 白名单没有 `close_held`，不能热加载补丁。D 必须等当前 dev 完成、v1.0 调度器正常退出后，使用同一 production config 和同一 SQLite 启动并列部署的 v1.1，再按 `SAFE_USAGE_D.md` 关闭旧 HELD 行；这不阻塞现有 dev。
