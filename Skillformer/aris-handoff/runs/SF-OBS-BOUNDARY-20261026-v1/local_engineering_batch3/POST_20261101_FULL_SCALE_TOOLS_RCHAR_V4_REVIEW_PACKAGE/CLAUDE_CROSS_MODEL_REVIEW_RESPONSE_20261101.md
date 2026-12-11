总判定：BLOCK

阻塞集中在一件事：新工具的执行入口没有接上，上面两层绑定也不够。公式本身、门槛不回退、`-I -B`、完整包装链和首批计划都没有阻塞项。GPU 请求单独写在同目录的 `CLAUDE_GPU_STATUS_REVIEW_RESPONSE_20261101.md`，判定是 PASS。

无论这份判定如何，都不授权上传、服务器连接、真实数据、全量批次、A 批次、GPU 查询、K、A4、训练或科学结论。

清单本身 SHA `0f3ab151…1f36`、请求 SHA `13fe7726…9f6c` 都相符。清单列的工具和测试 SHA 我抽查了生产候选和前代文件，都相符。

## Blocking：2

### B1：执行入口仍然调用 driver v11，新公式跑不到

`scaleout_batch_runner_v1.py:125` 写死了 `import formal_scaleout_driver_v11 as driver`，并在第 127 行要求 `approved_driver_sha256` 等于这个文件的 SHA。包里没有新版 runner，全工具目录也没有引用 v12 的 runner，设计文档第 2 节的版本链也没有列 runner。

后果：

- `prepare_scaleout_batch_v2` 生成的 init 绑定的是 driver v12，runner v1 会报 “driver bytes are not approved”。
- 如果改绑 v11，v11 的 `derive_limits` 是旧公式，和 plan 里的新上限对不上，同样拒绝。

所以都是失败关闭，不会跑出错误结果，但用 `scaleout_batch_runner` 就无法运行任何新公式批次，“全量工具已接入”这个结论不成立。

最小修复：新增 runner 版本，改调 driver v12，保留 v1，并加一个测试，让 runner 和 v12 的绑定真正走到 `run_batch` 之前的 SHA 检查。同时要准备新的 `batch_sources`：现有 `batch_sources_v1.json` 的 `remote_tools` 还指向 worker v11、supervisor v9、receipt v3。这些在上传后才能定，要明确写进上传请求。

### B2：新工具用文件名加载旧版核心代码，不校验内容

`proc_io_supervisor_v10.py`、`formal_scaleout_remote_worker_v12.py`、`formal_parent_receipt_v4.py`、`formal_scaleout_driver_v12.py` 都是薄包装：按同目录文件名加载 v9、v11、v3、v11，模块名还叫 `..._pinned`，但**没有检查 SHA**。`formal_rchar_formula_v4.py` 也是普通 import。

运行时的绑定只覆盖包装层：worker request 固定 v12、v10、v4，runner 固定 driver v12。真正做进程计量、清理和超限判断的 v9，以及握手和门禁的 v11，都没有被绑定。如果服务器目录里这些同名文件是旧的或错配的，运行不会拒绝，回执和 READY 行显示的仍是合法的 v12 和 v10 SHA。

这回答的是请求第 2 节第 3 问：现在的 SHA 和 provenance **不足以**拒绝错配的旧工具。这不是新增安全框架。这条路径是在服务器上运行的计量和进程清理代码，请求把它列为严格审查范围，而同一作者的 `formal_a_lidar_filter_v4.py` 已经用固定 SHA 校验加载了相同模式的依赖。

最小修复：照 v4 过滤器的做法，在包装层写入被加载文件和公式模块的固定 SHA，不符就拒绝启动。

## Non-blocking

- **N1：worker 到回执的测试用的是替身，报告说得过头。** `test_v12_worker_emits_v4_receipt_spec_and_v12_identity` 的 `Fixture` 里，`formal_parent_receipt_v3.py` 是测试写的几行替身（`test_formal_scaleout_remote_worker_v11.py:41-46`）。所以这个测试没有运行真实回执 v4，`LOCAL_TEST_REPORT_V1.md` 写“worker→receipt 测试确认……”，读起来像真实链路。

  我自己写了临时测试补上这一段（真实 worker v12、真实 supervisor v10 和包装链、真实回执 v4 加 v3，提取器是现有 stub），D0 和 A 都通过：`ENGINEERING_ACCEPTED`，回执 limits 正好五项，`rchar` 等于新公式，`rchar_formula.max_records` 正确，canonical 正确，v3 的 `load_receipt` 接受，supervisor schema 是 v6。脚本在同目录 `CLAUDE_REVIEW_HARNESS/review_real_v4_chain.py`。建议改成正式测试，并更正报告。
- **N2：服务器目录必须放齐全部同名依赖。** 包装层要求 v12 和 v11、v10 和 v9、v4 和 v3、公式模块都在同一目录。上传请求必须列全，否则启动就失败。
- **N3：driver 不检查 `rchar_formula`。** v12 的 driver 只比较五个 limit，公式 provenance 只有验收器 v3 看。上限数值已由 driver 自己算出并比较，所以不算阻塞。
- **N4：验收器 v3 仍只支持 D0/V0。** A 要另外的验收方式。
- **N5：首批计划是当下的快照。** 它绑定 D0 revision 8。运行前如果账本变了，要重新生成。

## 分项结论

| 项 | 结论 |
|---|---|
| 公式链 | 成立。driver、worker、supervisor、receipt、validator 都用同一模块和同一 `max_records`，worker 和 receipt 拒绝旧公式。`max_records` 来自运行前的冻结规则。未接入 runner 见 B1 |
| 门槛不回退 | 成立。物理读公式和 I/O 门槛未改；v9、v11 的计量、清理、门禁都是复用，没有重写。worker 和 receipt 用“影子值”调用旧校验，我读过，只替换了 rchar，其他校验保持原样 |
| 工具绑定 | **不足，见 B2** |
| `-I -B` | 成立。我跑了测试，11 个入口都能启动。服务器调用方式没有变化 |
| 完整包装链 | 成立。v10 和整条包装链在 WSL 真实运行；真实回执这一段我另外验证过，见 N1。真实提取器没有运行 |
| 首批计划 | 成立。8 个 D0，四城各 2 个，都来自冻结表和当前账本的 `NOT_STARTED`；veh-30 和 calib04 都 deferred 且原因正确；其余 160 个明确 deferred；总量和 validation 文件一致（读盘 5,808,724,062 B、墙钟 1,142 秒）；状态是 `PREPARED_LOCAL_ONLY_NOT_EXECUTABLE`，绑定当前 head `b894caf4…`。估算写明不是保证。我没有逐父日志重算读盘和 rchar 的估算 |
| 旧版本保留 | 成立。前代文件 SHA 与清单一致 |
| GPU 汇总请求 | PASS，见单独文件 |

## 实际运行和读取了什么

- **运行：** `test_scaleout_rchar_v4_package.py`，Windows `-I -B` 9 项（2 项跳过），WSL `-I -B` 9/9，都通过。我的临时测试 `review_real_v4_chain.py`（WSL，合成数据，只写临时目录）。`plan_check.py` 和清单核对脚本，只读。
- **读取的已存工程记录：** 首批计划的三个 JSON、`parents.csv`、D0 账本 revision 8、`batch_sources_v1.json`。
- **没有做：** 没有连接服务器，没有读 DB、地图、真实或 mini 数据、数组，没有查 GPU，没有改 `execution_policy.json`，也没有发送外部 API 包。除这份回复、GPU 回复和 `CLAUDE_REVIEW_HARNESS/` 下的脚本外，没有写项目文件。

## 审查者身份

模型 Claude Opus 5.5（`claude-opus-5-5`），提供方 Anthropic。代码作者是 Codex，所以是 cross-family。**会话不是 fresh。** 这个会话提出了 rchar 方向和“D0/V0 不等 A”，也做过前几轮复审。

本判定不授权任何服务器动作或实验。
