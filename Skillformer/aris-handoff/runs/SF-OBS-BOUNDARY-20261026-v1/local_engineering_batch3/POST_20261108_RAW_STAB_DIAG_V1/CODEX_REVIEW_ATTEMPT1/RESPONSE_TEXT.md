VERDICT: BLOCK

# 训练器 v6 / native 模型 v4 第一次跨家族复审

复审者为 Codex（OpenAI / GPT 家族），实现者为 Claude Opus 5.5（Anthropic）。本次为已知跨家族复审，沿用当前会话，非 fresh。范围是本地实现及其诊断证据。部署链和服务器执行另行处理。

## BLOCKING

### B1　真实记录器丢失非有限故障行和故障快照

`formal_s6_train_v6.py:419–448,467–472` 在写诊断失败行时，把含有 `np.random.get_state()` 的 `pre_step_rng` 一起交给记录器。到 `snapshot()` 之前才从 detail 取出该字段。`formal_s6_diag_record_v1.py:27–44,84–86` 支持 NumPy 标量，但 RNG 元组中的 `ndarray` 仍进入 JSON 编码。异常跳过了同一 try 块内的故障快照和 flush。

在同款 WSL PyTorch 2.7.1 环境，用真实 `train_s6` 控制流、真实文件记录器和小型合成模型，分别注入第一步非有限 loss 和梯度。两次都得到 `Object of type ndarray is not JSON serializable`，磁盘诊断只有 `step0_V0`，均无 `snapshot_failure.pt`。单独的 `on_failure` 仍能收到清理后的报告。既有测试使用 `MemoryRecorder`，没有在故障点执行 JSON 序列化（`test_raw_stab_diag_wsl_v1.py:112–132,341–401`）。证据目录为 `CODEX_REVIEW_ATTEMPT1/test-evidence/cpu_ki0pqm4j/` 下的 `loss/` 和 `gradient/`。

**修复要求。** 写 JSON 前将 RNG 等二进制状态从公开故障行分离，保留在快照里。分别保护故障行、快照和 flush，使任一写入失败时仍尝试保留其他证据及原异常。用真实文件记录器注入非有限 loss、梯度及更新后非有限状态，验收落盘内容。

### B2　故障身份、快照阶段和重放状态不一致

- `formal_s6_train_v6.py:473–483,503–505` 只记录 D0 下标，未写修订 §3.1 要求的稳定 `record_id`，且故障 detail 没有该步的 LR / β1。生产输入装载器已有相同顺序的 ID 及逐条 ID（`aris-handoff/tools/formal_data_load_v5.py:116–144`）。合成输入给了 ID，生成的每步行和故障 detail 都没有保存。
- `formal_s6_train_v6.py:341–366,435–443,467–474` 将取 batch 后的 sampler 与取 batch 前的 RNG 放在同一快照的默认恢复字段。另存的 `sampler_pending_before_draw` 足以手工取回原 batch，但 `restore_snapshot` 未处理 failure 类型，也没有拒绝。用 40 条、batch 32 在首步复现，调用该函数得到不同的下一批，使用保存的取样前 pending 与同一 RNG 才匹配。快照也没有记录修订要求的 SDPA 开关，恢复时未核对已记录的后端设置。
- `formal_s6_train_v6.py:157–170,496–502` 在 scheduler 之后才标记 optimizer 已更新。注入 scheduler 异常时，权重已经变化、Adam step 已为 1，快照仍标 `before_failing_update`。更新后检查只遍历两个 moment 张量，注入 `step=inf` 可通过。发现坏权重或坏 moment 时，计数也未进入结构化故障 detail。

**修复要求。** 用现有 D0 身份随步记录 ID，失败行保留已取得的 loss、LR 和 β1。分别记录 optimizer 和 scheduler 的实际阶段，检查 AdamW 的所有张量状态并保存坏值计数。明确区分取样前 RNG/sampler、模型及优化器所处阶段和可恢复状态。故障重放入口应拒绝不能直接恢复的阶段，或使用匹配的状态。记录并校验重放用的 SDPA/TF32 设置以及对应的模型变体。

### B3　第 0 步 V0 改变了关闭诊断时的标准执行路径

`formal_s6_train_v6.py:397–415` 无条件在取首个训练 batch 前调用 `evaluate`。v5 从 FLOPs 测量直接进入训练（`formal_s6_train_v5.py:98–107`）。本地以 `diagnostic_observation=False` 且无记录器调用 v6，注入 V0 错误后在 `step0_evaluation` 终止，已完成更新数为 0。新增 V0 遍历也增加正式路径上触发时间检查的机会。已存逐位测试比较的是正常完成的轨迹，不能检出此执行差异。

**修复要求。** 仅在诊断路径计算第 0 步 V0，保持无诊断路径的首个 V0 时机。诊断评估隔离 RNG 和模型模式。加一条无诊断时第 0 步不访问 V0 的回归，以及诊断打开时第 0 步不进入前缀或最佳选择的检查。

### B4　注意力有效行及异常步诊断不能用于目前声称的比较

`formal_s6_train_v6.py:253–318` 用「有一个有效 key」判定有效 query，未带入真实 query/车道有效性。捕获的 `model_utils.py:137–146,424–439` 对所有 query 广播 key mask，且全空序列临时解封。native v2 对空车道也保留一个 dummy key（`aris-handoff/tools/formal_native_model_v2.py:131–152`）。这些保底行进入 logit、top-2、entropy 和遮蔽质量统计。WSL 用真实 native v4 和单条合成输入，主 encoder 第 0 层报告 3,240 个 query-head 行，真实有效为 560；roadgraph 报告 4,800，真实有效为 640。roadgraph 没有输出 Q/K RMS；主 encoder 的 RMS 也把各头与 padding 混成一个中位数。

另有 `formal_s6_train_v6.py:484–513` 只在定期步取得裁剪前梯度统计，裁剪之后才判断异常触发。非定期异常步的 `gradients` 为 null。合成第 1 步已复现。这会漏掉诊断方案最需要观察的溢出步。

**修复要求。** 由真实 token/segment padding 得到独立的 query、key 有效性，并排除数值保底行。用相同的有效 query 范围计算遮蔽质量及 RMS，并提供承诺的分头及 roadgraph 统计。确定异常触发后在任何裁剪或 FP64 缩放之前采集梯度，保留裁剪算法及数值。增加不规则 padding、空 lane 和非整百回退步回归。

### B5　诊断门槛可接受不完整或非有限的 V0 曲线

`formal_s6_diag_record_v1.py:117–140` 接受外部 `completed_updates` 和 `all_finite`，然后直接取输入的最后五行。未核验 V0 更新的完整性、顺序及数值。补测给 H=19,200、只到 4,800 的五个 V0 点，得到通过；给足 20 个点但最后一点为 `inf`，中位数掩盖它，仍然通过。遗漏点也会让不相邻的验证被当作连续。修订 §3.4 要求完整的 H、有限结果、末尾五个实际点和连续两点警报。

**修复要求。** 验收完整的预定 V0 网格（正式诊断为 960 至 19,200 的 20 个点），拒绝缺项、重复、乱序及非有限的 step-0/V0，再计算中位数和警报。保留严格的比较边界。当前对完整有序曲线的警报逻辑正确：两个点都严格在 3,840 之后，且都严格大于首点前历史最佳的三倍。已补测 3,840/4,800、恰好三倍，以及 4,800/5,760 的首个触发。跨种子、双臂和 L/Q 选择留给后续汇总门槛。

### B6　诊断记录器的实际文件总量可越过 byte cap

`formal_s6_diag_record_v1.py:56–71,88–103` 的计数漏掉 `TRUNCATED.json`。真实记录器在 cap 300 的补测中留下 248 字节步骤日志及 182 字节截断标记，总计 430 字节。既有测试只合计 `.jsonl`（`test_raw_stab_diag_wsl_v1.py:438–445`）。滚动快照替换时也会同时持有旧文件与 `.pending`，若部署限额是峰值磁盘占用，应把这一点纳入预算。

**修复要求。** 明确预算计量口径，按约定上限计入所有最终文件及截断标记，预留必要的终止证据空间。若限额覆盖写入峰值，单独核对暂存快照。保持超限跳过的行为，补全量文件计数测试，并区分超限跳过与实际 I/O 写入失败。

## NON-BLOCKING

- `formal_s6_train_v6.py:173–186,229–249` 的 stride 子采样不消耗 RNG，AdamW 用参数实际步数计算 √v̂，按全体元素计算 ε 主导比例，这些口径成立。分位数和字段 `max` 则来自子样本，可能漏掉尖峰，建议显式标识或单独算全量最大值。相对更新当前用更新后权重范数作分母，建议标明口径。Q/K/V 拆分和 FP64 的裁剪前梯度范数本身正确。
- `formal_native_model_v4.py:37–46,101–112` 的动态类替换保留参数、buffer 及 `state_dict` 键，重新构建同一变体后可加载。整对象 pickle 在最小同结构探针上失败，现有工件走 `state_dict`，建议明确只承诺此保存/加载路径。Q 的显式 dropout 与标准 SDPA 保持相同位置和概率，二者在 GPU 上可能消耗不同的随机流，比较候选时应保留这一实现差异。

## 其余专项判断与证据

- **QK-RMS。** 对照本机 WSL PyTorch 2.7.1 的 `torch/nn/modules/transformer.py:881,907–941` 与 `torch/nn/functional.py:6369–6410`。对真实 native 调用，v4 的 additive mask 为 `[B*H,L,L]`，先逐头 RMS（非 affine、eps 1e-6），再做 QK 和 1/√d_head，最后加 mask。捕获 block 会处理全空 key 序列，v4 接受这条已定义的 native 路径。softmax 后是权重 dropout，随后 out projection 和 dropout1，pre-norm FFN 保持原序。主层直接调用 v4 覆盖的 forward，eval 的 PyTorch 融合入口不能绕过它；roadgraph、Fourier、state encoder 和 decoder 不改。见 `formal_native_model_v4.py:49–112` 和 `formal_native_model_v2.py:147–152`。
- **训练轨迹及全局开关。** 在现有模型中，诊断 attention 前向走 eval/no_grad，CPU 与实际 CUDA 张量所在设备的 Torch RNG 由 fork 恢复。取 RNG 状态与 sampler 副本不抽样。定向测试在正常返回和注入 predict 异常两种情况下均核实 hook、原 MHA 快速路径开关、模式及 CPU RNG 恢复。保留了新增的更新后 fail-stop（修订 §3.1 明确要求），它会使 v6 更早结束出现坏状态的轨迹。第 0 步 V0 的标准路径差异见 B3。已存 CPU bitwise 结果只适用于被测的有限轨迹。额外计算和诊断文件写入会占用时间与显存，GPU 轨迹及预算仍无实测结论。
- **ARIS Phase 2.5。** 三个诊断变体 B/L/Q 采用各自预先指定的峰值 LR 和注意力，沿用 D0 训练、V0 对实际目标做 ADE、AdamW、OneCycle、FP32、batch 32 及 norm-5 的 FP64 回退规则。按固定种子建模，常规 checkpoint 仍按 V0 最低且同分取最早，未发现新的角色泄漏或目标替代。诊断全量的 q、H、种子及两臂汇总应由另审的部署和验收链约束。
- **测试声明。** 请求和清单的 SHA-256 与用户提供值相同，清单内 20 个文件全部匹配。`V6_DELIVERY_V1.md` 的 13 个测试键均在 `TEST_RESULT_V1.txt`，原存证为 13/13，通过时间 1,973.278 s。主要缺口为真实文件记录器的故障组合、故障快照直接恢复、无诊断的第 0 步、padding/空 lane 的有效 query、非定期异常梯度、截断/非有限曲线和含标记的总 cap。
- **实际补测。** 本地 WSL 以指定 conda Python 3.9.25、PyTorch 2.7.1+cu128 运行合成 CPU 补测，隐藏 GPU。六项定向回归通过（sampler、mask=None、Q 的显式路径、记录器原测试、警报表、更新后原检查）；补测复现 B1–B6 所述问题，证据目录 `CODEX_REVIEW_ATTEMPT1/test-evidence/cpu_ki0pqm4j/`。本机 Windows PyTorch 2.8 CPU 另重现真实记录器、阈值和 scheduler 注入阶段标签错误。未重跑约 35 分钟的整套 WSL 测试。

本轮未连接服务器或运行网络命令，未使用 GPU。真实 policy、预注册和合同的 SHA-256 前后相同。
