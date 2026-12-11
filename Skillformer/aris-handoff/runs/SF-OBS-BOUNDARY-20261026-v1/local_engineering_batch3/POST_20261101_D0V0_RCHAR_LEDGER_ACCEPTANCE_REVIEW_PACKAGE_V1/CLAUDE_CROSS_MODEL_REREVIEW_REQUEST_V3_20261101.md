# 请 Claude 对 D0/V0 联合包最终修复做一次跨模型重审

请只读审查；不要改文件、连接服务器、读取真实/mini 数据或数组、修改 policy 或账本。
请给出唯一总判定 `PASS` 或 `BLOCK`，列 blocking/non-blocking，记录模型/提供方和
会话是否 fresh。若仍有 blocking，执行者将停下询问用户，不自动延续。

这是上轮 BLOCK 后获准的唯一一轮修复。旧版、失败证据、attempt 1–3、attempt 4 和
复审请求 v2 均保留。attempt 4 在送审前又做了一次边界收紧，因此已明确标为
`PASS_SUPERSEDED_BY_PRE_REVIEW_HARDENING`；本请求只把 attempt 5 作为最终证据。

## 1. 上轮与用户决定

上轮回复 SHA-256：
`89d279e805e5d697aa130513ddd7e66a4b5e90aefbb953b2f8eed8d1f590ec02`。
唯一 blocking 是批次验收器没有读取通用请求 v4 第 4 节的运行证据却输出整批 PASS。

用户尚未采用 `12 MiB * max_records`；请不要把 rchar 算术无阻塞写成公式已采纳、
calib04 已解锁或全量可执行。

## 2. 请重点审查

1. `validate_full_batch_acceptance_v2.py` 是否实际核对 batch summary、worker stdout/
   stderr、握手、门禁样本、control-upload、plan/policy/clock、ledger/receipt、网格等式、
   限额比例、RSS/墙钟；任一失败是否非零且不写报告。
2. 固定 SHA 完整 timeline metadata 的网格重算是否与 extractor `anchors()` 的
   `range(origin,last+1,5s)` 一致，是否防止 spec 自由填写网格数。语义解析应只发生在
   当前 plan 中的 D0/V0 父日志；混合文件中的 B、A、其他角色或非计划记录不得被保留，
   也不得因其 timeline body 畸形而影响 D0/V0 验收。夹具已加入畸形的非计划记录。
3. complete 与 clean-cutoff partial 是否严格区分；失败/未闭合是否拒绝；partial 后
   是否只允许从 post-ledger 新建 plan，不自动 retry/清理。
4. 工具是否明确不判断共享服务器占用释放。
5. 首个 D0 `2021.05.14.00.01.18_veh-30` 在正式 receipt-v2 导入前是否必然以
   `legacy_first_d0_pending_receipt_import` deferred，或被拒绝调度，避免重复提取。
6. 设计 v2 是否删除“D0/V0 等 A”的过时前提，同时保持 12 MiB 未采用。

## 3. 关键文件与 SHA-256

| 文件 | SHA-256 |
|---|---|
| `validate_full_batch_acceptance_v2.py` | `42ddca1df510bc544f7aabf24edeef4059157f613021ad79877575b877986c83` |
| `test_validate_full_batch_acceptance_v2.py` | `25971fa69fd9cbeddabe5b98064e129e4968986bdbb803fc1842bd2d504b84d2` |
| `run_review_package_tests_v5.py` | `2bc7c3e06a2d84306c4fe2a1e701577bb978bf27eedcdf101d3e93466c63f8af` |
| `D0V0_RCHAR_LEDGER_ACCEPTANCE_DESIGN_V2.md` | `ce2b255795dfd955ea6856c4d6bcb11b38de91c8f52cf89c2957ff30cf7eb979` |
| `LOCAL_SYNTHETIC_TEST_ATTEMPT5/SUMMARY.json` | `4e8f5122c0a06e47b76a69c3b809acf46c3801fd9c788f244f5cb10348178100` |
| `LOCAL_SYNTHETIC_TEST_ATTEMPT4/SUPERSEDED_RECORD.md` | `11ffaecd10f27b9a1e21f1a0d66b1ebfc4827851a05a6b274488f7a4e5b19fdf` |
| `../POST_20261101_FULL_BATCH_LEDGER_IMPORT_LOCAL_V1/formal_full_batch_ledger_plan_v2.py` | `96d6818848569fd4aafc10a8aa46a1f2013d9239eaad973530f3e7c7b849125a` |
| `../POST_20261101_FULL_BATCH_LEDGER_IMPORT_LOCAL_V1/FULL_BATCH_LEDGER_AND_FIRST_D0_IMPORT_DESIGN_V2.md` | `d7ee7db1d57991370709cd1bf7004306613298d251ead783f140a85f716febd1` |
| `rchar_formula_v3_candidate.py`（未采用） | `0569bf7a2ee008ecfa1835183bc4d68fb7a9e14fd24ee3fcfce20ae651b3a804` |
| `../POST_20261101_FULL_BATCH_LEDGER_IMPORT_LOCAL_V1/prepare_first_d0_import_v1.py`（未改） | `526f5783fb685ec3fd64472cc1cc57d50d6daa133d252929de8c3159402120fe` |

最终 attempt 5：rchar 候选测试、既有 ledger/import 测试均退出 0；验收器 v2 在
Windows Python 3.9.13 与 WSL `sf_server_cu128` Python 下均为 12/12，通过。测试只用
合成数据；未打开数组、真实/mini 数据，未连接服务器。

## 4. 锁定边界

即使重审 PASS，本包也只是交用户决定的候选；不自动采用 rchar 公式、不解锁
calib04、不授权首个 D0 导入、全量批次、服务器、GPU 或训练。
