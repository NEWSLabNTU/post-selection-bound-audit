# CL v0.90 夹具结果

全部在本地运行，没有连接服务器。被测远端脚本 SHA：`442f668648cb9ea8530bc91e67225a6e861a8cb909663f8fcb9dcb4e8e138735`。

| 套件 | 平台 | 结果 | 证据 |
|---|---|---|---|
| 远端脚本夹具 | WSL Ubuntu 22.04，Python 3.10.12（非 root，uid 1000） | **109 / 109 通过** | `evidence\local_tests\remote_fixture_tests.summary.json`（3dae36b7…）、`.console.txt`（c33f02a6…） |
| 本地 runner | Windows，Python 3.9.13；ssh、连接清单均为注入的假对象 | **30 / 30 通过** | `runner_tests.summary.json`（f4f83464…）、`.console.txt`（12dc26ed…） |
| 变异检查（夹具是否有效） | WSL | **14 / 14 被抓到** | `mutation_check.summary.json`（bec7b980…）、`.console.txt`（ab69eb0f…） |

**限制：** 夹具用假命令和临时目录，证明脚本逻辑，不证明服务器上的真实行为。服务器与 WSL 的 Python 同为 3.10，但小版本不同（服务器 3.10.22）。CL87 同形命令在服务器上跑通过，新增的 `/proc/self/mountinfo` 读取和 `ActiveEnterTimestamp*` 属性没有在服务器上跑过；若取不到，该项如实记录，不影响其他节。

## 1. 四类结果

| 类 | 夹具 | 结果 |
|---|---|---|
| 成功 | `checker_plan.json` | 内容完整，`cap_hit` false，全文 SHA 正确 |
| 缺失 | 驱动 `.stderr.log`；`expected_set.json` | 记 `FileNotFoundError` 并继续；记 `exists: false` |
| 无权限 | `plan_write.json`；点名产物文件；`app.slice/memory.swap.events` | 逐字记 `PermissionError(13…)` 并继续 |
| 超限 | `shell_write.stderr`（100 KiB） | 尾部 64 KiB，`complete` false，`cap_hit` true，`tail`，不从尾部冒充全文 SHA |
| | `BATCH_RECEIPT.json`（> 2 MiB） | 首部 32 块，无全文 SHA，引用表跳过 |
| | 驱动日志（> 2 MiB） | 尾部 2 MiB，仍能找到本批的行 |
| | `checker.stdout.json`（65 MiB 稀疏文件） | 超 SHA 上限，不算 SHA，记未完整 |

每个场景都核了：每行是 JSON；节序正确；末行 `done`；夹具树前后不变；输出无哨兵内容；命令都在白名单内；审计日志中打开和列出的路径都在白名单内；`0.h5`、`file_list.pkl`、`provenance.jsonl`、`native.log` 从未被打开。

## 2. 误指旧 0003 或其他批次路径时拒绝读取（附言第 4 条）

每个目标目录都放了哨兵内容；输出中未出现。

**场景 M：常量整组改成旧 0003（彼此自洽，模拟漏改的派生）**
- `binding` 行报告 `identity constants differ from the pinned IDENTITY_SHA256`。
- 7 个批次节（控制目录、驱动日志、单元状态、产物、两类日志、账本）全部 `refused`。
- `P` 之下没有任何打开或列目录；没有 journal 查询（list-boots 除外）；旧单元名从未进入命令。

**单独改一个常量也被拒绝：** UNIT、RUN、TOKEN、RECEIPT_SHA256、PRODUCT、DRIVER_LOG，各一项。

**身份正确时，直接把错误路径交给读取函数**（`safe_text`、`safe_sha`、`safe_capped` 都试；明细 `misdirect_guard_cases.json`，f289b309…）。20 项全部 `refused`，且都没有打开：

| 情形 | 情形 |
|---|---|
| 旧 0003 回执 | 旧 0003 产物 |
| **0003-r2 回执（同一 run_tag）** | 0003-r2 产物 |
| **0004 回执（同一 run_tag）** | 0004 产物 |
| 本批的另一个 run | **同前缀 `…-autobot-full-r2`** |
| **本批旧 HELD 根 `…-autobot-sample-gate`** | `..` 穿越到旧 0003 |
| 旧驱动日志 | `progress.jsonl` |
| 旧配置 `serial_config_v4.json` | 相对路径 |
| `0.h5` | `file_list.pkl` |
| `provenance.jsonl` | `native.log` |
| `writer_identity.json` | `RUN` 里不在清单上的文件 |

**列目录：** 旧 0003 控制目录、旧 0003 产物根、`C/` 顶层都拒绝。

**场景 A 的陷阱：**
- 符号链接 `gate_report.json` → 旧 0003：拒绝并记录。
- 符号链接 `checker.stdout.json` → `0.h5`：拒绝。
- FIFO `checker.stderr`：打开前拒绝，不阻塞。
- 回执里引用旧 0003、0003-r2、sample-gate、上游场景：分类为 `out_of_bounds_not_followed`，审计日志确认未打开。

**runner 侧（SSH 之前）：**
- 脚本里任一身份常量指向其他批次：`identity_check` 拒绝（7 项逐个试）。
- 去掉 `.scope`：拒绝。
- 旧标识残留：`STALE_TOKENS` 拒绝（7 项逐个试）；CL87 原脚本本身过不了这个扫描。
- CL87 的旧批准行：退出 2。

## 3. 附言其他条款

| 条款 | 夹具 | 结果 |
|---|---|---|
| 第 1 条跨日窗口 | A | 6 条日志查询都带 `2026-10-30 23:45:00` / `2026-10-31 00:10:00` |
| | A | dmesg 跨午夜过滤：保留 23:50 和次日 00:01；丢弃 23:44:59 和 00:10:01 |
| 第 1 条完整单元名 | A | `--user-unit=` 和 `systemctl show` 都用 `.scope` 全名 |
| 第 1 条只交命中行 | A、C | `-g` 不可用时脚本内过滤，未命中行不保存 |
| 第 1 条 boot 不明 | B | 两节跳过，无 list-boots 之外的查询，无 dmesg |
| | C | 失败 boot 是更早的 boot：dmesg 跳过 |
| 第 3 条空字段 | B | `InvocationID=`、`ActiveEnterTimestamp=` 保持空串，列入 `blank_fields` |
| 第 3 条挂载选项 | A、B | 有无 `memory_localevents` 都如实报告，并标「current observation only」 |
| 继承：ControlGroup 校验 | C | 含 `..` 的值：该级跳过并记原值 |
| 账本 | 全部 | 只有 token 675f6a5d… 一行与 `autobot_h5` 汇总；请求字节 `{"op": "status"}\n` |

## 4. runner

退出码与 attempt 规则都已覆盖：错批准行 2；stdin SHA 不符 3；已有 attempt 4 且不发 SSH；未确认 5 且不建 attempt；已确认但 VPN 断开 / 有 ssh 进程 / 有进程指向服务器 / 有 TCP 连接 / ssh 解析到 Git，都是 5 且不发 SSH；SSH 255、本地超时、无 `done` 行都是 1 且保留 attempt。

测试开始和结束时都核了真实的 `evidence\check\` 不存在（当前仍不存在）。

## 5. 变异检查

在临时副本中逐项削弱防线，确认夹具失败：

| 变异 | 结果 |
|---|---|
| 白名单拒绝关闭 | 抓到（105/109） |
| 不查不读文件名 | 抓到（108/109） |
| 身份固定值失效 | 抓到（91/109） |
| 目录白名单关闭 | 抓到（106/109） |
| 不拒绝非常规文件 | 抓到（FIFO 使测试卡住，60 s 后终止） |
| 沿用旧日志窗口 | 抓到（106/109） |
| 窗口不跨日 | 抓到（106/109） |
| 单元日志查询去掉 `.scope` | 抓到（108/109） |
| 单元状态查询去掉 `.scope` | 抓到（106/109） |
| 驱动日志不按批次过滤 | 抓到（103/109） |
| 账本行不过滤 | 抓到（103/109） |
| 回执引用被实际打开 | 抓到（88/93） |
| 空生命周期字段被补值 | 抓到（108/109） |
| boot 不明仍查询 | 抓到（107/109） |
