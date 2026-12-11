# 稳定化方案本地交付 V1（实现者：Claude Opus 5.5）· 跨家族复审请求

- 合同：`SF-OBS-BOUNDARY-20261026-v1`
- 日期：2026-11-07
- 背景：Codex 额度即将耗尽，用户指示本批工作由 Claude 实施。实现者是 Claude，所以必须经跨家族复审才能进入部署。
- 范围：本地实现与草案。没有连接服务器，没有写入预注册，没有修改真实 policy，hold 保持有效。

## 交付文件

| 文件 | SHA-256 | 说明 |
|---|---|---|
| `formal_native_model_v3.py` | `5dea1d95…` | v2 加原版 `init_weights`（与原文 AST 逐字一致），使用与 head 无关的独立初始化流，不重置冻结 codec |
| `formal_s6_train_v5.py` | `f1819fb3…` | v4 循环；FP64 稳定范数回退；裁剪集合为优化器参数；每次验证后的回调（A） |
| `formal_prefix_artifacts_v1.py` | `9380aeea…` | A 的原子前缀持久化与读取校验 |
| `test_stabilization_wsl_v1.py` | `32aaa271…` | 8 项 CPU 测试 |
| `test-evidence/WSL_STABILIZATION_TESTS_V1.json` | `4fa40321…` | WSL 同款 conda Python 3.9.25、torch 2.7.1+cu128 运行结果，PASS |
| `PREREGISTRATION_CANDIDATE_V1.json` | `0fa06289…` | 按字节修改并保留 CRLF 的候选预注册，基线为 `b321a1e4…` |
| `PREREG_STABILIZATION_DIFF_DRAFT_V1.patch` | `09541f18…` | 统一 diff，供阅读 |
| `../../../../AMENDMENT_REQUEST.md` | `7df74c75…` | 新增条目"稳定化方案……待复审与用户批准写入" |

## 测试结论

1. **初始化。** `init_weights` 与捕获原版（`e08487c1…`，第 102–123 行）的 AST 完全一致。v3 等同于"按原版规则对 v2 重新初始化"，raw 和 output_only 两个 head 都逐位相等。冻结 codec 的摘要前后不变。三个 Fourier 频率张量的标准差落在理论值的 ±25% 之内。在同一 seed 下，不同 head 的 backbone、decoder、query 完全相同。
2. **正常步。** 有限梯度的裁剪在 4 种量级下都与 v4 逐位一致；在不溢出的情况下，整个训练循环（TinyModel）与 v4 逐位一致。
3. **溢出步。** 与 FP64 预言值逐位一致；裁剪后范数为 5.0000000（误差 < 5e-5），余弦相似度 > 1−1e-9。
4. **非有限元素与 codec 梯度。** NaN、+inf、−inf 均被拒绝；冻结 codec 持有梯度时也被拒绝。
5. **前缀持久化。** 训练中途失败后，前缀仍保留 19 个验证点，不残留 `.pending` 文件；截断的 checkpoint 被拒绝；超过上限的写入被拒绝。

## 已知未完成与需复审关注的点

- 部署链尚未改造：boundary v9 写死了旧的预注册规则；run、stage、supervisor、readback 还不认识前缀产物，也不认识重缩放事件的日志。这部分要在本次复审通过、用户批准写入预注册之后另行交付。
- `PrefixWriter` 在 Windows 上不对目录做 fsync，服务器（Linux）上会做。
- provenance 中仍保存完整的事件列表（N15），尚未改为摘要。
- GPU 上的数值表现与开销尚未验证。
