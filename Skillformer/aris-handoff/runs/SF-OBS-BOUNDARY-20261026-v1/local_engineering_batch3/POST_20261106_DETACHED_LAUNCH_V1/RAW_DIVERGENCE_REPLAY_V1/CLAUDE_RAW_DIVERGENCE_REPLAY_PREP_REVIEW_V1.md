# Claude 复审：诊断 raw 发散记录与 CPU batch 重放 V1

- 审查对象：`RAW_DIVERGENCE_REPLAY_PREP_V1.md`（`b8fbd26d…`）
- 审查者：Claude Opus 5.5（Anthropic），相对 Codex 属已知跨家族；会话非 fresh
- 日期：2026-11-07

## 结论：PASS

## 已复核

1. 四个文件的 SHA-256 均与交付表一致；batch 文件共 276 行。
2. 由 CSV 原始值独立重算阈值首次超出的步数，得到 10 → 1,700、100 → 12,300、1e4 → 13,300，与交付一致。这些步数取自记录点的严格大于判定，未插值。
3. `REPLAY_SUMMARY_V1.json` 中：末批 32 条全部一致，步数范围为 [14401, 14676]，`measure_flops` 前后 CPU RNG 已恢复，Python 为 3.9.25。

## Non-blocking

- **N1.** 只有末批经过逐项核对，第 14,401–14,675 步依赖同一确定性流的推论。服务器重放时，应把第 14,500、14,600 步的 loss 与日志对照，作为旁证（已写入派发）。
- **N2.** 训练源码中，`last_validation_state.pt` 只保存 step、model、optimizer，**不含 CUDA RNG 和 scheduler 状态**。从第 14,400 步重放 dropout 时，结果不会与原运行逐位一致。已在派发中加入复现判定和多种子对照，并规定不复现不得重跑。
- **N3.** 每 100 步记一次的日志无法反映中间步的峰值，所以阈值步数是"首次被记录到的超出"，不是"首次发生"。
