# K 路径 V2 登记与读取工具 V1 交付报告

日期：2026-11-02  
合同：`SF-OBS-BOUNDARY-20261026-v1`  
范围：本地设计、代码与合成测试；未授权或执行真实读取

## 1. V2 决定文本复审与登记

- V2 原件：`K_PATH_DECISIONS_DELEGATED_V2.md`，SHA-256 `2cccb19073e21ab14e06d0f62971d0837de037f7957a1ccd4dbed863eacefdce`。
- 唯一一次修复后复审由任务 `/root/k_decision_v2_review` 完成；请求参数为 `gpt-6-astra`、`ultra`、`fork_turns=none`。审查者是 fresh native Codex，provider/family 为 OpenAI/GPT；宿主未独立返回实际 served model/effort，故实际值记为 unknown。
- 按 review-139 惯例，本次是 Claude Opus 5.5（Anthropic，非 fresh）决定文本由 fresh Codex 复审的 cross-model decision-text review，仅 `accepted_for_decision_text_only`。
- 结论 `PASS`，0 blocking；V1 的 B1–B3 全部关闭。回复 `FRESH_CODEX_DECISION_TEXT_REVIEW_RESPONSE_V2.md`，SHA-256 `f7112336fdda88d762499f8ddfb38757ae7c018f14bf729d54335941f4ccc14b`。
- V1 决定及其 `BLOCK` 回复继续按历史保留。V1 回复 SHA-256 为 `ccb22871ee9cecd924bac8f3d05a09e252c1e315ed07f7e5ef40f46631a48d78`。
- 两段用户原文、V1 历史、V2 采用和复审身份已经登记到 `refine-logs/EXPERIMENT_TRACKER.md` 与 `AMENDMENT_REQUEST.md`。没有改合同、预注册、K/过滤规则、统计方法或 policy。
- 复审 trace 固化在 `.aris/traces/research-review/2026-11-02_run02/`；其中 response 与交付回复原件逐字节同 SHA。

## 2. 读取一：DB 元数据 D2＋D4

文件：`formal_k_db_metadata_read_v1.py`

- 只接受 D0/V0/A；无 B 路径。
- D2 只对 D0/V0 运行，并逐字节核对八个生产模块的编译内固定 SHA。实际调用生产 `NuPlanInputs.timeline()` 和生产 extractor `anchors()`，因此明确会读取 D0/V0 的 `lidar_pc.timestamp`、`ego_pose.timestamp` 和 token 元数据；输出只含 role、父日志、理想网格和重建 anchor。
- D4 对声明的 D0/V0/A 父日志执行 SQLite `mode=ro&immutable=1` 加 `PRAGMA query_only=ON` 的 LEFT JOIN。只输出每父日志缺行计数及缺行 lidar 时间戳。A 不调用 production timeline，不读取 A 的 pose 时间戳。
- 数据库必须是显式绝对路径、非 symlink、single-link regular file，并匹配 size/mtime；父日志必须匹配 `log.logfile`。
- 编译内与动作内同时限制时间、数据库数量、父日志数量、单 DB/总 DB 字节、timeline 行、缺行行数和输出字节。
- exit `0` 表示读取成功且缺行总数为 0；exit `3` 表示读取成功但至少一个父日志缺行非零，完整逐项报告仍写 stdout，调用方必须交用户决定；输入、身份或资源失败 exit `2`。

## 3. 读取二：D1 身份数组与排除文件适配器

文件：`formal_d1_identity_exclusion_adapter_v1.py`

- 仅 D0/V0；无 A/B 路径。
- 每父日志先鉴别 accepted parent receipt，再核对 receipt→`inputs_manifest.json`→`record_id.npy`/`anchor_timestamp_us.npy` 的路径、SHA、大小、dtype、shape 和记录数。
- 只打开两份身份数组；不打开 agents、map、target 或其它数值数组。
- 排除文件必须与 manifest 和 accepted receipt 的 SHA、大小、数量一致，并且必须是 `formal_data_boundary_v3.canonical` 的精确单 LF 格式。
- 每个成功 record_id 必须重新绑定 `(parent_log, anchor_timestamp_us)`；成功 anchor 必须与 D2 重建的唯一网格独立一致。
- accepted 与 excluded 必须不重叠且并集精确覆盖该父日志全部 D2 网格；缺失、额外、重复、未知原因或身份不一致均 exit `2`。
- 输出使用现有 normalized source 行 schema，并如实标记 `server_file_read=true`、`array_read=true`、`exclusion_file_read=true`。

## 4. 组装连接器

文件：`formal_anchor_inventory_assemble_v2.py`

旧版 `formal_anchor_inventory_assemble_v1.py` 明确只允许纯合成/预归一化来源，若适配器谎报三个 provenance flag 为 false 才能通过，会丢失真实读取事实。因此没有修改旧版，而是新增一个很薄的 v2 bridge：

- 编译内固定旧 v1 SHA `7b56455ced63e270ef516117db3b2638b389263bace9c027c0304a412beb548b`；
- 只有 `FULL_TIME_RULE` 能接受 D1 adapter 的三个 true provenance flag；
- 行字段、父日志、固定 timeline certificate、逐父网格完整覆盖和最终 inventory 格式仍全部调用旧 v1 原入口校验；
- `LIDAR_PROXY` 使用 adapter provenance 会失败。

这不是第三个服务器读取动作，只是使读取二能诚实接到现有组装器校验与 `formal_anchor_rule_compare_v2.py` 的本地连接器版本。

## 5. 合成测试

执行入口：`run_synthetic_tests_v1.ps1`。测试数据通过真实 `formal_data_store_v5.write_group` / `manifest_bytes` 与 `formal_data_boundary_v3.canonical` 写法生成；所有正负例均启动真实 CLI 文件，没有自写替身入口。

结果：6/6 PASS，shell exit `0`。

覆盖：

1. D0/V0 合成 SQLite 经生产 timeline/anchors 得到 D2；缺 pose 逐项输出并 exit `3`。
2. A 只走 D4，输出 lidar 时间戳，不生成 timeline/D2 行，声明未读 A pose timestamp。
3. D1 正例从 accepted receipt、manifest、真实 NPY 写法和 canonical exclusion 生成 FULL_TIME_RULE source。
4. 新组装器连接现有 v1 校验；真实 comparator v2 报告两父日志的 eligibility/reason 差异及逐父行数。
5. 注入 DB mtime 身份故障、receipt SHA 故障、D2 未覆盖网格和 adapter→LIDAR_PROXY 越权，真实入口均 exit `2`。

保存输出：`SYNTHETIC_TEST_OUTPUT_V1.txt`。

## 6. 未执行事项与后续门禁

- 未连接服务器；未读取真实 DB、数组、排除文件、地图、mini 或另一主线文件；未使用 GPU。
- 未修改 `execution_policy.json`，未初始化条目，未运行 K、A4、过滤器真实数据、训练或 B。
- 两个真实读取动作仍各属三级，必须由用户分别批准；本交付和 Claude 代码复审都不授权服务器动作。
- production timeline 对 D0/V0 会读取 `ego_pose.timestamp`，未来真实读取一的授权文本必须明确这一事实。
- 任何真实 D4 非零结果必须先交用户；不能因为 D2 已生成就自动继续读取二。

## 7. Claude 交付复审重点

请 Claude 以代码交付复审身份检查：生产入口固定 SHA 与实际调用、A/D0/V0 读取边界、exit 3 语义、D1 回执链与 exact-grid coverage、NPY 安全读取、canonical LF、资源上限、v2 bridge 是否保持 v1 门禁，以及负例是否确实运行真实 CLI。若 BLOCK，按三级规则仅修一轮；non-blocking 只登记，不进入当前修复轮。
