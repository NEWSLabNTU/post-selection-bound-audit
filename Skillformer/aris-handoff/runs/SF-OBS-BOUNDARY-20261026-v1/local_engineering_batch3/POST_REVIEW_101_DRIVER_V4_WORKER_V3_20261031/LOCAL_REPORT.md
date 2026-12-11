# driver v4 和 worker v3：本地实现报告

状态：`LOCAL_ONLY / NOT_REVIEWED / NO_SERVER_ACTION / ALL_SWITCHES_FALSE`

作者 Claude Opus 5.5（`claude-opus-5-5`）。作者不复审自己的代码，需要 cross-family 复审。本轮没有连接服务器，没有打开 DB、地图、数组或标签，没有改真实 policy，也没有上传任何文件。

## 1. 改动

| 来源 | 改动 |
|---|---|
| 复审 095 P2-2 | plan 和 request 都记录真实时间、`clock_safety_margin_seconds`（固定 300）、`server_clock_offset_seconds`、`mainline_time_clock_basis`。旧的 `start_deadline_utc` 和 `next_mainline_action_utc` 字段会被严格键校验拒绝 |
| 复审 095 P2-2 | 截止线只有一个公式：`min(真实开始截止, 真实主线动作 − 2880) − 300`。basis 为 `server` 时先换算：`主线动作 − offset` |
| 复审 095 P2-2 | offset 缺失、非整数（含布尔）或慢于 −300 秒时拒绝 |
| 复审 095 P2-2 | plan 必须 pin 一份时钟测量记录，其 offset 与 plan 相同 |
| 本轮发现的缺陷 1 | v3 比较 `stat_report.parents_csv == plan.parents_csv`，包括路径。真实报告里是服务器路径，plan 里是本机路径，所以 v3 会拒绝全部真实报告。v4 只比较 SHA，地图报告同样处理 |
| 本轮发现的缺陷 2 | worker 的 `--grid-points` 和 `--per-record-bytes` 是必填参数，v3 既不要求也不替换这两个占位符，真实运行会在 argparse 失败。v4 已补上 |
| 跨机绑定 | driver 把截止线和 stat、地图报告 SHA 传给 worker；worker 用自己的 request 重算并比较，不同则在创建 attempt 前拒绝 |
| 复审 101 P3-3 | worker 在创建 attempt 前核对服务器上 stat 和地图报告副本的路径与 SHA。v2 要到提取结束后才发现 |

其余逻辑未改：账本、门禁值、磁盘余量、资源上限、超时、stderr 白名单、回执。旧的 driver v3（`9e814c88…41e9`）和 worker v2（`d5ea9b1b…d5a4`）原样保留。

## 2. 服务器时钟的处理

worker 用自己的时钟比较截止线，不应用 offset。按 offset −240 计算：

- 本机 driver 在真实主线动作前 53 分钟停止启动。
- 服务器 worker 在真实主线动作前约 49 分钟停止启动，仍比 2,880 秒（48 分钟）规则多约 1 分钟。

这与设计 v8 第 7 节的算术相同。设计 v8 写的是“写入 request 前手工减 300 秒”，复审 095 决定改为在代码中计算一次；本实现按复审 095。设计文档尚未更新。

## 3. 我自己定的参数（设计和复审都没有给出，请复审者判断）

- 时钟测量记录最长 24 小时，往返最长 30 秒。
- 比本机快的 offset 没有上限。快时钟只会让服务器更早停止，方向安全，所以按复审 095“慢于 300 秒时拒绝”的字面实现。
- 时钟测量只由 driver 校验，worker 不看测量记录，只校验 offset 字段。

## 4. 测试

| 测试 | 环境 | 结果 |
|---|---|---|
| `test_formal_scaleout_driver_v4` | Windows Python 3.9 | 25 项通过 |
| `test_formal_scaleout_v4_real_reports` | Windows Python 3.9 | 2 项通过 |
| `test_formal_scaleout_remote_worker_v3` | WSL，Python 3.9，服务器同款环境的本机副本 | 18 项通过 |
| 变异检查 | 同上 | 11 个单行破坏全部被抓到，见 `MUTATION_RESULTS.json` |

输出见 `TEST_OUTPUT.txt`。变异检查的两个基线中，`baseline_worker` 退出码是 1：`test_registered_warning_block_matches_first_d0_readback_exactly` 读取项目内的证据文件，放到临时副本后找不到。统计失败测试时已排除这一项；正常运行时它通过。

真实报告测试用的是本机已有的真实 `parents.csv`、已验收的 stat 报告和四份回传的地图报告；账本、policy 和时钟记录是合成的。它证明 v4 能接受真实报告，并推导出与地图复查请求相同的 S 和 M，也证实真实 stat 报告的路径确实与 plan 不同。

## 5. 未覆盖

- 没有在服务器上运行过，SSH 和真实提取链都没有经过 v4 和 v3。
- 时钟测量工具还没写，记录 schema `skillformer_server_clock_offset_measurement_v1` 目前只有 driver 一侧定义。
- 还没有生成真实 batch plan 和 worker request 的工具。真实地图报告的本机普通文件也还没生成，测试是从回传记录中临时取出的。
- 两份代码各有一份相同的截止线公式，有测试比较，但不是同一份代码。
- policy 中没有 v4 和 v3 的条目。
- 拉斯维加斯父日志对南北错位的检查力弱（回复 110），与本轮代码无关。
