# REPORT_CL173_STOP_01：缺量，停在写代码之前

- 派发：`PROMPT_CL173_label_converter.md`（本机 SHA ee841887822a149810524006859712c2eefba8115aab9be6058cbb3647497ba9）。2026-11-14，+08:00。
- 开工核对：
  - `FREEZE_RECORD_v1.md` 为 6b5529f0…cf0c，一致。
  - 241 `code_s2` 部署 tar 55c17427…5751 OK。逐文件 SHA 与冻结候选第 9 节一致（features_v1、labels、core、report、run_pipeline、compare、tests）。
- 到停止为止只做了这些：读了 `actions.csv`、`windows.csv` 的表头行（种子 2：`cl151_scoring/out/`；种子 3：`formal_s20261008/cl167/scoring/out/`）和 `ls`。没有读任何标签值或真值，没有写转换器，没有运行冻结流程的任何部分。SSH 记录 #147。

## 停止原因：打分输出里没有标签表要的第二个指标

冻结代码的标签表（`cl162/labels.py`）每个系统要三个指标，METRICS = (top1, pw, min6)，即 Top-1 ADE、概率加权 ADE、minADE@6。四个数组都带这一维：`D`、`Gdel`、`JS0` 是 (3 系统, 3 指标, …)，`switch` 是 (3, n_eval)。`report.py` 用到 pw 这一维：第 7 节的 `U_pw`，以及各指标的 oracle 表。`open_label_table` 拒收非有限值，所以这一维不能留空或填 NaN。

两颗种子的打分输出（`cl131.scoring`，表头逐字核对）：

- `actions.csv`：`D_mm, G_del_mm, G_fill_mm, J_at_m0_mm, J_top1_mm, R_geom_mm, R_switch_mm, T6_residual_mm, a_type, i_id, minADE_mm, mode_switch, o_id, o_slot, recording_id, top1_mode, vehicle_day, window_id`
- `windows.csv`：`H_w_mm, J_S0_mm, L_w, N_w, T6_max_abs_mm, best_swap, ego_speed_t0_mps, m0, max_G_del_mm, minADE_S0_mm, n_occ, recording_id, scorable, switch_share_of_swaps, vehicle_day, window_id, zero_extension`

各指标能否得到：

| 指标 | 能否得到 |
|---|---|
| top1 | 能。由 `J_top1_mm` / `D_mm` / `J_S0_mm` 直接得到 |
| min6 | 能。由 `minADE_mm` 与 `minADE_S0_mm` 相减得到 |
| pw | **不能。** 逐动作的概率加权 ADE 不在打分输出里：`cl131.scoring` 在内部算了 `per_mode_ade`，但只写出 `J_at_m0_mm` |

派发规定"不读真值……缺量就停下报告"，所以停在这里。

## 需要审查方定的事

### 1. pw 从哪里来（阻断项）

选项甲：转换器另读 CL169 留在 241 的两份逐动作存储，即 `store_s2.npz`、`store_s3.npz`（`store_s3` 为 75d2963f…；两份都含 `pw_ade`、Top-1、minADE 和逐模态 ADE）。
- 这两份是 CL169 读真值算出来的派生量，本任务不碰真值。但它们不在本派发列出的输入里。
- 种子 1 以后也要先做一次同样的存储（一次真值访问，记入访问日志）。
- 转换器可以再核对 store 与打分输出的 Top-1、minADE 逐值相等，作为两者对齐的证据。

选项乙：另派一次扩展打分，在打分输出里加上逐动作 pw。这要再读一次真值，本任务做不了。

我倾向甲：三颗种子的口径一致，pw 由与 CL155/CL169 相同的式子 Σ p·ADE_q 算出，且已经核对过 CL152 的 H̄（概率加权）。

### 2. 一张标签表含三个系统，种子 1 还没打分

冻结的标签表把三个系统叠在第一维（顺序为 20261006/07/08），流程按系统下标取用。单颗种子转换不出一张完整的表。

我打算的做法：
- 转换器分两步：第一步逐种子写一个"系统切片"（四个数组各一个系统，带头部和来源 SHA）；第二步由组装器检查三个切片齐全且与特征表绑定一致，再写出冻结格式的表。
- 现在能对种子 2、3 的切片做派发要求的全部核对；真实的组装只能等种子 1 到齐后做。组装器用合成数据测试。
- 不会用占位值补出种子 1。

请确认这个结构，或告诉我别的读法。

### 3. 解锁：冻结代码里没有参数或文件可以解锁

`open_label_table()` 写死了只收带 `"synthetic": true` 和 CL162 合成标记串的表。`run_pipeline` 也没有任何开关绕过它。所以不改冻结文件，就做不到"改一个参数或放一个文件"式的解锁。

可行的路有两条，都要审查方定：

- **丙：包装脚本。** 在 `code_s2` 之外放一个启动脚本，在运行时把 `cl162.labels.open_label_table` 换成真实标签的读取函数。
  - 读取函数要求表头带真实标签标记，并要一个解锁文件，内容包括审查方写定的 Δ、标签表 SHA、冻结记录 SHA。除标记外，其余检查（格式、绑定、SHA、形状、有限值）与原函数相同。
  - 然后调用 `cl162.run_pipeline.main`，固定传 `--delta <Δ mm> --clip none --band-scope listed --band-strata dev`。
  - 冻结文件一字不改，但入口行为变了。这个脚本需要单独测试和冻结。
- **丁：另立版本 v1.1。** 只改 `labels.py` 的解锁分支，按冻结记录"改动先记录原因、另立版本"的规定办。

不考虑的做法：给真实标签写上合成标记。这会让防线失去意义。

这件事也影响测试 3：冻结代码里"加载并校验"那一步可以与拟合分开调用。但对真实表，它按设计会在标记处拒收（`LabelRefused`），后面的检查不会执行。

### 4. 测试 1 的"已有合成打分输出"并不存在

CL162 的合成标签表是 `make_synthetic` 直接从特征生成的，不经过打分输出，所以没有可以重新转换的"合成账本"。CL167 的 `t2/scoring/` 是另一份合成打分输出，但它与任何 CL162 合成表都对不上。

我打算的做法：从 CL162 的 heavy/planted/noise 表反向写出 `cl131.scoring` 格式的 `actions.csv`/`windows.csv`（pw 由合成存储提供），再正向转换回来，要求与原表逐字节相同。原表的 `.npy` 文件和 HEADER 是确定性写出的，所以可以要求逐字节；HEADER 里多出的来源字段除外，这部分改为逐值比较。请确认。

### 5. 次要：窗口表列名

派发里的 H_top1、Hdel_top1 在 `windows.csv` 中叫 `H_w_mm`、`max_G_del_mm`。我会按这两列核对，容差 1e-9 mm。

## 现在的状态

- 本地只新建了 `cl173_label_converter/remote/s_probe.sh` 和本文件。241 上没有新建任何东西。
- 第 1 项是阻断项。第 2–4 项定下后，我可以直接写转换器与测试。
