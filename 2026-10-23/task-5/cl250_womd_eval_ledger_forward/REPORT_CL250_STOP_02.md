# CL250 補充 01 開工前停止報告

**STOP 02｜`raw_identity.jsonl` 仍會寫出以末幀時間戳計算的 `duration_seconds`**

補充 01 已將自車第 21–50 幀全部有效的資格判定延後。按補充 01 第 3 點允許的兩處刪除審讀，A2 仍會計算並寫出一個取值自第 21 幀以後的欄位，無法通過補充 01 第 8 點。依主派發第 5 節，在本機源碼審讀時停止。

## 綁定核對

| 文件 | 實測 SHA-256 | 結果 |
|---|---|---|
| `PROMPT_CL250_SUPPLEMENT_01.md` | `80d4b746f4280158016fa25c752dc1bf9e11d3c0bed5ea78a612e8bcd59cd24f` | 與使用者提供值吻合 |
| `PROMPT_CL250_womd_eval_ledger_forward.md` | `9a334a1ac8be0ac766997f0891e0039857aa104d464538530574515e85be5b81` | 與主派發綁定吻合 |
| `REPORT_CL250_STOP_01.md` | `2c292528f503d4940bbcb2eb8e3a01ae082c923e03625c62bbc3d57093645385` | 與補充 01 引用值吻合 |
| `cl196_womd_probe_stage0/convert_shards_stage0.py` | `46bc5935604d8ebf4be21b140fb5c1cd7fa66249695d7ed8fef8cdaccf9b0041` | 與 `SHA256SUMS_CL196.txt` 吻合 |
| `cl196_womd_probe_stage0/window_candidates_stage0_v2.py` | `8c81801cd462d8abd225dd48d3ee1fc49b9c6ded217fa1919ee0fa87739b1fa1` | 與 `SHA256SUMS_CL196.txt` 吻合 |

## 程式碼證據

1. `convert_shards_stage0.py` 第 54 行以 `scenario.timestamps_seconds[-1] - scenario.timestamps_seconds[0]` 計算 `duration_seconds`。91 幀場景的最後一個時間戳屬第 90 幀。第 77 行會把 `identity`（含此欄位）寫進 `raw_identity.jsonl`。這項計算獨立於第 57 行的 `sdc_score_valid`，也獨立於允許原樣轉存的完整場景檔。
2. 補充 01 第 13–15 行只允許刪除轉換腳本的第 57 行及窗口腳本的第 127 行。第 20 行要求 `raw_identity.jsonl` 與 `windows.jsonl` 不含任何由第 21 幀及之後導出的欄位。照准許的兩處刪除，`duration_seconds` 仍會留在前者。
3. 依源碼推導，僅做兩處刪除時，`raw_identity.jsonl` 的欄位為 `scenario_id`、`sdc_id`、`sdc_type`、`timestamps`、`duration_seconds`、`track_ids`、`track_id_counts`、`sdc_current_valid`、`sdc_history_valid_count`、`converted_file`。`timestamps` 在第 53 行只取陣列長度。`windows.jsonl` 的基礎欄位為 `scenario_id`、`sdc_id`、`N`、`context_occupancy`、`L`、`context`、`outside`。後兩者的項目欄位為 `track_id`、`object_type`、`rank`、`current_valid`、`current_distance`、`sorting_distance`、`history_valid_frames`。此處為靜態欄位清單。

可供裁定的最小改動是在 CL250 的轉換副本額外刪除第 54 行的 `duration_seconds`。窗口腳本與 CL197 輸入腳本均無此欄位的讀取；CL196 `parse_labels_stage0.py` 第 62 行使用它作完整場景時長統計，CL250 A6 只規定按 `scenario_id` 聯結並計數。

## 執行狀態

- 241 未連線。未建立遠端目錄、未產生轉換與窗口腳本副本，也未啟動輸入、抽查或前向。
- 評估場景反序列化、未來真值取用及評分取用仍各 0 次。
- 超集窗口數、每顆種子的動作數、帳本格式及 INDEX SHA 未產生。`/mnt/evo` 剩餘空間未量測。
