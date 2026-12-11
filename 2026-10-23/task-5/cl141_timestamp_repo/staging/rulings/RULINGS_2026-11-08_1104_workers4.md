# 用户裁定原文：2026-11-08 11:04（UTC+08:00），采用 workers 4

- 背景：两次预跑的 workers 判定都是 inconclusive，原因都在 PSS 采样记账规则上：
  - s01：workers 2 的 PSS 区间内只有 123 次，旧计数门槛要求 124 次；
  - s02：workers 4 的 PSS 有 1 次不完整采样。
- 四份吞吐记录（审查方 11:0x 在设备上核过）：
  - s01：w2 159.75 样本/s，PSS 峰值 1,393,605 KiB；w4 277.85 样本/s，峰值 1,673,822 KiB，**PSS 记录完全有效**；
  - s02：w2 161.07 样本/s，峰值 1,320,397 KiB；w4 281.74 样本/s，峰值 1,598,330 KiB。
  - M×2 约 58,072,280–58,215,416 KiB（即 M 约 27.7 GiB），四份峰值都约为 M 的 6%。
- 两次身份核对都是 `identity_passed`，新 manifest 都是 `3ffda6be…`。
- 证据：
  - `cl107_formal_v3\STATUS_READ_01_REPORT_PRERUN.md`（`c3df356b…`）
  - `cl107_formal_v3\STATUS_READ_01_REPORT_PRERUN_S02.md`（`12d01be0…`）
- 审查方建议：由用户依据 s01、s02 的合并证据直接裁定采用 workers 4；启动核对改为可以接受绑定了 SHA 的用户裁定文件，取代 `workers4_confirmed`；其他核对不变；不再改规则重跑。
- 用户原文（逐字）：

采用worker4吧，继续推进

- 效力：正式 v3 的 `load_num_workers=4` 以本裁定为依据。本裁定只覆盖 s01、s02 两次预跑 workers 判定中的 inconclusive；身份、配置、根表、来源链等核对照常执行。
