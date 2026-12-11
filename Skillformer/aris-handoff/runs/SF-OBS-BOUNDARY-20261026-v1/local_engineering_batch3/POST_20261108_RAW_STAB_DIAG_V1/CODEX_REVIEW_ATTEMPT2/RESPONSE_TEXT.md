VERDICT: BLOCK

# 训练器 v6 / native 模型 v4 第二次跨家族代码复审

复审者为 Codex（OpenAI / GPT 家族），实现者为 Claude Opus 5.5（Anthropic）。本次为已知跨家族复审，沿用当前会话，非 fresh。按 ARIS Phase 2.5 审查本地实现，并对照第一次复审原件、`REVIEW1_FIXES_V1.md` 和 `V6_DELIVERY_V2.md`。请求、清单及清单内 29 个文件的 SHA-256 均匹配。

## BLOCKING

### B2　CUDA 更新后检查会把健康的第一步判成执行故障

- **位置** `formal_s6_train_v6.py:182–196,436–444,597–607`。
- **失败情形** `build()` 使用默认的非 capturable、非 fused AdamW。本机服务器同款 PyTorch 2.7.1 的 `torch/optim/adam.py:161–181` 把这种 AdamW 的 `step` 创建在 CPU，把两个 moment 放在参数设备上。计划中的 CUDA 训练在第一次 `optimizer.step()` 后就得到 CUDA 参数和 moment，以及 CPU `step`。第 191 行直接把两个设备上的零维布尔结果交给 `torch.stack`，原生实现会把它们升维并传给要求同设备的 CUDA `cat`。异常发生在 scheduler 已推进、`completed_updates` 尚未增加时。即使权重、梯度和 AdamW 状态都有限，B/L/Q 也会在第一步停止。这条路径与 recorder 无关。
- **复现与证据** WSL CPU-only 调用真实 `check_after_update`，以 meta 张量代表模型及 moment、以真实 CPU 张量代表 `step`，复现设备不一致的 `RuntimeError`。同款安装的原生符号反汇编核对了 `stack → get_stack_inputs → unsqueeze → CUDA cat` 和 CUDA 包装器的公共设备检查。FakeTensor 直接调用 `stack` 会放行 CPU 标量，但用同款参考分解执行升维与 `cat` 时拒绝；直接 FakeTensor 调用无法验证原生路径。本轮没有执行 CUDA kernel。
- **修复要求** 按设备归约有限性标志，再合并各设备的布尔结果。保留全部浮点状态检查、参数名与计数、原 AdamW 配置以及 optimizer/scheduler 的顺序。补一个 CPU `step` 和模型设备上参数/moment 共存的健康更新用例，并验证其中任一设备上的坏值仍会被报告。既有 `test_post_update_finiteness` 只覆盖同设备的 CPU 路径（`test_raw_stab_diag_wsl_v1.py:602–620`）。

### B5　门槛的输入校验仍未一致地约束两道门

- **位置** `formal_s6_diag_record_v1.py:166–198` 和 `test_raw_stab_diag_wsl_v1.py:679–714`。
- **失败情形** 用完整有限的 20 点曲线、`completed_updates=19200`、`all_finite=True` 和零回退/零清零，分别输入 `step0_v0=None`、`NaN`、`inf`。三次都得到 `numerical_gate=True`、`learning_gate=False`、`pass=False`。总判定拒绝了这条记录，但单独的数值门给出了错误的通过结论。`REVIEW1_FIXES_V1.md` 的 B5 明确要求三项输入校验任一失败时两道门均不通过。现有 step-0 反例只断言总 `pass`。同一入口另有一个校验分支遗漏，`diagnostic_gates(2.5, [], 0, 0, 0, 0, True)` 把空列表与无效 horizon 的空预期判成完整网格，在取中位数时抛 `IndexError`。
- **修复要求** 在计算两道门前统一拒绝无效 horizon、step-0 或曲线，保留拒绝原因。对每个 step-0 反例分别断言 `numerical_gate`、`learning_gate` 和 `pass` 均为 false，再覆盖无效 horizon 加空曲线。完整曲线上的严格比较边界正确，应保留。

## NON-BLOCKING

- `formal_s6_train_v6.py:299–306` 的 `entropy_over_valid_keys` 实际存的是 **负熵**分位数与负熵最大值。等权二键的本地探针给出的真实熵约为 +0.693147，`p50`、`p99`、`max` 均约为 −0.693147。数值可离线解释，且不进入门槛。建议字段名明确写负熵，或直接输出正熵并另列低尾分位。现有 `entropy_min` 和 `masked_mass_max` 的方向正确。

## 对照上轮及专项判断

0. **B1–B6 关闭情况。** B1、B3、B4、B6 的原阻断已关闭。B2 已修正 D0 身份、取样时点、scheduler 失败阶段和后端记录，更新后检查仍有设备混用阻断。B5 已拒绝不完整、乱序、重复和非有限的定期曲线，仍有上列两处输入校验遗漏。
1. **轨迹与全局开关。** 与 v5 的代码及 CPU 逐位证据一致，有限路径保留 seed、原初始化、FP32、batch 32、SmoothL1、AdamW（wd 1e-4，eps 1e-4）、OneCycle、norm-5 及 FP64 范数回退。无 recorder 时首次 V0 在 U/20，step-0 只走 recorder 分支，未进入最佳选择或前缀（`formal_s6_train_v6.py:485–505,621–638`）。取 RNG/sampler 副本不抽样。诊断前向在 eval/no_grad 下执行，并由 fork 恢复 CPU 及所用 CUDA 设备的 Torch 随机流（同文件 :361–380,396–398,566–568）。真实 native 的本地探针验证，MHA fastpath 原开关为开或关时，正常返回及 `predict` 抛异常均恢复开关、模型模式、CPU RNG 和 hook。CUDA 的直接训练路径仍受 B2 阻断。GPU 逐位一致性、诊断开销和显存峰值没有实测结论。
2. **QK-RMS。** `formal_native_model_v4.py:44–53,56–102,108–119` 保留 native 已有 mask 路径并修复 `mask=None`。对照捕获的 `model_utils.py:137–146,424–439` 与同款 PyTorch `torch/nn/modules/transformer.py:881,907–941`、`torch/nn/functional.py:6369–6410`，Q 先逐头作非 affine RMS（eps 1e-6），做 QK 后按 1/√d_head 缩放，再加 [B×heads,L,L] mask。softmax 后作注意力权重 dropout，随后 out projection、dropout1，保留 pre-norm 残差及 FFN。六个主层调用覆写的 forward，融合 eval 路径无法绕过。类替换不新建参数或抽随机数，已有同变体 `state_dict` 重建加载测试。GPU 上 Q 的显式 dropout 与标准融合路径可能消耗不同的随机流，交付已披露。捕获的 `model_state.py:8–41` 也证实 state encoder 的 0.5 同时用于随机遮掉后五个状态 key 和注意力权重 dropout，eval 时两者关闭。
3. **首个故障及重放。** `formal_s6_train_v6.py:121–144,396–433,509–552,559–586` 将已取得的 batch 下标、稳定 ID、实际 LR/β1 和 loss 保存在故障 detail，坏梯度按名称和 NaN/+Inf/−Inf 计数。取样前 RNG 与 sampler 同时捕获，滚动快照取已完成边界，更新后快照可作现场证据但直接恢复入口拒绝。故障 JSON、快照、flush 独立尝试。存证覆盖真实文件记录器五种故障、CPU 逐位滚动重放、后端与变体拒绝。故障身份和快照修复成立，跨设备数值检查见 B2。
4. **统计与数据口径。** `formal_s6_train_v6.py:199–359,583–620` 在裁剪前采集梯度，按 Q/K/V 拆分投影，分母为更新前权重范数，用参数自己的 AdamW 步数作二阶矩偏差修正。ε 占比、最大值和计数取全量，分位数的确定性 stride 子采样不抽随机数。有效 query/key 来自真实 token/lane padding，保底行被排除，roadgraph 与主 encoder 均有分头 RMS。注意力行是同批数据在更新后另做 eval 前向所得，学习轨迹中的训练前向需与之区分，熵字段见非阻断项。D0 按装载器身份顺序取样，V0 ADE 使用真实 V0 目标，最低 ADE 同分留最早步（`aris-handoff/tools/formal_data_load_v5.py:116–144,160–188`、`aris-handoff/tools/formal_s6_train_v2.py:37–47`、trainer v6 :621–633）。未见新的角色泄漏或预测替代目标。
5. **上限与门槛。** `formal_s6_diag_record_v1.py:62–143` 为截断标记留空间，滚动替换前同时计入旧快照和 pending 字节。超过配额跳过并留标记，实际 I/O 错误走异常路径，旧结果与错误仍可区分。完整曲线上的警报要求两个相邻验证点都严格晚于 3,840，且都严格超过第一点前历史最佳的 3 倍。配对起点恰在 3,840 或某点恰为三倍均不触发（同文件 :187–197）。§3.4 的跨种子、跨臂及候选选择约束，还有生产的 H=19,200、q=full 和诊断产物隔离，应在后续部署和汇总验收中核对，本轮未审该执行链。
6. **测试声明。** `V6_DELIVERY_V2.md` 的 16 个结果键及 `REVIEW1_FIXES_V1.md` 引用的对应结果均见 `TEST_RESULT_V2.txt`，存档 16/16，1,902.233 s。自查表把两步之间的 `check()` 和验证异常明确列为代码检查。原失败存档保留了 scheduler 实例注入进入 `state_dict` 而不能 pickle 的故障，修订改为类级注入。现有存档无法覆盖混合设备的健康更新，step-0 门槛用例也未断言两道门的独立结果。

## 本轮实际复跑

使用本机 WSL `/home/thsxw/skillformer_envs/sf_server_cu128/bin/python -I -B`，Python 3.9.25、torch 2.7.1+cu128，隐藏 GPU，只用合成数据。重跑 7 项既有用例，全部通过（4.866 s）：sampler 顺序、mask=None、Q 层和 fastpath、有效行、CPU 更新后有限性、记录器峰值和 I/O、门槛表。另补测跨设备归约、门槛各返回字段、fastpath 四种恢复组合和等权二键熵，并核对本机 PyTorch 原生实现。未重跑约 32 分钟的整套。证据在 `CODEX_REVIEW_ATTEMPT2/test-evidence/46b73b4b9c1d49fc89ba350f9a12479b/`。

本次仅作本地审查。未连接服务器、运行网络命令或使用 GPU。真实 policy、预注册、合同和已交付文件在复审期间未修改。本回执不授予服务器动作。
