# 本机恢复接合：现有 E 授权接口阻塞

状态：`BLOCKED_EXISTING_E_PRODUCTION_AUTH_INTERFACE`。这是接口核对结果，不是实现完成、测试通过或生产放行。

本轮只读取本机交付及计算文件 SHA-256。没有 SSH、服务调用、预占、转换、H5、测试运行或源码修改。输出目录创建前不存在。本目录只保存本次阻塞证据。

## 具体不兼容

既定恢复范围是第 0006 批 index-only → AutoBot gate-only → 第 0007–0020 批；既有第 0001–0005 批须作为已完成前缀绑定。

但现有 E v0.13 `external_approval_contract.py` 的 `validate_production` 第 91–97 行仍限定：

```python
ordered = [b['batch_id'] for b in source['batches']]
same(ordered, ['train-s02-batch-%04d' % i for i in range(1, 21)], 'formal batch order')
selected = plan['batch_ids']
if not selected or selected != ordered[1:1+len(selected)] or bid not in selected:
    raise Rejected('batch outside approved contiguous continuation range')
same(plan['already_completed_batch_ids'], ordered[:1], 'completed batch prefix')
```

因此，恢复计划若按事实绑定 `batch_ids=0006–0020` 和 `already_completed_batch_ids=0001–0005`，会被现有 E 生产校验拒绝；只把 D 的常规 start0002 限制改成独立 recovery 分支，并不能完成真实接合。这是源码静态结论，本轮没有运行生产函数来试错。

## 实际调用链

1. D0.46 `e_writer_adapter.py:58` 的 `run_writer` 调用 `prepare_writer`。
2. `prepare_writer:42–51` 要求 E 使用与 D 相同的外部批准，绑定同一 plan/request/admission，并实际调用 `module.validate_production(...)`。该调用在 D 的 H5 reserve 之前，但 D 会在第 49 行写出请求证据文件；不能概括成整个 D 路径绝对零写入。
3. E `run_dynamic_autobot_sample.py:25` 导入同一 `validate_production`；其原生 `execute:365–366` 再次调用校验，之后才到第 403–404 行创建 LedgerClient/WriterSession。因此跳过 D 侧一次检查也不能使未改的原生 E 接受恢复计划，且不在本任务范围内。

原文件及完整哈希见 `SOURCE_BINDINGS.json`。没有修改这些文件。

## 停止位置与需父会话协调的最小接口项

依本轮“超出规格的设计/接口调整停在具体缺口”的要求，停止在真实 E 授权契约接合处。需要其责任方明确提供：在保留原常规模式 start0002/仅首批已完成限制的同时，接受本次精确 recovery0006、后续0007–0020、已完成0001–0005，并继续绑定同一外部批准/计划/代码/本批 admission 的显式恢复授权分支。该接口尚未交付；本轮没有自行修改 E、伪造旧范围计划、使用 ISOLATION 批准替代生产批准，或用桩成功代替此缺口。

未执行本地 A–G 验收：它们须经新增实际 CLI，不能在已知真实 E 授权不兼容时只跑一套桩流程并称接合完成。本轮没有生成恢复 CLI、源码 diff、有效或 pending 新批准、最终候选计划或启动命令。既有候选与全部历史批准文件保持原样。正式批准没有被置 true。

这不是权限工具拒绝、pending approval 或不确定执行结果；是已核实的现有代码接口不兼容。无任何生产动作发生，亦没有被中断或遗留的本轮测试进程。

## 本次交付范围

仅 `REPORT.md`、`SOURCE_BINDINGS.json`、`HANDOFF.json` 和文件哈希清单。所有实现/测试结果明确为 `NOT_RUN_DEPENDENCY_BLOCKED`。不作生产总 PASS 或放行判断。
