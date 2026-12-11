# 访问记录草稿：CL290 第 0 部分

- 条目编号：（留空，由审查方核定）
- 时间：2026-11-18 16:41–16:50（UTC+08:00）
- 执行方：Claude Code
- 用途：只读 CL259 已存的逐窗总收益（`total|N6|F0`、`total|baseline`、`total|S|F0` 三列，三颗种子），算 N6 − C-med 与 S − N6 的日级与速度十分位集中度（CL290 设计 v0.1 第 1 节）。未读真值（未构造 `H5Truth`，未打开任何 H5），未打开标签表，未连服务器。这些逐窗量由开发集标签算出，照第 37 条的先例记此一条。
- 读取的数据文件（读全部数据行）：
  - `cl259_direction_prior_selection_controls/results/real/out/PER_WINDOW_s20261006.csv`（`c8f7b5d6662fb666963ab8eaeb1c34429975c009136ef3ad60d7a4d154bd5b15`）
  - `cl259_direction_prior_selection_controls/results/real/out/PER_WINDOW_s20261007.csv`（`a6c09657bf82675dd78f80c88d6992e273c2baa5ba1063132a39b84f4d8bf025`）
  - `cl259_direction_prior_selection_controls/results/real/out/PER_WINDOW_s20261008.csv`（`9f40002edc5b052acd06bd52d6d9477108cf9eed86279fedd3dc121613c5a6f5`）
  - `cl135_seed2_formal_labelfree/EGO_V0_BY_WINDOW.csv`（`334c7ccc8b9a73347eed7129903323f880e1b795c4852778228caf07b61f68cd`；无标签窗口表，取 window_id、vehicle_day、recording_id、ego_speed_t0_mps）
- 读取的说明与清单：`cl290_own_swap_override/PROMPT_CL290_PART0.md`、`DESIGN_CL290_v0_1.md`；`cl259_direction_prior_selection_controls/SHA256SUMS_CL259.txt`；`cl135_seed2_formal_labelfree/SHA256SUMS_CL135.txt`（一行）；`cl259_direction_prior_selection_controls/code/*.py` 中含 speed / v0 的行（grep，查 v0 的来源）。
- 寻找无标签窗口表时只看了表头（第一行列名，未看数据行）的文件：`task-5` 下五层以内、大于 50 KB、表头含 `v0` 或 `speed` 的 CSV，包括含标签列的 `cl152_seed2_oracle_descriptives/results/out/window_quantities.csv`、`cl167_seed3_scoring_and_descriptives/results/out/window_quantities.csv`、`cl151_seed2_dev_scoring/results/windows.csv`、`cl167_seed3_scoring_and_descriptives/results/scoring/out/windows.csv`、`cl182_seed1_scoring_store_b6/results/scoring/out/windows.csv`、`cl160_seed2_uncertainty_vs_headroom/results/out/window_uncertainty.csv`、`cl135_seed2_formal_labelfree/results/s3_cache_v2_windows.csv`、`cl81_dev_v1/evidence/IDENTITY_JOIN_783_DRAFT.csv` 及备份目录中 `EGO_V0_BY_WINDOW.csv` 的副本。
- 落盘：`cl290_own_swap_override/part0/` 下的 `part0.py`、`PART0_SUMMARY.json`、`REPORT_CL290_PART0.md`、本文件、`SHA256SUMS_PART0.txt`。无逐窗值落盘。
