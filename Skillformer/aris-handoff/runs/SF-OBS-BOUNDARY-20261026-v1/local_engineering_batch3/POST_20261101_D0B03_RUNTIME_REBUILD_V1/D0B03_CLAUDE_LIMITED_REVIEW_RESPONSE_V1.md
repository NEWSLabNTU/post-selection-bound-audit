结论：PASS

Blocking 为 0。上次的路径问题已解决：证据目录从 252 字符降到 210，最长文件路径 232。这个 PASS 只允许用户决定是否初始化全锁条目，不授权服务器、数据读取、提取、GPU、训练、K、A4 或 calib04。

核对对象的 SHA 全部相符。真实 policy 仍是 `ac7987bc…683d`，没有 `scaleout_batch_d0b03` 条目，也没有打开的条目。

## Blocking：0

## Non-blocking

1. **I/O 放行门槛可能带来等待。** 今晚 23:02 和 23:04 的读数是 I/O full 1.61、1.34，都高于提取放行要求的 1.0。负载够低不等于马上能放行，提取可能要多等一会儿。门槛不变。
2. **00:17 前进入提取只有执行者能把关。** driver 在截止线后不开新父日志，但“没进入提取就不打开 gate”靠批准文本和执行者。
3. **worker v13 和真实提取器还没真正跑过这条链。** 第一个父日志最值得看。我用真实 worker 代码核对的只是请求内容，完整校验要读服务器上的文件。
4. **负载高时最晚可能到 01:07 才结束，** 超过用户原定的 12 点。请求如实写了，用户也已知情。

## 分项结论

**1. 绑定：成立。** batch id 是 `d0b03`，attempt id 是 `d0b03-<父日志>`；plan 里没有 `full_d0_batch02`。8 个父日志及顺序不变，ledger 是 revision 8。上传清单 24 个文件的 SHA 都对，脚本内嵌内容与本地文件逐字节相同，顺序与 manifest 一致，带等待门禁，`read_pressure` 在第一次 `mkdir` 之前。

我在 WSL 上用真实 worker v13 的代码核对了 8 个 worker request，全部通过：canonical、字段、身份、新 rchar 公式、物理读公式、gate、`extraction_argv` 与 `expected_extraction_argv` 逐项相等、supervisor v10、receipt v4、提取器 v5、worker v13 的 SHA、新工具目录、控制文件绑定、`validate_scope_against_reports`、时间字段。没有运行完整的 `validate_request`，它要读服务器上的文件。

**2. 截止线：成立。** 真实 `compute_start_cutoff` 算出 2026-11-02 00:17:00+08:00；真实 `validate_plan` 也通过。`00:17 + 3000 s = 01:07`，早于 01:10，这个证明只用在“实际启动者”上。

**3. 等长路径：成立。** 这是上次漏掉的地方，所以我逐项查了。测试里复制的批次目录是 123 字符，真实批次目录也是 123 字符，代码里长度不等就报错。我重跑了这个测试（测试根同样补到 41 字符，输出改到我的临时位置）：PASS，真实 gate v9、runner v3、driver v13 的 `run_batch` 走到 worker SSH 的 `Popen` 前，只替换这一个调用，`worker_argv` 路径实测 227 字符。

**4. 路径长度：成立。** 我按 driver 第 735 行的命名独立算：证据目录 210 字符（上次失败时 252，calib08 能跑时 214）。除了请求列的四类，我还算了 `limits.json`、`worker.stderr.bin`、`worker_result.json`、`failure_record.json`，最长仍是 `handshake_timing.json` 的 232，低于 240。这些路径里，真实写入走到的只有 `worker_argv.json` 这一步，后面的文件要等真实运行。

**5. CUDA：成立。** 8/8 的 `worker_argv` → `worker_request`（路径和 SHA）→ `extraction_argv` 一致，token 恰好一次，值为空。

**6. 请求和 init：成立。** init 的 gate、runner、plan、manifest、driver、ledger、request 都与当前文件一致。重跑前后，真实 policy、plan、ledger 和 Codex 的结果文件都没变，账本目录也没有新文件。

**7. 规则：成立。** 门槛、顺序、失败停止都没变。没有发现会在 worker SSH 前再次触发路径错误的问题。

## 实际运行和读取了什么

**运行：** `test_d0b03_real_length_boundary_v1.py`（Windows，`-I -B`，固定解释器，输出重定向，临时根已删除）；我写的只读核对脚本（Windows 和 WSL）。

**读取：** 核对请求、准备报告、执行请求、init、plan、上传清单、manifest、8 份 worker request 及控制文件、`batch_sources_v3`、本地 stat 和 map 报告、D0 账本 revision 8、driver v11 的相关部分、真实 policy（只读）。

**没有做：** 没有连接服务器，没有读真实数据、mini、数组，没有读 T7 的状态或目录，没有改 policy 或账本。除这份回复外没有写项目文件。

## 审查者身份

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。作者是 Codex，所以是 cross-family。**会话不是 fresh。** 上一版的路径问题就是这个会话漏掉的，所以这轮按真实长度重跑了。
