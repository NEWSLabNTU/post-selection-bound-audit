# Manifest：POST_20261102_K_READ_TOOLS_V1

合同：`SF-OBS-BOUNDARY-20261026-v1`  
生成日期：2026-11-02  
说明：下列 SHA-256 均对原文件字节计算；本 manifest 自身不递归列入表内。

## 本目录交付物

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| `formal_k_db_metadata_read_v1.py` | 14790 | `3a03c2028ca7bf37a7bef7691f70b4567aa40e0f33bb681e275d6a4580b5a133` |
| `formal_d1_identity_exclusion_adapter_v1.py` | 18723 | `c566dd9d391f0561217715a0ff3f4c196da69d1b4b2d713e562e2b828c263d08` |
| `formal_anchor_inventory_assemble_v2.py` | 6271 | `b221bc2a7f8cab420b2d76d395e2dd29bff167374ae99e5a74ac0a8edd37f94d` |
| `test_k_read_tools_v1.py` | 19707 | `46167f6bee29eb5bd3a809b1c4f1445dfbb64c00a22bb4b8c98c064a4a9f654b` |
| `run_synthetic_tests_v1.ps1` | 473 | `649b6dae48c399536a11f5259317f60e40d442d3972d73abe0ec6ac0243b44a5` |
| `SYNTHETIC_TEST_OUTPUT_V1.txt` | 491 | `055cbd09aef9e9860d40d8b8fe857ee31986513bb8436485c7753e4b2c9b181b` |
| `K_READ_TOOLS_DELIVERY_REPORT_V1.md` | 6706 | `e1af7bc7c2b2db216580d5c694e85e6fca87c91596cb75eb4e8e2865c0474c47` |
| `CLAUDE_DELIVERY_REVIEW_REQUEST_V1.md` | 4433 | `e9d8c424164f69cecaa7b2f5f8d33cd3f641be6b5aa734765dc2c1b7e287dd43` |

## 决定与审查原件

| 路径 | SHA-256 |
|---|---|
| `../POST_20261102_K_DECISIONS_V1/K_PATH_DECISIONS_DELEGATED_V2.md` | `2cccb19073e21ab14e06d0f62971d0837de037f7957a1ccd4dbed863eacefdce` |
| `../POST_20261102_K_DECISIONS_V1/FRESH_CODEX_DECISION_TEXT_REVIEW_RESPONSE_V2.md` | `f7112336fdda88d762499f8ddfb38757ae7c018f14bf729d54335941f4ccc14b` |
| `../POST_20261102_K_DECISIONS_V1/K_PATH_DECISIONS_DELEGATED_V1.md` | `85bc4a0727d3925b4306f1e6f552e11528bb7e9ea5f2f99dd0894ab164b9fed2` |
| `../POST_20261102_K_DECISIONS_V1/FRESH_CODEX_DECISION_TEXT_REVIEW_RESPONSE_V1.md` | `ccb22871ee9cecd924bac8f3d05a09e252c1e315ed07f7e5ef40f46631a48d78` |
| `../POST_20261102_K_PREP_TOOLS_V1/formal_anchor_inventory_assemble_v1.py` | `7b56455ced63e270ef516117db3b2638b389263bace9c027c0304a412beb548b` |

## 本次获准登记的既有文件

| 路径 | 本次交付时 SHA-256 |
|---|---|
| `../../../../refine-logs/EXPERIMENT_TRACKER.md` | `f5d1147be9bee99675ac7e68b2f24fb6ba24d74188c8e91f25d6da132df6ee23` |
| `../../../../AMENDMENT_REQUEST.md` | `0f0c59e66b111f727edf6f2848cb6d9a3bfeb8b421800ac2f444dcf3385b1920` |

## research-review trace

| 路径 | SHA-256 |
|---|---|
| `.aris/traces/research-review/2026-11-02_run02/run.meta.json` | `709954061ce7e0e7ade4a592a2ec35a583e400b597228d2fb9c0e243d5dd3cc1` |
| `.aris/traces/research-review/2026-11-02_run02/001-k-decision-v2.request.json` | `1df91f918d8cf3fb44e4d5b299e0e158e1246f750f7d7b2b9113217e78e5f98b` |
| `.aris/traces/research-review/2026-11-02_run02/001-k-decision-v2.response.md` | `f7112336fdda88d762499f8ddfb38757ae7c018f14bf729d54335941f4ccc14b` |
| `.aris/traces/research-review/2026-11-02_run02/001-k-decision-v2.meta.json` | `a3f2ec2e49084b864d5eb610a25b84c367f55a358547b74bc530bd769983a72c` |

## 验证结果

- `python -m py_compile`：通过。
- `powershell -NoProfile -ExecutionPolicy Bypass -File run_synthetic_tests_v1.ps1`：exit `0`，6/6 PASS。
- 测试仅创建临时合成 SQLite、NPY、manifest、receipt 和 exclusion；没有连接服务器或读取真实数据。
