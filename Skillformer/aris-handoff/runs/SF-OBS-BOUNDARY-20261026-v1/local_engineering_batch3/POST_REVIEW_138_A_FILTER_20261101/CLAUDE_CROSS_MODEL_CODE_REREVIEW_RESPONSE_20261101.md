唯一总判定：PASS

被审文件：`aris-handoff/tools/formal_a_lidar_filter_v3.py`（SHA `60176898…99c1`）及其测试（`2f2f92f4…7e51`）。请求 SHA `3e66b3b9…0a06`。请求固定的 12 项 SHA 都已核对，相符。

这个 PASS 范围很窄：**独立过滤模块，在合成数据上**。它不说明过滤器在真实父日志上能跑通，不说明已接入 K，也不说明 lidar 代理与完整规则相符。它不授权，也不禁止 A 提取、服务器动作、K 冻结或 Y_A。

## 1. BLOCKING

无。

## 2. NON-BLOCKING

### R1：v3 带来的回退，CLI 在项目标准的 `-I -B` 下无法启动（第一次真实 CLI 运行之前要修）

`formal_a_lidar_filter_v3.py:27` 新增了同目录导入 `from formal_data_boundary_v3 import ...`，但文件里没有 `sys.path` 处理。Python 的 `-I` 模式不把脚本目录放进 `sys.path`，所以 `python -I -B tools/formal_a_lidar_filter_v3.py ...` 会在进入 `main` 之前报 `ModuleNotFoundError`。v2 只用标准库，没有这个问题。

依据：

- 本目录 `LOCAL_SYNTHETIC_TEST_ATTEMPT1/windows_stderr.txt` 就是同一种失败，测试文件因此才加了 `sys.path.insert`。
- `scaleout_batch_runner_v1.py:157` 也是这样处理的。
- 测试抓不到：它在测试进程里调用 `subject.main`，路径已经被测试文件加好了。

这是静态推理，没有运行。

判非阻塞的理由：它在读取任何文件之前就明确报错，不会产生错误结果；现在也没有安排真实运行。但这个判断取决于“还没有真实运行”。要在 K 集成或第一次真实 CLI 运行之前修复，修改后的版本由集成复审覆盖。作为模块导入不受影响。

### R2：N1 的测试只做到一部分

三项测试确实调用了真实的 `anchors()` 和 `sample_grid()`，断言也符合源码（逐项推演过）。但：

- 只有 `test_real_anchors_initial_history_failure_shifts_origin` 把结果送进过滤器。规则帧和第一段短这两项只检查提取器，没有检查过滤器。
- 报告第 3 节写第一段短时“仍在严格 150 ms 内”。算术上对（早 50 ms），但没有测试断言这一点。
- `lidar_anchor_in_gap` 这个原因没有任何测试。这恰好是 A 才有的情况：理想点越过段尾不到 150 ms 时，提取器选段尾帧，历史通过，A 保留这条候选。静态看 `_lidar_reason` 的处理是对的。
- 测试的 timeline 不是从 `synthetic_frames` 生成的，两边的段边界不一致。第 262 行的用例只依赖原点，所以结论不受影响。

建议在集成前补上：用同一组帧生成 timeline 和候选，走完整过滤。

### R3：匹配规则文档没有跟上

没有 v3 规则文档。`A_LIDAR_FILTER_MATCHING_RULE_V2.md` 第 2 节写 record_id 是“canonical JSON … 的 SHA-256”，没有提结尾换行，这正是 B1 的根源；第 1 节也还写着 v2。建议另存一份，明确写出换行。

### R4：上轮 N1 的真实风险仍然存在

测试把“偏移 ≥ 150 ms 就整次中止”固定成了预期行为，这符合失败关闭。但一条父日志就能挡住全部 A 的 K 占用，真实频率未知。第一个 A 批次的 anchor 或 D0/V0 的逐条比较可以估计它。真的发生时，怎么处理是实质问题，要交用户决定，不能放宽容差。

### R5：上轮其余项，继续非阻塞

- N2（lidar 与完整规则的两个方向）：符合用户决定的代理口径。决定第 4 条的比较要分方向报告。
- N3、N4（A 角色和 manifest 绑定、K 集成）：在“独立模块、未接入 K”的范围内不阻塞，因为没有真实调用方。但这是推迟，不是解决：**在集成通过复审之前，`formal_k_select_v3.select_k` 的 A 输入依然未过滤，不能用于真实 K。**
- N5：第 497-498 行仍是 `return`，不是 `skipTest`；写入失败仍无故障注入。
- N6：逐候选重算时间线未改，只有效率问题。

## 3. 上轮 B1 与 N1 的处理结论

| 项 | 结论 |
|---|---|
| B1 | **关闭。** `:76` 用的 `record_identity_canonical` 就是 `formal_data_boundary_v3.canonical`，与 `formal_data_extract_v5.py:50`、`formal_data_load_v3.py:44-45` 相同。复用同一函数，不会再分叉 |
| 两种 canonical 分离 | 安全。身份用带换行的；报告和候选索引用不带换行的；互不混用。`formal_data_boundary_v3.py` 只导入标准库，导入没有副作用，也不打开新的数据路径 |
| 测试独立性 | 成立。字面字节和完整 SHA 不由被测函数生成（`:21-27`），我用 `sha256sum` 独立算过，是 `54898d35…91d1`。候选的 ID 改由测试自己的实现生成（`:30-36`、`:200`）。真实 `validate_input_record` 接受后再进入过滤器（`:220-228`） |
| N1 | **部分处理。** 见 R2、R4 |
| 相对 v2 的 diff | 只有 docstring、一行导入、报告 schema、`identity_record_id` 一行和文件结尾空行。复审 140 的三项没有回退 |
| attempt4 / attempt5 | attempt4 的 `ORCHESTRATION_FAILURE.md` 如实说明封套失败，没有 summary；v4 到 v5 的脚本差异只有目录、编号和 `$true`。attempt5：两端退出码 0，都是 `Ran 18 tests … OK`，stdout 相同 |
| calib02 第二份 addendum | 正确撤回“尾点解释合理”，保留“原因未知、没有读排除文件”，没有改历史文件。一个小限制：它引用的提取器网格计数（`GRID_RECHECK.txt`）用的是探针原点，不是提取器实际原点。这三个父日志的数字都相符，不影响结论 |

## 4. 审查范围和未验证内容

- 只读静态审查。没有运行代码或测试，没有连接服务器，没有读真实或 mini 数据、数组或 208 字节排除文件，没有运行 loader 或 K，没有改 policy（SHA 仍是 `b3651a45…a76c`），没有发送 API 包。
- 用过 `sha256sum`、`diff`、`grep` 和文件读取。18/18 的结论来自保存的日志，不是我跑出来的。
- 除这份回复外没有写文件，归档由执行者完成。
- 过滤器从未接触真实候选。真实 `stdout.json` 的结构只与探针源码核对过，没有实际走过 `timeline_index`；我没有读取这些文件来验证。**所以第一次真实运行可能还会暴露问题。** 合成测试抓不到 B1 就是例子。

## 5. 审查者身份

- 模型 Claude Opus 5.5（`claude-opus-5-5`），Anthropic 家族。代码作者是 Codex，这次是 cross-family。
- **会话不是 fresh。** 这个会话写过交接文档和 calib02 报告，提出过过滤方案，也做了上一轮复审（142），所以可能偏向自己提的方案，也可能只盯着自己上轮提的问题。
