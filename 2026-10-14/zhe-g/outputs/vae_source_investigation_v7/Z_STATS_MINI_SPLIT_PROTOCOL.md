# z_stats mini 分段绑定协议

冻结日期：2026-10-15（计算前）

## 依据与目的

`train_VAE.py` 固定按 `('train','val')` 顺序把轨迹追加到 `ego_trajs.npy`。既有数据审计确认前1,195条对应mini训练缓存，后265条对应mini验证缓存。README中遗失的 `compute_z_stats.py` 可能只使用训练集，因此补查这两个由源码唯一确定的分段。

## 固定候选

- 输入只检查 `train_prefix = [0:1195]` 和 `val_suffix = [1195:1460]`；不搜索其他边界、组合或随机子集。
- encoder 为当前 `2006c182…` 和私库对照 `9918138b…`。
- 每组只计算上一轮已登记的 `mu_sample`、`mu_population`、`posterior_mixture_population`。
- 输入哈希、目标哈希、CPU、float32、加载方式及比较容差完全沿用 `vae_source_investigation_v6/Z_STATS_BINDING_PROTOCOL.md`。

## 解释

唯一候选达到强匹配或数值兼容时，可绑定到相应mini分段、encoder与算法。多个候选匹配时只确认共同部分；均不匹配时只写无法进一步绑定。不得新增子集或算法。

