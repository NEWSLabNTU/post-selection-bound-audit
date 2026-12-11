# 请 Claude 对 D0/V0 联合包修复做一次跨模型重审

请只读审查；不要改文件、连接服务器、读取真实/mini 数据或数组、修改 policy 或账本。
请给出唯一总判定 `PASS` 或 `BLOCK`，列 blocking/non-blocking，记录模型/提供方和
会话是否 fresh。若仍有 blocking，执行者将停下询问用户，不自动延续。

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
   `range(origin,last+1,5s)` 一致，是否防止 spec 自由填写网格数。
3. complete 与 clean-cutoff partial 是否严格区分；失败/未闭合是否拒绝；partial 后
   是否只允许从 post-ledger 新建 plan，不自动 retry/清理。
4. 工具是否明确不判断共享服务器占用释放。
5. 首个 D0 在正式 receipt-v2 导入前是否必然 deferred 或拒绝调度，避免重复提取。
6. 设计 v2 是否删除“D0/V0 等 A”的过时前提，同时保持 12 MiB 未采用。

## 3. 关键文件与 SHA-256

| 文件 | SHA-256 |
|---|---|
| `validate_full_batch_acceptance_v2.py` | `34053f6f8c5e7f854ee8e194f4e28bfdeb7e635c9fdf55dd022c208bad8885ce` |
| `test_validate_full_batch_acceptance_v2.py` | `79c030bb71980c6cfabdaeca9d3263f758df0f3e30d4bc7058ccc60625fab219` |
| `run_review_package_tests_v4.py` | `02bd4d9c73d4ac52dae989fe23dd14e0cd1ab1a84218f05aade1fc364838f2e3` |
| `D0V0_RCHAR_LEDGER_ACCEPTANCE_DESIGN_V2.md` | `bc5a5735a12e4bdf1a9b79d83435e09b6f35c5ba9e2bc22c63d47ae0ac6e818a` |
| `LOCAL_SYNTHETIC_TEST_ATTEMPT4/summary.json` | `4de74e8cef1a77b1a00051a6f2b12e0a419fd48af04371ce201e0fd486d02033` |
| `../POST_20261101_FULL_BATCH_LEDGER_IMPORT_LOCAL_V1/formal_full_batch_ledger_plan_v2.py` | `96d6818848569fd4aafc10a8aa46a1f2013d9239eaad973530f3e7c7b849125a` |
| `../POST_20261101_FULL_BATCH_LEDGER_IMPORT_LOCAL_V1/FULL_BATCH_LEDGER_AND_FIRST_D0_IMPORT_DESIGN_V2.md` | `d7ee7db1d57991370709cd1bf7004306613298d251ead783f140a85f716febd1` |
| `rchar_formula_v3_candidate.py`（未采用） | `0569bf7a2ee008ecfa1835183bc4d68fb7a9e14fd24ee3fcfce20ae651b3a804` |
| `../POST_20261101_FULL_BATCH_LEDGER_IMPORT_LOCAL_V1/prepare_first_d0_import_v1.py`（未改） | `526f5783fb685ec3fd64472cc1cc57d50d6daa133d252929de8c3159402120fe` |

最终证据：rchar、既有 ledger/import 测试退出 0；验收器 v2 在 Windows 和 WSL
各 12/12，通过。旧版本与 attempt 1–3 保留。

## 4. 锁定边界

即使重审 PASS，本包也只是交用户决定的候选；不自动采用 rchar 公式、不解锁
calib04、不授权首个 D0 导入、全量批次、服务器、GPU 或训练。
