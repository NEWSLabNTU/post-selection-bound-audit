# CL250 停止報告 03

**B0 等待六小時，20261006 尚未訓練完成。**

2026-11-18 00:39:26（UTC+08:00）啟動 B0，於 06:39:37.856793 依主派發 B0 規則寫入 `STOP_phase_b` 並退出。停止原因為 `B0 wait exceeded six hours`，類型 `TimeoutError`。停止標記 SHA-256 為 `f94525516c175b6bff0f1954f8217506256a3a8d8db7ca3c5ac41dc6ec88ae9a`。

- 20261006 的 lineage 已記 99 條 checkpoint_complete，最後 epoch 99，尚無 `terminal.json`。
- 20261007 已 `completed_finished`，100 條 checkpoint_complete、最後 epoch 100，console 四項計數均 0。最後 checkpoint 實測 SHA 與 lineage 一致，為 `980bb3dc41051df222b9a5234807eb039e18cac84e6d9aecc5d87e169f7cb67d`。
- 第三顆 20261008 的 launch、job 與 entry 均已觀察到啟動。
- 本任務沒有啟動 GPU 前向。B1 的重複模型前向、B2、B3 均未執行，兩顆帳本均無 INDEX。斷點續跑 0 次。
- 階段 A 已完成，超集 5,867 個窗口，已知空遮罩異常排除 9 個，保留 5,858 個。每顆種子動作數 2,505,514，帳本格式凍結為 `xy30`。
- 評分取用與依主派發第 3 節定義的未來真值取用均為 0。三個輸入程序共反序列化 11,934 次，紀錄與 SHA 已原樣抄入 `WOMD_EVAL_TRUTH_ACCESS_LOG.md`。
- 最終收集時 `/mnt/evo` 可用 363,742,142,464 B。沒有刪除任何檔案。現場保留，B0 已退出。

完整階段 A 結果、磁碟追加查核、三支 CL196 副本的完整差異、設定逐鍵差異與 B0 證據見 `REPORT_CL250.md`、`CONFIG_DIFF_CL250.json`、`RUNTIME_BINDINGS.json` 和 `FINAL_EVIDENCE_CL250.json`。
