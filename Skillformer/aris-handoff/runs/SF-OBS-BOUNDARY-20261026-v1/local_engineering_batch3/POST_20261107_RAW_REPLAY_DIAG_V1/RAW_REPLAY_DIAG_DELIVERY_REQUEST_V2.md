# Raw 发散定点重放诊断工具 v2 · Claude 交付复审

合同 `SF-OBS-BOUNDARY-20261026-v1`。本地回归通过。请复审 B1–B3 和 N1–N5，并记录审查者、模型家族、会话是否 fresh 及 blocking／non-blocking 意见。

已核对 [v1 复审](CLAUDE_RAW_REPLAY_DIAG_DELIVERY_REVIEW_V1.md) SHA-256 `c054419bde587f86f8d0f6c3d659e03663e3246bb48e030183f96d0549d8e8b1`，以及三个探针的完整 SHA。原 v1 manifest 的 29 个文件逐字节复核通过。新交付的 38 项代码、草案、依据和证据均已固定 SHA。[v2 manifest](RAW_REPLAY_DIAG_MANIFEST_V2.json) `26878a2bc3333842e4644190421d5f95bf024ef3de7db371f4756c93390f8757`

| 复审项 | 实现与本地证据 |
|---|---|
| B1 · FP64 mask | 在 WSL 同款 conda Python 3.9.25／torch 2.7.1+cu128 上用原探针复现。FP64 query 混用 FP32 全零／padding mask 的相对误差分别为 2.99／2.61。原 native 首个 encoder attention 的输出误差为 0.286。新 hook 只在 FP64 副本把浮点 `attn_mask` 转成 query dtype。单独 MHA 和完整 native 模型均断言 loss、总梯度范数的相对误差 ≤ `1e-5`，最大实测约 `4.96e-7`。运行时也做健康样例检查，超阈值或健康路径报错写 `PRECISION_PATH_INVALID`，跳过精度对照。 |
| B2 · 当步权重与首个非有限步 | 模式 a 在更新前克隆当前权重，在开启梯度的 eval 路径上计算 FP32／FP64。顺序为 a（内含 c）→ b → d。保留最先 7 个有限且范数 >100 的步，另为第一个非有限步保留第 8 个名额。合成回归验证 14,401–14,407 和 14,410，末步 FP32 范数溢出且 FP64 有限，权重为该步 optimizer 更新前的权重。打开和关闭 c 时，a 的 loss、参数、优化器状态和测试中的 CPU RNG 逐位一致。 |
| B3 · 注意力观测 | 在只读 pre-hook 中重算每头 QK logit，应用 additive mask、key padding 和因果 mask（如有），记录未屏蔽位置最大绝对值、softmax 最小 entropy 和非有限／全屏蔽行计数。实测覆盖全部 16 个 native MHA 模块。Encoder、roadgraph、decoder cross 的重算平均权重与 eval `need_weights=True` 最大绝对误差为 `2.98e-8`，断言阈值为 `1e-6`。带 dropout 的 FP32 native 训练步在开启两类 hook 后保持 loss、梯度、更新后参数和 RNG 逐位一致。 |
| N1、N2 · 诊断状态 | 比对点缺失标为 `INCOMPLETE` 并写截断或非有限的步数。比原运行更早非有限时另记 `DIVERGED_EARLIER`。d-1001 明示为同种子运行间非确定性对照，并在每步记录与 a 的 loss 绝对差；无有限配对值时为 null。合成同种子配对差逐步为 0。 |
| N3 · 上传回执与绑定 | 静态包 44 项 SHA 均验收后，同一 SSH 动作在固定源路径做只读 stat 与流式 SHA-256，回执附大小、mtime 纳秒和 SHA。上传批准草案增加明确范围，gate 单设授权位。派生器复验已登记 PASS、计划 SHA 和原回执 SHA，生成带证据的请求、spec、投影、launch、readback 草案。合成派生清单逐字段列出 20 个变化，分为快照语义／来源和机械派生 pin／路径。缺授权、缺证据、篡改回执、launch 与上传绑定不一致均被拒绝。 |
| N4、N5 · 断言与执行路径 | 数值用例断言阈值、逐位相等或期望的溢出行为。所有观测 hook 对张量输入显式拒绝 nested；FP64／eval 对照在 `torch.enable_grad()` 下执行。Nested 负例通过。 |

本地命令使用 `/home/thsxw/skillformer_envs/sf_server_cu128/bin/python -I -B`，CPU 单线程。合成测试证明了 CPU 路径。CUDA RNG 用 `fork_rng` 保存和恢复，CUDA 上的数值、显存及 3600 s 内的完成范围仍待独立获批后验证。模式 c 关闭 dropout，精度对照只能解释同一步同一权重的 eval 数值。源快照没有 CUDA RNG 或 scheduler 状态，原 raw 发散仍待诊断。

- 原探针输出为 [native attention](test-evidence/REVIEW_V2/B1_PROBE2.txt) `b6bcc94aa748443aee6a021a5d13f244f4cc170fd95e3c0af30d24232e0cce64` 与 [单独 MHA](test-evidence/REVIEW_V2/B1_PROBE3.txt) `1ea867c255b1d693bedbacc80bda6aeb3847c0c75bfb9bc7cfba7eb9e6aabec6`。
- [WSL CPU 回归](test-evidence/REVIEW_V2/WSL_CONDA_CPU_V4.json) `353320ad900d1415d3528bfaa8f1e6db03ce9abd4fa59884d5a62b928c5e1d53`，包括 LR、逐样本梯度、选行 loader、stage v9 preflight、受限快照散列和输出上限。
- [真实 v13 gate／runner 的 policy 副本回归](test-evidence/R2_18e5a5826ef21ef0/SUMMARY.json) `c37d93ebdef96f08dda171724f470bacb7f3a945874b6751f19dda7dc50d7dfc`。六个用例到达注入的 SSH Popen，覆盖上传、launch、readback 和拒绝场景。 [合成派生清单](test-evidence/R2_18e5a5826ef21ef0/bound/BINDING_DERIVATION_V1.json) `d6432e92ff31bcf591ed5251af714f561fd83ab76e574f66d624a6adf6c687f2`。

| 动作 | 计划草案及 SHA-256 | 批准文本草案及 SHA-256 |
|---|---|---|
| Upload | [计划](DRAFTS_V2/REPLAY_BUNDLE_UPLOAD_DRAFT_V2.json) `f982b1e1e2463bca43eff74db01b1df027d998df3143dc45f48ecb2172152070` | [批准文本](DRAFTS_V2/REPLAY_BUNDLE_UPLOAD_APPROVAL_REQUEST_DRAFT_V2.md) `a13501047064c45d9025293108c16fdb65baa36751cf26880d067d168f0c41e2` |
| Launch | [计划](DRAFTS_V2/REPLAY_LAUNCH_DRAFT_V2.json) `23a3e75137692c738650de56e5369099efd7c2f76f5473886d9c0f3328a0cb3e` | [批准文本](DRAFTS_V2/REPLAY_LAUNCH_APPROVAL_REQUEST_DRAFT_V2.md) `7c09522532803e5af0a7b6f077c262fa8e3c91d899dec961b6adb9dd9202a244` |
| Readback | [计划](DRAFTS_V2/REPLAY_READBACK_DRAFT_V2.json) `29649f44bd97f7495ca5691a04554b7b999056a22e9eafd671e52736da0cc2ab` | [批准文本](DRAFTS_V2/REPLAY_READBACK_APPROVAL_REQUEST_DRAFT_V2.md) `97d0d57ebe540073994ff744da91ac3c3988b79728ab5c6bef581dba9ce938f6` |

Launch 草案的真实快照 SHA 与证明仍为 null，须来自获批上传回执。所有服务器动作均须独立批准。本轮服务器动作数为 0，真实 policy 和预注册 SHA 分别仍为 `96ee8ad34cd5cfbc345ee41e21c8fe6d1c3549639ac0743a7a2e6e28c83ffca8`、`d9d617a75a55c6161451d46f799bd632b14bcb7080d90b3b821051d6fff99809`。`read2-final-20261105-hold` 保持有效，诊断无 U 或 output_only 权限。
