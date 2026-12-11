结论：PASS

Blocking 为 0。这个 PASS 只允许用户决定是否初始化完全上锁的 `scaleout_batch_d0b04`，不授权服务器连接、控制上传、数据读取、提取、GPU、训练、K、A4 或其他父日志。

核对对象的 SHA 全部相符。真实 policy 仍是 `9dca3111…d231`，没有 `scaleout_batch_d0b04` 条目，也没有打开的条目。

## Blocking：0

## Non-blocking

1. **请求第 2 节的预计读盘偏高，这是好事，但不算上界。** 规划值 13.6 GB 用的是中位比例 1.36。首批实际读盘只有规划的约 32%，也可能和缓存有关。门槛是另外算的，不受这个估算影响。
2. **规划的总耗时 34 分钟不含上传和验收。** 从批准到提取开始还要几分钟。按 12:07 的截止线，今早有足够余量。
3. **calib04（`2021.09.13.13.20.43_veh-45`）是本批最大的父日志之一：** 12 个分片、grid 683、`max_records` 718，也是首次真实运行。如果它因资源或其他原因失败，整批会停在第 9 个，后面 3 个留到下一批。
4. **这是 role D0 的第二批，只验证了本地。** 请求内容我用真实 worker v13 的代码核对过，完整校验要读服务器文件，要真实运行才验证。

## 分项结论

**1. 父日志：成立。** 我查了 plan 绑定的冻结表和账本：12 个都是 D0，都是 revision 24 的 `NOT_STARTED`，没有重复；Las Vegas、Boston、Pittsburgh、Singapore 各 3 个；calib04 计入 Pittsburgh；历史首个 D0 不在其中。账本目录最新就是 revision 24，plan 的 ledger pin 与它相符。

**2. 绑定：成立。** 上传清单 36 个文件的 SHA 都对，manifest 一致；脚本内嵌内容与本地文件逐字节相同，顺序与 manifest 一致；带等待门禁，`read_pressure` 在第一次 `mkdir` 之前。`control_upload.sh` 是 244,766 B，不超过 262,144 B。

我在 WSL 上用真实 worker v13 的代码核对了 12 个 worker request，全部通过：canonical、字段、身份、新 rchar 公式、物理读公式、gate、`extraction_argv` 与 `expected_extraction_argv` 逐项相等、supervisor v10、receipt v4、提取器 v5、worker v13 的 SHA、新工具目录、控制文件绑定、`validate_scope_against_reports`、时间字段。没有运行完整的 `validate_request`。

**3. 规划量：成立。** 我重算了表格：读盘合计 13,638,126,155 B，活动 961 秒，加 720 秒冷却和 360 秒采样，共 2,041 秒。请求明确写了不是上界。

**4. 截止线和时钟：成立。** 真实 `compute_start_cutoff` 得 2026-11-02 12:07:00+08:00，`validate_plan` 也通过。`12:07 + 3000 s = 12:57`，早于 13:00。时钟记录 19:56 才到 24 小时，覆盖整批。

**5. 等长路径测试：成立。** 我重跑了（测试根同样补到相同长度，输出改到我的临时位置）：PASS，批次目录 123 字符，与真实目录相同；真实 gate v9、runner v3、driver v13 的 `run_batch` 走到 worker SSH 的 `Popen` 前，只替换这一个调用，没有联网。

**6. 路径和 CUDA：成立。** 证据目录都是 210 字符；`worker_argv` 路径实测 227，最大 232。12/12 的 `worker_argv` → `worker_request` → `extraction_argv` 一致，token 恰好一次，值为空。

**7. init 和真实状态：成立。** init 的 gate、runner、plan、manifest、driver、ledger、request 都与当前文件一致。重跑前后，真实 policy、plan、账本和 Codex 的结果文件都没变。旧 `scaleout_batch_calib04` 全锁，两个动作 attempts 都是 0。

**8. 规则：成立。** 请求把用户明确同意 calib04 并入设为启动前提，旧条目不用。等待、截止线、`FAILED_PRESERVED`、未启动和失败停止的规则，与现有工具链和 d0b03 的实际行为一致。

## 实际运行和读取了什么

**运行：** `test_d0b04_real_length_boundary_v1.py`（Windows，`-I -B`，固定解释器，输出重定向，临时根已删除）；我写的只读核对脚本（Windows 和 WSL）。

**读取：** 核对请求、执行请求、准备报告、init、plan、上传清单、manifest、12 份 worker request 及控制文件、`batch_sources_v3`、冻结表、本地 stat 和 map 报告、D0 账本 revision 24、真实 policy（只读）。

**没有做：** 没有连接服务器，没有读真实数据、mini、数组，没有读 T7 的状态或目录，没有改 policy 或账本。除这份回复外没有写项目文件。

## 审查者身份

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。作者是 Codex，所以是 cross-family。**会话不是 fresh。** 这批的构成和 calib04 并入都是这个会话提议的。
