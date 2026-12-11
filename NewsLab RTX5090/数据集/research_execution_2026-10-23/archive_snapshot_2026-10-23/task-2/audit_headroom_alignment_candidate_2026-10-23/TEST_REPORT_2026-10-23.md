# CANDIDATE_NOT_INTEGRATED：H/策略收益日级对齐候选

依据：正式 v1.2 第164–175行定义 `A_all` 与 exact full-outside oracle；第202–210行定义 `D`、`H=max(0,max D)`、`U`、`U≤H`、结构 no-op 与 NA；第223–229行定义 window→recording→vehicle-day 权重。

## 实现与指纹

- `audit_headroom_alignment.py` SHA256 `0b1435180066cfd885c3b028dbc8f0817e20797674a5f496883932e980d7cf99`
- `test_audit_headroom_alignment.py` SHA256 `1bc356064176f4e97b1ca22d79c7613bf965d8ead996dd2f1b344e5c7bef6455`
- 复用 input-contract v0.2 SHA256 `f3db5f34bf3b6e4e5442bd91544c62510c31435fee090d98d8fe6ac6de77ba06`
- 复用底层聚合器 SHA256 `f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df`

## 契约

- 注册、oracle、每策略必须逐字段精确绑定 `model_name/checkpoint_sha256/K/loss_definition/action_set_version/sample_census_version/action_manifest_sha256`。
- oracle 使用外部输入 H，不从策略 U 推导；oracle 与每策略均须覆盖共同合格窗口全集，缺失、多余、重复均拒绝。
- 验证 `0≤H≤J0`、结构 no-op `H=0`、逐 seed 与 seed mean `U≤H`；未冻结统一浮点容差，因此候选采用 exact 比较，真实浮点容差仍待锁定。
- H 的层级聚合通过独立数值载体 `carrier_s0=输入H, carrier_seed_loss=0` 调用原聚合器；这些字段不是预测 loss，不与真实 S0 混用。避免 `J0-(J0-H)` 的消减；原始 oracle 行在输出 `oracle_records` 中保留并保持权威。
- H 和每策略 U 分别输出原始日级值，不计算 U/H、相关、CI 或显著性。

## 实际测试

`python -m unittest -v test_audit_headroom_alignment.py`：**9 passed / 0 failed / 0 skipped**，exit code 0，0.003 s。

覆盖：错 checkpoint/K/loss/action-set/census context；缺/多/重复 oracle 与缺策略；H 负/NaN、计数/manifest错；结构 no-op H=0 与主动弃权 H>0；H>J0；单 seed U>H 但均值未越界；不同窗口数 recording 等权；清点不完整保持 INCOMPLETE。手算夹具 `甲:H=(2,4),U=(1,3); 乙:H=8,U=4` 得日级 `H=5.5,U=3`，且不取窗口 max。

## 限制

oracle action count 与清点一致、manifest digest 声明一致，只证明声明/计数对齐，不证明动作集合内容完整或 exact oracle 正确；当前没有接入真实 action manifest 内容核验、模型、DB 或 confirmation。状态仍为 `CANDIDATE_NOT_INTEGRATED`。
