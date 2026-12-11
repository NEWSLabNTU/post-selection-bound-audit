# CANDIDATE_NOT_INTEGRATED：H/策略收益对齐复核修正版 v0.2

旧版实现 SHA256 `0b1435180066cfd885c3b028dbc8f0817e20797674a5f496883932e980d7cf99`、测试 SHA256 `1bc356064176f4e97b1ca22d79c7613bf965d8ead996dd2f1b344e5c7bef6455` 及 **9 passed** 保留为历史，但复核发现两项未拦截错配，不能视为完成版本：oracle 未携带自身 J0；context model_name 未逐行绑定数据 model。

## 修正版指纹

- `audit_headroom_alignment.py` SHA256 `4785f26e061fe3c35b25015c362adfe69b75665255d28fe9455c746355c2e1d5`
- `test_audit_headroom_alignment.py` SHA256 `dc56517a00d58d42430348853b978662f8ce2a61c708046cba88c083b8903a44`
- 复用 input-contract v0.2 SHA256 `f3db5f34bf3b6e4e5442bd91544c62510c31435fee090d98d8fe6ac6de77ba06`
- 底层聚合器 SHA256 `f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df`

## 修正

1. oracle 行现在必须提供其自身 `loss_s0`；逐窗检查它有限、非负、`0≤H≤oracle J0`，并对每个策略 exact 检查 `oracle J0 == policy S0`。本候选不自创新容差；真实浮点容差仍待正式锁定。
2. 将注册 `model_name` 做唯一登记的 case normalization 后，逐行核对 day roster、window inventory、policy result、oracle 的 model。当前不支持或猜测别名；如需要别名，必须另行显式登记。
3. 移除未使用的 `baseline_by_window`。

Context/checkpoint/version/hash 与 action manifest 目前仍只检查输入声明一致；没有读取或验证 checkpoint、manifest 的真实文件内容，不能表述为文件已查验。

## 实际测试

首次重跑为 10 pass/1 fail；唯一失败是旧测试仍匹配旧错误文案，实现已正确拒绝 `H>oracle J0`。只更新断言文案后重跑：**11 passed / 0 failed / 0 skipped**，exit code 0，0.003 s。

新增直接反例：

- oracle `J0=11`、policy `S0=10`、`H=1`（H 对两基线都不越界）仍因 baseline 不一致被拒绝。
- context 全写 `fake-model`、全部 roster/inventory/policy/oracle 行写 `other-model` 被逐行 model 绑定拒绝。

其余既有 context、覆盖、H/U 界、结构 no-op、主动弃权、每 seed 越界、层级权重和 incomplete 清点测试继续通过。状态仍为 `CANDIDATE_NOT_INTEGRATED`。
