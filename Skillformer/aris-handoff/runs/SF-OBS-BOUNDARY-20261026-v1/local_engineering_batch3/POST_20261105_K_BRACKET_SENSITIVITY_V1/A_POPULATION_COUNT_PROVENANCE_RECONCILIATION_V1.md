# A 人口计数来源与可追溯边界（V1）

日期：2026-11-05。合同：`SF-OBS-BOUNDARY-20261026-v1`。

本文只固定旧的约 `17,501` 与当前精确 `17,620` 的来源。它不读取数值数组，不改变注册 K 规则，不解释或消除二者的 119 条差异，也不授权冻结 K。

## 1. 旧估算的固定来源

旧估算脚本及原始输出：

- `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/SCALEOUT_BATCHES_20261031/executor_scripts_claude/a_extra2.py`
  - 1,900 B
  - SHA-256 `45d3490042cb74bdf3dd3bbef25a692c722398e00f643d9a7bf681e402b84e2a`
- `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/SCALEOUT_BATCHES_20261031/executor_scripts_claude/a_extra2_output.txt`
  - 561 B
  - SHA-256 `fdfa4d73a5e52201f6c7df05975ce8394d7f06d79f6b023bcd1a65917ab5f00e`

脚本直接读取的角色和边界输入：

- `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/parents.csv`
  - 45,155 B
  - SHA-256 `ff525b696b2e1cae5876a0576ba560f8c578712e47b5f44ac4bcf67b1424b4ca`
- `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/preflight/timeline_full_run01_b1of4/stdout.json`
  - 731,429 B
  - SHA-256 `9188c1516e122c675e8316bce16dab208bba5ff6f16dc84da47bb2e5be108f67`
- `.../timeline_full_run01_b2of4/stdout.json`
  - 705,199 B
  - SHA-256 `8d5e4dd6cd8fd506677ce42881b6f75751e9e55d23c18926c76cb5d771a85eba`
- `.../timeline_full_run01_b3of4/stdout.json`
  - 736,914 B
  - SHA-256 `d79eda1069980a6ff8f0a2b9ffb8d70f8f421649cb23a94589e110bcb50ee5da`
- `.../timeline_full_run01_b4of4/stdout.json`
  - 712,640 B
  - SHA-256 `b4ef3c41efb5e53b7ababc7bed5086c615fb9dda08871c826957f2a722daa4c8`

旁证（旧脚本没有读取此文件）：

- `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/records_A.csv`
  - 1,379,668 B
  - SHA-256 `3faf6aac9c3eb3c321b90936098a13192e081aca2c654ab589c5adef1dce23a5`
  - 除表头外 17,245 行，与旧输出的 `future ok 17245` 相符；这只是聚合旁证，不是逐条重建。

旧脚本只在每个父日志的 `origin_us + k*5,000,000 <= last_frame_us` 理想网格上检查 `segment_bounds`：网格点需落在分段中，段内历史需满 2 秒；未来 3 秒仍在同一段记为 `ok`，历史足够但未来不足记为 `extra`。它不运行 `nearest_grid_v3`，不选择实际帧，不检查实际位姿时间，也不读取提取后的 record ID、manifest 或排除明细。

旧输出对 45 个 A 父日志给出：

- `future ok = 17,245`
- `history ok future missing = 256`
- 因而旧的完整 A 上界估算为 `17,245 + 256 = 17,501`

## 2. 当前精确计数的固定来源

当前 read2 工程计数：

- `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/KR2/k_read2_fv2br/ATTEMPT1/reason_counts.json`
  - 90,045 B
  - SHA-256 `bbc775e68caddff71df486a119847ef13dacf4ec9c25d8ad289ef11632d0c645`

该报告中 45 个 A 父日志的 `records` 合计为 17,620，字段语义是 `INPUT_ONLY_CANDIDATES_NOT_FINAL_FULL_VALID_A`。这是当前已验收 catalog/回执/manifest 的计数；它不读取 A 数值数组。

## 3. 差异的可解释范围

两数相差 `17,620 - 17,501 = 119`。现存证据只能证明它们使用了不同口径：旧数是理想 5 秒网格加分段边界的聚合估算；新数来自实际已验收 A input-only 记录计数。旧脚本和旧输出没有保存 17,501 个候选的逐条 record ID，因此无法把这 119 条逐条归因，也不能声称差异已经解释。

结论是：旧估算的脚本、输出和输入来源已经固定；17,245 + 256 的算术来源明确；119 条逐条差异在保存的旧证据下不可重建。K 夹逼使用当前精确的 17,620 条完整 A input-only 人口，旧 17,501 只保留为历史估算，不能充当当前人口或冻结依据。
