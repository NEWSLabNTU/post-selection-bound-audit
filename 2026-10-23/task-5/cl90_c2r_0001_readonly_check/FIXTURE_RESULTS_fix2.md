# CL v0.90 P1 fix2 夹具结果

全部在本地运行，没有连接服务器。被测远端脚本 SHA：`607087f1483259261265a16f218738fa5db30866bfe0c8ca2cea9d9bea39c40b`。

| 套件 | 平台 | 结果 | 证据（`evidence\local_tests_fix2\`） |
|---|---|---|---|
| 远端脚本夹具 | WSL Ubuntu 22.04，Python 3.10.12（uid 1000 非 root，私有内存 `/tmp`） | **533 / 533 通过** | `remote_fixture_tests.summary.json`、`.console.txt` |
| 本地 runner | Windows，Python 3.9.13；ssh、连接清单均为注入的假对象 | **37 / 37 通过** | `runner_tests.summary.json`、`.console.txt` |
| 变异检查 | WSL，同上；分三段前台运行后合并 | **43 / 43 被抓到** | `mutation_check.summary.json`、`mutation_check.part{1,2,3}.*` |

**回归：** fix1 的 353 个远端用例和 33 个 runner 用例按名称逐个核对，都在新套件中跑过。新增 H0–H5 六个场景，并在所有场景上加了哈希组通则。fix1 用例的断言没有放宽。

**过程中出现过一次漏网，如实记录：** 第一轮变异检查是 42/43，`truncation published` 没被抓到。原因是我写的这条变异还留着 mtime 判断，而截断也会改 mtime，所以脚本仍然拒绝发布。这条变异写得太弱，不是脚本或夹具的缺口。改成同时去掉两项判断后，第三段重跑，抓到。远端脚本和夹具文件都没有改动。

**限制：** 夹具用假命令和临时目录，读取事件由钩住的 `open` 注入，证明脚本逻辑，不证明服务器上的真实行为。

## 1. 附言要求的三类用例

实际读取量有两个来源：脚本报告的 `bytes_read`，以及钩子独立累计的 `bytes_really_read`。H2、H3、H4 都核了两者相等。

### 超过剩余额度（H1，预算 100 B）

| 文件 | 大小 | `sha_state` | `incomplete_reason` | `bytes_read` | 是否打开 |
|---|---|---|---|---|---|
| `checker.a` | 60 B | `complete` | — | 60 | 是 |
| `gate_report.json` | 60 B | `not_checked` | `over_remaining_budget` | 0 | **否（审计日志确认）** |
| `expected_set.json` | 10 B | `complete` | — | 10 | 是 |

汇总：`complete: false`；`incomplete` = `gate_report.json` + 原因；`bytes_read` 70。这就是 fix1 会误报完整的情形。

### 读取失败（H2）

| 文件 | 事件 | `state` | errno | `incomplete_reason` | `bytes_read` |
|---|---|---|---|---|---|
| `checker.big`（3 MiB） | 第 2 次读取 EIO | `read_failed` | 5 | `read_failed` | **1 MiB**（钩子实测相同） |
| `checker.perm` | 打开时无权限 | `read_failed` | 13 | `read_failed` | 0 |
| `gate_report.json`（2 B） | 无 | `present` | — | — | 2 |

汇总：`complete: false`；两个 `read_failed`；`bytes_read` 为 1 MiB + 2 B，`bytes_hashed` 为 2 B。失败那次的字节计入预算；后面的文件照常哈希。

### 读取途中同 inode 增长（H3，预算 3 MiB）

| 文件 | 事件 | `sha256` | `incomplete_reason` | `bytes_read` |
|---|---|---|---|---|
| `checker.grow`（2 MiB） | 第 1 次读取后长到 7 MiB | 无 | `changed_during_read` | **2 MiB，停在原大小**（钩子实测相同） |
| `gate_report.json`（2 MiB） | 无 | 无 | `over_remaining_budget` | 0 |

汇总：`complete: false`；`bytes_read` 2 MiB，`bytes_hashed` 0。第二行证明那次没取得 SHA 的读取计入了预算：如果不计，这个文件就会被哈希。`size_after_read` 记录 7 MiB。

## 2. 其他新增用例

| 场景 | 布置 | 结果 |
|---|---|---|
| H0 | 全部取得 | 两行 SHA 正确；汇总 `complete: true`，无原因，150 B。证明这个汇总不是永远 false |
| H4 | 截断（3 MiB → 1 MiB） | 无 SHA，`changed_during_read`，`bytes_read` 1 MiB |
| H4 | 同大小改写（只变 mtime） | 无 SHA，`changed_during_read` |
| H5 | `plan_write.json` 增长 | 无 SHA，`equal_to_registered: false` |
| H5 | `shell_write.stderr` 读取失败 | 无 SHA，errno 5 |
| H5 | `BATCH_RECEIPT.json` 增长 | `complete: false`，无全文 SHA，引用表跳过 |
| H5 | `checker_plan.json` 截断 | `complete: false`，无全文 SHA |
| T2 | 产物根确认不存在 | `complete: true`，无应检查项 |
| T1 / S1 / L | 清单失败 / 被拒绝 / 截断 | `complete: false`；`listing_read_failed` / `listing_not_checked` / `listing_truncated` |
| L | 超过 32 个文件 | 未哈希的计入 `hash_group_limit_reached`；`incomplete` 只列 32 行 |
| A | 3 个被拒绝项 + 1 个无权限 | `complete: false`，`refused` 3、`read_failed` 1 |
| B | 超过单文件 64 MiB | `over_file_cap` |

## 3. 每个场景都核的通则

- `bytes_read` 汇总等于各行之和，且不超过哈希组预算。
- 只有 `sha_state: complete` 的行才有 SHA，且 `complete: true`；其他行都有原因。
- 汇总 `complete` 为 true，当且仅当没有未完成项、没有未哈希项、清单没有问题。
- `bytes_cap_scope` 写明只属于这个哈希组。

## 4. runner

- 绑定 fix2 附言；全部 29 项相符。
- 新增禁用 token `iter(lambda`；fix1 脚本过不了新扫描。
- fix1 脚本仍在磁盘上，SHA 未变。
- 测试前后，真实的 `evidence\check\` 都不存在。

## 5. 变异检查

fix1 的 30 项全部保留（字符串随代码更新），新增 13 项，都被抓到：

| 附言条目 | 新增变异 |
|---|---|
| 第 1 处（汇总） | 汇总忽略未完成项；汇总忽略清单；超额原因丢失；未完成项不登记 |
| 第 2 处（读取） | 读取循环无字节上限；无 SHA 的读取不计预算；预算按大小而非实读量；增长被发布；截断被发布；同大小改写被发布；读取失败被发布；读取失败丢失字节数；固定读取变动后仍称完整 |

明细见 `mutation_check.part{1,2,3}.console.txt`。「不拒绝非常规文件」这一项会让测试卡在 FIFO 上，90 秒后终止，按抓到计。
