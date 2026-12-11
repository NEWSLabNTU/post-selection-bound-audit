# CL250 WOMD 評估真值取用紀錄

**評分取用 0 次｜依 CL250 第 3 節定義取用未來真值 0 次**

| 執行狀態 | 輸入進程啟動次數 | 含未來欄位的場景檔反序列化次數 | 已讀取場景數 |
|---|---:|---:|---:|
| STOP 01，於本機源碼審讀後停止 | 0 | 0 | 0 |
| STOP 02，補充 01 於本機源碼審讀後停止 | 0 | 0 | 0 |

STOP 01、02 當時未連線至 241。

## 241 A2–A4

三個輸入進程共反序列化 11,934 次（窗口生成 5,867、抽查 200、原生快取 5,867）。評估分片轉換另轉存並回讀 5,867 個完整場景。

`INPUT_PROCESS_ACCESS.jsonl` SHA-256 `598be7b7c8f9305ad8e5166bcd9bf127fd6b9c122cb1773fb24192451c229f70`

```jsonl
{"kind": "start", "time": "2026-11-17T23:48:20.391114+08:00", "pid": 1397310, "file_set": "/mnt/evo/thsxw/womd_eval/formal_v1/converted/*/raw_identity.jsonl referenced converted_file (superset)", "purpose": "生成输入；反序列化后立即清除未来帧"}
{"kind": "end", "time": "2026-11-17T23:50:34.829202+08:00", "pid": 1397310, "file_set": "/mnt/evo/thsxw/womd_eval/formal_v1/converted/*/raw_identity.jsonl referenced converted_file (superset)", "purpose": "生成输入；反序列化后立即清除未来帧", "deserialized_scenarios": 5867}
{"kind": "start", "time": "2026-11-17T23:50:42.023572+08:00", "pid": 1873270, "file_set": "/mnt/evo/thsxw/womd_eval/formal_v1/converted/*/raw_identity.jsonl referenced converted_file (200-window sample)", "purpose": "生成输入；反序列化后立即清除未来帧"}
{"kind": "end", "time": "2026-11-17T23:50:53.737948+08:00", "pid": 1873270, "file_set": "/mnt/evo/thsxw/womd_eval/formal_v1/converted/*/raw_identity.jsonl referenced converted_file (200-window sample)", "purpose": "生成输入；反序列化后立即清除未来帧", "deserialized_scenarios": 200}
{"kind": "start", "time": "2026-11-18T00:01:50.617525+08:00", "pid": 3062354, "file_set": "/mnt/evo/thsxw/womd_eval/formal_v1/converted/*/raw_identity.jsonl referenced converted_file (native cache)", "purpose": "生成输入；反序列化后立即清除未来帧"}
{"kind": "end", "time": "2026-11-18T00:27:44.502308+08:00", "pid": 3062354, "file_set": "/mnt/evo/thsxw/womd_eval/formal_v1/converted/*/raw_identity.jsonl referenced converted_file (native cache)", "purpose": "生成输入；反序列化后立即清除未来帧", "deserialized_scenarios": 5867}
```


## 241 CL722 Supplement 06 WOMD MTR 評估輸入建置

此次作業記為建置輸入（build, not a read）。場景反序列化後即清除未來幀。共反序列化 5,858 場景，儲存 5,858 筆，儲存未來欄位 0。

241 續接紀錄 `/home/thsxw/cl722_supp06_20261129/eval_history_map/INPUT_PROCESS_ACCESS.jsonl` SHA-256 `a9b2a0b9b8ab29694b0b1d5bdf44c7658ad6987624419cd6c6694e047f62e1ea`。

```jsonl
{"access_accounting": "build, not a read", "file_set": "/mnt/evo/thsxw/womd_eval/formal_v1/converted/*/raw_identity.jsonl referenced converted_file (registered windows only)", "kind": "start", "output_future_field_count": 0, "output_scope": "/home/thsxw/cl722_supp06_20261129/eval_history_map", "pid": 2095355, "purpose": "生成 MTR 評估輸入；反序列化後立即清除未來幀；不寫入評估未來欄位", "registered_windows": 5858, "time": "2026-11-30T00:14:20.893529+08:00", "window_manifest_sha256": "cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f"}
{"access_accounting": "build, not a read", "deserialized_scenarios": 5858, "file_set": "/mnt/evo/thsxw/womd_eval/formal_v1/converted/*/raw_identity.jsonl referenced converted_file (registered windows only)", "kind": "end", "output_future_field_count": 0, "pid": 2095355, "purpose": "生成 MTR 評估輸入；反序列化後立即清除未來幀；不寫入評估未來欄位", "stored_scenarios": 5858, "time": "2026-11-30T00:22:47.870398+08:00", "window_manifest_sha256": "cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f"}
```


## NDPNet / DenseTNT native history and map preparation on 241

Build, not a read. Raw validation remains on 241. Native projection drops track, signal and timestamp future rows immediately after deserialization; prediction annotations are removed. Receipt SHA-256: dc49e27fc64f5612a798b842cfab9d3a1a85061ab16aa5c9d1399ae81be60210

```jsonl
{"kind": "start", "time": "2026-12-03T11:07:54.347963+08:00", "purpose": "build, not a read; history-only native projection", "shards": [0, 3, 5, 16, 19, 26, 40, 49, 53, 57, 71, 74, 78, 81, 98, 124, 128, 133, 135, 143], "expected_windows": 5858}
{"kind": "end", "time": "2026-12-03T11:09:13.706426+08:00", "purpose": "build, not a read; history-only native projection", "deserialized_scenarios": 5867, "stored_windows": 5858, "stored_future_fields": 0}
```


## NDPNet / DenseTNT native history and map streamed rebuild on 241

Build, not a read. Raw validation remains on 241. Native projection drops track, signal and timestamp future rows immediately after deserialization; prediction annotations are removed. Receipt SHA-256: 71c97bcc5ad67ca5d26e0790e18494409489236898c12c0fc99be0adb9f7da5e

```jsonl
{"kind": "start", "time": "2026-12-03T11:29:14.357819+08:00", "purpose": "build, not a read; history-only native projection", "shards": [0, 3, 5, 16, 19, 26, 40, 49, 53, 57, 71, 74, 78, 81, 98, 124, 128, 133, 135, 143], "expected_windows": 5858}
{"kind": "end", "time": "2026-12-03T11:31:49.120693+08:00", "purpose": "build, not a read; history-only native projection", "deserialized_scenarios": 5867, "stored_windows": 5858, "stored_future_fields": 0}
```

## 1. CL436 S3 意图

2026-12-05T23:35:38.786+08:00　用途：S3 摘要计算，不解码，不是真值读取。范围：S1 点名的 5,867 个转换文件。脚本 SHA-256：7a2ea553a686f67c41452ba3ff40c02a5765a2bcb3573d5558259792f574184d。执行主机：241。

## 2. CL436 S3 结果

2026-12-05T23:36:29.528+08:00　意图编号：1。完成文件数：5867/5,867。摘要登记表 SHA-256：09154626d404f0a6fd7498ff701bcc9b3ffb0e197c163416102ba4d8b064ac34。文件前后 stat：每个文件的前后 stat 均与 S2 完全一致。退出码：0。
