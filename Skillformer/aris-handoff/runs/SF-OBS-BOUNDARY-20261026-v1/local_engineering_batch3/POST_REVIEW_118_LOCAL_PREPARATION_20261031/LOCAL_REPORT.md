# 复审 118 之后的本地准备报告

状态：`LOCAL_ONLY / NOT_REVIEWED / NO_SERVER_ACTION / ALL_SWITCHES_FALSE`

作者 Claude Opus 5.5。复审 118 判 driver v10、worker v9、supervisor v7 PASS，附 4 项非阻塞。本轮处理这些非阻塞项，并写校准之前需要的工具。没有连接服务器，没有打开 DB、地图、数组或标签，没有改真实 policy，也没有上传任何文件。

## 1. 复审 118 的非阻塞项

| 项 | 处理 |
|---|---|
| N1 失败证据 | worker v10：门禁失败时，已读样本进入失败输出；超时错误带上 stop failure 详情。driver v11：保存握手时序 `handshake_timing.json` |
| N2 真实回执 | 新测试 `test_formal_scaleout_worker_v10_real_receipt`：真实 supervisor v7、真实包装链、真实回执 v3。提取器是替身，但写真实的 store 和 manifest。覆盖成功、stdout 与 summary 不符、manifest 被改、非零退出 |
| N3 变异基线 | 变异检查改为每次使用完整工具副本，失败项与基线比较，见第 5 节 |
| N4 文档 | 设计 v9。**没做：** transport、`formal_data_supervisor_v3` 和 launch 规则的离线核对；复审包里仍不含 transport（含服务器地址）和 launch 工具（不在本项目内） |

worker v10 和 driver v11 除以上改动外，与复审 118 通过的版本相同。supervisor v7 没变。

## 2. 新工具

- **`formal_scaleout_batch_builder_v1.py`**：本机生成一个批次的提取 request、control policy、worker request、driver plan 和上传清单。不连接任何东西。所有比较值都从已验收的 stat 和地图报告推导。control policy 是候选状态，不等于授权。
- **`update_execution_policy_gate_v6.py`**：新 policy 条目和三个轻量动作的开关。只改目标条目，其他字节不变。
- **`scaleout_light_runner_v1.py`** 和 **`scaleout_handshake_probe_v1.py`**：`tool-upload`、`clock-measure`、`handshake-probe`。都不读数据，命令里都没有另一主线的路径。
- **`tool_upload_prepare_v1.sh`、`tool_upload_finalize_v1.sh`**：由准备脚本按当前文件 SHA 写入。
- **批次执行的 gate 和请求还没写。** 等握手探针在真实 SSH 上通过之后再写，因为探针可能改变实现。

## 3. 用真实文件核对的结果

- 校准的 10 个父日志（D0、V0、A 都有）全部能生成 bundle，并通过 worker 的逐项比较。
- 生成的每一份 request 和 control policy，都被**真实的** `formal_data_boundary_v5.load_scope` 接受（在 WSL 离线运行，用真实 freeze、parents 和 contract；不打开 DB）。这说明它们符合真实提取入口的检查，包括 `max_records`、DB 清单、角色和 targets。
- 生成的 plan 被 `driver.validate_plan` 接受（policy 是合成的）。
- 生成的 worker request 在文件就位后被真实的 `worker.validate_request` 接受（服务器目录是临时目录）。
- 真实提取器没有运行，真实数据没有读取。

## 4. 测试

| 环境 | 结果 |
|---|---|
| Windows Python 3.9：driver v11、真实报告、时钟工具、gate v6、runner、批次工具 | 99 项，5 项跳过（只能在 Linux 运行），其余通过 |
| WSL Python 3.9：supervisor v7、worker v10、真实链路、真实回执、上传脚本、探针、批次工具（含真实提取入口） | 95 项通过 |

gate v6 的状态机在真实 policy 的副本上运行。上传脚本用 `env -i` 加 `bash -s` 运行，只改了 `WORK`。探针脚本用真实管道运行。

## 5. 变异检查

47 个，每个都在完整工具副本上运行，只统计比基线新增的失败。结果在 `MUTATION_RESULTS.json`。

- 第一轮 44 个抓到，3 个没抓到：`builder_allows_b`（测试先被另一处拦住）、`gate_changes_other_entries`（防御性检查没有测试）、`runner_probe_no_ready_pin`（第二道检查拦住了）。补了测试后只重跑这 3 个，都抓到了，见 `MUTATION_RERUN_AFTER_NEW_TESTS.json`。
- 基线：5 组退出码 0。driver 组有 1 项失败：`test_real_first_d0_request_matches_the_real_stat_and_map_reports`，它在临时目录里因目录联接（junction）通不过 realpath 检查；在正常目录下通过。这一项相关的变异可能被掩盖，不算完全干净的基线。

## 6. 未覆盖

- 没有在服务器上运行。真实 `ssh.exe`、sshd、远端 shell 和握手的组合未验证，这正是握手探针要做的。
- 真实提取器和真实数据没有走过这条链。
- 批次控制文件上传和批次执行的 gate、请求都还没写。
- 另一主线 launch 工具的判定规则没有核对。
- 首个 D0 导入放到 finalizer 之前。

## 7. 此前同模型验收的记录

stat 上传和四城地图复查、报告回传，当时由执行者（Claude）自己验收，用户接受了这种方式，但约定要跨模型核对。这些动作用的是 runner v2，代码经过复审 101（Claude 对 Codex 代码的 cross-family 复审）。相关的 `ACCEPTANCE_REPORT.md` 和 `SUMMARY.json` 放在复审包里，请复审者只读核对：记录的证据是否支持 PASS。不需要重新审 runner v2。
