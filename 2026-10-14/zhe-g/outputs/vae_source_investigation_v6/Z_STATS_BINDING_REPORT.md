# z_stats 来源绑定补充检查报告

日期：2026-10-15

## 设计

计算前已冻结协议。用同一份1,460条 mini 轨迹，分别通过当前 VAE encoder（`2006c182…`）和私库对照 encoder（`9918138b…`），比较三种确定性统计：`mu` 的样本标准差、`mu` 的总体标准差，以及计入 posterior 方差的解析混合分布矩。未尝试随机种子、数据子集或事后新增算法。

运行仅使用 CPU encoder，不调用 decoder 或预测器，不修改任何旧资产。

## 结果

六个预登记候选均未达到强匹配或数值兼容标准：

| Encoder | 候选 | 最大绝对差 | 判定 |
|---|---|---:|---|
| 当前 `2006c182…` | `mu_sample` | 1.11059 | 不匹配 |
| 当前 `2006c182…` | `mu_population` | 1.11059 | 不匹配 |
| 当前 `2006c182…` | posterior mixture | 1.11059 | 不匹配 |
| 对照 `9918138b…` | `mu_sample` | 0.04388 | 不匹配 |
| 对照 `9918138b…` | `mu_population` | 0.04388 | 不匹配 |
| 对照 `9918138b…` | posterior mixture | 0.04388 | 不匹配 |

当前 encoder 的 latent 各维均值结构与现有 `z_stats.pt` 明显不同。对照 encoder 的均值和标准差整体明显更接近目标，但误差仍远大于预登记容差。

## 解释

按冻结规则，本检查不能把 `z_stats.pt` 精确绑定到任一 encoder 与这份完整输入。结果提示 `z_stats.pt` 更可能来自 `9918138b…` 或与其相近的 encoder，并可能使用不同的 mini 子集或额外处理；这只是诊断性线索，不构成来源证明。

该结果没有提供使用80个开发 recordings 的迹象。两份 encoder 的现有时间和项目证据均指向课题开始前的 NuPlan mini 工作。需要披露的是：现有 `z_stats.pt` 不能由当前 `2006c182…` encoder 对全部1,460条轨迹按三种常见确定性定义直接复现。

## 文件

- 冻结协议：`Z_STATS_BINDING_PROTOCOL.md`
- 执行代码：`check_z_stats_binding.py`
- 完整数值：`Z_STATS_BINDING_RESULT.json`

结果文件 SHA256：`76ed31705090bd4faa4c24b460444403b7b19ab99e9545b386733a73b4d3720d`

