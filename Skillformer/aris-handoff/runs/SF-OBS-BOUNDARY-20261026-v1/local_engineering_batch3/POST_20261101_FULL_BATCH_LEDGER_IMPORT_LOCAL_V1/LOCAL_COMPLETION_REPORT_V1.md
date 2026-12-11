# 本地工作流 B 完成报告 v1

## 状态

本地实现与合成测试完成，**尚未跨模型复审，不能用于正式导入或全量批次执行**。没有连接服务器或网络，没有读取真实/mini DB、地图或 `.npy`，没有 GPU/安装；真实账本、已验收运行目录和 `execution_policy.json` 未改。

## 产物与 SHA-256

| 文件 | SHA-256 |
|---|---|
| `formal_full_batch_ledger_plan_v1.py` | `92d2d3b6ce263af1d979c4290051f1bf31aca71b2869be00026e13c887c1ccd5` |
| `prepare_first_d0_import_v1.py` | `526f5783fb685ec3fd64472cc1cc57d50d6daa133d252929de8c3159402120fe` |
| `test_full_batch_ledger_import_v1.py` | `1d57be0a8faa8bdab016a3c136a41591f69e294d7330c35f8fa5649f639af00c` |
| `FIRST_D0_IMPORT_LOCAL_JSON_SPEC_V1.json` | `e5222bf44af20a14dcb15d4ea7982dc52bc9ae72238bb4077286e47b9553e4bb` |
| `FULL_BATCH_LEDGER_AND_FIRST_D0_IMPORT_DESIGN_V1.md` | `8bb7e9fa5f4256450b3ffdc2c872a1310c613e30295aa052f1d9797158debb9a` |
| `FIRST_D0_IMPORT_MIGRATION_REQUEST_DRAFT_V1.md` | `4ca2892a6cf2e15ca18b518dca8ae2c9000e0be522976db6844b16aa56aa669b` |
| `SYNTHETIC_TEST_ATTEMPT2/stderr.txt` | `6a2231a544dfa974242368aea3ae0968066beb5d8bd7aef2e48b3cd90ec8ab76` |
| `SYNTHETIC_TEST_ATTEMPT2/exit_code.txt` | `13bf7b3039c63bf5a50491fa3cfd8eb4e699d1ba1436315aef9cbe5711530354` |
| `REAL_JSON_READINESS_ATTEMPT2/FIRST_D0_IMPORT_LOCAL_JSON_READINESS_V1.json` | `b4728d3d04b99554feac17a7abf8224158ad46d5f486d7fd2eb7868fe09535ca` |
| `REAL_JSON_READINESS_ATTEMPT2/stdout.txt` | `318ead4293f08800213716dc9a496eb958f99316ca0d8a4aa7ca395c38c12ce4` |
| `REAL_JSON_READINESS_ATTEMPT2/exit_code.txt` | `13bf7b3039c63bf5a50491fa3cfd8eb4e699d1ba1436315aef9cbe5711530354` |

测试使用 `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`，Python `3.9.13`。unittest 的进度按默认行为写入 stderr；测试 stdout 为空不是缺证据。

## 测试结果

- 最终合成测试：8/8 PASS，exit 0。
- 首个 D0 真实 JSON-only 就绪检查：exit 0，状态 `PREPARED_JSON_ONLY_NOT_AUTHORIZED`。
- 就绪快照确认：D0 ledger revision 8；父日志仍为干净 `NOT_STARTED`；239 条记录、10 条排除；`numeric_arrays_opened=false`、`numeric_array_metadata_checked=false`、`formal_parent_receipt_generated=false`、`ledger_mutated=false`、`server_connected=false`。

## 真实与替身边界

真实复用：生产 ledger v2 的初始化/transition/完整链验证，生产 receipt v2 的 supervisor v4 与 stat/map 报告校验；首个 D0 已保存的 JSON request/policy/summary/manifests/exclusions/supervisor/full-stat/map/review-meta/ledger 链。

合成部分：批次划分、账本分叉、manifest 冲突、已启动父日志和禁止 `.npy` pin 等测试夹具。没有运行真实 driver/worker/extractor/receipt 命令；非 JSON 证据只做文件元数据存在性检查，内容没有在本轮重读或重哈希。

## 阻塞

1. 需要 Claude 跨模型代码复审；
2. rchar 新公式和真实全量批次分组/估算尚未冻结，所以没有生成 runner plan；
3. 首个 D0 正式 receipt v2 必须在服务器原数组目录做 metadata-only `stat`，需用户单独批准；
4. receipt v2 的远端路径/上传核验、acceptance decision、白名单回读和复审尚未准备；
5. 正式本地账本两步迁移也需另行批准，并且必须重新 pin 届时的权威 head。

