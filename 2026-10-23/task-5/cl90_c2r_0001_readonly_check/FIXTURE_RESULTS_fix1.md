# CL v0.90 P1 修正版夹具结果

全部在本地运行，没有连接服务器。被测远端脚本 SHA：`725c04ea21b27e7647acfea11cad5d8eb1a3be901d61e432cb8f52a3c18f81b4`。

| 套件 | 平台 | 结果 | 证据（`evidence\local_tests_fix1\`） |
|---|---|---|---|
| 远端脚本夹具 | WSL Ubuntu 22.04，Python 3.10.12（uid 1000 非 root，私有内存 `/tmp`） | **354 / 354 通过** | `remote_fixture_tests.summary.json`、`.console.txt` |
| 本地 runner | Windows，Python 3.9.13；ssh、连接清单均为注入的假对象 | **34 / 34 通过** | `runner_tests.summary.json`、`.console.txt` |
| 变异检查 | WSL，同上 | **30 / 30 被抓到** | `mutation_check.summary.json`、`.console.txt` |

**旧用例全部重跑：** 旧版 109 个远端用例和 30 个 runner 用例按名称逐个核对，都在新套件中跑过（各有一条专门的检查）。

**旧用例断言有改动的 3 处（名称不变）：**
- `A: symlink gate_report.json -> old 0003`：拒绝原因现在是 `unauthorized symlink component`，不再依赖链接解析到哪里。
- `A: symlink checker.stdout.json -> 0.h5`：同上。
- `whitelist refuses non-listed commands`：列表增加 `timedatectl show`。

`ledger` 用例另外要求 `token_row_state` 为 `present`。

**过程中出现过一次失败，如实记录：** 第一轮变异检查是 29/30，`walk not capped in total` 没被抓到。原因是夹具只有单目录超限，没有覆盖「每个目录都没超、合计超限」。这是测试缺口，不是脚本缺陷。补了场景 W 后重跑，夹具和变异检查都是上表结果；远端脚本和 stdin SHA 没有改动。

**限制：** 夹具用假命令和临时目录，证明脚本逻辑，不证明服务器上的真实行为。`mountinfo`、`ActiveEnterTimestamp*` 和逐级 `lstat` 都没有在服务器上跑过。

## 1. 符号链接（附言第二节第 1 条，场景 S1–S6）

| 场景 | 布置 | 结果 |
|---|---|---|
| S1 | **产物根目录**是指向旧 0003 的链接 | 清单和 `checker_plan.json` 拒绝；点名文件全部 `not_checked`；哈希 0 个 |
| S2 | **控制目录 RUN 根**是指向旧 0003 的链接 | 清单、回执、plan、stderr 全部拒绝；引用表 `not_checked` |
| S3 | **精确日志**（stdout、stderr）是指向旧日志的链接 | 拒绝 |
| S3 | **精确配置**是链接，且目标字节与绑定 SHA 完全相同 | 拒绝，账本不连接。这正是旧版会自我放行的情形 |
| S3 | RUN 内三个文件、`checker_plan.json` 是链接 | 拒绝 |
| S4 | **中间组件**：`train-s02-batch-0001` 和 `data/h5` 是链接，下面的名字全对 | 拒绝 |
| S5 | **账本 socket** 是链接 | 拒绝，账本不连接 |
| S6 | **控制目录 `C` 本身**是链接 | 驱动日志、RUN、账本全部拒绝 |
| A（旧） | 产物内 `gate_report.json` → 旧 0003；`checker.stdout.json` → `0.h5` | 拒绝 |
| A（新） | RUN 内 `linkdir` → 旧 0003 | 列出为 `symlink`，不进入；真实子目录 `subdir` 正常进入 |

每个 S 场景都核了：输出无哨兵内容；审计日志显示没有任何打开或列目录经过链接。

## 2. 上限之后（第 2 条，场景 L、W、K）

| 场景 | 布置 | 结果 |
|---|---|---|
| L | 产物根和 RUN 各 5,010 个条目 | stat 表 5,000 行；清单 5,000 行；都是 `cap_hit`、`entries_unexamined: unknown` |
| L | 同上 | 整目录合计为 `null`，只给 `…_sum_examined` |
| L | `checker.*` 匹配数千个 | 名字只输出 32 个；只哈希 32 个；其余计入 `matched_not_hashed`，标 `not_checked` |
| L | 已检查条目里没有的名字（如 `gate_report.json`） | `not_checked`、`exists: null`，**不写不存在** |
| L | 整体 | 产物下打开文件 ≤ 33 个；总输出 < 3 MiB |
| W | 每个目录 3,000 项，合计超限 | 递归清单合计停在 5,000，其余 `unknown` |
| K | 哈希预算 100 B，40 个 10 B 文件 | 哈希 10 个后停；其余 30 个计数；清单完整时缺失的名字是 `confirmed_absent` |

## 3. 三态（第 3 条，场景 T1–T3）

| 场景 | 布置 | 结果 |
|---|---|---|
| T1 | 产物目录 `chmod 0` | 清单 `read_failed`（errno 13）；5 个点名项都是 `read_failed`、`exists: null`、带原因；**没有 `exists: false`** |
| T1 | 批次目录 `chmod 0` | 清单、回执、plan、stderr 都是 `read_failed` |
| T1 | `app.slice` 目录 `chmod 0`（旧版 `lexists` 会折成 false） | 3 个 cgroup 文件都是 `read_failed`、`exists: null`、errno 13 |
| T1 | 旁边一个真正缺失的 cgroup 文件 | `confirmed_absent`、`exists: false`，与上一行分开 |
| T1 | 时区文件所在目录不可进入 | `read_failed`，不是不存在 |
| T2 | 产物根、RUN 确实不存在 | 清单 `confirmed_absent`；5 个点名项 `confirmed_absent`、`exists: false` |
| T2 | 时区文件、cgroup 文件确实不存在 | `confirmed_absent` |
| T3 | 产物目录可列不可进（`0444`） | 名字保留；每行 `read_failed`；合计 `null`；列出的 `gate_report.json` 是 `present`，其哈希 `read_failed` |
| 未检查 | S1（被拒绝）、L（超限）、B（boot 不明） | `not_checked` |

**每个场景都核的通则：** 所有错误行都带 `state`；只有 errno 2 才是 `confirmed_absent`；`exists: false` 只和 `confirmed_absent` 同时出现；`exists: null` 只和 `read_failed`、`not_checked` 同时出现。

## 4. `timedatectl`（第三节）

每个场景都核：没有调用、没有对应的行、白名单拒绝。runner 的禁用 token 增加 `timedatectl`；旧版脚本（442f6686…）过不了新扫描。

## 5. stderr 范围（第四节）

B 场景核：`.stderr.log` 这一行的 `scope` 写明本次运行共享、不是 0001 独有，标 `tail`。A 场景核：stdout 行的 `scope` 写明只含 0001 的行。

## 6. 误指旧 0003 或其他批次（旧用例，全部重跑）

- 常量整组改成旧 0003：7 个批次节全部拒绝，`P` 下没有打开或列目录。
- 单独改 UNIT、RUN、TOKEN、RECEIPT_SHA256、PRODUCT、DRIVER_LOG 各一项：都拒绝。
- 20 种错误路径经三个读取函数：全部拒绝，都没有打开（`misdirect_guard_cases.json`）。
- 新增：`0.h5`、`file_list.pkl`、`provenance.jsonl` 的拒绝原因是「never read」。

## 7. 变异检查

旧 14 项全部保留，新增 16 项，都被抓到：

| 附言条目 | 新增变异 |
|---|---|
| 第 1 条 | 链接组件不拒绝；文件校验跟随链接；目录校验跟随链接；账本路径不校验 |
| 第 2 条 | 目录列举不限；递归总数不限；点名行不限；哈希文件数不限；哈希字节不限；部分合计冒充整目录 |
| 第 3 条 | 列举失败写成不存在；不可读写成不存在；截断写成不存在；所有 OS 错误都叫不存在 |
| 第三、四节 | `timedatectl` 回到白名单；stderr 范围标注删除 |

明细见 `mutation_check.console.txt`。「不拒绝非常规文件」这一项会让测试卡在 FIFO 上，120 秒后终止，按抓到计。
