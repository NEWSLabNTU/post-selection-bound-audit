VERDICT: PASS（诊断版训练模块 B，0 blocking；它接入执行链这一步放在 C 里一起做）

- 我逐行读了 `formal_s6_train_v3.py` 的训练循环。seed、批次流、FLOPs、AdamW、OneCycle、验证公式和 checkpoint 选择都直接复用 v2，没有改动。
- 梯度范数相关：
  - 范数有限时，`clip_grad_norm_(…, error_if_nonfinite=False)` 的裁剪结果和原来逐位相同。
  - 范数非有限时，先用 `get_total_norm` 只读地记录出问题的参数和权重峰值（不会在原位污染梯度），再写入 `nonfinite.json`，最后抛出与原来完全相同的 RuntimeError，optimizer 不会执行这一步。
- 进度记录每 100 步一次，验证时也会记录；每次验证后保存一次原子快照。
- 测试：在 CPU 上把原版和诊断版各跑 50 步，结果逐位一致；4 项故障注入的异常类型和异常文本都保留不变。
- 非阻断项：
  1. 我补充的“每 100 步记录权重最大绝对值和梯度最大元素”还没做。出现非有限时已经会记录参数名和权重峰值，所以不影响本次诊断，以后需要时再加。
  2. 每一步都多做一次范数探测和 isfinite 同步，速度会略慢，等真实运行时实测。
  3. 快照里没有保存 RNG 和批次游标，没法逐位重放，只能用来离线定位问题。

审查者：Claude Opus 5.5（Anthropic，cross-family，非 fresh）。
