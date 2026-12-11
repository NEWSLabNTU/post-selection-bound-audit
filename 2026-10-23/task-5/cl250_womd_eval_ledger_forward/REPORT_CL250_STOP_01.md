# CL250 開工前停止報告

**2026-11-17（UTC+08:00）｜STOP 01｜窗口資格規則與未來真值取用上限衝突**

依 CL250 第 1 節及第 5 節，在本機源碼審讀時停止。階段 A 的伺服器作業與階段 B 均未啟動。

## 停止依據

1. 登記凍結版第 2.2 節（第 49、52 行）與 CL250 A2、A3 綁定 CL196 的轉換與最終 `windows.jsonl` 生成邏輯。登記同節要求三顆種子全部訓練完成前不得讀取評估窗口未來真值。CL250 第 3 節（第 42–44 行）明列第 21 幀及之後的有效位在禁止範圍內，允許完整場景轉存及輸入反序列化後立即清零。
2. `cl196_womd_probe_stage0/convert_shards_stage0.py` 第 57 行計算 `all(s.valid for s in sdc.states[21:51])`，將第 21–50 幀的自車有效位彙總為 `sdc_score_valid`，並於第 77 行寫入 `raw_identity.jsonl`。照原樣執行 A2 即會求值。
3. `cl196_womd_probe_stage0/window_candidates_stage0_v2.py` 第 119–129 行消費 `raw_identity.jsonl`。第 127 行依 `sdc_score_valid` 排除窗口。`REPORT_CL196_FINAL.md` 第 56–60、112、210 行確認這項資格條件、讀取順序與成功採用的腳本版本。即使之後把輸入張量的未來幀清零，該有效位仍已用於窗口資格判定。

保留原資格條件需要讀取未來有效位。省略或以常數代填 `sdc_score_valid` 會改變已綁定的窗口資格邏輯。恢復執行前，需裁定窗口資格規則及第 21–50 幀有效位允許判定的時機。

## 本機綁定核對

| 文件 | 實測 SHA-256 | 核對依據 |
|---|---|---|
| `PROMPT_CL250_womd_eval_ledger_forward.md` | `9a334a1ac8be0ac766997f0891e0039857aa104d464538530574515e85be5b81` | 使用者提供值，吻合 |
| `WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md` | `9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313` | CL250 §1，吻合 |
| `WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_01.md` | `735c1fd06deb0c280341adcc107d0575034612b3c2362c182e1582264d767a35` | CL250 §1，吻合 |
| `WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md` | `14700b929c4d56a0ad8d5f6ec70c2766bb41ef46b14068c2b30bbd969d8af549` | CL250 §1，吻合 |
| `WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_03.md` | `5a09a5079681fa7b561fdfb0a127f0f600fd1686a4ee1c31473c1ef66fc53d16` | CL250 §1，吻合 |
| `REPORT_CL196_FINAL.md` | `ac6088c98c446e424002223828bf2a4bfd4da117b69b9c5c3ec44707d89cd27e` | CL250 §1，吻合 |
| `PROMPT_CL197_womd_probe_stage1.md` | `2204aa60e8f676e3a74763dfd5b749e9515bd893511527354ead43b1111aab7f` | CL250 §1，吻合 |
| `PROMPT_CL197_SUPPLEMENT_01.md` | `f8e7aa9bb879db8dfe7dd32d17232392ef29f580a34bc1cc7ba6592c9dbc669d` | CL250 §1 的縮寫值與 `SHA256SUMS_CL197.txt` 的全值，均吻合 |
| `PROMPT_CL197_SUPPLEMENT_02.md` | `b2e699708952f8a3f935922589876229a2e0e26d09934dac22d4e5b1e723fa4b` | 同上，均吻合 |
| `PROMPT_CL197_SUPPLEMENT_03.md` | `2911b6b054b9df493ea9fd60a8479d5086f08d4c61c3dd2c44e2590656b51380` | 同上，均吻合 |
| `PROMPT_CL197_SUPPLEMENT_04.md` | `c313a5cf5940c89b93891632692f0a86ab90b9b2f44e1e520847460db96af390` | 同上，均吻合 |
| `REPORT_CL197.md` | `dc6f0316094190e9903fd52666224f7863f055db6d26bac43ef5de96c1896836` | CL250 §1，吻合 |
| `cl194_external_view_womd_probe/PROBE_SHARDS_v1.txt` | `3654dad48f63246c222a0f5397c0147191d1162998c7f574954484a6df1d839d` | `REPORT_CL196_FINAL.md`，吻合 |
| `convert_shards_stage0.py` | `46bc5935604d8ebf4be21b140fb5c1cd7fa66249695d7ed8fef8cdaccf9b0041` | `SHA256SUMS_CL196.txt`，吻合 |
| `window_candidates_stage0_v2.py` | `8c81801cd462d8abd225dd48d3ee1fc49b9c6ded217fa1919ee0fa87739b1fa1` | `SHA256SUMS_CL196.txt`，吻合 |

僅以編號重算分片選取規則。排除已綁定的 20 個探路分片後，取 `SHA256("womd-eval-v1|" + 五位序號)` 最小的 20 個，按序號排列所得為 `0, 3, 5, 16, 19, 26, 40, 49, 53, 57, 71, 74, 78, 81, 98, 124, 128, 133, 135, 143`，與登記及 CL250 A1 一致。

## 執行狀態

- 241 未連線。原始分片清單與各分片 SHA、訓練配置與 checkpoint、GPU 和 `/mnt/evo` 剩餘空間均待核。此任務未建立 `formal_v1/` 或啟動遠端進程。
- 評估分片轉換與輸入進程皆為 0 次。評估資料反序列化、未來真值取用與評分取用均為 0 次，見 `WOMD_EVAL_TRUTH_ACCESS_LOG.md`。
- 排除後窗口數、各種子動作數、帳本格式與 INDEX SHA 皆未產生。沒有部署評分、統計或前向程式。
