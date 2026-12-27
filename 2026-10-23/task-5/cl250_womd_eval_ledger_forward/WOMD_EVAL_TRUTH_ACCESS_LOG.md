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

## 241 CL1014 Wayformer WOMD 評估輸入建置

Build, not a read（負責人 11-29：WOMD 評估輸入在 241 上建，照「建不是讀」記賬，評估分片不離開 241）。場景反序列化後即清除未來幀。每個場景反序列化兩次：先掃描一遍（CL1014-03 Q2 的先掃描規則），再建構一遍；兩遍各 5,858，共 11,716 次，對應 5,858 個不同場景。儲存 5,858 筆，儲存未來欄位 0，回讀 P3_PASS。快取 `0.h5` SHA-256 `5d305e6133f54e58dc0b63332fb3fa8e5263933b48b39ce8b6ecc81159992935`，留在 241。

241 續接紀錄 `/mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014/INPUT_PROCESS_ACCESS.jsonl` SHA-256 `0f7f5ac6aed2b1220f3f19e187494e65324f290ea31111cb6dd52532936215bc`；交付 `T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\DELIVERY_P5B_CL1014_05_20261211.md` SHA-256 `23a506a711e277f40c8bb3cc6bbacd5cf9c260b85edfed36230d18896fcab9db`。由統籌「科研（7）」發布。

```jsonl
{"access_accounting": "build, not a read", "file_set": "/mnt/evo/thsxw/womd_eval/formal_v1/converted/*/raw_identity.jsonl referenced converted_file (registered windows only)", "kind": "start", "output_future_field_count": 0, "output_scope": "/mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014", "pid": 632596, "purpose": "Wayformer WOMD evaluation inputs (history and map); futures cleared right after deserialization; no evaluation future field stored", "registered_windows": 5858, "time": "2026-12-11T21:49:11.852979+08:00", "window_manifest_sha256": "cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f"}
{"access_accounting": "build, not a read", "builder_pid": 632596, "builder_rc": 0, "deserialized_scenarios": 5858, "file_set": "/mnt/evo/thsxw/womd_eval/formal_v1/converted/*/raw_identity.jsonl referenced converted_file (registered windows only)", "kind": "end", "outcome": "built and read back", "output_future_field_count": 0, "pid": 937687, "purpose": "Wayformer WOMD evaluation inputs (history and map); futures cleared right after deserialization; no evaluation future field stored", "readback": "P3_PASS", "readback_line": "P3 records=5858 fields_outside_allow_list=0 problems=0 (expected: problems 0, outside 0)", "registered_windows": 5858, "scan_deserialized_scenarios": 5858, "stored_scenarios": 5858, "time": "2026-12-11T21:58:40.248013+08:00", "window_manifest_sha256": "cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f"}
```
{"kind": "start", "time": "2026-12-14T12:36:22+08:00", "purpose": "CL1005-WOMD-multi-object-single-read", "mode": "real", "what": "AutoBot WOMD multi-object supplementary analysis: one scan of the WOMD evaluation labels for seeds 20261006, 20261007, 20261008 together; labels stay in the memory of one process", "host": "241", "run_root": "/home/thsxw/cl131/cl1005_multiobj/womd/formal/root", "scenarios": 5867, "deploy_sha256": "c870ea671892d7ed1a2df2c4b809cb251d54ce3715c436e1d327d080ef3cec73", "config_sha256": "071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77", "owner_ruling_sha256": "85f3acd5b83b2395bf42b8192bed4320bc78c0656930e71e6f13d1ac177104af", "openings_allowed": 1}
{"kind": "end", "time": "2026-12-14T13:09:27+08:00", "purpose": "CL1005-WOMD-multi-object-single-read", "start_line_sha256": "221b68d1b1ffe87a0d952096e7148a1981b60695e88a22bb4ce3d5b5e0789376", "exit_code": 0, "outcome": "complete", "stage": "finish", "label_openings": 1, "results_main_sha256": "aa00ae4e9c0579b62bd6be6c835ac3f02c3e808ed16592c0bb5b2594b3441b3a", "results_descriptive_sha256": "34450c3bc1297182171054d534580f4e7b9ad65f3e212e9520af8205b448ebbc", "server_log_sha256": "172d26bf463598ea33ac6af9380953ddfda85e8bd5498189591eac0773c2b14b", "access_record_sha256": "9539e626f48dd7715b91e7176f62eaf4c7b49522ea9d1d9d7dfbe5e4e13815dd", "release_sha256": "30315fcdf1a225a037fc803821d66db793a5b1fb2f791e06da6eb74fc2cd1ac7", "report_sha256": "32ffb978407fafec1c262a519783125c8c8938e9a471e4612f82b608fe8e976a", "rerun": "none; labels are not reopened"}

## 补记：三次 WOMD 首读的访问记录所在（科研（11），2026-12-23T23:43:33+08:00）

这是补记，不是一次新的访问。本条只指出已做的三次 WOMD 首读各自的访问记录放在哪里；写本条时没有开标签，没有连服务器，只读了本机的记录。依据：`T5\cl1338_ndp_t1_prep\SUPP01_NDP_T1_RUNTIME_20261223.md`（b26f3df4752b300329d3b2853d709765dfd2319fcd4723559bc126192f38d626）第四节。本日志在这之前只记了输入构建、摘要计算和 CL1005 多对象单次读。

1. **AutoBot WOMD 正式首读（CL436，formal_dev35_evo20，12-06 完成）。** 241 上每颗一件访问记录，各记 1 次：
   - `/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/run/ACCESS_20261006.jsonl`，583b711a652468605d637b25d89414f8b990d3b685fc6ca4ca62aa89b527b1ce，00:37:38；
   - `…/run-root/run/ACCESS_20261007.jsonl`，57ca2f3b78b8100242d9612ac05f58fd91104965b5d1fb84f96952b6a89dab3e，03:30:48；
   - `…/run-root/run/ACCESS_20261008.jsonl`，2e7f6bfdc4e88c28a3db53fd9863da32f6785f7490d7b56289abf994e7f0728b，05:53:40。

   控制登记在同一任务根下的 `control/ADMISSION.jsonl`。本机的终态回执是 `T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_TERMINAL_241.json`（200b13d1eb4fd3d6e5d7e47302a5520fb40b588459da1b5f718215eab781ac43），报告是同目录的 `REPORT_CL436_FORMAL_TERMINAL_241.md`（7c1ff9448c66de5898f047ae386c90504ecad3e912967f6f192b777c8ecd831a），第 30–36 行。

2. **Wayformer WOMD 首读（WF-MAIN-CL1313-a01）。** 241 上每颗的目录是 `/home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-0{6,7,8}-a01/`，里面有：
   - `prelog.json`：开标签前的访问票据；
   - `transaction.json`；
   - `commit.json`：其中 `reservation` 一栏是 prelog.json 的摘要；
   - `wait.json` 和 `exit.json`。

   整轮五段的退出记在 `/home/thsxw/WF-MAIN-CL1313-a01/internal.json`。写入和核对这些文件的代码是 `T5\cl1328_keyan10\wf\cpu28\wf24\WF21_tree.zip`（eb3acc7df12c3aecb36641156a791922e5615cbbaa0489c70e029b717cd60871）里的 `wf16/supervisor.py`（c1b514e447715e96f999944c351185a6076f70856f5d5f43b6f002c5a4554f94），第 108–129 行和第 210 行。收表时的只读核查在 2026-12-18 20:08，见 `T5\cl_mainline_next_after1328_20261218\CLOSE241.txt`（e691d472af469beb7e97d1032d869298a5a228003f1dff3cebe5a1facfbc590f）和 `WF_SUMMARY_ONLY.txt`（75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964）。本机点名目录里没有这几件的逐件摘要。

3. **DenseTNT WOMD T1 首读（DenseTNT_CL1330_T1）。** 241 上的访问记录在 `/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/reader-journal/`：
   - 每颗读前写 `reserve-<颗>`，读后写 `closed-<颗>`，每件都带同名的 `.done` 目录；
   - 整读结束时写 `complete`；
   - 同一根目录下的 `journal/` 是受理日志。

   写入代码我看的是本机副本，没有和 241 上的运行副本逐字比对：`T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\` 下的
   - `worker24.py`（758a3cc314b2ce863f9bab6e84d8f7dd8a7e917b71f30c137d8c802470700f40），第 141 行和第 151 行；
   - `provider24.py`（17f514aac952e014e839c6f8a369f9f0e529fa3d2f6df8ea220cec8c0a9f4709），第 176–204 行；
   - `registrar24.py`（45f4110fb50b269e19a414a6cfe2342debe140025fec8f2cd94500ee62ab7c03），第 84–87 行。

   本机点名目录里没有这些文件的摘要。这条线归分出来的会话，数值不出受限账户。

MTR WOMD 和 NDPNet WOMD 的首读负责人没有批，还没有做，所以没有记录。

## 补记二：Wayformer、DenseTNT 首读访问记录件的摘要（科研（11），2026-12-24T02:00:44+08:00）

这是补记，不是一次新的访问。依据：`T5\cl1338_ndp_t1_prep\SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md`（43ab8a2106f828dadf7733f2f73371e5fbb983df1113f9a01ea4834ae63fb3d0）第三节，“只取摘要，不打开内容”。2026-12-24 01:59:46 在 241 上用只读脚本 `T5\cl1329_keyan11\access_log_supp\acc_digests_01.sh`（270ad014289e80f4a35d5c4cc0ac464a99e98e961fc8337cdfc501d1ba6e61f5）对上一条补记点名的文件逐个取 SHA-256、大小和修改时间，没有显示任何文件内容（ssh 记录 #11375，本机记录 `acc_digests_01_call01.txt`，8bb0b364cf131a3148e7a8ced44948c90129276cab4b2a904face2b5396e374d）。

1. **Wayformer WOMD 首读（WF-MAIN-CL1313-a01）**，每颗五件，加整轮的 internal.json，共 16 件，都在：
   - `/home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-06-a01/prelog.json`，fde65ac8a54baef9833024f1861b45dde89754461d902424a527fb94251cf380，2807 字节，2026-12-18 18:16:50
   - `/home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-06-a01/transaction.json`，18672fec1470a524116e55df6ae72c12905f8bf36e59201c591ccfe43cac0867，2450 字节，2026-12-18 18:16:50
   - `/home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-06-a01/commit.json`，a613bf5b1375f56bc0635b64cc71182867ad75869eb5b905acbe71897dce8cb6，1185 字节，2026-12-18 18:45:20
   - `/home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-06-a01/wait.json`，97bc520273e009401754a355b57d851829f9fb9131104c807576f7c8d317e4f7，140 字节，2026-12-18 18:45:22
   - `/home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-06-a01/exit.json`，43cfc079df337c329386b534ccc07418f2716b0b794c16b23defd756dc09beb7，173 字节，2026-12-18 18:45:22
   - `/home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-07-a01/prelog.json`，73f47e59d9a61fc4730e08dd528862ae88a80266025f1ca2e76607617ada2aeb，2807 字节，2026-12-18 18:45:29
   - `/home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-07-a01/transaction.json`，ce4c66939f45158bbbd3f1056945e334a043c972003ec181d92eb264f8e2acb7，2450 字节，2026-12-18 18:45:28
   - `/home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-07-a01/commit.json`，2cac06018bc1d21a7ca72b5654410538ebe7c298eba0e19220e63d31bda6b457，1185 字节，2026-12-18 19:15:18
   - `/home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-07-a01/wait.json`，031f338edc4a75d04ac9f812ff1409308b14e42f88ecf30ef28d90293c45b3dd，140 字节，2026-12-18 19:15:19
   - `/home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-07-a01/exit.json`，834b5330d6a22b3d036be5c3ffd860b72b6e69b29ffffb29a9980681ba2cb0f1，173 字节，2026-12-18 19:15:19
   - `/home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-08-a01/prelog.json`，3a168847f8706bfe267a7cf401c1d98813d348bac0061593fe77cf88b261ba81，2806 字节，2026-12-18 19:15:25
   - `/home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-08-a01/transaction.json`，608197b80ef1a5adfcbc0c055680df1c1267d56e02188c630168d3c897205a62，2448 字节，2026-12-18 19:15:25
   - `/home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-08-a01/commit.json`，913c13d3b65b356565bb197234ea28a0becd45dcadcae81aea2b90b279446f81，1184 字节，2026-12-18 20:03:28
   - `/home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-08-a01/wait.json`，acc835ad672e2ce014896af0bfd3e4ab05d812cf797b5570e7d7a4751d0dd23a，139 字节，2026-12-18 20:03:35
   - `/home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-08-a01/exit.json`，ba60c8dd022552759a6ad66ce77faa7ded83d1d4327def4578be185091579d47，172 字节，2026-12-18 20:03:35
   - `/home/thsxw/WF-MAIN-CL1313-a01/internal.json`，4b5abb35738590cc30a867cdf03834ce941d6e3bcc62d893cd7de77ac6f3922e，473 字节，2026-12-18 20:07:21

2. **DenseTNT WOMD T1 首读（DenseTNT_CL1330_T1）**，`reader-journal/` 一层共 14 件记录，每件带一个同名的空 `.done` 目录（14 个，里面都没有文件）。上一条补记只点了 reserve、closed 和 complete；这个目录里还有 accepted-<颗>、begin、primary、reader 和 supplement，一并取了摘要。同一根目录下的受理日志 `journal/` 没有取。
   - `/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/reader-journal/accepted-20261006`，e3351b31b8d68b302dd33edd24227b0c2785fb75508691f267d6cc365a2d6aaf，378 字节，2026-12-22 04:17:00
   - `/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/reader-journal/accepted-20261007`，ca810b41ea69972070bb7ecea61be04e17ec73af050f45898e79377e922d44ae，378 字节，2026-12-22 09:06:10
   - `/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/reader-journal/accepted-20261008`，18f09e05962db23bacfd626af5497fca4e7a38c06f834d5947b289a16d50c05a，378 字节，2026-12-22 13:50:46
   - `/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/reader-journal/begin`，633b919ec9aaf3493d5ee6ae009d1f97f2e7abf6d5047bfc289bacdbc47457d8，458 字节，2026-12-21 23:42:54
   - `/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/reader-journal/closed-20261006`，76f8d3b620b8e56c3eb2332aa02128357a906825023b7198333449b3d1450f27，376 字节，2026-12-22 04:17:01
   - `/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/reader-journal/closed-20261007`，9151c69476d9efa9d4f9bd74e7e40a97f40d1c07bd355d7f37f2df614c1a7591，376 字节，2026-12-22 09:06:11
   - `/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/reader-journal/closed-20261008`，92c7c5f3a99b5b374e16bd780574b7d9f2ca30ebfe001b73251a7f8a6e6265a4，376 字节，2026-12-22 13:50:47
   - `/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/reader-journal/complete`，c2c3dfe78cbbbcfd688b4176fb0223dd54d1d9b726b8d737ba67823d12533fd4，542 字节，2026-12-22 13:52:53
   - `/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/reader-journal/primary`，3242bae67f24b46e61153a8239ab4dc4bcd9da060a0e6b34a225360352fa1302，6722 字节，2026-12-22 13:52:53
   - `/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/reader-journal/reader`，9be47e097ab5115c356c76f8faac4615ce8d915d9a353231799db6eba625aa10，505 字节，2026-12-21 23:42:54
   - `/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/reader-journal/reserve-20261006`，3c6bcb345fc7ed44fbc506bd4c662770c42e31f4b713abc7a3118272c4aae89a，377 字节，2026-12-21 23:47:04
   - `/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/reader-journal/reserve-20261007`，d66af5f19d0ec5eeaad2b2edf82fea660ab01655e5c9508d240d54de0db502b7，377 字节，2026-12-22 04:17:01
   - `/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/reader-journal/reserve-20261008`，19d0d913c83ebe71e30b5c2e536e0834790281d6e5eb44a60704f97134283c87，377 字节，2026-12-22 09:06:12
   - `/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/reader-journal/supplement`，d4cb089f3b8eddfb2b13a12e67bc1b3e6b9de082d37c76b71b86aa143be81567，3060 字节，2026-12-22 13:52:53


## 补记三：NDPNet WOMD T1 首读的合并在旁目录补做（科研（11），2026-12-25T12:46:26+08:00）

这是补记，不是一次新的访问。措辞照负责人 12-25 10:24 的批示（`T5\cl1329_keyan11\ORDER_OWNER_T1_REJOIN_20261225.md`，35f3bb4ea9636071ff722e7f4e86a18838a919439d0dbe3f90371875cd2bc80a），用建议件第四节第 3 条原文（`T5\cl_mainline_ndp_t1_fault_20261225\RECOMMENDATION_NDP_T1_CL176_STOP_20261225.md`，9b416fa305e6d2c3504e18e87166b735f48daae349970dd976e008c3526beb4b，第 61 行）：

三颗已读，各一次。合并在扩展部分因 CL176 零并列闸停下，主表未在首读进程写出。经负责人批准，在旁目录由盘上三颗私表重算合并，未再读真值。

- 首读根目录（只读，未写）：`/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01`。
- 补做合并的旁目录：`/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01_rejoin_r01`；`journal/primary` 863dcf6c8c686c47a78c6c29a4e3b9e9d376cb095a39f8f2bf665831a2539955，`journal/complete` 8e395f4129466b81e03d3b0a4c85354b21d44c86729fb01940bd085fa5eb7cb2；241 调用记录 #11527。
{"kind":"start","time":"2026-12-26T20:30:11+08:00","purpose":"MTR-WOMD-first-read-run1","mode":"real","what":"three-seed first read; 20261006 only now, 07/08 conditional on handover","host":"newslab-server-241","run_root":"/home/thsxw/mtr_womd_first_read_run1/root","run":"mtr_womd_first_read_run1","scenarios":5858,"seeds":[20261006,20261007,20261008],"release_sha256":"c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9","config_sha256":"c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9","code_manifest_sha256":"fe258e37de7751ceba62e4d6728d582625dc0e1c7c1252fb66fecddb939e9424","code_manifest_encoding":"RELEASE.json code object, exact compact sorted bytes, no LF","owner_ruling_sha256":"c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3","openings_allowed":3,"openings_allowed_per_seed":1,"resource_receipt":12705,"resource_time":"2026-12-26T20:27:15+0800","swap_enabled":false,"swap_delta_pages":{"pswpin":0,"pswpout":0},"loadavg":[1.080078125,1.0302734375,1.09423828125],"free_bytes":{"/home":253750083584,"/mnt/evo":167024832512},"mem_free_bytes":37327040512,"mem_available_bytes":123740299264}
{"kind":"end","time":"2026-12-26T21:41:26+08:00","purpose":"MTR-WOMD-first-read-run1","start_line_sha256":"41cc2ebd49ce54e8f44811db75e555415fa8aefc2aaf4281852c85f8491eb7b3","start_line_hash_includes_lf":false,"host":"newslab-server-241","run_root":"/home/thsxw/mtr_womd_first_read_run1/root","seed":20261006,"exit_code":0,"outcome":"交接了","stage":"20261006_01","ended_at":"2026-12-26T21:29:46+0800","label_openings":1,"read_again":0,"future_off_the_grid":39,"scenarios":5858,"access_record_sha256":"219097d835067856f3d2494d8e3f2ba0099e6bee26922a7f70d4211f8956d5c3","handed_sha256":"e55839133cc13a33872cd77d810090ad7cbc61212d4642134e4f2a62ab0eac50","release_sha256":"c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9","watch_receipt":12714,"close_receipt":12715}
{"kind":"end","time":"2026-12-26T23:17:29+08:00","purpose":"MTR-WOMD-first-read-run1","start_line_sha256":"41cc2ebd49ce54e8f44811db75e555415fa8aefc2aaf4281852c85f8491eb7b3","start_line_hash_includes_lf":false,"host":"newslab-server-241","run_root":"/home/thsxw/mtr_womd_first_read_run1/root","seed":20261007,"exit_code":0,"outcome":"交接了","stage":"20261007_01","ended_at":"2026-12-26T23:16:45+0800","label_openings":1,"read_again":0,"future_off_the_grid":39,"scenarios":5858,"access_record_sha256":"066e3c743c8bb64ccf140a582fd2449693f9d718fe801461647f3c57b9e76971","handed_sha256":"7308fbd1665d120941e28a4adb037ad49549f9768dd27ccd8bb7cfbde02f7f52","release_sha256":"c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9","watch_receipt":12728,"close_receipt":12730}
{"kind":"end","time":"2026-12-27T00:19:35+08:00","purpose":"MTR-WOMD-first-read-run1","start_line_sha256":"41cc2ebd49ce54e8f44811db75e555415fa8aefc2aaf4281852c85f8491eb7b3","start_line_hash_includes_lf":false,"host":"newslab-server-241","run_root":"/home/thsxw/mtr_womd_first_read_run1/root","seed":20261008,"exit_code":0,"outcome":"交接了","stage":"20261008_01","ended_at":"2026-12-27T00:19:14+0800","label_openings":1,"read_again":0,"future_off_the_grid":39,"scenarios":5858,"access_record_sha256":"764d6fcd2e21d70a1b32c5e54a4429fe51ecfe498534e56d06cbe70c57db93de","handed_sha256":"d1504b9ffb7635060249da06bf021c53a20d3c7e3df55c778023d3629ca41f68","release_sha256":"c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9","watch_receipt":12738,"close_receipt":12739}
