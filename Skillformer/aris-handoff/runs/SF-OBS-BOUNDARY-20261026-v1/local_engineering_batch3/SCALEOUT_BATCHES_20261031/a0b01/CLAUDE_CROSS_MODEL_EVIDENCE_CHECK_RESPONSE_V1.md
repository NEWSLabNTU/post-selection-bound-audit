VERDICT: PASS

a0b01 的 22 个 A 父日志工程验收成立，blocking 为 0。这个 PASS 只说明用户可以决定是否登记 `record-result PASS`。它不是科学结论，不授权 loader、K、A4、训练或下一批，也不替用户决定是否释放占用。

## 核对结果

**1. 验收器可复现。** 我用真实 `validate_a_batch_acceptance_v2.py` 重跑真实 spec（SHA `911ae47d…`），结果与 Codex 的逐字节相同（`254905ff…`）。spec 用的是 receipt v4、四个固定 timeline 之一的集合，账本工具也是已复审的那份（`e5ef502f…`），所以复审时遗留的 ledger tool 未固定这项，这批我手工核过了。

**2. 独立证据检查：22/22 没有失败项。** 我用自己的脚本读已存证据，逐父日志核对：

- READY 行、worker 结果和回执逐字节一致，worker stderr 为 0，每个父日志一条 SSH，无重试和清理；
- `worker_argv → worker_request(path, SHA) → extraction_argv` 成立，CUDA token 恰好一次且为空，worker argv 里没有 CUDA；
- 回执工具 SHA 等于 receipt v4，extractor 是 v5；
- rchar 上限等于 v4 公式，回执带 `rchar_formula`，这也补上了复审时遗留的公式出处项；
- 记录、物理读、rchar、输出都低于上限，门禁样本的标记按真实 driver 重算一致。

**3. 合计。** 记录 10,304 + 排除 2,219 = 12,523，等于固定 timeline 网格，逐父日志都相等。物理读 10,414,964,736 B，rchar 59,704,279,662 B，输出 1,754,483,193 B。最高限额比例：物理读 31.20%、rchar 31.23%、输出 68.58%。

**4. A 只读输入。** 22 份回执的 manifest 都只有 `inputs`，`target_validity_source` 都是 `UNCHECKED_A_INPUT_ONLY`，numeric artifacts 非空且路径都在 `/inputs/` 下。报告第 4 节的边界写得准确：依据是 extractor v5 的 A 分支、新输出根和回执内容，回执不枚举远端目录。回执里没有 `A_future_read` 这个字段，这项依据是签发时工具的检查，报告也如实写了。时间戳方法披露完整保留。

**5. 账本。** revision 46（`43b876eb…df58`），等于 revision 2 加 44 次转换，链无断点。23 个 ENGINEERING_ACCEPTED，22 个 NOT_STARTED。

**6. 控制上传和时间。** 66 条 `FINAL … mode=400 nlink=1`，stderr 为 0。gate 13:06:09 打开，早于 15:30；首个 SSH 13:07:19，末个 14:01:36 返回，早于 17:55 的 cutoff，没有碰到 18:00 的授权到期。批准记录写的是 `running=false`，T7 字段为 null，60 分钟，占用窗口 `a0b01-hold`。

**7. policy。** `788080df…4528`，没有打开的条目，全部开关关闭。batch-extract 仍是 `PENDING_EVIDENCE_INTERPRETATION`，等待登记。

## Non-blocking

1. **control-upload 差点超时。** 门禁等了 1,654 秒，上限 1,800 秒，只差约 2.4 分钟。12:33–13:01 的 load1 在 23.84 到 81.02 之间，前 55 个样本都超限，来源不明。提取开始后 load1 降到 5–18，全程没有样本超过硬门槛。超时的话要新版本重走，所以上传最好避开这种时段，而这种时段没法预知，只能如实看读数。
2. **请求第 2 节的 “extractor grid” 列其实是冻结表的 `grid_points`。** 它比真实提取器网格少：11 个父日志各差 1，合计 12,512 对 12,523。`max_records` 留了约 5% 余量，没有影响，验收用的是固定 timeline。差 1 的原因我没查，下一批请求的这一列要写清来源。
3. **规划值过于保守。** 规划活动 3,357 秒，实际 GNU 活跃 996.34 秒；规划 5,337 秒，实际 3,257 秒。下一批可以多排一些。
4. **排除比例差别大。** 单父日志 7%–48%，整批 17.7%。这和 D0 的未解释差异是同一件待办，要在 K 和统计之前处理。这里不解释，也没有打开排除文件。

## 未验证

服务器上的实际目录内容（回执不枚举）。数值数组没有打开，没有运行 loader，这只是工程验收。

## 审查者、运行内容和读取范围

**身份：** Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。作者和执行者是 Codex，属于 cross-family。

**会话不是 fresh。** 这批的构成、窗口和批准文本都是本会话起草的。

**实际运行（Windows Python 3.9 `-I -B`）：** 我的只读证据脚本，以及真实 A 验收器（输出放在我的 scratchpad）。

**写入：** 除这份回复外，没有写项目文件。

**读取：** a0b01 的本地证据（worker 结果、回执、limits、argv、summary、控制上传 stdout、审计、批准记录）、A 账本、bundle 控制文件、固定 timeline 工程 JSON（只用 `recording_id`、`origin_us`、`last_frame_us`）、真实 policy。

**没有做：** 没有连接服务器，没有读 DB、地图、mini、数值数组、排除文件或另一主线文件，没有用 GPU，没有改 policy 或账本，没有打印 SSH 选项或密钥路径。
