VERDICT: BLOCK

上一轮的 B1、B2、B3 都已关闭，批量工具这条线没有 blocking。总判定仍是 BLOCK，因为同轮新增的首个 D0 元数据 runner v2 有 2 个 blocking。

按用户的止损规则，工作到此停下，由用户决定。批量工具的范围结论另写在 `CLAUDE_BATCH_TOOLS_SCOPED_REVIEW_RESPONSE_V2.md`，结论是 PASS，只在用户决定把两者分开时才生效。

manifest 的 96 个文件路径、大小和 SHA 全部相符。Codex 的 28 项测试我重跑也都通过。真实 policy 是 `3344ab2e…7adb`，没有打开的条目，也没有新增下一批、新时钟或首个 D0 元数据的条目。d0b04 的 batch-extract 是 PASS，绑定的是我的回复 `2f30467f…b609`。

## 1. Blocking

这两个问题都只影响首个 D0 元数据入口，不影响批次、A 或时钟工具。

### M1：runner v2 换了记录目录，gate 还指着旧目录

- **位置：** `first_d0_metadata_receipt_runner_v2.py:21-23` 把记录放到 `..._FIX_V2/`。`update_first_d0_metadata_receipt_gate_v1.py:16-21` 仍固定在 `..._NEXT_TOOLS_V1/`。`FIRST_D0_METADATA_RECEIPT_POLICY_INIT_V2.json` 仍绑定 gate v1。
- **复现（policy 副本，真实 gate 和真实 runner，只替换 `Popen`）：** runner 跑完后：
  - `close --execution-started yes` 被拒绝：`execution-started yes requires the record directory`；
  - `close --execution-started no` **被接受**，`attempts_started` 回到 0，`result_status` 变成 `NOT_STARTED`，`not_run_history` 记一条。
- **后果：** 真实运行后，服务器上已经写了目录，policy 却要么关不上，要么只能记成“没有运行”并允许重开。这是错误的状态记录，也违反单次尝试的规则。`record-result` 同样读旧目录，所以也无法登记。
- **最小修复：** 新版 gate 把 `REQUEST`、`RECORD_ROOT`、`RECORD` 指向 runner v2 用的位置，再更新 init，并补一项不打补丁的“真实 gate + 真实 runner”测试。现有测试的 fixture 同时替换了 gate 和 runner 的 `RECORD`，这个不一致测不出来。

### M2：`read_pressure || fail` 让门禁在读不到字段时放行

- **位置：** `first_d0_metadata_receipt_runner_v2.py:80`。
- **原因：** 在 `||` 左边，bash 会对整个函数关闭 `set -e`。`read_pressure_sample` 里的 `test` 和正则检查全部失效。空字段传给 awk 后，`"" <= 10.0` 按字符串比较，结果为真。
- **复现（真实生成的脚本，只把服务器根改成 WSL 临时目录，receipt 工具用替身）：**

| 故障 | 结果 |
|---|---|
| `/proc/pressure/io` 读不到 | `io_some_avg60=` 为空，`PREFLIGHT_PASS`，目录被创建，`STREAM_COMPLETE`，exit 0 |
| `/proc/loadavg` 读不到 | 目录被创建，`STREAM_COMPLETE`，exit 0 |
| 同样读不到 PSI，只把这一行改成单独的 `read_pressure` | exit 1，目录没有创建 |

- **后果：** v1 和请求 v2 都写明字段缺失时拒绝，这里退化成了放行。服务器上这些文件一直存在，实际触发的概率很低，但这是门禁的 fail-closed 语义被破坏了。批量控制上传是单独调用 `read_pressure` 的，没有这个问题。
- **为什么测试没发现：** 等待门禁的测试用的是自写的 `if read_pressure; then` 外壳，里面替换了采样函数，并不是真实生成的脚本。
- **最小修复：** 改成单独一行 `read_pressure`，让 `set -e` 生效。补两个负例：在真实生成的脚本上模拟字段缺失和 `/proc` 文件缺失，确认没有写入。

## 2. Non-blocking

| # | 问题 | 处理建议 |
|---|---|---|
| 1 | **核对器 v2 不固定 `batch_sources` 的 SHA。** 我把 supervisor SHA 改错、用同一份错误 sources 造 bundle，验证结果 PASS。其他工具 SHA 也来自 sources | 下次改版时固定 `e0a8c6af…61fd`。在此之前，我在每批的有限复审里核对这个值 |
| 2 | **报告说逐字节比较了 plan，代码没有重建 plan。** 字段是逐项查的：改 gates、margin、freeze、created_at 都被拒绝。但 `plan.work_root` 改成另一个存在的目录，同步 manifest 后 PASS | 更正报告，下次改版时比较 `work_root` |
| 3 | **A 验收器 v2 不固定 `ledger_tool`。** 我换了改动过的账本工具，PASS。D0 验收器也是 spec 指定，属于已复审行为 | 下次改版时固定 |
| 4 | **A 验收器 v2 不检查 rchar 公式出处。** v4 回执工具在签发时会强制这个公式，而 A v2 已经固定工具 SHA，所以有覆盖 | 下次改版时补上 |
| 5 | **`targets_absent: true` 把上一版的证据依据丢了。** v1 写明依据是 extractor v5 的 A 分支加新输出根，回执没有枚举远端目录。真实证据只到这一步 | 下次改版时恢复。在此之前，每批 A 的验收报告要写明这个边界，不能只引用这个字段 |
| 6 | **历史首个 D0 在账本里是 `NOT_STARTED`，preparer 和核对器都接受它进 bundle。** 它按字典序排第一。Codex 的 14 个父日志正确地避开了它，但“取最前面 N 个”就会把它带进来 | D0 还剩 149 个可提取，加这 1 个待回执。每批 D0 请求都要明确排除它，我在有限复审里核对 |
| 7 | **`batch_spec` 不是 preparer 的产物。** 核对器要它，测试里是手写的 | 下一批准备时要生成并固定它 |
| 8 | **A 批次如果在 cutoff 处部分完成，没有自动验收路径。** v2 只收 `COMPLETE`，这是 fail-closed | 发生时再单独处理 |
| 9 | **项目根目录有 15 个测试残留 `sf_bv2_*`。** 时间都是 11:31:57，每个 6 项，内容是 ledger 副本、合成 clock 和 request spec。报告没有提，manifest 也没列 | 不影响结果。如实写进报告，是否清理由用户决定 |

## 3. B1、B2、B3 逐项结论

**B1：已关闭。** preparer v5 只改了上限，其余门槛不变。走真实入口，真实路径长度（批次目录 123 字符）：

| 角色 | 父日志数 | 脚本大小 | 结果 |
|---|---|---|---|
| D0 | 14 | 355,349 B | 到达 worker SSH 的 `Popen` |
| D0 | 24 | 582,537 B | 到达 control SSH 的 `Popen` |
| D0 | 44 | 977,408 B | 到达 control SSH 的 `Popen` |
| D0 | 48 | 超过 1 MiB | 拒绝 |
| A | 22 | 477,396 B | 到达 worker SSH 的 `Popen` |
| V0 | 24 | 597,671 B | 到达 worker SSH 的 `Popen` |

Codex 只测了 D0。A 和 V0 这两行是我补的。两者都用 receipt v4 和 extractor v5，CUDA token 恰好一次且为空，最长证据路径 232 字符。

**B2：已关闭。** 上一轮表格里的每一项，我用真实长度的新 bundle 重新改坏，全部被拒绝。过期账本和 25 小时前的时钟也被拒绝（后者用当前时间判断）。已接受的父日志，preparer 就会拒绝。D0、A、V0 的基线都通过。报告第 5 节的更正与代码一致，也没有把本地检查说成服务器检查。遗留见 non-blocking 1、2。

**B3：已关闭。** 我重跑 calib08，结果与 Codex 的逐字节相同（`9980eb26…`），892 + 83 = 975。全部被拒绝的情况：

- 假回执工具；
- v4 工具但 worker request 绑定的是 v3；
- timeline 副本；
- 账本转换缺失；
- 网格差 1；
- worker request 字节不同；
- summary 有未关闭的父日志；
- handshake 晚于 cutoff；
- role 不是 A；
- 部分完成模式。

报告第 7 节的更正与代码一致。遗留见 non-blocking 3、4、5。

## 4. 同轮改动

- **元数据等待门禁：** 四项阈值没变，1,800 秒等待有界，超时前不写入，先超限后恢复能放行，超时/目标已存在/工具失败都正确停止，真实解析器接受输出。但有 M1 和 M2。
- **时钟名称：** 9 字符可用，10 字符在 preparer、gate、runner 都被拒绝。真实 CLI 和真实长度走查通过，最长路径 248 字符，真实 driver 接受新记录。
- **报告更正：** 第 5、7 节的更正成立。第 4 节的 plan 说法不准，见 non-blocking 2。

## 5. 审查者、运行内容和读取范围

**身份：** Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。作者是 Codex，属于 cross-family。

**会话不是 fresh。** 上一轮 BLOCK 和“元数据改等待门禁”的建议都来自本会话，M1 和 M2 正是落实这条建议时引入的。

**实际运行（Windows Python 3.9 `-I -B`，加 WSL bash）：**

- Codex 的 3 个测试文件，28/28 通过；
- 我的只读探针，放在我的 scratchpad 里：真实长度走查（真实 preparer、核对器、gate v9、runner v4、driver v13，只替换 `Popen`）、改坏副本、A 验收器副本、时钟 CLI、元数据 gate 和 runner；
- 真实生成的元数据脚本在 WSL 的 `/tmp` 下运行，只改了服务器根目录，receipt 工具是替身。

**写入：**

- 除这两份回复外，没有写项目文件；
- 走查时在 `aris-handoff/test-evidence/` 下建过临时目录（真实 builder 和 driver 要求在工作根内），结束后已删除；
- 没有动 `sf_bv2_*` 残留。

**真实状态核对：** 真实 policy 前后都是 `3344ab2e…7adb`，D0 账本头仍是 revision 48。

**读取的已存工程记录：** d0b04 和 calib08 的本地证据；D0、V0、A 账本；固定 timeline 工程 JSON；`batch_sources_v3`；stat 和 map 报告。

**没有做：** 没有连接服务器，没有读 DB、地图、mini、数值数组或另一主线文件，没有用 GPU，没有打印 SSH 选项或密钥路径。

**未验证：** 真实 receipt 工具在服务器上的结果；所有批次的真实服务器行为。

## 6. 这份结论的边界

这是工程复审，不是服务器授权，也不是科学结论。下一批、时钟重测、A 批次、首个 D0 元数据、K、A4 和训练都没有被授权。
