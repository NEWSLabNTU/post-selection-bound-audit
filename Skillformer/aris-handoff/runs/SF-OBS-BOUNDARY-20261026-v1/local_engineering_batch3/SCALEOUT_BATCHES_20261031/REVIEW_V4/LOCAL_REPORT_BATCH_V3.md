# 校准批次工具的本地报告 v3（复审 129 之后）

状态：`LOCAL_ONLY / NOT_REVIEWED / NO_SERVER_ACTION / ALL_SWITCHES_FALSE`

作者 Claude Opus 5.5。没有连接服务器，没有打开 DB、地图、数组或标签，没有上传任何文件。真实 policy 没有变（`0a2d9f2c…c395`）。之前的报告继续有效，这里只写变化。

## 1. 阻塞项

释放查询把检查失败或读不到当成没有残留。采用复审给的流程层面的最小修法：

- `scaleout_release_check_v2.py` 不再有“可以释放”的结论。结果只有 `RESIDUE_FOUND`、`NOTHING_FOUND_NOT_A_RELEASE`、`INCOMPLETE_OUTPUT`，退出码都不是 0。
- 释放只看每个已启动父日志的退出证据（执行请求 v3 第 5 节）。
- 不释放之后，解除需要该 attempt 的 supervisor 退出证据，再加查询没有发现残留。拿不到 supervisor 证据，占用继续，要不要放行由用户决定并记录风险。

复审列出的两个反例（`ps` 失败但标记齐全；相关进程不可读但没有路径匹配）现在都得到 `NOTHING_FOUND_NOT_A_RELEASE`，不解除占用。有测试。

## 2. 非阻塞项

| 项 | 处理 |
|---|---|
| N1 上传 stderr | 批次 runner 现在要求 stderr 为空，否则判失败，有测试 |
| N2 `run_step` 异常路径 | **没有修。** 这在已复审的轻量 runner v4 里，批次 runner 已捕获异常并把原因写进 SUMMARY，但这种情况下没有 outcome 文件 |
| N3 部分父日志成功后到截止线 | 执行请求 v3 第 5 节写明：按已启动父日志的证据判断，可以释放，但不能登记为全计划完成 |

## 3. 验证

| 项 | 结果 |
|---|---|
| Windows Python 3.9 | 171 项，13 项跳过（只能在 Linux 运行），其余通过 |
| WSL Python 3.9 | 199 项，1 项跳过（只能在 Windows 运行），其余通过 |
| 变异 | 38 个，37 个抓到，4 组基线干净。没抓到的 `script_second_run_allowed` 是冗余检查：去掉后 `mkdir` 仍会因目录存在而失败 |

gate v8、prepare 工具、真实来源文件、样例 bundle 都没有变。

## 4. 未覆盖

真实提取器、supervisor v9 和回执 v3 在服务器上的整条链从未跑过，第一个批次就是第一次。占用约定是人工流程。释放的判断也是人工的，代码不强制。读取服务器上的 `supervisor_receipt.json` 还没有写成工具，要到真的需要时单独写请求。另一主线的规则属于 v0.88.1。
