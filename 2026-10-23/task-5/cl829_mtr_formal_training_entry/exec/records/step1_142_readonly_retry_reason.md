# CL829 142 唯讀查詢修正記錄

首次請求的第一條遠端命令是完整的 `nvidia-smi`。原始 stdout 在 `step1_142_first/ssh_log/0001_10.2.15.142/stdout.txt`，包含兩卡表格、GPU 1 計算程序與 GPU 0 匯流排 `0000:01:00.0` 的 `infoROM is corrupted` 警告。相鄰 `meta.json` 記錄狀態 14。`RULING_CL722_GPU0_INFOROM_STATUS.md` 和 `REPORT_CL471_PGREP_JUDGE_STOP_20261123.md` 有相同狀態或警告的歷史讀回。CL829 首版查詢錯把這條已知狀態用作排除其餘唯讀資料的理由。

修正另存 `run_step1_142_readonly_r2.py`。第一條遠端命令及完整輸出照留，額外列出其狀態。只有已知 GPU 0 警告和狀態 14 的組合可繼續收集後面的唯讀資料。續接的 Python 查詢字節、路徑、比較項、期望值與所有 GPU 使用條件不變。此例不作為對正式訓練或 142 GPU 驗收的放行。僅執行一次修正後的唯讀查詢。
