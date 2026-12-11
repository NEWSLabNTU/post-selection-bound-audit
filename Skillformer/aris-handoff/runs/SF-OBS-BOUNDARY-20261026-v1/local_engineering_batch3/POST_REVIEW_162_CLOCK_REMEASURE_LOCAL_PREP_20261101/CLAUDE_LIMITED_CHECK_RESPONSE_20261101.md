结论：BLOCK

阻塞只有一处：新 runner 写出的时钟记录，driver 不接受。除此之外的核对项都成立。这个结论不授权初始化条目、时钟重测、批次、服务器、GPU 或实验。

本轮核对对象的 SHA 全部相符。真实 policy 仍是 `c2b58187…218f4a`，旧 light runner 仍是 `fdc29f93…eaf`。

## Blocking：1

### B1：`clock_measurement.json` 多了一个字段，driver 会拒绝

- `aris-handoff/tools/scaleout_clock_runner_v1.py:195-202`：runner 先把 `driver_formula` 写进 `result`，再用 `clock.write_record` 写成 `clock_measurement.json`。
- `aris-handoff/tools/formal_scaleout_driver_v11.py:201`：driver 要求 `set(value) == CLOCK_MEASUREMENT_KEYS`，第 84-86 行只列了七个字段，不含 `driver_formula`。

我用真实 gate、真实 runner 和 policy 副本跑了一遍，只把 `Popen` 换成返回合成 `date` 输出（慢约 240 秒），然后把产物交给真实的 `validate_clock_measurement`：

| 记录 | driver 结果 |
|---|---|
| runner 写出的原样记录 | `Refused: clock offset measurement identity differs` |
| 同一记录去掉 `driver_formula` | 接受，offset -241 |

**后果：** 用户批准并执行后，runner 会报 `CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE`，唯一一次机会也用掉了，可到了首批建 plan 或运行时，这份记录才被拒绝。请求第 3 节第 7 条写的“使用前 driver 再验证”实际过不了。

**测试没发现的原因：** `test_valid_synthetic_clock_output_passes_actual_driver_formula` 只断言 `summary["result"]["driver_formula"]`，没有把记录交给 driver 的验证函数。runner 只是自己算了一遍公式。

**最小修复：**

1. `clock_measurement.json` 只写 `clock.measure` 返回的七个字段。`driver_formula` 只放进 SUMMARY。
2. 加一项正式测试：把 runner 产出的记录交给真实的 `validate_clock_measurement`，包括 offset 约 -240 的正例。
3. 更新 runner SHA、init JSON、请求（新版）和报告。不要改旧证据。

## 其他核对项

| # | 项 | 结论 |
|---|---|---|
| 1 | 绑定新条目和新记录根，不能借旧 PASS 重开 | 成立。runner 和 gate 的条目名、记录目录都是写死的，也不调用旧 runner。消耗后再打开会被拒绝，我试过 |
| 2 | approval 不能选额外开关；runner 要求恰好 3 个 true | 成立。gate 打开时只设固定的 3 个开关，approval 没有动作和开关字段。多一个开关，`true_switches` 和 runner 都拒绝 |
| 3 | 唯一远端命令、`shell=False`、一次性、占用门禁 | 成立。远端命令是 `/usr/bin/date -u +%s.%N`，没有重试和清理。gate 和 runner 都核对占用事实 |
| 4 | 公式 | 成立。runner 第 129-133、193 行与 driver 第 214 行一致。请求已改用这个公式，并写明不能用“不慢于 -300” |
| 5 | 测试和失败证据 | 基本成立，缺口见 B1。我重跑了一次：6/6 通过。只替换 `Popen`，路径常量指向副本。Attempt 1 的失败证据保留（exit 1） |
| 6 | 真实 policy、旧 runner、init JSON | 成立。没有新条目。init JSON 的 SHA 绑定与当前文件一致，但修复后要重新生成。在副本上 init，只新增这一个条目 |
| 7 | 首个历史 D0 排到首批之后 | 成立。现有 8 个父日志的计划本来就把它 deferred，报告也明确写了这是用户的决定 |
| 8 | 时钟依赖和缺项 | 成立，但建议补两项，见下 |
| 9 | 旧 transport 残留字段 | 成立。我在 `aris-handoff` 和 `.aris` 下搜索 `.py`、`.sh`、`.ps1`、`.bat`，两个字段名都是 0 命中。runner v3 的 `require_policy` 要求主开关为 true，当前都是 false。三个固定记录目录也都已存在。结论限于现存代码，与报告一致 |

## Non-blocking

1. **缺项清单建议加一项：拿真实 bundle 走到 worker SSH 启动前。** 启动前，用真实 gate、runner v2、真实 `run_batch`、policy 副本和真实 plan，只替换 `Popen`。这能把上次复审留下的那段缺口（runner v2 到真实 `run_batch` 没连起来跑过）补上。B1 这种问题也会在这一步暴露，因为 `validate_plan` 会读时钟记录。
2. **时钟记录要在整批运行期间都不过期。** driver 在每个父日志启动前都重新验证年龄（第 731 行），上限 24 小时。首批极端上界是 6 小时 24 分，所以记录最好在启动前 17 小时内测得。
3. **余量很小。** 上次 offset 约 -240，RTT 1 秒时左边是 -271，离 -300 只差 29 秒。如果服务器时钟继续变慢，公式会失败。这是真实风险，不是工具问题。
4. **负例还能再加。** 窗口编号为空、已释放、未担保这些情况，代码里都有检查，测试只覆盖了不足 20 分钟这一种。

## 实际运行和读取了什么

**运行：**

- `test_scaleout_clock_policy_to_ssh_boundary_v1.py`（Windows，`-I -B`）。它会建 `CLOCK_LOCAL_TEST_TEMP` 空目录，这个目录原本不存在，我跑完后删掉了。
- 我自己写的探针：真实 gate 和 runner 在 policy 副本上，合成 `date` 输出，再交给真实 driver 验证。临时目录已删除。
- 全文搜索两个旧字段名。

**读取：** 核对请求，新 runner、gate 和测试，时钟请求 v2，init JSON，三份报告，`server_clock_measure_v2.py`，driver v11 的相关部分，`scaleout_light_runner_v4.py` 和 `first_d0_server_request_runner_v3.py` 的相关部分。真实 policy 只读。

**没有做：** 没有连接服务器，没有运行真正的 SSH，没有读真实数据或数组，没有查 GPU，没有改 policy，也没有写批准文本。除这份回复外没有写项目文件。

## 审查者身份

Claude Opus 5.5（`claude-opus-5-5`），Anthropic。作者是 Codex，所以是 cross-family。**会话不是 fresh。** 这个会话指定了这次修改的范围，也做过前面的复审。
