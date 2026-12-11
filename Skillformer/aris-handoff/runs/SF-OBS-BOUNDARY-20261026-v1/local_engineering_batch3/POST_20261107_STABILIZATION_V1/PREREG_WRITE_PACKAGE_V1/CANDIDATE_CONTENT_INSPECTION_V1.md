# 候选预注册内容核对（响应写入包复审"写入前须核对候选内容"）

- 核对人：Claude Opus 5.5
- 依据：副本 prepare 生成的 `test-evidence/T20261107T132339209716Z/PREPARED/FIELD_CHECK.json`（`bd326223…`），候选文件 SHA 为 `0fa06289…`

## 结论

候选文件的实际改动与 AMENDMENT 草案（`../AMENDMENT_ENTRY_EXCERPT_V1.md`）以及用户批准的方向（A + 恢复原版初始化 + 稳定范数裁剪）逐字段一致。

| 键 | 改动前 | 改动后 | 是否与草案一致 |
|---|---|---|---|
| initialization | 不存在 | 原版 `init_weights`（源文件 SHA 为 e08487c1…，第 102–123 行），作用于 backbone、decoder、regressor；query 按 N(0,0.01) 重新抽取；不重置 codec；独立的初始化随机流，跨 head 一致 | 一致 |
| nonfinite_step_handling | `LIGHTNING_TOTAL_NORM_OVERFLOW_V1`（清零） | `STABLE_FP64_TOTAL_NORM_FALLBACK_V1`：loss 或梯度元素非有限即 FAIL_STOP；FP32 总范数有限时照常裁剪；溢出时用 FP64 计算范数并缩放到 5（eps 1e-6）；FP64 范数也非有限则 FAIL_STOP；裁剪集合为优化器中的参数，codec 的梯度须为 None；注明偏离原版 | 一致 |
| updates_U | 原文 | H=19,200，每 960 步验证；候选步 3,840、7,680、11,520、15,360、19,200；对比点为 0.75 t_k；两臂都要有认证的完整前缀；阈值为严格小于 1%；不插值、不外推，不用失败步作 U；负改善要披露；没有合格候选时 U 记为未定 | 一致 |
| validation | 原文 | 并列时取最早的一次；每次评估后以原子方式持久化；失败运行只留 `CALIBRATION_PREFIX_ONLY`，不晋升、不参与正式选择或 B 评分；仍计入预算 | 一致 |

batch_size、gradient_clip、optimizer、precision、scheduler、seed_and_selection_controls 共 6 个兄弟字段没有变化，decision 之外的 JSON 也完全一致。
