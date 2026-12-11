# K 方案 B 有界夹逼敏感性：本地实现与测试报告 V2

状态：`LOCAL_FIXED_REREVIEW_PENDING_NOT_EXECUTABLE`。本报告不表示敏感性检查已在真实数据上运行，不表示 K 已冻结，也不授权服务器、真实数组、policy、A4、GPU 或训练。

## 1. 用户决定和不变量

用户决定原文：

> 批准按方案 B 做有界夹逼敏感性检查；不改变注册 K 规则，检查通过后仍须由我明确冻结 K。

注册候选、`n_min=30`、seeds 0–4、seed0 中心、1000 轮、父 cell 等权 ARI、90% 含空 cell 占用和最小候选退路不变。注册 proxy 是唯一主结果；完整 A input-only 只生成诊断上界。所有可达输出固定 `actual_K_frozen=false`。

## 2. V1 复审与修复

fresh native Codex `/root/k_bracket_sensitivity_review` 判 V1 `BLOCK`（2 blocking，scope complete）；身份为 OpenAI GPT-6 家族、same-family provisional，实际 served model/effort 无独立回执。原回复固定在 `FRESH_CODEX_REVIEW_RESPONSE_V1.md`，SHA-256 `4aebf8d94857e753a6de97b6792980b0410aa40e89a5774114250ba7e535cd7e`。

- P1：无效 D0 候选的 cell 占用现在显式写为 `available=false / reason=D0_CANDIDATE_INVALID`；未拟合 cell 的 counts、阈值计数和极值均为 `null`，不伪造零占用。有效候选仍严格要求实际 cell 数等于 planned cells。blocked primary 也固定三个冻结/代表性字段。worker 成功写出科学 STOP 后进程返回 0，completion 内保留 blocked 的 exit 2；runner 对 GO 与两类 STOP 的 registered/completion 配对分别校验。
- P2：新增 `A_POPULATION_COUNT_PROVENANCE_RECONCILIATION_V1.md`，固定旧脚本、旧输出、角色表、四份 timeline、旁证 `records_A.csv` 和当前 read2 计数报告的路径、字节数与 SHA。旧 `17,501=17,245+256` 的聚合算法已说明；保存证据没有 17,501 个逐条 ID，因此 119 条差异不能逐条重建，明确不宣称已解释。

## 3. 当前实现 SHA

- `formal_k_bracket_v1.py`: `d775d1327c5d025137958c61808d95e982961ab3b264c6230313b4d84a4494e9`
- `k_select_worker_v3.py`: `591fbef29e4b9c1587b7b9964929ebdc435d972044eec49d1312203759b3e300`
- `k_select_common_v3.py`: `fb384946ae80ecdeb57302ec32a3e34ceb31ab58d89163c18ef72f33bec4277c`
- `k_select_gate_v3.py`: `7b572e55e5346400f540967681632d18bfbe99e88507b45112bc22e15c4ca259`
- `k_select_runner_v3.py`: `569690e5f5e8bdb9e6fbe3856264ba36cd701c41c3a8df61200c7b9cc00ba544`
- `k_select_remote_v3.py`: `4d4ea540a4ab83106b16e5a9cc76c177ffffc3ec335f1fd4054a5702b33233b1`
- 人口来源报告：`b74a413399d452920aa54d8786111cdb11d8255e23b867cd0cc2f9b24be3f864`

原 `formal_k_select_v3.py`、`formal_k_math_v2.py`、`formal_k_boundary_v6.py`、`formal_k_run_v6.py`、A filter 和 input stream v1 未修改。worker 继续只读认证 D0/A inputs 和固定 A timeline；没有新增 DB、B、targets、exclusions 或 GPU 入口。

## 4. 17,620 与旧 17,501 的边界

当前精确数 17,620 来自 `local_engineering_batch3/KR2/k_read2_fv2br/ATTEMPT1/reason_counts.json`（SHA `bbc775e68caddff71df486a119847ef13dacf4ec9c25d8ad289ef11632d0c645`）中 45 个 A 父日志的 input-only records 合计。旧 17,501 是 `a_extra2.py` 在理想 5 秒网格与 `segment_bounds` 上得到的 `17,245 future ok + 256 history-ok/future-missing`，不运行 nearest-grid、不选实际帧、不查位姿时间，也不保存逐条 ID。

本实现从同一认证 A input stream 同时导出完整人口和 proxy 子集，以真实运行报告中的实际行数为准。旧值只作历史披露，不参加 GO/STOP。两数相差 119，但现有旧聚合证据不能逐条解释，详见固定来源报告。

## 5. GO / STOP

只有 E/M/N 三层所选 K 全同、missing ego pose 为 0、且没有人口引入的新无效候选原因时，状态才是 `K_BRACKET_SENSITIVITY_GO_REQUIRES_USER`。任一层人口所选 K 不同或最小候选无效则 STOP。较大候选无效但较小有效时，保持原候选选择/fallback，同时披露无效原因和不可用占用。GO/STOP 都要求用户后续明确决定，执行者不得冻结、改人口、改候选或切换规则。

## 6. 最终本地测试

解释器：Windows Python 3.9，全部入口 `-I -B`；`run_tests_v1.ps1` SHA `a72aa4aa891f8e583615f2ac8135dbe50c7ecd80a1d5687fd3e7e376c8b2737d`，最终 exit 0。

1. 算法：primary 去除诊断后与原 v3 canonical 字节相等；GO、人口分歧 STOP、missing-pose STOP、有效最小+无效较大、最小候选无效均通过。`TEST_RESULT_V1.json` SHA `bb6e5eedf25129d062c6e3620d62f3dbccf7b773945c139e62e002132a5c5117`。
2. 真实合成 store→receipt→manifest→loader→worker：正常 GO 与 worker v2 primary 字节相等；有效最小+无效较大、最小候选无效均成功回传结构化 STOP；模块一字节篡改被拒。证据 `WORKER_V3_3d0fb116/TEST_RESULT.json` SHA `ed8cb6edd84f3857ba697f91eed962c4ae6a6f8f0762996ebc99e6875eac5fcf`；GO/最小无效/较大无效 report SHA 分别为 `8e224744de6dc8201fc47313ec7011c41d110d6203097751fc2be592c226663f`、`69e47ab3b474971ebadb59b7a87987fad77351f88191580c7892aff3d79b8de3`、`21e736e71422c256ea59ccf0b4cf86d70f688912b9b1f01c24788555cbae453b`。
3. 真实 gate/runner 边界：真实 policy 副本、gate v3、runner v3、close 与 record-result；只替换最终 SSH `Popen`。GO 和上述两类 STOP 的远端 envelope 均经真实 runner 校验；mutex=false 与冻结标志篡改均被拒。`CHAIN_V3_540dae74/TEST_RESULT.json` SHA `b530be54d6d0f58426e4865edb6ec7021a66606e37a614ea99adc56ab8b6f198`。

边界：远端 controller、实际 SSH transport、压力等待和远端资源限制没有执行；gate 测试在 SSH Popen 边界后用真实 worker report 人工组装远端 envelope。测试未连接服务器、未读真实数组、未用 GPU、未改真实 policy；历史测试证据均保留。

## 7. 未授权/未完成

本包仍需 fresh Codex 重审和一次跨家族 Claude 只读复审。即使两者 PASS，也只可进入未来逐动作申请：真实 upload、真实读取、policy 写入和任何服务器动作仍需用户单独批准；真实敏感性结果为 GO 后，K 仍必须由用户明确冻结。
