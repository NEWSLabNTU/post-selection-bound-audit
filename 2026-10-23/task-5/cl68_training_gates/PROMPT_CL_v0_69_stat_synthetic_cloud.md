# 执行任务 CL v0.69：STAT-INFERENCE 合成验证的其余 18 个组合（云端电脑，纯合成）

你是执行方，在云端电脑运行。本任务只用合成数据，不读任何真实数据，不连实验室服务器。

## 1. 输入（先核 SHA，不符即停）
- `PR\code\synthetic_validation.py`（SHA e4ff41a7…）、`PR\code\stat_inference.py`（f102a34b…）、`PR\SYNTHETIC_DGP_SPEC.md`（2d0a99ec…）、已完成的正式结果 `PR\synthetic_iid_null_formal.json`（f42b3d99…）。`PR` 的位置按 `cl67_training_gate_inventory\INVENTORY.md` 第 1 节的路径。
- 规范：5 个情景（iid_normal、iid_heavy_tail、skew_shared_j0、sparse_swap、vehicle_date_dependence）× 效应 {0, 0.005, 0.01, 0.02}，外层 2,000、内层 bootstrap 10,000，城市数固定 21/141/19/40/22。已完成 iid_normal × 0；本任务跑其余 18 个组合。

## 2. 执行
- 不改 `synthetic_validation.py` 与 `stat_inference.py` 的任何逻辑；只允许写一个调度脚本按组合逐个调用，并把每个组合的输出单独落盘。
- 随机种子按规范或已完成结果中的 `bootstrap_index_sha256` 同一派生规则；每个组合记录种子、外层/内层次数、运行时间、`family_false_positive_rate` 或覆盖率、二项蒙特卡洛误差、`all_four_usable` 计数。
- 复核线 0.0646201915 只对独立日有限方差基准情景（iid_normal、iid_heavy_tail 的效应 0）有放行含义；跨日依赖情景按规范是失效压力测试，只报告，不判放行。
- 任一组合中断或结果缺字段，停下报告该组合，不补造。

## 3. 交付
`PR\synthetic_formal_v2\` 下每组合一个 JSON、一份 `SUMMARY.md`（5×4 表，含已完成的那一格），`SHA256SUMS.txt`。结论只写数字，不写“通过统计门”。
