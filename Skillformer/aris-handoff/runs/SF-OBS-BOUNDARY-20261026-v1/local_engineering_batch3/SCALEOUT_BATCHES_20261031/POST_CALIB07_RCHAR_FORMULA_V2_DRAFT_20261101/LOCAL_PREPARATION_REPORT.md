# rchar 公式 v2 草案本地准备报告

## 1. 结论

已形成一个独立、未激活的 v2 草案：在现行公式上增加

```text
record_term_bytes_per_record * pre_run_pinned_max_records
```

系数状态固定为 `UNSET_PENDING_FIRST_A`。没有系数时模块失败关闭；本轮没有选系数、改生产代码、改 policy、连接服务器或解锁 calib04。

物理读盘公式和 I/O 门槛保持原样：

- `read_bytes_limit = shard_bytes + map_bytes + 2 GiB`；
- 启动 PSI some/full avg60 为 `2.0 / 1.0`，连续两次；
- 硬 PSI some/full avg60 为 `10.0 / 5.0`。

上述生产快照来自只读核对：

- `aris-handoff/tools/formal_scaleout_driver_v11.py` 第 239–256 行；
- `aris-handoff/tools/formal_scaleout_remote_worker_v11.py` 第 56–68、325–330 行。

生产 driver、worker、监督器和既有请求均未修改。

## 2. 为什么记录项使用 `max_records`

硬上限必须在打开 DB 前固定，实际记录数只能在运行后知道。因此草案用已写入请求的预运行 `max_records` 作为 `record_budget`，不允许以实际结果反向选预算。该绑定仍是草案的一部分，须与公式和系数一起复审；它不是 A 实际记录数的预测。

## 3. 系数边界

本轮不定系数。已有七点全部是 D0/V0，描述性模型仍有明显留一误差和外推分歧；`rchar / record` 还混入每父日志固定启动、导入和读取成本。至少等首个真实 A input-only 工程点通过验收后，才可提出系数估计、安全余量和向上取整规则，并另走版本化、跨模型复审与用户批准。

## 4. 合成验证

解释器：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`，Python `3.9.13`。

有效证据为 `SYNTHETIC_TEST_EVIDENCE_V2/`：9 项标准库合成整数测试全部通过，退出码 0。覆盖：未设置系数失败关闭、类型和正值检查、记录项精确算术与单调性、候选不降低现行基线、物理读公式、I/O 门槛快照、未激活状态和 calib04 锁定状态。

`SYNTHETIC_TEST_EVIDENCE_V1/` 是保留的不完整第一次封装证据。测试子进程产生了 stdout/stderr，但 Python 3.9 不支持该封装器使用的 `Path.write_text(..., newline=...)`，所以封装器在写退出码前报错。没有把它认定为有效测试，也没有覆盖；新建 v2 封装器后只运行一次并成功。

测试明确没有使用网络、服务器、真实/mini 数据、数组、GPU 或安装操作。

## 5. 验证不能证明的事项

本轮不能证明：

- 应采用何种系数或安全余量；
- v2 能保证任一真实父日志不超限；
- 首个 A 点或 A 通路本身合规；
- 物理读盘/I/O 门槛足以消除共享服务器影响；
- calib04 可以执行。

这些都必须等待后续证据、复审和用户逐项决定。本草案没有执行入口，也没有正式授权效力。

## 6. 受保护文件

本轮没有修改：

- `aris-handoff/config/execution_policy.json`；
- `aris-handoff/refine-logs/EXPERIMENT_TRACKER.md`；
- `aris-handoff/MANIFEST.md`；
- `.aris/meta/events.jsonl`；
- `aris-handoff/AMENDMENT_REQUEST.md`。
