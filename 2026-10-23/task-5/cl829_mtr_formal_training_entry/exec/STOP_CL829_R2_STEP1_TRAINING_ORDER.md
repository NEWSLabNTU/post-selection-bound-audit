# CL829 r2 補充 02 後第 1 步｜訓練實際次序待裁定

Tier 1 - 如果選錯排序，MTR 訓練不能逐種子對照原模型，意圖點聚類也會使用未裁定的排列。須在產生清單及聚類前先裁定。
Action: none

## 第 0 步與已閉合的路徑

1. 補充 02 的原件、使用者給定摘要、相鄰 PASS 回執和三個 SHA 綁定在本機一致 [C01][C02]。
2. 243 的第 0001 批依新增的四個指定路徑核到證書及 15,772 筆。清單與逐筆摘要的 SHA-256 相符，H5 檔案大小相符。本輪未重算 H5 整檔摘要。連同前次指定根下的第 0002–0020 批，共定位 20 批 MTR 輸入。另確認 243 的 Wayformer 參照 H5 與清單 20/20 批存在。本輪沒有讀取 H5 內容或核對實體成員。 [C03][C04][C05][C06][N01]

## 第 1 步發現

3. **nuPlan 的實際參照次序依種子而異。** 142 的三份正式配置根次序相同，`train_shuffle=false`、`use_cache=true`，`data_order_seed` 分別是 20261006、20261007、20261008。所用入口先以該次訓練種子初始化環境 [C08]。三份配置綁定的 `BaseDataset.get_data_list` 都在根內呼叫 `np.random.shuffle(data_list)`，這一步在構造 DataLoader 之前。用首根同一份 `file_list.pkl`、實際綁定的 Python/NumPy 和三個順序種子重放這一呼叫，得到三個不同的有序摘要，三次各有 15,772 筆。這項重放只核第一根的 shuffle，未讀既有正式執行的曝光日誌。 [C03][C07][C08][C09][N01]
4. **r2 的輸入順序尚欠一個科學決定。** r2 要求 MTR 凍結次序照 Wayformer 正式訓練的根次序與根內次序 [C10]，也要求每個資料集用該凍結次序重聚一次 [C11]。一份共同有序清單無法同時對應三種重放排列。建議共用一份物理成員集合，每個 nuPlan 種子另存一份對應 Wayformer 同種子的有序清單。聚類另明定沿用其中哪一份次序。可選 20261006 的次序作為事前指定的參照，KMeans 仍使用已登記的獨立種子 20261201。尚未產生有序清單或執行聚類。 [C03][C10][C11][C12][N02]
5. **WOMD 參照證據。** 241 上 `cl213` 父目錄存在，逐一核對三個規定名稱的 v1 `configs/` 路徑時均返回 ENOENT，未讀到正式配置。CL213 既有報告記錄原生讀取門的 100 根按分片升序、`data_order_seed=20261008`，且當時產生的身份清單 SHA 與 CL211 完全相同。請提供配置現址，或指定採用這份報告與已綁定 CL211 清單作為 WOMD 順序依據。 [C13][C14][N02]

## 前提、驗收計畫及完成範圍

第 1 步續查停在科學次序與證據來源。入口派生、驗收計畫 P1–P14、241 歸因、物理身份核對、意圖點重聚、冒煙、GPU 驗收和正式配置草稿尚待執行。保留前次 118 掛載、142 部署模板與 241 輸出目錄前置記錄。 [N01]

| 角色 | 路徑與來源 | 支撐項 |
|---|---|---|
| 前提 | 補充 02、原派工和 `records/step0_supplement02_bindings.txt` | 1、4，授權與設定 |
| 前提 | `records/supplement02_step1_142/`、`records/supplement02_order_evidence_142/` | 3、4，三份正式配置、綁定源碼及第一根重放 |
| 前提 | `records/supplement02_order_evidence_241/` 與 `REPORT_CL213_START.md` | 5，讀不到的原配置及已存原生讀取門證據 |
| 前提 | `records/supplement02_step1_243/` 與 `records/supplement02_order_evidence_243/` | 2，第 0001 批中繼資料及 Wayformer 20 批參照檔名 |
| 前提 | `records/supplement02_step1_summary.txt`，由 `compare_supplement02_readback.py` 讀取已存 SSH stdout | 2、3、5，客觀讀回摘要 |
| 工具 | `run_supplement02_readonly.py`、`step1_supplement02_remote.py`、`run_step1_order_evidence.py`、`step1_order_evidence_remote.py` | 只讀探測及其固定輸出範圍 |

補充 02 常設分類用到的環境與源碼，均以 142 `formal_v3_2/configs/` 中三份 CL471 正式配置點名的 `interpreter_path` 及 `bound_source_sha256` 為據。使用 `/home/thsxw/cl464/venv310/bin/python` 的 NumPy 2.2.6，並逐一複驗 `/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/` 下的 `unitraj/datasets/base_dataset.py`、`unitraj/datasets/wayformer_dataset.py`、`unitraj/models/wayformer/wayformer.py`、`unitraj/models/wayformer/wayformer_utils.py`。所用的第一根快取清單屬 r2 的 142 參照訓練目錄。243 第 0001 批的 `repack_result.json` 由補充 02 第 1 節逐項點名。 [C01][C04][C07][C09][N01]

## 破壞性命令掃描與工程偏差

人工掃描來源為本輪可見工具紀錄，以及上述 `records/supplement02_*` 記錄中的六筆 SSH 請求、完整 stdout、stderr 和 meta。142、241、243 各兩筆。PC 回執的台北時間約為 12:30 至 12:32。遠端第一條命令均為 `nvidia-smi`，後續讀取只用配置、凍結清單、目標訓練快取清單、證書、源碼或檔案狀態。142 的既有 GPU 0 infoROM 已以先前相同的唯讀規則辨識，保留完整狀態。無遠端寫入、刪除、掛載、程序信號或正式訓練。沒有開啟 H5、開發集、留出集或評估資料。 [N01]

第一次 243 參照檔名探測漏列站存的 `-wayformer-full` 後綴和第一批 `-a2`。已保留原輸出，依 142 正式配置回讀的精確根名另存查詢，再核同一批次 20/20 存在。241 的第一次配置探測沒有返回配置，第二次只對派工點名的路徑做逐個 `stat`，保留每個 ENOENT。兩次診斷均未改動資料、驗收判據或預期筆數。 [C04][C05][C07][C13][N01]

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_02_CL829_R2_READ_SCOPE.md | 67b7c36e64bc25c21e40b2ab0748f67e080a1d8840a49f144b41716657a7075e
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\records\step0_supplement02_bindings.txt | b87d4430bb1f296d509035d8e68e23442385991aef6ef6c45f6e9deb2f9f55b8
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\records\supplement02_step1_summary.txt | 4b40d9667387b0c744242f2d183f4b7e6ce34e1c0634c8bde7710f2caa891637
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\records\supplement02_step1_243\ssh_log\0001_10.4.42.243\stdout.txt | 673892b91941eb7dcb16c50ecad9ea6b19b8363ca289834997f1a47590db01e5
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\records\supplement02_order_evidence_243\ssh_log\0001_10.4.42.243\stdout.txt | 36a2c907d0c39bd488b6ab05c51293a21d05b4db28c7e8bc74aef8f7f60ce0ab
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\STOP_CL829_R2_STEP1_NUPLAN_BATCH0001_SCOPE.md | 1ae44642afd43b60a2368b8490361d290152be5e590279ca2f7ae6185b703186
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\records\supplement02_step1_142\ssh_log\0001_10.2.15.142\stdout.txt | d68aca986306a97fbc35d5a3ca5585f542503048b526ce8e6eb98ac70c8517c5
C08 | line | T5\cl471_wayformer_training\entry\train_entry.py | 702 | contains "entry_determinism.seed_all(values['seed']"
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\records\supplement02_order_evidence_142\ssh_log\0001_10.2.15.142\stdout.txt | c2ca1628799aa4085a35af40bdecb606e501e51ddab5a1d8cf7dc605d44c9ad8
C10 | line | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 47 | contains "冻结次序照 Wayformer 正式训练的实际次序"
C11 | line | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 30 | contains "按冻结次序"
C12 | line | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 29 | contains "**20261201**"
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\records\supplement02_order_evidence_241\ssh_log\0001_10.4.42.241\stdout.txt | b62c6f232a3d899dfb39e67cb7112dd0fd15d2b612b1e9011d9c0b63ad0cbe36
C14 | line | T5\cl213_womd_training\REPORT_CL213_START.md | 13 | contains "data_order_seed 保持正式参考配置原值 20261008，100 根按分片升序"
N01 | nocode | 查詢與交付範圍及觀察來源
N02 | nocode | 待裁定的作法，非當前程式行為
```
