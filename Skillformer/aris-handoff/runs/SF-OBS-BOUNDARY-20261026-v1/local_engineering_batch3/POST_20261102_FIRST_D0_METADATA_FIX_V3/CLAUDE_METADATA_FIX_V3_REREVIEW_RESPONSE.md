VERDICT: PASS

M1、M2 都已关闭，blocking 为 0。这个 PASS 只说明这个独立的元数据入口可以进入后续初始化和逐项批准准备。它不是服务器授权，不是真实数据验收，也不是科学结论。

manifest 的 26 个文件路径、大小和 SHA 全部相符。真实 policy 仍是 `3344ab2e…7adb`，没有元数据条目，固定记录目录不存在。

## M1：已关闭

我没有替换任何 `RECORD`，直接用真实 gate v2 和真实 runner v3，在 policy 副本上走完全程，只替换最终的 SSH `Popen`。喂给 runner 的 stdout 来自真实生成的脚本在 WSL 里的实际输出，比 Codex 的测试多验证了一层。

| 步骤 | 结果 |
|---|---|
| runner、gate 的 `RECORD`、`REQUEST`、`ENTRY` | 完全相同，`GATE` 指向 gate v2 |
| init v3 | 绑定新的 gate、runner 和请求 |
| runner 运行 | exit 0，`shell=False`，送出的正是 v3 脚本，本机超时 2,580 秒 |
| 同一条目再运行 | 拒绝：记录已存在 |
| `close --execution-started no` | **拒绝**：`cannot mark not-run after record appeared` |
| `close --execution-started yes` | 通过，开关全部关闭，attempts 为 1 |
| `record-result PASS` | 通过，仍全部上锁 |
| 再次打开 | 拒绝：`action was already consumed` |

上一轮的问题（只能记成“未运行”并允许重开）不再出现。走查结束后我把固定记录目录复制到自己的 scratchpad 并删除，确认它不存在。

## M2：已关闭

v3 脚本与 v2 脚本相比，确实只把那一行换成了单独的 `read_pressure`（逐字节比较成立），位于首次 `mkdir` 之前。阈值、30 秒采样、1,800 秒上限、receipt 命令和读取边界都没变。

我在真实生成的脚本上注入故障，只改服务器根目录和 `/proc` 路径，receipt 工具用替身：

| 故障 | exit | 目录创建 | STREAM_COMPLETE |
|---|---:|---|---:|
| `/proc/pressure/io` 缺失 | 1 | 否 | 0 |
| `/proc/loadavg` 缺失 | 1 | 否 | 0 |
| `/proc/meminfo` 缺失 | 1 | 否 | 0 |
| PSI 缺 `full` 行 | 1 | 否 | 0 |
| load1 不是数字 | 1 | 否 | 0 |
| 一直超限（等待缩短） | 1，`PREFLIGHT_TIMEOUT` | 否 | 0 |
| 目标目录已存在 | 2，`target_exists` | 已有目录未动 | 0 |
| 先超限后恢复 | 0 | 是 | 1 |
| 工具失败 | 2，`tool_exit` | 是，证据保留 | 0，无回执 |
| 正常 | 0 | 是，三个控制文件 mode 400 | 1 |

上面故障行里的前五种，上一轮都会放行或未覆盖，现在都拒绝了。

## Non-blocking

1. **字段缺失时 stderr 是空的。** 脚本因 `set -e` 直接退出，只有 exit 1，没有 `REFUSED` 字样。行为正确，出事时要从 exit code 和缺失的 `PREFLIGHT_PASS` 判断。
2. **批准时要知道 SSH 可能开很久。** 最长约 43 分钟（等待 30 分钟加工具 10 分钟），占用窗口要覆盖这段时间。
3. **15 个 `sf_bv2_*` 残留已如实披露且未删除。** 是否清理由用户决定，不影响任何工具。

## 未验证

真实 receipt 工具在服务器上的运行结果。这要等真实执行。工程验收和复审通过后，是否把首个 D0 导入账本仍由用户另外决定。

## 审查者、运行内容和读取范围

**身份：** Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。作者是 Codex，属于 cross-family。

**会话不是 fresh。** “改成等待门禁”的建议和 M1、M2 都来自本会话。

**实际运行：** 我的只读探针（Windows Python 3.9 `-I -B`）；真实生成的脚本在 WSL 的 `/tmp` 下运行，结束后已删除。没有重跑 Codex 的测试文件，因为它会写真实固定记录目录，我用上面的走查代替。

**写入：** 除这份回复外，没有留下项目文件。走查时固定记录目录短暂存在于本包内，已移到我的 scratchpad 并删除。没有动 `sf_bv2_*`。

**读取：** 本包文件、manifest 列出的旧版工具和 trace、receipt spec 与 decision 的 SHA。

**没有做：** 没有连接服务器，没有读 DB、地图、mini、数值数组或另一主线文件，没有用 GPU，没有改真实 policy，没有打印 SSH 选项或密钥路径。
