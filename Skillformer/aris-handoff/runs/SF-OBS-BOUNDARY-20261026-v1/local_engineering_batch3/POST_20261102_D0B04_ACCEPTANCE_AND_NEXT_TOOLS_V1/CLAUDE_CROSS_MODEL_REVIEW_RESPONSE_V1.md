VERDICT: BLOCK

Blocking 3 个，都在下一轮工具上。d0b04 验收（第 1、2 项）没有 blocking，已单独写成 `CLAUDE_D0B04_ACCEPTANCE_REVIEW_RESPONSE_V1.md`，结论是 PASS。

manifest 的 32 个文件 SHA 全部相符。Codex 的 22 项测试我重跑也都通过。这 3 个问题在测试之外，是走真实入口和改坏副本时才发现的。

按 ARIS 规则修一轮后复审。修完仍 BLOCK 就停下问用户。

## 1. Blocking

### B1：preparer 的 256 KiB 上限没改，真实入口造不出下一批

- **位置：** `prepare_scaleout_batch_v4.py:54-57` 只设了 builder、driver、WORK 和 PRESSURE。`prepare_scaleout_batch_v1.py:30,116` 的 `MAX_SCRIPT_BYTES` 仍是 262,144。runner v4 的 1 MiB 根本走不到。
- **复现：** 用账本 revision 48 里最前面的 NOT_STARTED 父日志跑真实 preparer v4：

| 父日志数 | 结果 |
|---|---|
| 8 | 199,296 B，通过 |
| 10 | 254,173 B，通过 |
| 11、12、13、14、16、24、48 | 拒绝：`control upload script exceeds its size limit` |

- **为什么测试没发现：** 测试用的是 d0b04 那 12 个较小的父日志（244,766 B）。runner 的测试只断言了常量。
- **最小修复：** 新版 preparer 设 `_v1.MAX_SCRIPT_BYTES = 1 << 20`。补一项测试：用真实下一批的 13 个以上父日志，走 preparer → gate v9 → runner v4 → SSH `Popen`。
- **其余路径没问题：** 我只在内存里临时提高这个上限，继续走完了全程。12 个父日志（298,976 B）到达 control SSH 的 `Popen`。14 个父日志到达 worker SSH 的 `Popen`，用的是新时钟记录（路径 244 字符），批次目录 123 字符，与真实长度相同。上限提高后，44 个父日志是 977,408 B，48 个超过 1 MiB。

### B2：bundle 核对器放过了错误 bundle

- **位置：** `validate_scaleout_bundle_v1.py` 的 `validate`。
- **复现：** 在 d0b04 bundle 副本上逐项改坏，并同步更新相关 SHA。下面这些全部返回 `BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED`，exit 0：

| 改动 | 真实运行时谁会拦 |
|---|---|
| request 的 `gates.hard_load1_max = 999` | worker `validate_request` |
| request 的 `disk_reserve_bytes = 1` | 同上 |
| request 多一个字段 | 同上 |
| request 的 stat 或 map SHA 错 | 同上 |
| request 的 deadline 与 plan 不同 | 同上 |
| plan 的 `gates.hard_load1_max = 999` | driver `validate_plan` |
| plan 的 `disk_reserve_bytes = 1` | 同上 |
| job 的 `worker_request.path` 指向另一个父日志 | 未逐项验证 |
| `control_policy.json` 加 `B_access_authorized=true`，SHA 链同步更新 | 未逐项验证 |
| `extraction_request.json` 加字段，SHA 链同步更新 | 未逐项验证 |
| `upload_list.json` 清空 | 核对器不读这个文件，上传脚本和 manifest 也不读 |
| 账本过期：d0b04 的 plan 固定在 revision 24 | driver 写第一个 transition 时才失败 |

- **账本过期这条已经发生在 Codex 自己的结果里。** `D0B04_BUNDLE_VALIDATION_RESULT_V1.json` 给 12 个父日志都写了 `ledger_state: NOT_STARTED`，而账本头 revision 48 上它们已经全是 ENGINEERING_ACCEPTED。
- **报告有两处与代码不符。**
  - 第 5 节说 `worker_argv` 与真实 driver 逻辑逐项一致。实际只调用了 `driver.build_worker_argv`，返回值被丢弃，没有比较任何东西。
  - 同一节说按真实 worker 逻辑核对。实际只用了 `expected_extraction_argv`，没有检查 `REQUEST_KEYS`、gates 和时间字段。
- **后果：** 数据不会被写错，真实运行时有另一层拦截；表中两个 driver 和多个 worker 项已按代码确认，标“未逐项验证”的三项我没有确认。但这个工具本来是要替代我手工核对的（我手工核对过这些项）。它假通过的代价是白费一次批准和一个窗口。
- **最小修复（任一失败都返回非零，每项配一个负例）：**
  1. 用真实 `validate_plan` 检查 plan，只替换还不存在的 `validate_policy`。
  2. 固定的账本 revision 必须是账本目录里的最新 revision。
  3. request 比照 `validate_request` 做不依赖服务器文件的全部检查：字段集合、schema、gates、disk reserve、work root、目录布局、evidence 键、stat/map SHA 等于 plan、由时间字段算出的 cutoff 和 binding 等于 plan。
  4. `job.worker_request.path` 必须等于该批该父日志的固定远端路径。
  5. 核对 `upload_list.json`、`control_upload_manifest.json` 和 `control_upload.sh`：文件集合、SHA、内嵌字节一致，大小不超过 1 MiB。
  6. `extraction_request.json` 和 `control_policy.json` 要核对完整内容。如果 builder 是确定性的，最简单的办法是用相同输入重建到临时目录再逐字节比较，这一项能同时覆盖第 3 到第 5 项。我没有验证 builder 是否确定性。
  7. 时钟有效期用当前真实时间判断，不只用 spec 里写的时间。

### B3：A 验收器的“固定回执工具”并不固定，且缺少完整证据链

- **位置：** `validate_a_batch_acceptance_v1.py:70-87`、`:177`。
- **复现（在 calib08 spec 副本上）：**
  - 把 `receipt_tool` 换成我写的 4 行假工具（只读文件，不做任何校验），结果 PASS。输出仍写着 `A_future_read_enforced_by_pinned_receipt_tool_at_issuance: true`，这个值是硬编码的。
  - 把 timeline 换成一份未固定的副本，也 PASS。
- **为什么这要紧：** 回执里没有 `A_future_read` 字段（已核对）。这个性质唯一的依据，就是签发回执时用的工具。所以工具不固定，就等于这项没有核对。报告第 7 节“固定加载回执工具”不成立。
- **证据链缺口：** 完整验收器拒绝 role A（`validate_full_batch_acceptance_v2.py:115`）。A 现在只有这一个验收器，它不查账本转换、worker stdout 与回执的绑定、资源上限、handshake、门禁样本和控制上传。D0 这些都查。A 还有 44 个父日志，又是 K 和 A4 的关键路径，不能只靠我每批手工核对。
- **最小修复：**
  1. 回执工具 SHA 用白名单：v3 `8fe86a59…eab`，v4 `4c226983…d863`。并要求它等于该批 worker request 里 `parent_receipt_tool.sha256`，也就是实际签发时用的工具。
  2. timeline 只接受 4 个固定 SHA（`8d5e4dd6…`、`9188c151…`、`b4ef3c41…`、`d79eda10…`）。
  3. 复用 `v1.chain_segment`、`v1.validate_parent_pair`，以及 `v2.validate_control_upload`、`validate_plan_clock`、`validate_runtime_row`、`timeline_grid_index`，不经过 D0/V0 专用的 plan tool。保留现有的 inputs-only 检查和披露。
  4. 补负例：假工具、timeline 不匹配、账本缺转换、worker 结果与回执不一致。
  5. calib08 跑的是旧版工具链。如果它过不了完整证据链，如实写明，不要为了让它通过而放宽。

## 2. Non-blocking

1. **首个 D0 元数据的资源门禁只查一次（建议本轮一起改）。** load 一超就失败。条目和记录目录都是固定的，失败后要出新版本才能再试。今早 d0b04 的 12 个父日志里有 2 个的首次采样超过硬门槛。建议复用 `PRESSURE_WAIT`，并相应放宽远端和本机超时。
2. **时钟条目名没有长度上限。** 正则允许 89 字符，此时最长文件路径 299 字符。我实测 34 字符的条目名（如 `scaleout_clock_remeasure_20261102a`）可用，最长路径 244。建议 preparer 把 id 限制在 9 字符内，或者直接限制最终路径长度。
3. **T7 路径已经过期。** T7 已于今天 05:00 结束，但固定的 T7 文字仍能打开新的时钟条目（我实测打开了）。之后的批准必须走 `running=false`。另一主线有新任务时，要有新的共存决定和新版 gate。
4. **preparer 拒绝时留下半成品。** 超限发生在 bundle 建好之后，留下无脚本的目录，同一个 batch id 就不能再用。建议先算大小，或者如实写进流程。
5. **测试缺口。** runner 的测试只断言常量，验收器的负例只测比较函数。我用全流程验证过验收器没问题，但这些测试本身挡不住回退。B1 就是这么漏掉的。
6. **本包目录下有 `__pycache__`（2 个 `.pyc`）。** 不是证据，也不影响结果。

## 3. 第 1 到第 9 项结论

| 项 | 结论 |
|---|---|
| 1. 验收器 v4 | **成立**，详见 PASS 回复 |
| 2. d0b04 证据 | **成立**，详见 PASS 回复 |
| 3. 未来 bundle 字典序 | **成立。** v5 排序副本、拒绝重复、不改调用方对象，其余交给 v4。实测输出已排序。但 preparer 有 B1 |
| 4. 1 MiB 上限 | **部分成立。** runner v4 只改了这一个常量，也没有改资源门槛。实测 298,976 B 和 325,663 B 都走到了 `Popen`。但目标没有达到，见 B1 |
| 5. bundle 核对器 | **不成立**，见 B2 |
| 6. 可重复时钟 | **成立。** 我走了真实 CLI 和真实长度：preparer → gate v3 → runner v4 → 只替换 `Popen`。真实 driver 接受新记录。错误条目名、记录目录已存在、关闭后再运行、结果登记后重新打开，都被拒绝。见 non-blocking 2、3 |
| 7. A 验收器 | **部分成立。** 网格等式、inputs-only、无 targets 的证据边界和方法披露都准确，未来时间戳元数据没有被写成未读。回执工具绑定不成立，见 B3 |
| 8. 首个 D0 元数据 | **成立。** 见下方说明和 non-blocking 1 |
| 9. 测试和历史 | **部分成立。** 旧失败证据都保留了，也没有把替身边界写成真实运行。覆盖缺口见 B1、B2 和 non-blocking 5 |

第 8 项的核对内容：

- 请求 v2、runner、gate、init 的 SHA 一致，开关集合一致。
- 我把生成的真实脚本只改服务器根目录，放在 WSL 里跑了一遍，receipt 工具用替身。
- 成功路径 exit 0，三个控制文件都是 mode 400，真实解析器接受输出。
- 目标目录已存在：`target_exists`，stdout 为空。
- load 门禁失败：`load1_limit`，目录没有创建。
- 工具失败：`tool_exit`，没有输出回执，证据保留。
- 缺 STREAM_COMPLETE、base64 被截断、缺 preflight、缺控制文件行、SHA 被改，解析器都拒绝。
- **未验证：** 真实 receipt 工具在服务器上的运行结果，只能等真实执行。

## 4. 修复后的复审范围

只复审 B1、B2、B3 和实际改动的部分。不要改验收器 v4、builder v5 和时钟工具的已通过部分，除非实施 non-blocking 建议。

## 5. 审查者、运行内容和读取范围

**身份：** Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。作者是 Codex，属于 cross-family。

**会话不是 fresh。** 这轮工具清单就是本会话提出的。

**实际运行（都是 Windows Python 3.9 `-I -B`，加一个 WSL bash）：**

- Codex 的 3 个测试文件，22/22 通过。
- 我的只读探针脚本，放在我的 scratchpad 里：
  - 验收器全流程负例；
  - bundle 核对器的改坏副本；
  - A 验收器的副本；
  - preparer → gate v9 → runner v4 → 替换 `Popen` 的真实长度走查；
  - 可重复时钟的真实 CLI 走查；
  - 我之前写的 d0b04 证据检查脚本。
- 元数据脚本在 WSL 的 `/tmp` 下运行，receipt 工具是替身，结束后已删除。

**写入：**

- 除这两份回复外，没有写项目文件。
- 走查时在 `aris-handoff/test-evidence/` 下建过临时目录（driver 拒绝工作根以外的路径），结束后已删除，确认没有残留。
- 把 preparer 上限提高只在我的探针进程内存里做过，这不是修复。

**真实状态核对：** 真实 policy 前后都是 `9d2dcd1f…5f2a`，账本头仍是 revision 48。

**读取的已存工程记录：** d0b04 和 calib08 的本地证据 JSON、stdout 和回执；D0 账本；固定 timeline 工程 JSON（只用 `origin_us`、`last_frame_us`）；`batch_sources_v3`；stat 和 map 报告；首个 D0 的 receipt spec。

**没有做：** 没有连接服务器，没有读 DB、地图、mini、数值数组或另一主线文件，没有用 GPU，没有打印 SSH 选项或密钥路径。

## 6. 这份结论的边界

这是工程复审，不是服务器授权，也不是科学结论。下一批、时钟重测、A 批次、首个 D0 元数据、K、A4 和训练都没有被授权。
