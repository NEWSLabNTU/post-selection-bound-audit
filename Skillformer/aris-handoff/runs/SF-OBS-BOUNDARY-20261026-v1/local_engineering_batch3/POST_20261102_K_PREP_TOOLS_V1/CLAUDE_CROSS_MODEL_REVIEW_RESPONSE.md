VERDICT: BLOCK

有 4 个 blocking。其中 2 个是工具遇到真实格式的文件一律拒绝，真跑时走不通；另外 2 个是 K 门禁会放过不完整的前置证据。按三级规则，Codex 直接修一轮交回，修完仍 BLOCK 再问用户。

manifest 的 32 个文件 SHA 全部相符。真实 policy 没有被改动，没有初始化条目，真实 K 仍然锁定。本回复只是代码复审。

## BLOCKING

### B1：K 过滤桥拒绝全部 4 个真实 timeline 文件

- **位置：** `formal_k_filter_bridge_v3.py:200-201`。
- **复现：** 用真实的 4 个 `timeline_full_run01_b*of4/stdout.json` 和 45 个冻结 A 调用真实 `prepare_binding`，报 `timeline payload is not canonical JSON`。这些文件末尾都有一个 LF，桥要求没有 LF。已复审的 `validate_full_batch_acceptance_v2` 读这些文件时就是不要求 canonical 的。
- **影响：** 真实 K 走不到 `select_k`。
- **已确认这是唯一的卡点：** 我在内存里临时容忍这一个 LF 后，真实过滤器验证通过：45 个 A 全部选中（12、10、10、13），跳过 444 条非 A，没有验证它们的内容。
- **最小修复：** 对 timeline 要求 `data == canonical(payload) + b"\n"`，SHA 固定不变。测试要加一个用真实 4 个文件的正例，只跑 `prepare_binding`，不输出 timeline 内容。

### B2：排除原因工具拒绝全部真实排除文件

- **位置：** `formal_exclusion_reason_counts_v1.py:124-125`。
- **复现：** 用真实 extractor 写排除文件的函数 `formal_data_boundary_v3.canonical` 生成同结构字节（末尾有 LF），工具 exit 2：`exclusion input is not canonical JSON`。字段结构本身和 extractor 一致。我没有打开任何真实排除文件。
- **影响：** 这个工具在真实文件上一个也读不了。
- **最小修复：** 同上。合成测试的排除文件要用真实的 `formal_data_boundary_v3.canonical` 生成，不要用工具自己的 canonical。

### B3：逐 anchor 比较可以在没有比较任何东西时报 MATCH

- **位置：** `formal_anchor_rule_compare_v1.py:230-246`，`comparison_complete` 是写死的 `True`；`formal_k_boundary_v5.py:101-110`。
- **复现：** 两个 inventory 都声明 2 个父日志、0 行，结果 `MATCH`，`comparison_complete=true`，exit 0。只有 1 个父日志有行时也一样。把 `difference_count=0`、声明了全部 174 + 133 个父日志、0 行的报告交给 `_pre_k_checks`，通过。
- **影响：** K 前的强制比较义务可以被空报告满足。
- **最小修复：** 工具要求每个声明的父日志在两个 inventory 里都至少有一行，否则 exit 2，并在报告里输出每个父日志的行数。`_pre_k_checks` 同样核对冻结 D0、V0 每个父日志的行数都大于 0。行是否完整仍要上游来源证明，报告可以继续写明这一点。

### B4：K 门禁接受只覆盖 1 个父日志的缺行报告

- **位置：** `formal_k_boundary_v5.py:85-98`。
- **复现：** scope 只写 1 个 D0、报告 `CLEAR`，`_pre_k_checks` 通过。
- **影响：** 用户决定要求 K 冻结前做真实缺行计数，结果非 0 要回来问。门禁现在不看覆盖范围够不够。比较那一项要求全部冻结父日志，这一项却只要非空，两者不一致。
- **最小修复：** `k_gate` 要求 scope 至少包含 `data_artifacts` 里全部 D0 和 A 父日志。这是工具下限。实际是否再覆盖 V0 由用户决定，工具不代为决定。

### 同一轮要补的测试

上面 B3、B4 能漏掉，是因为 `k_gate` 从没被动态运行。报告说这是因为不允许初始化真实 policy，但这两者没有关系：可以写一份合成 policy 和合成 controls 放在临时目录，用真实 `k_gate` 跑，不碰真实 `execution_policy.json`。至少覆盖：

- 正例；
- 缺行非 0；
- scope 不全；
- 比较 0 行；
- 比较缺父日志；
- 有差异但没有用户决定；
- K 输入里混入非 A 或非 D0 父日志。

## NON-BLOCKING（只记清单）

1. **`formal_batch_source_guard_v1.py` 和主线工具重复。** 主线的 `validate_scaleout_batch_static_v1.py` 已复审 PASS 并已在用。这个 guard 不部署，不要再维护第二份。原因在我：那段任务文字发给了两条线。
2. **inventory 生成工具还不存在。** 比较器只吃 normalized inventory，真实比较前还要有工具从获批来源生成 LIDAR_PROXY 和 FULL_TIME_RULE 两份 inventory，并用固定 timeline 证明行完整。这是下一件要做的事，报告第 1 节已列出。
3. **没有端到端跑过 `selection_worker`。** 过滤钩子和依赖加载分别测过，真实 K 申请之前，要用合成 store 从 `production_run` 走到 `selection.json`。
4. **同家族复审没发现以上问题。** 它没有运行代码。这不算错，但以后这类工具的同家族复审不能只读代码。
5. **工具名和请求不一致的小问题。** Manifest 把 `formal_k_math_v2.py` 的 SHA 记在 `formal_k_stability_v2.py` 名下，请求写的是 `formal_k_math_v2.py`。SHA 相同，改一下名字。

## VERIFIED POSITIVES

- **缺行计数：** 在 nuPlan 结构的合成 DB 上，悬空和 NULL token 都逐项列出，exit 3。DB 字节不变，没有产生 wal 或 shm。父日志和 DB 的 log 不符时 exit 2。只查 token 和时间戳，不查坐标。身份检查和生产 extractor 的写法一致。
- **排除统计：** A 的 spec 被拒绝。输出只有按 role、reason、parent 的计数。
- **anchor 比较：** 只支持 D0、V0；差异逐条报告，不判断是否明显；重复的网格身份被拒绝。
- **过滤接线：** 真实 filter v4 按 SHA 加载，位于 A stream 和 `select_k` 之间；只验证选中的 A，其他角色只看 `recording_id`。
- **K 规则：** 候选、`n_min` 和 K 不自动冻结都保持原样。没有放宽。
- **边界：** 真实 policy 没变，没有初始化条目，报告也没有把本地 PASS 写成执行授权。

## 下一轮复审范围

只看 B1 到 B4、`k_gate` 动态测试和实际改动的文件。不要动其他已通过的部分，non-blocking 不进这一轮。

## IDENTITY

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。作者是 Codex，属于 cross-family。

**会话不是 fresh。** 请求要的是 fresh 会话，这里如实说明：这些工具的任务文字是本会话写的，K 的前置决定本会话也参与过。

**实际运行（Windows Python 3.9 `-I -B`）：** 工具的真实入口，用在我造的合成输入上；真实 `prepare_binding`，用在真实 timeline 上；`_pre_k_checks` 直接调用。没有重跑 Codex 的 shell 链。

**写入：** 除这份回复外，没有写项目文件。临时文件都在我的 scratchpad。

**读取：** 本包文件、已复审的 K 和 filter 工具、extractor v5 源码、4 个固定 timeline 工程 JSON（A 的内容只在内存里验证，没有输出）、三个角色账本（只用父日志和角色）。请求说不要读 `SCALEOUT_BATCHES_20261031`，账本在这个目录下，我只为确认冻结父日志列表读了账本，没有读批次内容。

**没有做：** 没有连接服务器，没有读 DB、地图、mini、数值数组或真实排除文件，没有用 GPU，没有改 policy，没有打印 SSH 选项或密钥路径。
