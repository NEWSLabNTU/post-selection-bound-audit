# joint 身份咨询：GPT 回复的事实核对 v1（2026-11-14，台北时间）

- 材料包：JOINT_IDENTITY_CONSULT_PACKAGE_V1.md。
- 回复由用户从一个新的会话转来（用户称"codex的回复"），原文保存在用户本轮消息里。下面只核对其中的事实性陈述，不替用户做决定。

## 回复的结论（摘要）
- 倾向 A：joint 用共同的 QK-RMS 编码器、学习率 3e-4，定义为"共同 Q 编码器下的联合损失参照臂"，不再算原项目复现。
- 附带的条件和提醒：
  - 按冻结核心修订处理，存为新的合同版本；
  - 写明新的参照臂是否正式替代旧的 9 条必需作业；
  - 预先规定 joint 覆盖失败时怎么处置；
  - 列出完整的披露清单；
  - 如果"忠实复核原项目"比"共同骨干比较"更重要，就改选 B。

## 逐条核对
| 回复的陈述 | 核对 | 依据 |
|---|---|---|
| joint 不进入 C1 的计算 | 正确 | 合同第 3 节 Δ_q 的定义 |
| joint 只有一个学习率，主两臂各三个，搜索预算不同 | 正确 | 预注册 search_grid：joint [3e-4] |
| joint 的轨迹项系数为 2，output_only 为 1 | 正确 | joint_lambda λ_traj = 2.0；代码 loss = mse_loss(latent, posterior) + 2.0 × trajectory；output_only 只有 trajectory 一项 |
| 三个 head 属于冻结核心，改变它要用户明确决定并另存新合同版本，只在预注册写入时登记可能不够 | 正确，是材料包遗漏的要点 | 合同第 1 节："以下是冻结核心：……三个 head……冻结核心的修改须由用户明确决定，以新版本合同保存"；第 9 节表格的"地位"一栏写着"原项目复核" |
| B 也偏离"三个臂共享骨干"的承诺，并非完全与登记一致 | 正确，材料包写得不全 | 合同第 9 节："共享场景骨干" |
| C 的"L 候选曾采用的 joint 设置"有歧义 | 正确，是材料包的措辞错误：joint 1e-4 只是 L 分支拟用的设置（DD5 D1），从未运行 | DELEGATED_DECISIONS_V5 D1 |
| joint 的完整操作定义需要核对（latent 标签、reduction、codec 冻结、checkpoint 选择） | 已在代码中确定：标签是冻结 codec 编码器给出的 posterior 均值 μ（与原项目 encode_gt_skill 一致）；latent 项为 MSE，按均值 reduction；codec 处于 eval，参数 requires_grad = False；use_z_norm = False；checkpoint 与其他臂相同，取 V0 记录加权 ADE 最低者 | formal_native_model_v2 第 102–106、164–171 行；audit/source-text/current-wayformer-*.py；预注册 validation 规则 |
| joint 覆盖失败后的处置需预先规定 | 已有登记规则：D3 第 7 条，第一段以外任何经验收的失败都停下报告，不自动调参。正式网格里同样是失败后暂停、报告用户（D4）。所以不会看结果再挑处置方式 | DELEGATED_DECISIONS_V5 D3 第 7 条、D4 |
| 缺 joint 只阻止正面判定，不自动构成对 C1 的反证 | 正确，与登记的 D4 一致 | DD5 D4 |

## 结论
- 回复的事实陈述都成立。它指出了材料包的三处问题：
  1. 冻结核心修订的要求没有写；
  2. B 的偏离写得不全；
  3. C 的措辞有歧义。
- 回复提出要核对的操作定义，代码里已经确定，见上表。
- 如果用户选 A，需要的流程比原先设想的更重：要写一个冻结核心修订（新合同版本），在读取 B 之前由用户确认，并写明新参照臂替代旧的 9 条必需作业（或不替代）。
