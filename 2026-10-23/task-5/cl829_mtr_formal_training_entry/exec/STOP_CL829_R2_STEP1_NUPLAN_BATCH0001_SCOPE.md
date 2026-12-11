# CL829 r2 補充 01 後第 1 步｜nuPlan 第 0001 批唯讀範圍停點

Tier 1 - 243 若漏讀第 0001 批，正式成員比對和意圖點聚類會少一批。點名來源及證書後可從唯讀核對續行。
Action: none

## 第 0 步

1. 補充 01 的 SHA-256 與用戶給定值及相鄰回執一致，回執末行為 `RESULT: PASS`。三項摘要綁定複算相符 [C01][C02]。補充有效解除 241 歸因腳本的寫入矛盾。指定輸出目錄在現場檢查時尚未存在 [C08]。
2. r2 指定在 243 上用完整 20 批做物理身份核對與聚類 [C03]，243 讀取範圍只列 `/mnt/disk1/thsxw/cl722_supp06_20261129/` [C04]。本次該目錄內找到 19 份完成證書，對應第 0002–0020 批 [C09][C10]。CL722 的構建讀回顯示第 0001 批是從 `/mnt/disk1/thsxw/cl722_supp04_20261129/` 沿用，證書為 `repack_result.json`，H5 與順序檔在 `lzf768/`，逐筆摘要在來源根 [C05][C06][C07]。這次未在 243 讀取該來源根。
3. 依 r2 的範圍停點，暫停第 2 步及後續執行。續行需書面點名 243 上第 0001 批的唯讀輸入與證書。可直接點名 `cl722_supp04_20261129` 下的 `repack_result.json`、`record_digests.jsonl`、`lzf768/0.h5` 和 `lzf768/file_list.pkl` [C04][C05][C06][C07]。

## 第 1 步讀數

| 主機 | 2026-12-01 台北時間的證據與觀察 |
|---|---|
| 142 | 12:17。部署目錄的 13 個 Python 文件與本機 `entry` 逐檔相符。`entry_v2` 有兩檔不同 [C10][C12]。GPU 0 的 7g.40gb MIG 未見計算程序，原表帶 GPU 0 的已知 infoROM 警告。GPU 1 是非 MIG A100，Wayformer 第三顆種子狀態為 `running`、PID 1040823，結果行未出現。`/tmp3` 可用 3,299,535,048,704 B。已看到第 0001–0008 批的接收完成回執及相符的當前檔案大小。這次沒有重算大檔摘要。 [C12][N01] |
| 118 | 12:15。兩張 RTX 4090 均未見計算程序。目標 SSHFS 掛載、`cl820_sample1024` 和 WOMD 路徑存在。CL823 Python 執行檔與環境配置存在，attention 與 knn 的已編譯檔摘要已記錄。未用 GPU，也未把 WOMD 目錄的存在當成落地證書。 [C11][N01] |
| 241 | 12:15。CL211 身份清單摘要與綁定值相符，100 個 WOMD 產物分片有完成證書。AutoBot 訓練快取有 100 份根內 `file_list.pkl`。CL211 清單的整體順序是否等於正式訓練的根次序與根內次序尚未證實。 [C08][N01] |
| 243 | 12:15（PC SSH 回執；243 時鐘顯示 12:12）。指定根下的 `products` 目錄有 19 批證書。第 0001 批的舊來源由 CL722 存檔定位。 [C05][C09][C10] |

CL722 本機指定的 WOMD 落地接受記錄沒有找到。已讀的最近相關把關是續傳停步與 WOMD 等待，並記載第 0009–0020 批的新版接收根。142 的第 1 步只是現場唯讀讀數，GPU 驗收尚待 Wayformer 正常完成與 CL722 對 20/20 接收批次的接受記錄。 [C10][C12][C13]

## 驗收計畫與未執行項

本次執行到唯讀前置。P1–P14、入口派生、WOMD 歸因、物理身份對照、聚類、冒煙、S1–S6 實測和正式配置草稿均未進入。訓練 H5、開發集、留出集及評估集均未開啟，GPU 和 CPU 訓練未啟動。 [N01]

## 前提與原始記錄

| 角色 | 來源 | 支撐項 |
|---|---|---|
| 前提 | 補充 01、原派工和 `records/step0_supplement01_bindings.txt` | 1、2，授權邊界與摘要一致性 |
| 前提 | 243 本輪首次請求與 CL722 `build_readback_r2.sh` | 2，當前 19 批及 0001 的歷史來源 |
| 前提 | `records/step1_comparisons.txt`；由 `compare_step1_readback.py` 使用 SSH 原始讀回與本機兩份入口生成 | 2 與第 1 步，入口逐檔核對、243 批次與本機把關檔名搜尋 |
| 前提 | `records/step1_118_first/`、`step1_142_retry/`、`step1_241_first/`、`step1_243_first/` | 各主機的請求、原始輸出、返回狀態、摘要和觀察時間。普通包裝器輸出位於各自的第一筆 `ssh_log` 子目錄。 |
| 背景 | CL471 的 STOP 方法及歷史 GPU 0 警告記錄，CL722 的歷史 GPU 0 裁定、接收路徑與掛載把關，CL823 已存環境紀錄 | 142 的狀態與結果行位置、警告既有性、新接收根及 118 環境路徑 |
| 工具 | 已綁定包裝器、`run_step1_readonly.py`、`step1_readonly_remote.py`、`run_step1_142_readonly_r2.py` | 遠端唯讀探測及本機專屬日誌目錄 |

## 破壞性命令掃描與工程偏差

人工掃描涵蓋本輪可見 Codex 工具命令和六條遠端 SSH 請求（118 兩條、142 兩條、241 和 243 各一條）。首條遠端命令在各主機均為 `nvidia-smi`。查詢限於入口摘要、GPU、掛載、檔案中繼資料與已點名狀態和回執。SSH 包裝器保留已綁定原文件，僅把本機日誌位置和 118 的本機查詢腳本位置指到 CL829。未進行遠端寫入、刪除、移動、提權、掛載、程序信號、服務調整、啟動或推送。 [N01]

142 第一次完整 GPU 表帶既有 GPU 0 infoROM 警告，遠端返回 14，首版查詢因此提前退出。按照紀律 E，保存首次輸出及狀態，另存原因與修正版，保留相同的查詢內容、範圍與預期值。修正版唯讀查詢跑一次，退出 0，原始 GPU 狀態 14 仍記入結果。原因和差異在 `records/step1_142_readonly_retry_reason.md` 及 `records/step1_142_readonly_retry_diff.txt`。 [C12][N01]

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_01_CL829_R2_WOMD_ATTRIBUTION_WRITE_SCOPE.md | 0a3a366c52d4f2661bf445d092fd167ee1a46198e4f0cde3a9cbc5b0f0616065
C02 | output | T5\cl829_mtr_formal_training_entry\exec\records\step0_supplement01_bindings.txt | regex Digest binding failures: observed=0 expected=0 | exactly 1
C03 | line | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 116 | contains "nuPlan 在 243 的产物上做"
C04 | line | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 132 | contains "243 只读 `/mnt/disk1/thsxw/cl722_supp06_20261129/`"
C05 | line | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\build_readback_r2.sh | 55 | contains "batch1 = Path('/mnt/disk1/thsxw/cl722_supp04_20261129')"
C06 | line | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\build_readback_r2.sh | 56 | contains "prior = batch1 / 'repack_result.json'"
C07 | line | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\build_readback_r2.sh | 61 | contains "sizes(batch1 / 'lzf768', ('0.h5', 'file_list.pkl'))"
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\records\step1_241_first\ssh_log\0001_10.4.42.241\stdout.txt | 12618d6713042f6500e90ad5fafc9d3704ae439cf9fb85a854e1a2012ae2bafb
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\records\step1_243_first\ssh_log\0001_10.4.42.243\stdout.txt | ca54f653d79882ffd49213430f653ddb3bef1d460f24016856ee04809f239a49
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\records\step1_comparisons.txt | b90bcbfbb87d52ec970b901220d49c3f6d3412ca371c80d065f2196fd14ccc7f
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\records\step1_118_first\readonly.txt | 1ba631cb424ee2cda8d4e484655a36358e775c375352c5ee2b75e1d1e624d2fb
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\records\step1_142_retry\ssh_log\0001_10.2.15.142\stdout.txt | ab39a24fd2083a22c7aea91bae9a1ee0475d77c9ec630e4d1cbb8912c0995845
C13 | sha | T5\cl722_mtr_trial_dispatch\GATE_CL722_RELAY_STOP_AND_WOMD_WAIT_20261201.md | 77ed11996d4ada5eb056539f47295b2e60ae17bb60f0b78a1dd692735a8653dd
N01 | nocode | 檢索邊界、程式執行範圍及觀察紀錄，不是未驗證的程式行為斷言
```
