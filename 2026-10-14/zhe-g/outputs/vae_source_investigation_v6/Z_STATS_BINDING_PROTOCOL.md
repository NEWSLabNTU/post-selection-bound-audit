# z_stats 来源绑定核查协议

冻结日期：2026-10-15（计算前）

## 目的

检验现有 `z_stats.pt` 是否可由同一份 mini 输入和指定 VAE encoder 复现。本检查只验证既有文件，不生成替代资产。

## 冻结输入

- mini 轨迹：`ego_trajs.npy`，SHA256 `209f27948cf6a90f3266744ccc45cd16a4a71b17bd6bdf8374b3106773d06773`，预期形状 `[1460,30,2]`。
- 当前 encoder：VAE best，SHA256 `2006c18213da648f06d0cca11e6dda80844906ab33a054d2ca5b4129dc2f0d30`。
- 对照 encoder：私库 VAE best，SHA256 `9918138beece445613918bc2c2e9528df3ef8837844347a47e8f15dff96300a9`。
- 目标统计：`z_stats.pt`，SHA256 `13edb8f53390f02a9aae2d5d3186dce0ef8666d9a6f501853ef5447d1fa7a2b9`。

所有二进制文件仅用 `torch.load(..., weights_only=True)` 或 NumPy 读取。CPU、float32、`eval()`、无梯度；不调用 decoder 或预测器。

## 候选算法

对每个 encoder 一次性编码全部轨迹，得到 `mu` 与 `logvar`。只比较下列三个预先固定的确定性定义：

1. `mu_sample`：`mean = mean(mu, dim=0)`；`std = std(mu, correction=1)`。
2. `mu_population`：同一 mean；`std = std(mu, correction=0)`。
3. `posterior_mixture_population`：mean 为 `mean(mu)`；方差为 `mean(exp(logvar) + (mu-mean)^2)`，std 为其平方根。

不尝试随机采样的 `z`、不同随机种子、数据子集、重新归一化或其他事后变体。原因是缺少原随机状态时，随机样本无法提供可重复的精确绑定。

## 判据

逐元素比较目标 mean 和 std，共16个数：

- 强匹配：全部元素 `abs_diff <= 5e-7`，且对非零目标 `rel_diff <= 5e-6`。
- 数值兼容：不满足强匹配，但全部元素 `abs_diff <= 1e-5`，且对非零目标 `rel_diff <= 1e-4`。
- 不匹配：超出数值兼容范围。

只有一个 encoder/算法达到强匹配或数值兼容，才据此绑定该 encoder、输入和算法。多个候选同时达到时只报告无法唯一识别；全部不匹配时只写“本协议无法确认”，不推断文件错误或数据泄漏。

## 输出边界

输出输入哈希、运行环境、目标值、各候选计算值和误差。不得写回模型、NPY 或 `z_stats.pt`，不得将计算值用于后续模型替换。

