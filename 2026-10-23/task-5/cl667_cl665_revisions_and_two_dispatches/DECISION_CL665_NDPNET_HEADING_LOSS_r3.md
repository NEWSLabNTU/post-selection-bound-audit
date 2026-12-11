# CL665 决定：NDPNet 朝向一致性损失用哪套配置（r3：照把关记录第 3 节改）

级别 1 - 写错的代价是 NDPNet 按与发布成绩不对应的配置去训，白费若干天；恢复途径是 NDPNet 训练启动前的放行检查再核一次。
Action: none
写于 2026-11-27 21:15，审查方（按交接 [D01] 新开的审查会话）。收件：负责人。输入：论文 [D02] 及其提取文本 [D03]、损失文件 [D04]、仓库 README [D05]、预测器文件里与开关有关的各段。写入目标：本目录。本文件取代 `T5\cl665_third_model_142_checks_and_ndpnet\` 下的 r2 稿，照主审查会话的把关记录 [D26] 第 3 节改了三处：核对表第 7 项撤回说过头的一句，只留核实过的三点；符号一条先去数据集类里核了真值张量的最后一维再写；披露现在不定。下游：负责人裁定 NDPNet 的训练配置；本文件不派任何执行。可能的花费：无。

## 0 服务的句子与一句话结论

服务的句子里与 NDPNet 有关的半句是“其中两个模型的代码不来自 UniTraj”：NDPNet 的角色是“别人发布的实现、按它发布的配方训练”。结论：**训练配置维持 README 命令（不开 `--output_head`），但在冻结配置前加一步不训练、不前向的核实（读作者发布检查点里存的超参数）；论文没有触发把关记录里写的改主意条件 [D06]。** 负责人已同意下载检查点，取回派发见 [D27]。披露写什么现在不定。

## 1 读了什么、没读什么

- 读完的：论文正文 10 页的提取文本全文（摘要至结论；表格里的数字单元格没有逐格读，正文引用到的数除外）；损失文件 102 行全文；README 的成绩、检查点、训练命令各段；预测器文件里拼接输出、调用两项损失、合成总损失、评估时取朝向、命令行开关定义这几段；构造真值张量的变换文件里生成目标的一段 [D28][D29]。
- 没读的：预测器文件其余部分与解码器（不决定本件）；仓库 issue 页（抓取被站点规则拒绝，取不到；负责人用浏览器可以看）；作者发布的检查点（不在本机）。

## 2 核对表

| # | 项 | 出处 | 结果 |
|---|---|---|---|
| 1 | 论文式 (6)：朝向一致性损失比较“预测朝向”与“上一步预测朝向加真值角速度乘步长”，是朝向对朝向；式前一句写的是“给定预测的位置与朝向” | 提取文本 [D07] | 成立。旧主会话读到的第 1 点相符。 |
| 2 | 论文有没有说 NDPNet 的预测朝向来自一个朝向输出头 | 提取文本全文 | **没有说。** 论文写 HiVT 与 SceneT 的朝向由位置插值得到、QCNet 用独立的朝向头，三者都加了这项损失 [D08]；引言还把“独立输出头”列为已有做法的缺点。所以“朝向由预测位置的相邻差分得到”与式 (6) 同样相容。旧主会话的推断“论文描述的损失对应代码里开朝向头的分支”因此不成立，只能说两个分支的左边都与式 (6) 的形式相容。 |
| 3 | 训练设置一段写了什么 | 提取文本 [D09] | AdamW、隐层 128、学习率 2e-4、权重衰减 0.1、L20 卡。全文检索 epoch 与 batch size 均无命中 [D10][D11]：没有写轮数、批大小，也没有写成绩用的哪套开关。旧主会话读到的第 2 点相符。 |
| 4 | README 训练命令 | README [D12][D13] | 有 `--pose_ac`、`--head_ac`，`--pose_lr 0.5`、`--head_lr 0.1`；没有 `--output_head`，该开关缺省为假 [D14]。两项一致性损失直接加进总损失 [D15]。 |
| 5 | 不开朝向头的分支 | 损失文件 [D16][D17][D18] | 左边：由预测位置相邻差分取 atan2 得到朝向，错后一步，加真值朝向差。右边：取输出里下标为“位置维数加朝向头个数”的一列，朝向头个数为 0 时就是 x 方向尺度参数，代码注释自己写明，并把这个分支叫作原有行为。即左边是朝向、右边是尺度。 |
| 6 | 开朝向头的分支 | 损失文件 [D19] | 右边取预测朝向一列，左边是预测朝向错后一步加真值朝向差：预测朝向对预测朝向。 |
| 7 | README 的成绩与论文的成绩 | README [D20][D21]；提取文本 [D22][D23][D30][D31] | 核实过的是三点：(a) 两组数不同，README 平均 minADE 0.5164、minFDE 1.0321、soft-mAP 0.4504，论文正文 0.5160、1.0319、mAP 0.4335；(b) README 写它所列成绩是答辩期间修正之后第 31 轮的结果；(c) 论文正文已经写了只对车辆一类生效的类型掩码，论文那组数是榜单上的官方平均。两组数为什么不同没有核实：README 没写它的成绩出自哪个划分，指标名一个是 mAP、一个是 soft-mAP。**r2 稿写的“发布的代码晚于论文版本、论文里的数出自更早的版本”说过头，撤回**；它是几种解释之一，不是核实过的事实。 |
| 8 | 作者发布的检查点 | README [D24]；网页抓取（今天） | README 给出 Hugging Face 上的检查点地址。抓取到的文件列表：一个 131 MB 的检查点文件，没有单独的超参数文件。检查点里存没存超参数，没有下载，未核。 |

## 3 审查方补充（读码所得，没有运行；披露现在不定，等 NDPNet 真要训时连同检查点读出的超参数一起定）

1. **真值朝向差的符号。** 前提已核：真值目标张量有 4 维 [D28]，最后一维是未来各步朝向减当前帧朝向并做了绕回 [D29]；损失取的正是最后一维 [D32]。两个分支都用“前一步真值朝向减后一步真值朝向”作增量 [D25]，而式 (6) 加的是角速度乘步长，即后一步减前一步。按代码字面二者符号相反。这是读码的结论，没有用数值例子运行验证。另外增量是两个已绕回角度直接相减，相减之后没有再绕回。
2. r2 稿的第 2 条（“发布版本晚于论文版本”）撤回，见核对表第 7 项 [D20][D30]。能对应上的公开配方仍是 README 的命令，这一点不靠那句话。

## 4 决定（四段）

**我的决定与做法。**
- 训练配置维持 README 命令原样：开 `--pose_ac` 与 `--head_ac`，`--pose_lr 0.5`、`--head_lr 0.1`，不开 `--output_head` [D12][D13]。
- 在 NDPNet 的配置冻结之前加一步核实，不训练、不前向：取回作者发布的检查点 [D24]，不加载，只列出压缩包成员并反汇编其中的序列化记录，读出保存的超参数（`output_head`、`pose_ac`、`head_ac`、`pose_lr`、`head_lr`）与参数名里有没有朝向输出头。读到 `output_head` 为假：维持本决定。读到为真：改为开 `--output_head`，其余照检查点里的值。检查点没存超参数：以参数名里有无朝向头为准。负责人已同意下载；给 Codex 的取回派发已写 [D27]，其中禁止加载该文件，只列压缩包成员并反汇编序列化记录。
- 披露写什么现在不定（把关记录 [D26] 第 3 节第 4 项）。到 NDPNet 真要训时，连同检查点读出的超参数一起定；届时可用的事实是核对表第 5 项 [D17] 与第 3 节第 1 条。
- NDPNet 按不对称方案先在 WOMD 训，这件事不挡 142 的只读核对，也不挡 MTR。

**理由。**
- 我们要检验的是“别人发布的模型，在它发布的配方下”是否呈现同样的机制，指标是自车位置的 Top-1 ADE；不是训出更合论文公式的 NDPNet。
- 把关记录写的改主意条件是“论文显示成绩用的是带朝向头的配置”[D06]。论文没有显示这一点（核对表第 2、3 项 [D08][D09]）：它没说 NDPNet 有朝向头，也没写开关。
- 公开可查的配方就是 README 这一条命令，README 写它的成绩是修正之后第 31 轮的结果（核对表第 7 项 [D20]）；代码注释把不开朝向头的分支叫作原有行为 [D18]。README 成绩由这条命令得到，是推断，直接证据要靠检查点里的超参数，所以加了上面那一步。
- 打开 `--output_head` 会多出一个朝向输出头和一项朝向似然，是没有任何公开成绩的另一种模型；自己把右边改成插值朝向则成了我们改过的 NDPNet，削弱它在论文里“代码不来自我们、不来自 UniTraj”的作用。

**主要风险与会改变决定的证据。**
- 风险：这一项（权重 0.1，只作用于车辆）把尺度参数与朝向绑在一起，梯度经 atan2 一侧也会传到预测位置；对位置精度的影响幅度没有测过。第 3 节第 1 条的符号问题同理。若它明显拖累精度，NDPNet 可能过不了最低可用性门。
- 会改变决定的证据：检查点的超参数显示 `output_head` 为真；作者在 issue 区或答复里说明成绩所用开关；我们照 README 训出的模型过不了最低可用性门（那时先查这一项的贡献，再考虑改正并登记为偏离）。

**不选的方案。** 打开 `--output_head`，走预测朝向对预测朝向的分支。不选的原因：论文与 README 都没有把它标为成绩所用配置，它改变了模型本身；上面的核实若显示作者用的正是它，就改走这条。

```claims
D01 | sha | T5\cl662_third_model_two_items_handoff\HANDOFF_CL662_TWO_ITEMS_r2.md | 09d2d63ae59749c5f069aea633e17eb87317acdb82087b555b829634182d9381
D02 | sha | T5\cl649_three_model_tech_survey\refs\NDPNet_CVPR2026_Hu_paper.pdf | 925fbb7ade8a82500d956a4f728c37f2e9f6dcc54d01d3a32c768bea468b63e3
D03 | sha | T5\cl665_third_model_142_checks_and_ndpnet\NDPNet_CVPR2026_Hu_paper_pdftotext.txt | 4f35117d99f76c9e5fba2b4fd2880932f2c710ab8fa3637eeb9e7f795ed186d5
D04 | sha | T5\cl649_three_model_tech_survey\repos\NDPNet\losses\motion_consistency_loss.py | dfdc10fefd3ff6bca1ccbfd8ad32dedc0ff9c368d31ae22d169d51d698ab4de4
D05 | sha | T5\cl649_three_model_tech_survey\repos\NDPNet\README.md | ad7d17057016201b317d4789fbaccbb4fc85926bb3524d23461151bfa80f0994
D06 | line | T5\cl654_cl649_report_gate\GATE_CL649_REPORT_r2.md | 181 | contains "若论文显示成绩用的是带朝向头的配置，改用那套"
D07 | output | T5\cl665_third_model_142_checks_and_ndpnet\NDPNet_CVPR2026_Hu_paper_pdftotext.txt | regex Given the predicted positions | exactly 1
D08 | output | T5\cl665_third_model_142_checks_and_ndpnet\NDPNet_CVPR2026_Hu_paper_pdftotext.txt | regex derive heading angles via position interpolation | exactly 1
D09 | output | T5\cl665_third_model_142_checks_and_ndpnet\NDPNet_CVPR2026_Hu_paper_pdftotext.txt | regex learning rate of 2e-4 | exactly 1
D10 | output | T5\cl665_third_model_142_checks_and_ndpnet\NDPNet_CVPR2026_Hu_paper_pdftotext.txt | regex epoch | exactly 0
D11 | output | T5\cl665_third_model_142_checks_and_ndpnet\NDPNet_CVPR2026_Hu_paper_pdftotext.txt | regex batch size | exactly 0
D12 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\README.md | 122 | contains "--head_ac"
D13 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\README.md | 120 | contains "--head_lr 0.1"
D14 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\predictors\NDPNet.py | 542 | contains "'--output_head', action='store_true'"
D15 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\predictors\NDPNet.py | 279 | contains "cls_loss + pose_l2_loss + head_l2_loss"
D16 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\losses\motion_consistency_loss.py | 82 | contains "head_cal = torch.atan2(motion_vector_2d[..., 1], motion_vector_2d[..., 0])"
D17 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\losses\motion_consistency_loss.py | 87 | contains "head_target = traj_refine_best[:, :loss_steps, output_dim + output_head]"
D18 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\losses\motion_consistency_loss.py | 78 | contains "original behavior"
D19 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\losses\motion_consistency_loss.py | 76 | contains "head_target = traj_refine_best[:, :loss_steps, output_dim]"
D20 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\README.md | 41 | contains "fixed WOMD outcomes at epoch 31"
D21 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\README.md | 48 | contains "0.5164 \| 1.0321 \| 0.1238 \| 0.4504"
D22 | output | T5\cl665_third_model_142_checks_and_ndpnet\NDPNet_CVPR2026_Hu_paper_pdftotext.txt | regex 1\.0319 and 0\.5160 | exactly 1
D23 | output | T5\cl665_third_model_142_checks_and_ndpnet\NDPNet_CVPR2026_Hu_paper_pdftotext.txt | regex competitive mAP6 of 0\.4335 | exactly 1
D24 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\README.md | 65 | contains "huggingface.co/Pahok/NDPNet"
D25 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\losses\motion_consistency_loss.py | 65 | contains "dt_theta = gt_head[:, :-1] - gt_head[:, 1:]"
D26 | sha | T5\cl666_cl665_delivery_gate\GATE_CL665_DELIVERY_r2.md | ac3cf2e936ef647eb5a04927312f21e98a6317046bef002c9f6e3bb4f96a74b0
D27 | sha | T5\cl667_cl665_revisions_and_two_dispatches\DISPATCH_CL667_FETCH_NDPNET_CHECKPOINT.md | b80af1de721c049d1429fdbd60dd4dea61e0a1ba40352717d3137065ca93c4d7
D28 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\transforms\target_builder.py | 42 | contains "self.num_future_steps, 4)"
D29 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\transforms\target_builder.py | 59 | contains "data['agent']['target'][..., 3] = wrap_angle(data['agent']['heading'][:, self.num_historical_steps:] -"
D30 | line | T5\cl665_third_model_142_checks_and_ndpnet\NDPNet_CVPR2026_Hu_paper_pdftotext.txt | 310 | contains "we introduce an agent-type mas"
D31 | line | T5\cl665_third_model_142_checks_and_ndpnet\NDPNet_CVPR2026_Hu_paper_pdftotext.txt | 550 | contains "followed by the official averaged metrics"
D32 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\losses\motion_consistency_loss.py | 64 | contains "gt_target[:, :loss_steps, -1]"
```
