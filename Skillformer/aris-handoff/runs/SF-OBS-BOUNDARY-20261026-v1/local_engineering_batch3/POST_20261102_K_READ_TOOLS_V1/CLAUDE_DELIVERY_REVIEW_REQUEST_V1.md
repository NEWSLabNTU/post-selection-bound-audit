# Claude 交付复审请求：K 路径读取工具 V1

请以 Claude Opus 5.5 / Anthropic 身份执行一次第 2 级代码交付复审，并记录：审查者身份、模型家族、是否 fresh、是否 cross-family。只读审查本目录原件；不得连接服务器、读取真实 DB/数组/排除文件、修改 policy、运行 K/A4/训练或使用 GPU。

## 背景与决定文本

- 合同：`SF-OBS-BOUNDARY-20261026-v1`；合同、预注册、K/过滤规则和统计方法均未改。
- V2 决定：`../POST_20261102_K_DECISIONS_V1/K_PATH_DECISIONS_DELEGATED_V2.md`，SHA-256 `2cccb19073e21ab14e06d0f62971d0837de037f7957a1ccd4dbed863eacefdce`。
- fresh Codex V2 决定文本复审：`../POST_20261102_K_DECISIONS_V1/FRESH_CODEX_DECISION_TEXT_REVIEW_RESPONSE_V2.md`，SHA-256 `f7112336fdda88d762499f8ddfb38757ae7c018f14bf729d54335941f4ccc14b`，结论 PASS；该复审没有审查本次代码。
- V1 与 V1 BLOCK 回复仅作历史，不得视为现行决定。

## 本次代码原件

| 文件 | SHA-256 |
|---|---|
| `formal_k_db_metadata_read_v1.py` | `3a03c2028ca7bf37a7bef7691f70b4567aa40e0f33bb681e275d6a4580b5a133` |
| `formal_d1_identity_exclusion_adapter_v1.py` | `c566dd9d391f0561217715a0ff3f4c196da69d1b4b2d713e562e2b828c263d08` |
| `formal_anchor_inventory_assemble_v2.py` | `b221bc2a7f8cab420b2d76d395e2dd29bff167374ae99e5a74ac0a8edd37f94d` |
| `test_k_read_tools_v1.py` | `46167f6bee29eb5bd3a809b1c4f1445dfbb64c00a22bb4b8c98c064a4a9f654b` |
| `run_synthetic_tests_v1.ps1` | `649b6dae48c399536a11f5259317f60e40d442d3972d73abe0ec6ac0243b44a5` |
| `SYNTHETIC_TEST_OUTPUT_V1.txt` | `055cbd09aef9e9860d40d8b8fe857ee31986513bb8436485c7753e4b2c9b181b` |
| `K_READ_TOOLS_DELIVERY_REPORT_V1.md` | `e1af7bc7c2b2db216580d5c694e85e6fca87c91596cb75eb4e8e2865c0474c47` |

既有、未修改、由 bridge 固定的组装器：`../POST_20261102_K_PREP_TOOLS_V1/formal_anchor_inventory_assemble_v1.py`，SHA-256 `7b56455ced63e270ef516117db3b2638b389263bace9c027c0304a412beb548b`。

## 必审 blocking 项

1. **读取一的真实边界**：确认 D2 确实调用固定 SHA 的 production `NuPlanInputs.timeline()` 与 extractor `anchors()`；确认请求/报告没有把“未输出 pose timestamp”误写成“未读取”。确认 A 只走 D4 LEFT JOIN 行存在性，不调用 timeline，不读取 A pose timestamp。
2. **只读与 fail-closed**：确认 SQLite 是显式绝对路径、single-link、size/mtime 绑定、`mode=ro&immutable=1`；D4 另设 `query_only`；无 DB 写入、map、mini、数组、排除、B、网络、SSH 或 GPU 路径。确认资源上限与失败 exit `2`。
3. **D4 非零门禁**：确认所有非零缺行逐父输出计数和 lidar 时间戳，然后 exit `3`，不能被误当 clean success；A/D0/V0 都覆盖。
4. **D1 身份鉴别**：确认 accepted receipt→inputs manifest→两份身份数组及 exclusion 的路径、SHA、大小、dtype/shape、记录数全部核对；record_id 重新绑定 parent+anchor；只打开 `record_id.npy` 与 `anchor_timestamp_us.npy`。
5. **逐网格覆盖**：确认每个成功 anchor 唯一映射到 D2 重建网格，accepted 与 excluded 不重叠且并集精确等于每父日志全部 D2 网格；缺失/额外/重复/未知 reason 失败。
6. **连接器不放宽旧门禁**：确认 v2 bridge 固定旧 v1 SHA，只允许 FULL_TIME_RULE 的 D1 true provenance；所有行、certificate、父日志和完整性检查仍由 v1 执行；LIDAR_PROXY 越权失败。
7. **真实入口测试**：复跑 `run_synthetic_tests_v1.ps1`；确认 6 个测试确实 subprocess 调用真实 CLI，测试数据使用真实 store/canonical 写法，负例真实注入故障，并最终接到既有 comparator v2。
8. **没有科学越权**：确认没有改变合同、预注册、角色、K/过滤规则、comparison semantics 或统计方法，也没有声称真实读取、K 冻结或科学结论。

## 输出格式

请给唯一结论 `PASS` 或 `BLOCK`，随后列：

- blocking（如无写“无”）；
- non-blocking（只登记，不进入当前修复轮）；
- 逐项对应上述 1–8 的证据；
- 审查者身份、模型家族、freshness、cross-family 状态；
- 实际运行的命令和退出码；
- 明确声明未执行的禁止动作。

若 `BLOCK`，请给可复现的最小失败步骤和精确文件/行。按用户三级规则允许直接修一轮再交回 Claude；修完仍 BLOCK 必须停止并询问用户。
