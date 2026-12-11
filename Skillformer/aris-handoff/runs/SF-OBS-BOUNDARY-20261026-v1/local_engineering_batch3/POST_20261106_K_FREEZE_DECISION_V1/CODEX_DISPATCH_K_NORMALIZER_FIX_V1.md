# 派发：K 路径归一化修正 v1（本地工具交付；不含服务器动作）

依据：`CLAUDE_K_FREEZE_DELEGATED_DECISION_V1.md`（SHA `19907b19f6f48dd81d461f32506631191b9b6e50a41d1609add4998d53f74532`）。用户已把 K 冻结交给 Claude 决定。Claude 的决定是：现在不冻结，先修正 S2 归一化器，再重算 K，并预先承诺接受重算结果。

## 第 0 步：fresh Codex 决定文本审查（只读）

开一个 fresh Codex 会话，审查上面那份决定文本，只回答三个问题：
1. 这项修正是否只是实现层面的更正，没有改动任何注册规则？
2. 阈值 `std <= 1e-9 * max(1, |mean|)` 是否在看到新结果之前就已固定，理由是否成立？
3. 预先承诺和披露义务是否完整？

结论写成 `FRESH_CODEX_K_FREEZE_DECISION_REVIEW_V1.md`，放在决定文件旁边，注明审查者身份。结论为 BLOCK 时停下来，交回用户和 Claude。

## 第 1 步：版本化修正（第 2 级工具）

1. **不在原地修改** WSL 源码，也不修改 `interface_observations.py`（e4ce627c…）。另建一个新版本文件，只改 `_fit_normalizer` 一处：
   ```python
   scale = values.std(axis=0)
   scale[scale <= 1e-9 * np.maximum(1.0, np.abs(mean))] = 1.0
   ```
   交付时附上与原文件的 diff，证明除这一处外完全相同。
2. 把 K 选择链路重新绑定到新文件：feature_source、各处 REVIEWED 表、worker、bracket 工具，按需要递增版本号。以下内容一律不改：候选 K、seeds 0–4、k-means++ 单次初始化、1000 轮上限、ARI 方案二、0.8 门槛、n_min=30、90% 占用、退路规则、两条口径（注册代理 / 完整 input-only）、只读 D0 和 A 的 input、不读 B。
3. **测试（要实际跑，exit 0）：**
   - 精确常数列 → scale 为 1；
   - mean=5.7662812973316475、std=3.75e-12 → scale 为 1；
   - E[16] 型列（mean 0.49876、std 0.0012531）→ 不变；
   - mean=0、std=1e-10 → scale 为 1；mean=0、std=1e-8 → 不变；
   - 负均值的对称情形；
   - 回放：把真实 `report.json`（2a4b3762…）里三层的 mean/scale 代入新规则，结果只有 M[58] 变化，其余 100 维逐位相同；
   - 原有 K 链路回归测试全部通过；
   - 在 policy 副本上走真实入口，一直走到 SSH 边界（`Popen` 被捕获），真实 policy 不变。
4. 后续 S3/S5/S6 用到 S2 归一化器的地方，必须绑定这个新版本。本轮先在交付说明里列出受影响的文件，不改。

## 第 2 步：交付与复审

交付请求写成 `K_NORMALIZER_FIX_DELIVERY_REQUEST_V1.md`，列出所有新文件的 SHA、测试命令和结果、diff，以及服务器重算的准确命令草案（含 cutoff 和 policy 到期时间）。交给 Claude 做交付复审（第 2 级）。

## 禁止

- 本派发**不授权任何服务器动作**，包括上传和重算。重算属于第 3 级动作，要等 Claude 复审 PASS 后由用户逐项批准，批准文本要求对准确的服务器命令申请 `require_escalated`。
- 不改合同、预注册、注册 K 规则和 k-means 算法。
- 不删除、不覆盖旧的 K 结果 (4,2,2)，它要和新结果一起披露。
- 不冻结 K。
- 不改 `read2-final-20261105-hold`。
