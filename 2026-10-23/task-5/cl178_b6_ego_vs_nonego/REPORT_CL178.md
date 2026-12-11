# REPORT CL178：ego 与非 ego 的基线 ADE（登记 B6），种子 2 与种子 3

- 派发 `PROMPT_CL178_b6_ego_vs_nonego.md`，本机实测 SHA `7e863dd85ab3512aba099bfda9e388aab4bf1a450c6fdda91a093a759b62973d`，内容与用户消息一致。冻结稿 `9bc95cf8…90fd`，本机与 241 副本都已核。2026-11-14，+08:00。
- 远程调用都经 `phase_b/ssh_log.py`（密钥，BatchMode），只连 241：#165（只读检查）、#166（部署与启动）、#167（等待与状态）、#171（取回）。#168–#170 是其他会话的调用。
- VPN 全程连着，没有重连。
- **没有触发任何停止条件。** 单位 mm。

## 1. 结果

**每颗种子**（S0 输入，`highest`，新 dev H5；聚合用 `ego_scorer.aggregate`）

| 量 | 种子 2 | 种子 3 | 两种子算术平均 |
|---|---|---|---|
| ego Top-1 ADE | 324.955 | 316.064 | 320.509 |
| ego Top-1 ADE 名义带 | [297.471, 352.438] | [290.511, 341.616] | — |
| ego minADE@6 | 123.837 | 125.001 | 124.419 |
| ego minADE@6 名义带 | [111.957, 135.717] | [113.131, 136.870] | — |
| 非 ego Top-1 ADE | 605.699 | 594.880 | 600.290 |
| 非 ego minADE@6 | 245.099 | 245.504 | 245.301 |
| 差（非 ego − ego），Top-1 ADE | 280.745 | 278.816 | 279.781 |
| 差（非 ego − ego），minADE@6 | 121.262 | 120.503 | 120.883 |

| 计数 | ego | 非 ego |
|---|---|---|
| 记录数 | 2,915 | 30,763 |
| recording 数 | 146 | 146 |
| vehicle-day 数 | 40 | 40 |

- 两颗种子的计数相同。

**非 ego 记录在各 recording 的条数**（146 条 recording）：最小值 21，中位数 223.5，最大值 429。

**定义**
- ego：窗口 → recording → vehicle-day，日等权。
- 非 ego：记录 → recording（在 recording 内对记录平均）→ vehicle-day（日内对 recording 等权）→ 日等权。用的是同一个 `aggregate`，只是用记录代替窗口。
- 指标是 `ego_scorer.multimodal_metrics` 在未来掩码前 30 帧（+0.1–3.0 s）上的 Top-1 ADE 和 minADE@6。
- 非 ego 记录中有 1,800 条（两颗种子相同）的 30 帧掩码不是全部有效，按评分函数自身的 `ade` 在有效帧上平均。30 帧都无效的记录有 0 条。ego 记录 30 帧全部有效。

**名义带的判断（按冻结稿原文）**
- 乙部通用规定写的是："只有'窗口级标量的日等权均值'这一类量……附带名义的重抽带"；补充说明 1 第 3 条写的是"凡是窗口级标量的日等权均值都附带"。
- ego 的两个量是每个窗口一个标量（窗口的 S0 ADE），按三级聚合取日等权均值，属于这一类，所以附带。做法与 CL152 相同：
  - 登记代码 `stat_inference.py`（`f102a34b…`）的 `analyze_effect`，B 恒为 1，城市分层日级学生化重抽，`expected_cities` 取登记的五层；
  - 名义水平 98.75%（固定分位数 0.9875）；四个带都可用，q 在 2.642 到 2.714 之间。
- 非 ego 的量以记录为单位：一个窗口（场景）有多条非 ego 记录，B6 规定先在 recording 内对记录平均。这不是窗口级标量，所以只报点值。差值按派发只报点值。

## 2. 对账与核对

| 核对 | 种子 2 | 种子 3 |
|---|---|---|
| ego 逐窗口 Top-1 ADE 与窗口表 `S0_top1` 的最大差 | 0.0 mm | 0.0 mm |
| ego 逐窗口 minADE@6 与窗口表 `S0_min` 的最大差 | 0.0 mm | 0.0 mm |
| 容差（T5，1e-5 m） | 0.01 mm，通过 | 0.01 mm，通过 |
| 两次运行：`records.csv` 和 `SUMMARY.json` | 逐字节相同 | 逐字节相同 |
| 预检：前 20 个 ego 窗口的 S0 输出与账本 S0 逐位相同 | 20/20 | 20/20 |
| 记录数：33,678 = ego 2,915 + 非 ego 30,763 | 是 | 是 |
| `center_objects_type` 全为 1（VEHICLE） | 33,678 / 33,678 | 33,678 / 33,678 |

- 窗口表：种子 2 用 CL152 的 `window_quantities.csv`（`bb77c1e1…`），种子 3 用 CL167 的 `window_quantities.csv`（`31e802aa…`）。
- 两份输出文件里都没有时间戳，计时只写在 stderr 和 `*.time` 里。
- ego 的 H5 输入（4 个 agent 字段、7 个窗口字段）在 2,915 个窗口上都与 cache_v2 逐位相同。脚本逐窗断言了这一点，不等就停，实际没有停。
- 参考值（不是对账项）：ego 走通用批次路径时，相对主路径的最大差为 Top-1 ADE 0.034 / 0.038 mm、minADE@6 0.034 / 0.016 mm（种子 2 / 种子 3）。这一差别来自批次组成，在 A4 的批次翻转容差 1 mm 以内；B6 的 ego 值取主路径。

## 3. 做法

- **代码**：`cl178_b6.py`（`ad152d17a84eff6983999817a932c8e1cc4f05a0f99ed749408f31a296bba495`），新文件，没有改动已有工具。
  - 模型加载与前向用 `cl131.model_adapter.load_checkpoint_model` / `LabelFreeAutoBot.forward`，与 CL165 的账本相同：unitraj 根目录 `UniTraj_dea7c744_worker_patch`，`bound_seed2.json`（`f8ef0dcb…`，CL166 第 0 步已确认与种子 3 训练的绑定相同），`highest`，确定性开启，`CUBLAS_WORKSPACE_CONFIG=:4096:8`。
  - 输入只读 H5 记录的白名单字段（`cl131.cache_build.H5InputSource`）。
  - 评分用 `ego_scorer`（`2c422b83…`）。
- **记录的划分**：
  - ego：cache_v2 中 2,915 个窗口绑定的 H5 组（meta 的 `h5_group`、`sdc_id`）；
  - 非 ego：H5 中其余全部组。
  - 每条记录的 recording 按 H5 provenance（`h5_b1/provenance.jsonl` `06a8e24c…`，即 cache_v2 头部绑定的那份）的 `scenario_id` → 场景映射（`31a32838…`）→ `recording_id` 取得。vehicle-day 取自登记表 `development_v2_full_recordings.csv`（`8998cbaa…`）的 `vehicle_day` 列。ego 记录逐条核对了与 cache meta 的 recording、vehicle-day、场景一致。
- **两条前向路径**（都在读真值之前完成）：
  - **主路径（ego）**：照账本的批次重建每个窗口的第一批，即 S0 加上该窗口按账本顺序的前 127 个动作，批大小 128。S0 取自 H5 记录，用 `cl131.semantics.build_actions` 构造。这样对账检验的是输入路径，批次组成保持不变。A4 写明批次组成会让输出在 1e-3 m 以内变动，T5 的 1e-5 m 不覆盖这种变动。
  - **通用路径（全部记录）**：33,678 条记录按组名排序，每 128 条一批。非 ego 的 B6 值取自这条路径。
- **真值**：前向全部完成后，调用 `check_split('dev', 'scoring', unlock)`，通过后另开 H5 句柄，只读 `center_gt_trajs`、`center_gt_trajs_mask`。访问记录为 `DEV_TRUTH_ACCESS_LOG.md` 第 16 条，用途写明 B6。

## 4. GPU

- 开工时（#166，15:01）`nvidia-smi` 显示两张卡都没有任何计算进程（GPU0 空闲 32,131 MiB，GPU1 空闲 32,132 MiB；只有 Xorg），所以并行运行。
- **种子 2 在 GPU0**（bus `00000000:02:00.0`），**种子 3 在 GPU1**（bus `00000000:04:00.0`）。
- 两颗种子各自启动时的计算进程列表（`apps_at_start.txt`）都为空，即卡上没有其他进程。
- 每颗种子在自己的卡上依次执行：预检 → 运行 1 → 运行 2 → 逐字节比较。
- 没有改批大小或参数；没有动任何其他进程或 MPS；没有用 sudo；没有删除文件；没有往 `/home` 复制大型数据，新目录 `/home/thsxw/cl131/cl178_b6/` 只放代码、小文件和两个约 5 MB 的 `records.csv`。

## 5. 文件

- 逐记录结果留在 241：

| 文件 | SHA-256 | 字节 | 行（含表头） |
|---|---|---|---|
| `/home/thsxw/cl131/cl178_b6/s2/run1/records.csv`（= run2） | `428796bdc37c3ec312af925120aebaf5b551d90b076fd11ae9f84201260d06e4` | 5,197,194 | 33,679 |
| `/home/thsxw/cl131/cl178_b6/s3/run1/records.csv`（= run2） | `242e06e3776ec59b7cebd24f0dadbedad844b454416c01dcf99b6424728d643d` | 5,197,564 | 33,679 |

- 取回本机（`results/`）的汇总：

| 文件 | SHA-256 |
|---|---|
| `s2/run1/SUMMARY.json`（= run2） | `252a2c4c4924982541145fa5dd27b4e705b614a079296c0e6bc237a51176a3d0` |
| `s3/run1/SUMMARY.json`（= run2） | `a6b1b53234fbe1ef6b1d73b09bc328faf8271ec75a91620b29ec966fcf9a8c62` |
| `s2/PREFLIGHT.json` | `42193ef6a0996dd408509ab336e7c90789a40361f246facb439f5642d5ff3e9d` |
| `s3/PREFLIGHT.json` | `64b9ca97e240420f5454f467b0689f28c385b2666e7001577591d362bc12d196` |

- 全部文件的 SHA 见 `SHA256SUMS_CL178.txt`，含 ssh_log #165–#167、#171 与访问记录的新版本。
