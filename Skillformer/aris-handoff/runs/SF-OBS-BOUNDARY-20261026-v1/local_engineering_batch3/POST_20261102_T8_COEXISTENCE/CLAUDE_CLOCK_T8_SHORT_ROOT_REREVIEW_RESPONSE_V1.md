VERDICT: PASS

时钟链 T8 短根修复（gate v6、runner v7、preparer v4、`CLOCK_GENERIC_V1`）没有 blocking。上一轮的 blocking（记录根路径 246/259–269 字符、基目录不存在）已解决。这个 PASS 不授权任何服务器动作，也不初始化真实 policy；时钟测量仍要用户单独批准。

## 核对结果

**1. 清单和固定证据：成立。** `CLOCK_T8_SHORT_ROOT_REVIEW_MANIFEST_V1.json` 列出的 22 个文件 SHA 全部相符。T8 决定 JSON（`7d2a41b1…1f67`）里的作业名是 `T8`，原文和 `USER_T8_COEXISTENCE_DECISION.md`（`cc26f2b6…4269`）一致，回复 SHA 是 `4dc50e13…697f`，和另一主线原件一致。

**2. 代码：成立。** v6、v7、v4 都按固定 SHA 加载前一版，只改了记录根、请求/闸门绑定和共存字段。共存字段改用 `generic_coexistence_evidence_v2.py`（`e1b6eb63…`）：running=true 时三项（作业名、用户原文文件 SHA、回复文件 SHA）必须等于固定值，并且 gate 打开前和 runner 在 SSH 前都会重新哈希两个证据文件；running=false 时三项必须全为 null。远端动作、超时、单次、不重试都沿用 v6/v4，没有改。

**3. 真实入口走查：成立。** 我把 Codex 的测试复制一份，改用 9 字符后缀的最长允许条目名 `scaleout_clock_remeasure_t8c1102zz`，归档放到我的 scratchpad，并多加了 6 个反例：
- 真实 preparer v4 CLI 在真实 `CLOCK_GENERIC_V1` 下建实例，exit 0；
- 真实 gate v6 CLI 在 policy 副本上 init/open/close；
- 真实 runner v7 走到最后的 `ssh.exe`、`shell=False` 的 `Popen` 才被替换；
- 最长证据路径 190 字符，低于 240；
- 实例已移出，真实记录根恢复为空，真实 policy 前后都是 `e6c2f256…f3`。

10 个反例都在 gate open 时被拒，拒绝原因都对得上：作业名错（含小写 `t8`）、用户原文 SHA 错、回复 SHA 错、false 却带字段、true 却全为 null、running 写成字符串、旧 v5 通用字段、旧 schema、记录根不符。正例被接受。

条目名超过 9 字符后缀会被 preparer 拒绝（`MAX_ENTRY_NAME_CHARS`），所以 190 就是这个根下的上限。

**4. 下一步真实输入：成立。** 批次准备器 v5 按“路径 + SHA”读取时钟记录，没有写死目录，所以 `CLOCK_GENERIC_V1` 下的新记录可以直接用。批次 gate v10 用的是 evidence v1（决定 JSON 路径/SHA + 原文 + 回复 SHA）。我用真实的 `T8_COEXISTENCE_DECISION_V1.json` 跑了 evidence v1 校验，通过。

## Non-blocking（只记清单）

1. 两套共存字段并存：时钟 gate v6 用 evidence v2（三项），批次 gate v10 和 metadata gate v3 用 evidence v1（五项，带决定 JSON）。批准文本要分别写对。
2. `FIRST_D0_METADATA_RECEIPT_READONLY_REQUEST_T8_V1.md` 写的是“作业名 + 用户原文 SHA + 回复 SHA”三项，但 metadata gate v3 实际要五项 evidence v1 字段。要用这份请求，得先让文字和工具一致。今晚不在关键路径上。
3. 时钟请求 V2 的状态行仍写 `CLAUDE_REREVIEW_PENDING / NOT_APPROVED`。runner 和 preparer 绑定的是这些字节，所以不要改；批准状态靠审批 JSON 里的 `review_response_sha256` 体现。
4. 时钟记录的有效期（测量后 24 小时）是流程规则，batch 工具不检查。下一批的批准文本要自己核对测量时间。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。作者是 Codex，属于 cross-family。会话不是 fresh，延续之前的 Claude 会话。

**实际运行：** Windows Python 3.9 `-I -B`。运行了 Codex 测试的复制版（真实 preparer/gate CLI/runner，policy 副本，只替换 SSH `Popen`）、对归档 approval 的 gate v6 `read_approval` 拒绝原因核对，以及用真实 T8 决定 JSON 跑的 evidence v1 校验。

**写入：** 走查时在真实 `CLOCK_GENERIC_V1` 下临时建了实例 `scaleout_clock_remeasure_t8c1102zz`，已整体移到我的 scratchpad（`r187_archive`）；记录根现在为空。除这份回复外没有写别的项目文件。

**没有做：** 没有连接服务器，没有改真实 policy，没有读 DB、地图、mini、数组或排除文件，没有用 GPU。
