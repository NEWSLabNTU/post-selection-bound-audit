Verdict: PASS

Blocking 为 0。真实 bundle、时间设置和 clean cutoff 的处理都成立。这个 PASS 只允许用户决定是否初始化完全上锁的条目，不授权服务器、提取、GPU、K、A4、calib04 或训练。

第 2 节列出的文件 SHA 全部相符。真实 policy 仍是 `f06bfcd6…d307`，没有 v2 批次条目。旧 v1 bundle 的 plan 仍是 `eab6f7a4…7e57`，没有被覆盖。

## Blocking

无。

## Non-blocking

1. **21:05 和 21:20 只有执行者能把关。** gate、runner 和 driver 都不看这两个时刻：plan 的 `true_start_deadline_utc` 是 22:25，driver 的硬截止只有 21:32。所以批准文本要写明，打开 gate 前先看本机时间，不在 21:05–21:20 内就不打开。
2. **8 个多半跑不完。** 按规划值，每个父日志约 3.5–4 分钟。21:08 开始提取的话，第 7 个约在 21:30 启动，第 8 个约在 21:34，赶不上 21:32。预期 7 个左右，实际取决于缓存和门禁等待。请求没有虚称 8 个必然完成，这一点正确。
3. **上传预检失败就没有今晚的这次机会了。** `load1` 超过 24 时上传停止，这个条目的一次尝试也用掉了。下午出现过 26.49。按请求，只能停下来报告，由用户另外决定。
4. **这是 v12 工具链第一次在服务器上真正运行，也是真实提取器 v5 第一次跑这条链。** 本地核对覆盖不到服务器上的实际情况，所以第一个父日志最值得看。
5. **31 分 02 秒没有计入上传和验收的几分钟。** 它是提取部分的规划值。

## 分项结论

**1. 新目录和绑定：成立。** plan、manifest、script、请求、init 的 SHA 都与真实文件一致。init 绑定 gate v9、runner v2、driver v12、ledger v2。上传清单 24 个文件的 SHA 都对；脚本内嵌内容解码后与本地文件逐字节相同，顺序与 manifest 一致。

**2. 截止线：成立。** 我用真实 `compute_start_cutoff` 算 8 个 worker request，都是 21:32:00+08:00。公式 `min(22:25, 22:25-2880 s) - 300 s` 正确。`21:32 + 3000 s = 22:22` 早于 22:25，这个证明只用在“最后一个实际启动者”上，没有用来声称 8 个都完成。

**3. 耗时和窗口：成立。** 8 个父日志的读盘合计 `5,808,724,062 B`，提取规划合计 1,142 秒，都与表格相符。`1142 + 480 + 240 = 1862 s`。两个禁入时段在请求和报告中一致，plan 的时间字段也和请求一致。

**4. clean cutoff：成立。** driver 在第 725、729、734 行以 `STOPPED_AT_START_CUTOFF` 停止，未启动的父日志不做状态转换；runner 返回 2。保持 `EVIDENCE_PENDING_INTERPRETATION` 是保守的，没有伪造 PASS 或 FAILED。验收器 v2 已支持这种情况：`completion_mode` 不是 `COMPLETE` 时，要求 `STOPPED_AT_START_CUTOFF` 和非空原因（`validate_full_batch_acceptance_v2.py:536-545`）。

**5. 真实链路：成立。** 我重跑了 v4 测试，把输出改到临时位置，所以没有动 Codex 的结果文件。结果 PASS：真实时钟记录通过真实 `validate_plan`，走到 worker SSH 的 `Popen` 前，8 条 CUDA 链都恰好一个空值 token。

第一次重跑失败过两次，是我把测试根放到了工作根之外，driver 正确拒绝（`role ledger path escapes the approved work root`），与 bundle 无关。放回工作根下就通过了。

**另外我自己核对的（测试没有覆盖的部分）：**

Codex 的测试只查了 token，没有用 worker 的逻辑比对完整命令。我在 WSL 上用真实 worker v12 的代码核对了 8 个 `worker_request.json`，全部通过：

- canonical、字段集合、schema、父日志和 attempt 身份；
- `extraction_argv` 与 `expected_extraction_argv` 逐项相等，`--max-records` 与 limits 一致；
- rchar 符合新公式，物理读公式未变，gate 和磁盘保留值与 worker 固定值一致；
- supervisor v10、receipt v4、worker v12、提取器 v5 的 SHA 都对；
- 控制文件的 SHA 绑定和 `validate_scope_against_reports`（用本地保存的 stat 和 map 报告）；
- 时间字段与 plan 相同。

我没有运行完整的 `validate_request`，因为它要读服务器上的文件。这部分要等真实运行。

上传脚本我在 WSL 临时目录用改过工作根的副本跑过：去掉主机预检后 exit 0，24 行 FINAL，都是 mode 400、单硬链接，没有 partial，stderr 为空；第二次运行因目标已存在而拒绝。

**6. 没有改动真实状态：成立。** 重跑前后，真实 policy、真实 plan、ledger revision 8 的 SHA 都没变，账本目录也没有新文件。

## 实际运行和读取了什么

**运行：** v4 边界测试（Windows，`-I -B`，固定解释器，输出改到我的 scratchpad，临时根在 `test-evidence` 下，结束后已删除）；上述 WSL 核对脚本和上传脚本沙箱（`sf_server_cu128`，`-I -B`）。

**读取：** 核对请求、执行请求 v2、本地报告 v2、init v2、边界结果 v4、测试 v4、plan、上传清单、manifest、8 份 worker request 及其控制文件、`batch_sources_v2`、本地 stat 和 map 报告、driver v11、worker v11、验收器 v2 的相关部分。真实 policy 只读。

**没有做：** 没有连接服务器，没有运行真实 SSH，没有读真实数据、mini、数组，没有读 T7 的 `terminal.json`、`ps` 或目录，没有查 GPU，没有改 policy 或账本。除这份回复外没有写项目文件。

## 审查者身份

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。作者是 Codex，所以是 cross-family。**会话不是 fresh。** 这个会话指定了这次的时间安排。

这个结论不授权服务器、提取、GPU、K、A4、calib04 或训练。
