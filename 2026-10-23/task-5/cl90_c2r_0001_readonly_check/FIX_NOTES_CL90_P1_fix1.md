# CL v0.90 P1 修正说明（逐条对应附言 bcac418d…）

**最终 stdin SHA：** `725c04ea21b27e7647acfea11cad5d8eb1a3be901d61e432cb8f52a3c18f81b4`（`remote_c2r_0001_readonly_fix1.py`）。Runner `run_c2r_0001_readonly_fix1.py` 24e17868cdb1c1078c982c9bb6aefffbc4e96a0993fe0656a8257b337d8eefde 已绑定它，并新增绑定修正附言。

夹具 354/354、runner 34/34、变异 30/30。未连接服务器，未登记 SSH 尝试（`evidence\check\` 不存在）。没有新增服务器取数项。

| 附言 | 修法（行号指修正版） | 夹具 |
|---|---|---|
| 二.1 符号链接自我放行 | `guard`（第 219 行）不再解析路径，先按文本比对白名单；`check_components`（第 207 行）从 `/` 起逐级 `lstat`，任何一级是链接都拒绝。`guard_dir`（第 240 行）同样校验根目录。递归清单改为只进入 `lstat` 确认的真实目录 | S1–S6：根目录、精确日志、配置（含目标字节正确的情形）、中间组件 |
| 二.2 上限之后 | `bounded_names`（第 395 行）边读边停，不再先取全量名字。点名行 ≤ 32，哈希 ≤ 32 个文件且合计 ≤ 256 MiB。超限部分标 `unknown` / `not_checked`，整目录合计给 `null` | L、W、K |
| 二.3 三态 | `state_of`（第 142 行）、`presence`（第 252 行）；`state` 取 `present` / `confirmed_absent` / `read_failed` / `not_checked`。`s_product` 记录清单结果，不再默认空列表。cgroup 和时区文件不再用 `lexists` | T1–T3，及每个场景的通则 |
| 三 `timedatectl` | 从白名单和读取项删除。时区来源是 `date` 与 `/etc/timezone`。runner 禁用 token 增加 `timedatectl` | 每个场景 |
| 四 stderr 范围 | `.stderr.log` 这一行带 `scope`：本次运行共享日志的尾部，不是 0001 独有（第 123、870 行）。stdout 行也带 `scope` | B、A |
| 一 `ActiveEnterTimestamp` | 不改取数。行内注明它只是辅助证据（第 120 行）。解释规则见下 | B |
| 四 外部记忆目录 | 见下方登记 | — |

## P3 解释规则（附言第一节，留给报告）

- `ActiveEnterTimestamp` 早于 CL87 读取，只能支持「这次单元激活开始于基线之前」。
- 单元状态、cgroup 目录、内存控制器计数状态不是同一个对象。路径不变不证明计数没有重置；计数不小于基线，也不能排除重置后又增加。
- 不升级为连续性证明，也不预先锁死为「可比性不足」。逐级记录它能支持什么。
- 任何关键连续性、统计语义或 0001 覆盖证据仍缺失，就保留不足，不据计数排除或归因。

## 超出附言字面的小改动

都是为落实上述条目，都在 diff 里。如不需要，告诉我就撤；撤了 stdin SHA 会变。

1. **账本 socket 路径**也走逐级校验（第 1047 行）。附言点名的是配置和日志，这里按同一规则处理，不然连接时仍会跟随链接。
2. **打开后核对 inode**（`same_file`，第 263 行）：校验与打开之间文件被换掉时拒绝。这只缩小窗口，不能完全消除。
3. **账本行三态**（`token_row_state`）：响应失败或被截断时，不把「没有这一行」说成不存在。
4. **缺失的命令**记 `read_failed`，不记 `confirmed_absent`。

## 需要您审阅时知道的风险

**逐级校验比旧版严格，P2 只有一次。** 如果服务器上这些路径中有一级是符号链接，对应各节会被拒绝并记录，而不是读到内容；按继承规则不能重连补查。

| 路径段 | 本地证据 |
|---|---|
| `/mnt`、`/mnt/disk1`、`thsxw`、`unitraj_av2_v1` | 已核：preflight 中解释器 `realpath` 仍以这段路径开头（`cl88_1_c2r_tools\evidence\preflight\attempt_01\stdout.jsonl` 第 14 行）。这是当时的读数 |
| `data`、`h5` | 间接：`serial_driver.py` 第 1522 行要求账本 `output_root` 等于 `out.resolve()`，第 0008 批验收记录存在。未直接核 |
| `runtime`、`task_CL75_h5_serial`、`cross_stage_scheduler_v1` | **未找到本地证据** |

这是附言要求的修法带来的代价，我没有放宽。

## 仍然成立的旧限制

- 第 0001 批 WRITE 的实际 cgroup：仍可能保留「覆盖未证」。
- `/etc/timezone` 若是链接会被跟随，只影响这一个系统文件（`READ_LIST_CL90_fix1.md` §3）。
- 夹具不证明服务器行为。

## 越界登记（附言第四节）

**P1 轮写到 cl90 之外的内容，未删改，如实登记：**

| 位置 | 内容 |
|---|---|
| `C:\Users\12254\.claude\projects\D--Codex-2026-10-18\memory\newslab-cl90-p1-facts.md` | 新建的记忆文件 |
| 同目录 `MEMORY.md` | 增加一行索引 |
| 会话临时目录 `scratchpad\`（`x1.py`–`x6.py`、`clean_wsl.py`） | 本地解析用的脚本。**P1 收尾时我没有提到这一项** |
| WSL 的 `~/cl90_*`、`/tmp/cl90_*` | 测试临时文件，P1 收尾时已清除 |

记忆文件里的 stdin SHA 442f6686… 现已过时。本轮不许写该目录，所以没有更新。

**本轮：**
- 我写的文件都在 cl90 内。没有写记忆目录和 scratchpad。
- WSL 夹具用私有挂载命名空间里的内存 `/tmp`（`tests\wsl_private_tmpfs_fix1.sh`），真实 `/tmp` 没有文件落地；Windows 侧把 `TEMP` 指到 cl90 内的临时目录。
- 用过并已删除的 cl90 内临时项：`.work_probe_fix1.py`、`.work_fix1_tmpfs\`、`.work_fix1_draft\`、`.work_fix1_wintemp\`。
- **一处未能避免：** 变异检查两次用后台方式运行，应用把这两条命令的控制台输出记录到会话的 `tasks\` 目录（`bybcel3nv.output`、`b5e7l9knx.output`）。第一条的记录含变异检查的控制台文本（我让它在结束时打印了一遍），第二条已把输出全部重定向到 cl90。写入方是应用，起因是我选了后台运行。

## 旧版保留

旧版 `DELIVERY_MANIFEST.sha256`（99d297ed…）所列 35 个文件逐个复算，全部未变。其中包括 `remote_c2r_0001_readonly.py`、`run_c2r_0001_readonly.py`、`READ_LIST_CL90.md`、`FIXTURE_RESULTS.md`、`P1_LOCAL_FINDINGS.md`。该清单本身也未变。

`P1_LOCAL_FINDINGS.md` 未改，其中的 stdin SHA、夹具计数和 §5 文件名都指旧版；核清结果（§1–§4）按您的结论保留。

五个既有证据目录：`evidence\old_evidence\AFTER_fix1.sha256` 仍是 1e0d0ab9…，与 P1 前后相同。

## 本轮交付

| 文件 | 内容 |
|---|---|
| `remote_c2r_0001_readonly_fix1.py` | 修正版远端脚本 |
| `run_c2r_0001_readonly_fix1.py` | 修正版 runner |
| `READ_LIST_CL90_fix1.md` | 更新后的读取清单 |
| `DIFF_cl90_P1_to_fix1.diff` | 旧版到修正版的 diff（b77920d8…） |
| `FIXTURE_RESULTS_fix1.md` | 夹具结果 |
| `DELIVERY_MANIFEST_fix1.sha256` | 新交付清单 |
| `FINAL_STDIN_SHA_fix1.txt` | 最终 stdin SHA |
| `tests\*_fix1.*`、`make_diff_fix1.py`、`evidence\local_tests_fix1\` | 测试与证据 |
