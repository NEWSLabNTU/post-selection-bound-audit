VERDICT: PASS

a0b02（22 个 A）和 d0b05（28 个 D0）的工程验收都成立，blocking 为 0。这份回复同时覆盖两批，a0b02 目录不再另写一份。这个 PASS 只说明用户可以决定是否登记两批的 `record-result PASS`。它不是科学结论，不授权 loader、K、A4、训练或下一批，也不替用户决定是否释放占用。

## 核对结果

| 项 | a0b02 | d0b05 |
|---|---|---|
| 验收器重跑 | A 验收器 v2，结果与 Codex 逐字节相同（`e07a8c18…`） | 验收器 v4，`COMPLETE`，与 Codex 逐字节相同 |
| 逐父日志独立检查 | 22/22，没有失败项 | 28/28，没有失败项 |
| 记录 + 排除 = 网格 | 6,424 + 1,714 = 8,138 | 18,780 + 3,447 = 22,227 |
| 物理读、rchar、输出最高比例 | 30.28%、21.93%、67.66% | 21.40%、43.86%、71.54% |
| 门禁样本 | 47 个，全部过硬门槛 | 120 个，45 个超限，都是放行前的等待样本，最后放行的都过了 |
| 账本 | A revision 90，链无断点，45 个全部 ENGINEERING_ACCEPTED | D0 revision 104，链无断点，52 个 ENGINEERING_ACCEPTED，122 个 NOT_STARTED |
| 控制上传 | 66 条 FINAL，stderr 为 0，门禁一次通过 | 84 条 FINAL，stderr 为 0，门禁一次通过 |

逐父日志检查的内容：READY 行、worker 结果和回执逐字节一致；worker stderr 为 0；每个父日志一条 SSH，无重试和清理；`worker_argv → worker_request → extraction_argv` 链成立，CUDA token 恰好一次且为空；回执工具是 receipt v4，extractor 是 v5；rchar 上限等于 v4 公式；所有资源都低于上限；门禁标记按真实 driver 重算一致。

**a0b02 只读输入：** 22 份回执的 manifest 都只有 `inputs`，`target_validity_source` 都是 `UNCHECKED_A_INPUT_ONLY`，numeric artifacts 都在 `/inputs/` 下。报告“A 接触边界与披露”一节的证据边界和时间戳披露写得准确。spec 用的账本工具就是已复审的那份（`e5ef502f…`）。

**d0b05：** manifest 有 inputs 和 targets，符合 D0。历史首个 D0 不在这批，账本里仍是 NOT_STARTED。

**时间：** a0b02 的 gate 15:06 打开、15:49 关闭；d0b05 的 gate 15:55 打开，早于 17:15，17:45 关闭，早于 17:55 的 cutoff，也早于 18:50 的授权到期。

**批准记录：** 两批都是 `running=false`，T7 字段为 null，60 分钟。批准文本里没有提前写释放约定，所以释放由用户决定。

**policy：** `0af7d7d0…d7bf`，没有打开的条目。两批的 batch-extract 都是 `PENDING_EVIDENCE_INTERPRETATION`，等待登记。

## Non-blocking

1. **d0b05 门禁等得久。** 第 8 个父日志等了约 1,234 秒（load1 最高 32.84），第 11、14 个父日志的 I/O some 最高 18.11 和 28.88。门槛没有放宽，最后放行都合格。离 1,800 秒上限还有约 9 分钟余量。
2. **排除比例。** a0b02 单父日志 7%–35%，最高的几个是 Boston 的 veh-28。d0b05 单父日志 4%–32%，合计 15.5%，比前两批 D0 低，因为这批大多是 Las Vegas。这和之前记下的城市差异一致，仍然要在 K 之前查原因。这里不解释。

## 进度

A 已经全部完成，45/45。D0 52/174，另有历史首个 D0 待补元数据回执。V0 3/133。

## 审查者、运行内容和读取范围

**身份：** Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。作者和执行者是 Codex，属于 cross-family。

**会话不是 fresh。** 这两批的构成和批准文本都是本会话起草的。

**实际运行（Windows Python 3.9 `-I -B`）：** 我的只读证据脚本，以及真实 A 验收器 v2 和验收器 v4，输出都在我的 scratchpad。

**写入：** 除这份回复外，没有写项目文件。

**读取：** 两批的本地证据（worker 结果、回执、limits、argv、summary、控制上传 stdout、审计、批准记录）、A 和 D0 账本、bundle 控制文件、固定 timeline 工程 JSON（只用 `origin_us`、`last_frame_us`）、真实 policy。

**没有做：** 没有连接服务器，没有读 DB、地图、mini、数值数组、排除文件或另一主线文件，没有用 GPU，没有改 policy 或账本，没有打印 SSH 选项或密钥路径。
