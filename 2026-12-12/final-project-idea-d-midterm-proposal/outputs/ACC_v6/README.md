# 車輛動力學與控制期末專題

**考慮執行器響應差異的自適應巡航控制與異質車隊穩定性**

陸一銘、楊宥廷、吳昀宸。期末書面報告是本目錄的 `ACC_results.pdf`。報告依序涵蓋十車模型、解析穩定條件、參數整定、兩類領航車輸入、排列比較、失配與交叉對照、平均量及獨立數值驗證。目錄可直接跳至各節。

## 執行與驗證

run_acc.m 的本機 MATLAB R2026b 輸出保存在 matlab_results，程式、設定與主結果另以原始記錄核對。在獨立工作副本以 MATLAB 26.2.0.3386108 (R2026b) 從頭重新執行主程式與三個補充入口，18 份 CSV 及 42 份 MAT 的共同資料逐欄或逐點核對通過（相對與絕對容差均為 1e-11）。

- matlab_results/main.csv 共 36 行。每組 H、O、A 分別使用 N、C，測試平滑減速與五個正弦頻率。Hz = 0 代表減速與恢復。
- matlab_results/python_difference.csv 是 MATLAB 記憶體資料對 Python 匯出值的 11 項跨工況最大絕對差。最大值為 gap_min 的 6.3948846218409e-14 m，低於程式的 1e-7 門檻。
- compare.py 另依 group、tune、Hz 配對兩份已序列化的 CSV。396 個比較均通過，最大差 9.9475983006414e-14 m。前一種對照只經過一次 CSV 轉換，兩個數值不必相等。
- results/runtime_comparison.csv 另列各表共有數值欄位的誤差，results/paired_absolute_differences.csv 為每個主工況的 11 項絕對差。results/comparison.log 記錄來源摘要。
- 時間戳不屬上述 11 項。H–N 在 0.15 Hz 的 F1 最小淨距對應 65.4 或 285.4 秒，正好相隔 33 週期。逐車表有 5 筆時間差，均為整數個週期，對應淨距差至多 7.11e-15 m。詳見 gap_time_review.csv 及 vehicle_time_review.csv。raw_trace_differences.csv 已逐點核對 36 對原始軌跡。
- main.csv 各列為確定性工況。逐車、取樣點及重疊視窗不能視為獨立重複試驗。

## 本機使用

若需複製到指定目錄，可在解壓後的 ACC_v6 資料夾開啟 PowerShell，執行 .\run_local.ps1。預設只複製到 D:\汽车动力学与控制\final project\ACC_v6，若已有同名目錄則保留原檔並停止。從預設目標目錄執行時可直接使用現有檔案。

若要重跑，請使用新的工作副本，以保留附帶的原始結果。MATLAB 僅需 run_acc.m 與 protocol.json，若同一目錄有 results/main.csv，則會額外比對 Python 的參考值。PowerShell 範例沿用 MATLAB 的預設偏好目錄。

```powershell
& 'D:\Matlab\bin\matlab.exe' -batch "disp(version); fprintf('det(A) = %.0f\n',det([1 2;3 4]));"
# 看到 det(A) = -2 且命令成功後，在工作副本中執行下列命令
& 'D:\Matlab\bin\matlab.exe' -batch "run_acc"
```

run_local.ps1 -Rerun 也可在目標專案下建立帶時間戳的重跑目錄，先檢查行列式，再執行主實驗、單車與平衡驗證、跨速度視窗重建及兩張 MATLAB 原生檢視圖。直接在含有既有輸出的目錄執行 run_acc 會更新該處的 matlab_results。

Python 3.9.13 的重現順序如下。相依套件版本見 requirements.txt。在工作副本重跑時，experiment.py 會更新 results 與 data，figures.py 會更新 figures 下的預覽及 report/figures 下的正式排版圖。compare.py 需要兩種語言的輸出，並以同一版參數核對。

```powershell
python experiment.py
python diagnostics.py
python figures.py
python compare.py
```

## 資料與符號

- protocol.json 在最終測試前記錄兩個輸入檔的 SHA-256、模型、網格、權重、積分方法及各工況。正式 v6 提案優先於僅含同質車隊的舊單人稿。提案未定的項目採共同增益網格、等權單位尺度及固定測試頻率。整定先決定最小時距，才在該時距比較 J。N、C 的 J 在不同設計集合上計算。
- 兩個程式均為雙精度固定步長 RK4。MATLAB 直接計算四個階段，Python 預先合併線性狀態矩陣與首、中、末輸入的權重。Python 另從絕對位置以 DOP853 驗證六組減速測試。posthoc_kp 與 posthoc_margin 僅是事後敏感度分析，不參與篩選。
- matlab_results/data 下的 MAT 檔含 y.t、y.dv、y.a、y.gap、y.e、y.j、y.u。dv 第一欄是領航車，其餘依序為 F1 至 F9，實際車速為 dv + 25 m/s。其他逐車欄位從 F1 起算。th 依序為 h、kp、kv。data 下為 Python 寫出的平行資料，變數平鋪。頻域檔的 G 為相鄰傳遞函數，H 為逐段累積乘積，角頻率單位 rad/s。
- gap、e 單位 m。a、u 單位 m/s²。jerk 的單位為 m/s³。時間為 s。veh_km0 為每公里單車道的平衡車數代理量。L2 比為速度擾動平方積分開根號的比值。gap_i 與 e_peak_i 從 1 起算，RMS 先對時間積分後對各車的均方值取平均再開根號。
- sine_fit 以末 80 秒回歸常數、正弦及餘弦項，相位以度表示。adj 是相對前車的量，from0 是相對領航車的量。主表含暫態，不應與穩態增益混用。
- 高速平均量先對完整視窗作有號平均，再取加速度正部或 jerk 負部幅值。只比較所有樣點都高於 20 m/s 的視窗。invalid 是未達該條件的視窗數，over 是完整有效窗中超線的數量。主測試與補充失配必須分開解讀。
- 報告 8 幅圖採用繁體標示與向量 PDF，位於 report/figures。figures 保留 8 張比較圖與 6 張逐車 PNG。同一整定與隊形在各圖使用固定的線型與顏色。6 張 MATLAB 輸出原圖位於 matlab_results。

## 補充的 MATLAB 驗證與圖表

- 在專案根目錄執行 `verify_single_follower`。它獨立積分 F1 的三狀態模型，並在移動座標中積分無擾動十車隊形。六組對照寫入 `matlab_results/single_follower_check.csv`。
- 執行 `review_transition_windows` 可用自適應步長重算唯一包含車速低於或等於 20 m/s 的失配工況。輸出 `matlab_results/transition_windows.csv` 列出跟隨車、起訖時刻、速度範圍和有號平均後的單向幅值。兩類視窗分別有 274、174 筆，計數與原始 MATLAB 主程式一致。
- 執行 `plot_report_checks` 可從 MATLAB 輸出產生逐車最小淨距及 H–N 平均量的原生檢視圖，存於 `matlab_results/check_figures`。正式報告的八幅圖由 `python figures.py` 共同繪製，直接讀取既有數值。當專案中有原生 MATLAB 資料時優先使用，時距掃描與延伸增益代價讀取 `results` 的事後分析表。

## 重新編譯書面報告

完整原始碼位於 `report/ACC_results.tex`，採 A4 LaTeX，數學與英文使用 NewTX，中文使用隨附的 Noto Serif TC。正文字型授權在 `report/fonts/LICENSE`。向量圖的中文字取自 Noto Serif TC，另存成 TrueType 字型子集 ACC Report Han，以便列印及文字選取。其授權在 `report/fonts/ACCReportHan-OFL.txt`。LaTeX 直接讀取主程式對應行的程式碼以及專案內的相對圖檔路徑。

在專案根目錄開啟 PowerShell，以下指令使用已安裝或已加入 PATH 的 Tectonic。完成後會更新根目錄的 PDF。亦可在 `report` 目錄使用 XeLaTeX 編譯兩次，再將輸出 PDF 複製至專案根目錄。

```powershell
Push-Location -LiteralPath .\report
try {
    tectonic --outdir .. ACC_results.tex
    if ($LASTEXITCODE -ne 0) { throw 'LaTeX compilation failed.' }
} finally {
    Pop-Location
}
```
