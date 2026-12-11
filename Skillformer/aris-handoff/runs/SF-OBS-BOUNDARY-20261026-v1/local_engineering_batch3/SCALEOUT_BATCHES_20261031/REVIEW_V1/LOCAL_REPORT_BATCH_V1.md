# 校准批次工具的本地报告

状态：`LOCAL_ONLY / NOT_REVIEWED / NO_SERVER_ACTION / ALL_SWITCHES_FALSE`

作者 Claude Opus 5.5。这一轮写校准批次需要的工具。没有连接服务器，没有打开 DB、地图、数组或标签，没有上传任何文件。真实 policy 自三个轻量动作登记之后没有变（`0a2d9f2c…c395`）。

## 1. 新工具

- **`update_execution_policy_gate_v8.py`**：由 gate v7 改来，差异见 `gate_v7_to_v8.diff`。每个批次一个条目。批准记录必须带另一主线的占用确认原话，否则拒绝。`control-upload` 不能读数据，也不能运行 driver。`batch-extract` 要求上传已 PASS，窗口至少 60 分钟。每个动作只有一次机会。
- **`scaleout_batch_runner_v1.py`**：`control-upload` 用一条 SSH，复用轻量 runner v4 的 `run_step`。`batch-extract` 把批准的 plan 和当前 policy 的 SHA 交给 driver v11。
- **`prepare_scaleout_batch_v1.py`**：本机生成角色账本、bundle、上传脚本和清单。批准之前运行，因为 plan 绑定用户给的时间。

## 2. 用真实文件核对的结果

- `batch_sources_v1.json` 由已验收的证据生成：地图报告正文的 SHA 与回传头相同，工具 SHA 与已上传的相同，freeze、parents、contract 的 SHA 与首个 D0 使用的相同。
- 真实提取器和依赖的 12 个文件 SHA，都与首个 D0 请求记录的 `code_sha256` 相同。服务器上的副本这次没有重新读取；worker 运行时会比对提取器和控制文件的 SHA。
- 演练（`REHEARSAL_OUTPUT.txt`）用真实来源文件，为第一个校准父日志生成 bundle，放在单独的 `REHEARSAL_SAMPLE` 目录，有自己的账本。真实 policy 的副本经 gate v8 `init`、上传 `open/close/record-result`、提取 `open` 之后，`driver.validate_plan` 接受，并生成了 worker 的远端命令。命令里没有另一主线路径。
- 真实账本目录仍然是空的。

## 3. 测试

| 环境 | 结果 |
|---|---|
| Windows Python 3.9 | 158 项，12 项跳过（只能在 Linux 运行），其余通过 |
| WSL Python 3.9 | 186 项，1 项跳过（只能在 Windows 运行），其余通过 |

包含复审过的旧工具的测试组。`test_scaleout_light_actions_v4.py` 里有一项时间断言放宽了（本机进程启动慢，−239 不算错），这是复审 124 之后的测试改动。输出见 `TEST_OUTPUT.txt`。

上传脚本在 WSL 里用真实 bash 跑：完整安装、第二次运行被拒、中途截断、内容被改。runner 的上传路径用真实子进程。

## 4. 变异

`MUTATION_RESULTS_BATCH_V1.json`，基线 3 组退出码 0、无失败。28 个变异（删掉了 1 个对应多余代码的变异）。第一轮 2 个因缺测试没抓到，补了测试后重跑，见 `MUTATION_RERUN_BATCH_V1.json`。`script_second_run_allowed` 没抓到：这是冗余检查，去掉后 `mkdir` 仍会因目录存在而失败。

## 5. 未覆盖

- **真实提取器、supervisor v9 和回执 v3 在服务器上的整条链从未跑过。** 第一个批次就是第一次。
- 上传脚本和 driver 到 worker 的真实 SSH 只由轻量动作间接验证。worker 主流程在服务器上没有运行过。
- 真实提取器在 V0、A、其他城市可能产生白名单之外的 stderr，这会让该父日志失败并停批。
- `true_next_mainline_action_utc` 在对方没有排期时由用户填最早时间，代码无法核对这个值。
- 占用约定是人工流程，gate 只检查批准记录里有这句原话。
- 另一主线的规则属于 v0.88.1；下一版工具的规则还要再确认。

## 6. 三个轻量动作的同模型验收

验收者是执行者本人。相关记录放在复审包里，请跨模型核对。批准记录如实写明，后两次用户只回复了“批准”。
