结论：PASS

Blocking 为 0。tools04 只改了批次编号和 plan 绑定；首批 v3 绑定了新工具、当前时钟和 ledger revision 8；时间证明成立。这个 PASS 不授权初始化真实条目、服务器动作、提取、GPU 或训练，初始化要用户决定。

真实 policy 仍是 `3c5598a9…2794`，两个新条目都没有写入，也没有打开的条目。

## Blocking：0

## Non-blocking

1. **23:00 和 23:20 只有执行者能把关。** gate、runner 和 driver 都不看这两个时刻。批准文本要写明：打开每个 gate 前先读本机时间。
2. **工具上传可能在 23:20 之后才通过。** 脚本最多等到约 23:30，也就是说工具可能传上去了，但首批按规则不启动。这是预期内的，不算失败，也不影响之后复用工具。
3. **首批控制文件上传也可能等待。** 它有自己的 30 分钟等待，如果等到 23:37 之后才过，`batch-extract` 会在 driver 里因截止线停止，不会启动 worker SSH，这个 bundle 也就用不了了。批准文本应写明，到 23:37 还没进入提取就不要打开 `batch-extract`。
4. **第一个父日志最值得看。** worker v13 还没在服务器上真正跑过，真实提取器 v5 也没走过这条链。我用真实 worker 代码核对的只是请求内容，它的完整校验要读服务器上的文件，只有真实运行才验证得了。
5. **负载高时的结果是停止，不是完成。** 请求如实写了 `FAILED_PRESERVED` 这条路径。今晚 21:27–21:57 的读数全部超限，23:00 的情况未知。

## 分项结论

**1. tools04 差异：成立。** 我直接比对：`control_upload.sh` 与 tools03 逐字节相同（`875854d3…`）；plan 只有 `batch_id` 不同；manifest 只有 `batch_id` 和 `plan` 不同，`files` 完全相同，plan 路径和 SHA 指向新文件；`batch_extract_authorized=false`。

**2. tools04 请求：成立。** 写明不早于 23:00、23:20 前通过才继续，否则首批不启动且 bundle 弃用；门槛和时限（1,800/1,920/1,980 秒）没有变化。

**3. 首批绑定：成立。** plan 的 clock 是 `88db68b6…`，role ledger 是 `b894caf4…`（revision 8，账本目录没有更新的文件，8 个父日志都是 `NOT_STARTED`），worker 指向 `scaleout_rchar_v4_v2`，SHA 是 v13。上传清单 24 个文件的 SHA 都对；脚本内嵌内容与本地文件逐字节相同，带等待门禁，`read_pressure` 在第一次 `mkdir` 之前。

我在 WSL 上用真实 worker v13 的代码核对了 8 个 worker request，全部通过：canonical、字段、身份、新 rchar 公式、物理读公式、gate 和磁盘保留值、`extraction_argv` 与 `expected_extraction_argv` 逐项相等、token 恰好一次、supervisor v10、receipt v4、提取器 v5 的 SHA、控制文件绑定、`validate_scope_against_reports`、时间字段。我没有运行完整的 `validate_request`，因为它要读服务器上的文件。

**4. 截止线：成立。** 真实 `compute_start_cutoff` 算出 2026-11-01 23:37:00+08:00。`LOCAL_SSH_TIMEOUT_SECONDS` 是 3,000，所以最后一个实际启动者严格早于 00:27 返回，比 00:30 早 3 分钟。这个证明只用在“实际启动者”上。

**5. 请求内容：成立。** 如实写了 1,800 秒等待、`FAILED_PRESERVED` 且没有读数据的路径、8 个不保证完成、不重试、逐动作批准。31 分 02 秒也写明了只是规划。

**6. 测试：成立。** 我重跑了正式测试的主体，把输出改到我的临时位置，没有动 Codex 的结果文件。结果 PASS：tools04 走到 `ssh.exe`，时限 1,920/1,980 秒；首批的真实时钟通过真实 `validate_plan`，走到首个 worker SSH 的 `Popen` 前，8 条 CUDA 链都恰好一个空值 token。跑完后真实 policy、plan、ledger 和 Codex 的结果文件都没变，账本目录也没有新文件。首批上传脚本我也用改了工作根的副本跑过（只把读数换成合成的）：exit 0，24 行 FINAL，mode 400，单硬链接，第二次运行因目标已存在而拒绝。

**7. init 草案：成立。** 两份草案的 gate v9、runner v3、plan、manifest、driver v13、ledger v2、request SHA 都与真实文件一致。

报告里提到 v1/v2 测试没有拿到退出码、v3 没有启动，都如实保留了，也没有拿来冒充正式结果。

## 实际运行和读取了什么

**运行：** `test_tools04_and_first8_ssh_boundaries_v1.py` 的主体（Windows，`-I -B`，固定解释器，输出重定向）；我写的只读核对脚本（Windows 和 WSL）；首批上传脚本的沙箱运行。临时目录都已删除。

**读取：** 核对请求、准备报告、两份执行请求、两份 init 草案、tools03 和 tools04 的控制文件、首批 bundle 全部文件、`batch_sources_v3`、本地 stat 和 map 报告、D0 账本 revision 8、真实 policy（只读）。

**没有做：** 没有连接服务器，没有读真实 DB、地图、mini、数组，没有读 T7 的状态或目录，没有查 GPU，没有改 policy 或账本。除这份回复外没有写项目文件。

## 审查者身份

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。作者是 Codex，所以是 cross-family。**会话不是 fresh。** 这个会话提出了今晚的时间安排，也复审过上一版工具链。
