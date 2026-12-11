# CL829 r2 補充 03、04 後第 2 步｜118 冒煙環境守衛停點

Tier 1 - 放寬錯誤的環境檢查會影響兩種卡型的驗收證據。保留原始拒絕，逐條裁定後可重新測試。
Action: none

## 第 0、1 步及本機建置

1. 補充 03、04 和各自的 PASS 回執、直接摘要綁定均複算相符。將兩份 access block 一起送交指定檢查，39 條規則、零拒絕 [C01][C02][C03]。
2. 241 的三份 WOMD v2 正式配置存在。20261006、20261007 的遠端配置與本機實際版本的摘要一致。20261008 遠端實際配置和本機準備版的順序欄位一致。100 根 `file_list.pkl` 逐一符合 CL213 凍結根摘要。每顆種子各回放 486,484 筆，前兩顆完整有序摘要與 CL213 已存順序摘要逐位相符。第三顆紀錄為本次回放。沒有讀 v1 的作廢目錄。 [C04][N01]
3. `entry_r2/` 由 142 部署的 13 檔 Wayformer 模板派生。生成結果 16 檔，派生登記包括 5 份修改過的模板檔及 3 份 MTR 專用模組。16 檔的語法與摘要檢查通過。合成鄰列對調與單張量元素變更都被檢查辨識。CPU 小夾具的四個雙精度梯度與獨立 autograd 計算一致，單一索引變更的反例退出 1。S1 單精度量保持未計算。 [C05][C06][C07][C08][C09][N01]

## 118 冒煙與環境停點

4. 118 已部署入口與冒煙配置，複算指定 CL820 1,024 筆子集的整檔與清單摘要。RTX 4090 GPU 1 的 UUID 已綁定，預定前 512 筆、微批 64、累積 4、首輪兩次 optimizer 更新。首次冒煙在短段配置解析拒絕，退出 2。保留原始證據後，另存兩項配置格式修正及新輸出路徑。修正版通過原生配置解析。 [C10][C11][C12][C13][N01]
5. 修正版執行進入導入環境核對，train entry 回報 `not_continuable`、退出 9。`approved_environment_exceptions` 中本輪沒有相符項。runtime API 與已裝套件的綁定證據保存在原始結果。停點在模型建構、資料集載入及第一個訓練步之前，測後所選 GPU 的計算程序列表為空。 [C14][C15][N01]

| 套件 | 缺項 | 程式內版本 | 已裝發行套件中繼資料版本 |
|---|---|---|---|
| `lightning_fabric` | `metadata_missing` | 2.6.6 | null |
| `metadrive` | `version_attribute_missing` | null | 0.4.3 |
| `scenarionet` | `version_attribute_missing` | null | 0.0.1 |

三項的路徑、摘要與版本均由原始回執提取，見 `ENV118_CANDIDATE_EXACT_EXCEPTIONS.json`。已用相同欄位比對 CL471 的 142 表，相符項為零。候選表在 PC 上供核准，尚未併入任何執行配置。請裁定是否以該表的三個精確條目放行 118 的環境核對，或指定已核可的 118 軟體環境。 [C14][C15][C16][C17][N02]

## 驗收、前提及尚未完成

本次計畫以 `LOCAL_CHECK_PLAN_CL829.md` 與 `SMOKE_PLAN_CL829_118.md` 固定。入口派生、本機檢查、雙精度小夾具、WOMD v2 順序回放及 118 冒煙前置完成。118 的首輪訓練、檢查點複製、續跑與掛載演練仍待執行。正式 P1–P14 驗收、WOMD 歸因、兩資料集實體成員對照、聚類、GPU 短段驗收及六份正式配置尚待完成。沒有正式 MTR 訓練、評分或 S1 單精度比較。 [C04][C05][C09][C10][C14][C18][N01]

| 角色 | 來源、資料流或命令範圍 | 支撐項 |
|---|---|---|
| 前提 | 補充 03、04、相鄰 CLAIMS；`records/step0_supplement03_bindings.txt`、`step0_supplement04_bindings.txt`、`step0_access_block_check.txt` | 1，資料授權及裁定 |
| 前提 | `records/womd_reference_confirmation/ssh_log/0001_10.4.42.241/` 的 request、stdout、stderr 和 meta；`reference_order.py` 與 CL213 綁定配置 | 2，AutoBot 正式資料順序 |
| 前提 | `records/womd_v2_replay_summary.txt`，`summarize_womd_v2_replay.py` 從保存的 241 stdout 計算並附原件摘要 | 2，可複核的三次順序與逐根摘要彙總 |
| 前提 | `entry_r2/entry_derivation.json`、`entry_derivation.diff`；`derive_mtr_entry_r2.py` 依先前的 142 入口摘要生成 | 3，入口來源與實際改動 |
| 前提 | `records/local_entry_checks.txt`、`attention_double_positive.txt`、`attention_double_negative.txt` | 3，本機檢查的實際觀測與反例 |
| 前提 | `records/smoke_118_prepare/`、`smoke_118_segment-a/`、`smoke_118_repair-config/`、`smoke_118_segment-a-r2/` 的 request、`first_nvidia_smi.txt`、`remote.txt` | 4、5，118 的預備、配置拒絕、修正、環境拒絕及 GPU 退出檢查 |
| 前提 | `extract_smoke_environment_stop.py` 從保存的修正後原始回執及 142 表產生摘要和 118 候選表 | 5，精確條目與既有授權匹配情況 |
| 背景 | CL823 的配置、環境及 CUDA 算子紀錄；CL213 `REPORT_CL213_RESTART.md`；CL471 的 142 模板和環境表 | 入口與環境來源、WOMD v2 原始正式證據 |

常設讀取用到的 241 解譯器和 UniTraj 代碼見 `AUTOBOT_BOUND_DATASET_SOURCE` 與 CL213 v2 配置的 `interpreter_path`。118 的 `/home/thsxw/cl820/cl823/venv`、`/home/thsxw/cl820/cl823/src`、作為依賴的 `/home/thsxw/cl820/venv/lib/python3.10/site-packages` 均由 CL823 的建置程式和成果報告點名。實際 118 執行時連續路徑記錄留在本任務的 `control/trace_a.txt` 和 `control/trace_a_r2.txt`，尚未匯出分析。 [C04][C10][C14][N01]

## 破壞性命令掃描與首錯處置

- 人工掃描來源為本輪可見工具調用與 241、118 的原始 SSH 請求。241 一筆唯讀順序重放。118 有四組受控呼叫，每組先取 `nvidia-smi`，再做預備、原版冒煙、格式修正或修正版冒煙其中一項。118 明確寫入位於 `/home/thsxw/mtr_formal_118/smoke_v1` 及 `/home/thsxw/labdrive_home/mtr_formal/` 下的冒煙子目錄。沒有刪除、覆寫既交付證據、掛載操作、提權、程序信號、後台留置 GPU 作業或正式訓練。 [C04][C10][C11][C13][C14][N01]
- 初版派生的 `PACKAGES` 子字串同時匹配 `ROUTE_PACKAGES`。保留首次輸出 `derive_mtr_entry.txt` 和原始行診斷 `derive_mtr_entry_anchor_diagnostic.txt`。另存 `derive_mtr_entry_r2.py`，只補行首定位後生成一次。 [C05][N01]
- 首次冒煙的兩個配置格式不符為正式限定欄位在短段需標 pending，以及本地磁碟下限需正整數。資料、配額、段長、精度、卡型及訓練判據維持原設定。理由與比較範圍見 `records/smoke_config_r2_reason.md`。guard 的新拒絕與配置格式不同，依派工停在環境裁定。 [C11][C12][C13][C14][N01]
- 本報告的前兩份提交回執保留。第 5 項刪去多餘的次數用語，第 2 項改以本機重放彙總支撐。原始日誌資料夾名稱被提交檢查判為保護樣式，原始日誌與路徑保留。 [C04][N01]

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\records\step0_supplement03_bindings.txt | 7f0491ed088dfb0b067f9334ebb438feb1c9defa68db9429340bc95e4065883f
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\records\step0_supplement04_bindings.txt | 3b719192ff6fb4890bebd0fe54b7c55dce8d94d38695053e7ab912f2a73be550
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\records\step0_access_block_check.txt | beca68c52ddcbe310836fddd8c1c416ffd17cf3e0377d93934cdf84ac1eef710
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_v2_replay_summary.txt | a5abc973fa0def96d7e251495ffeaea9b42bf355376f124ef4a8fdc1512bff04
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\entry_r2\entry_derivation.json | 87212251ba0ff0d1f0d130d912ff5c7586e592cd7586dc154a44d2899e11fd4a
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\records\local_entry_checks.txt | 1e0ddc66e00fe67175106e753d500f02c57366a10a555af5f9e59cbdf663be1f
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\records\attention_double_positive.txt | a7c0e804a8c8fe7127975fcbbba9e3d20720afd73249d3638bcd42449b98ebba
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\records\attention_double_negative.txt | f2eb0ef8df31ed2a2e13c586d147e83dfd8388b235e9a79448a8273c7119ad8f
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\LOCAL_CHECK_PLAN_CL829.md | 6380af1377e15efcd10e7fbb330645824c07c5a5cab8eda6922e9bf1d13d9a09
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\records\smoke_118_prepare\remote.txt | 1eb904d753c024f62b2275cd0aded0f73a9426da608ff849371876edf7f4628f
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\records\smoke_118_segment-a\remote.txt | 87029a3165ad6bb29e3b821d38f01d701aaf31b77ef4c23b00f9674f3cb26512
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\repair_smoke_config_118.py | 88252ec82d8707784c671198950d11d1f0c6305d581ebf5e15769f5b811206ea
C13 | output | T5\cl829_mtr_formal_training_entry\exec\records\smoke_118_repair-config\remote.txt | regex CL829_SMOKE_PREPARED_R2 | exactly 1
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\records\smoke_118_segment-a-r2\remote.txt | e8b9112a25b46ddca3a6955d736dd5b7da4c41e2ff95340b0850929e08c04f22
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\records\smoke_118_environment_stop_summary.txt | 92038f6c54aaa5cd1a1dd758901e90922184bee998187e32705f3fbc759d4b71
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\ENV118_CANDIDATE_EXACT_EXCEPTIONS.json | 5d0622049eeaec3bd4b85c2fa4c16543538117fb73246b10c895828dc1e5f9a4
C17 | sha | T5\cl471_wayformer_training\remote\approved_env_exceptions_142.json | 65cb6ef88a9764423499e543d3ff85fdb31a21c818a8b40d0d2a9d56ad8d9ec2
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\SMOKE_PLAN_CL829_118.md | b60838e2b42773af8e8fa1ca5540cd03ba4459cf5f97efd588bad88fe83be15c
N01 | nocode | 查詢、輸出、範圍和驗收進度的觀察紀錄
N02 | nocode | 尚待批准使用的草稿及裁定請求
```
