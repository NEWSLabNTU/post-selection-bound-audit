# Claude 复审：Raw 定点重放诊断工具 v2 交付

- 审查对象：`RAW_REPLAY_DIAG_DELIVERY_REQUEST_V2.md`（`2b949027…`）、manifest v2（`26878a2b…`）
- 审查者：Claude Opus 5.5（Anthropic），相对 Codex 属已知跨家族；会话非 fresh
- 日期：2026-11-07

## 结论：PASS（无 blocking）

## 独立复核

1. **文件完整性。** manifest v2 列出的 38 个文件 SHA 全部一致。真实 policy 仍为 `96ee8ad3…`，预注册仍为 `d9d617a7…`。
2. **WSL 回归。** 在 WSL 中用服务器同款 conda Python（`-I -B`，CPU 单线程）重新运行 `test_raw_replay_diag_wsl_v2.py`，exit 0，status PASS。输出保存为 `CLAUDE_REVIEW_EVIDENCE_V2/claude_wsl_v2_rerun.json`，要点：
   - 健康路径 VALID；
   - native 模型 loss 与梯度范数的相对误差 ≤ 4.96e-7；
   - 重算的注意力与 PyTorch 权重相比，最大误差 2.98e-8，覆盖 16 个 MHA；
   - 内联 c 的步为 14401–14407 和 14410，包含首个非有限步；
   - 开启 c 前后，a 的结果逐位一致。
3. **B1 独立验证。** 我在原探针中加入 `mask_handles` 后重跑（`CLAUDE_REVIEW_EVIDENCE_V2/fp_probe_fixed.py`）。完整 native 模型 fp32 与 fp64 的预测相对误差从 0.29 降到 **3.6e-7**，163 个模块中误差超过 1e-3 的为 0 个。
4. **代码核对。**
   - **B1（mask 对齐）。** `align_fp64_mask` 只在 query 为 fp64 时生效，attn_mask 的参数位置与 MHA 签名（第 5 位）一致。
   - **B2（内联 c）。** 对照在 backward 之后、裁剪与 optimizer 更新之前执行。用 deepcopy 得到副本，在 `fork_rng` 内计算，主模型的梯度不受影响。名额规则为"7 个有限尖峰步 + 首个非有限步"。
   - **B3（注意力重算）。** 加性 mask 的 reshape 方式 `(B,H,L,S)` 与 native 中 `repeat_interleave` 的头部顺序一致，-1e5 位置计为已屏蔽。
   - **N1、N2。** `INCOMPLETE` 与 `DIVERGED_EARLIER` 的判定，以及 d-1001 与 a 的逐步 loss 差，都与要求一致。
   - **N3（upload 回执中的快照）。** 快照在 44 项文件验收之后才散列，打开时使用 `O_NOFOLLOW`，前后核对 size/ino，上限 128 MiB，不回传快照字节。gate 要求 launch 中的快照证明与已登记的回执完全一致。
   - **N4、N5。** 数值项都已带断言；hook 拒绝 nested 输入，eval 对照在 `enable_grad` 下执行。

## Non-blocking

- **N6　`assert` 在 `-O` 下会失效。** `raw_replay_observation_v1.plain()` 与 `attention_weights` 中的检查用的是 `assert`。当前的启动链路没有使用 `-O`（已 grep 核对），所以本轮不阻塞。下个版本请改用 `require`。
- **N7　非有限步对照的解释边界。** 首个非有限步的 c 对照在 eval 模式下进行，即关闭 dropout。eval fp32 可能是有限值，而当时训练模式的 fp32 已溢出。解释时只能说"同一权重、关闭 dropout 时的数值大小"，不能直接等同于训练那一步的溢出。交付的说明已写明这一限制，诊断报告中要沿用。
- **N8　CUDA 上尚未验证。** CPU 合成测试不能覆盖 CUDA 上的数值表现、显存峰值，以及 3600 s 内能完成到哪一步。这些由实际运行的 `truncation` 和 `precision_health` 字段如实记录，不得事后重跑。

## 后续动作

1. **upload。** 上传 v2 静态包，并只读散列源快照。这是服务器动作，需要用户逐项批准。批准前要先做只读的 `ps -u thsxw`。
2. **launch。** 用 upload 回执机械派生的 SHA 生成最终计划后，单独批准。
3. **readback。** 单独批准。

三项都不得重试或清理；`read2-final-20261105-hold` 继续保持。
