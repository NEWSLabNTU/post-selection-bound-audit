# CL649 补充 01：增加一项，核对 Beyond Accuracy 代码仓库里移植进 UniTraj 的两个模型

级别 1 - 写错的代价是漏掉一条工程量小得多的五模型路线，或误以为它可用；恢复途径是训练启动前的放行检查再核一次。
Action: read-only
写于 2026-11-27 11:34，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]。收件：正在执行三模型技术摸底派发 [C02] 的 Claude Code 会话。本文件不改动原派发的任何一条，只增加第 10 项；约束与原派发相同。输入：负责人已放入 refs 目录的论文原文 [C03]。写入目标与原派发相同。可能的花费：你的会话额度。

## 审查方从论文原文读到的四个事实（供你核对，不必重查；与你读到的不符就指出）

- 五个模型是 DeMo、ForecastMAE、Wayformer、AutoBot、MTR，全部在 UniTraj 框架内从头训练；公共数据接口的对象上限为 32 [C04][C05]。
- 训练轮数：DeMo 60、ForecastMAE 100、Wayformer 150、AutoBot 100、MTR 40 [C06]。
- 两个数据集上各有三颗种子：AV2 上每个架构三颗 [C07]，Waymo 上共 15 个检查点 [C08]。
- 删除的实现是把该对象的轨迹坐标置零并在每个时刻关掉有效标志 [C09]。

## 第 10 项

它的代码仓库（项目主页给出的那个）自述含一份基于 UniTraj 的代码，其中 DeMo 与 ForecastMAE 是“移植进 UniTraj”的。请查清并给出代码位置：

1. 仓库里是否确有这两个模型的模型代码、数据集类与配置；训练入口命令是什么。
2. 它所基于的 UniTraj 与我们所用提交之间的差别有多大（哪些公共文件被改动），这两个模型的代码能否原样放进我们的流水线。
3. 这两个模型按原派发 Q1 至 Q8 作答（Q9 的路线对它们即“直接采用这份移植”，请估工作量）。
4. ForecastMAE 的预训练阶段需要什么数据与多少轮；DeMo 对环境有无特殊依赖。

在汇总表里把 DeMo 与 ForecastMAE 各加一行。是否采用它们由负责人与审查方决定，你给事实与工作量。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl649_three_model_tech_survey\DISPATCH_CL649_THREE_MODEL_TECH_SURVEY.md | 77404f5f2ee6085c3138213a5b32621ab8f6584bd30855fe6b794c4b7a3ac4ba
C03 | sha | T5\cl649_three_model_tech_survey\refs\1016_Beyond_Accuracy_Auditing_.pdf | 02d5096d44c0589e0c682f934817737369d5dbbd28ae4cab4bfcbc28c1d48b03
C04 | output | T5\cl649_three_model_tech_survey\refs\ba_pdftotext_layout.txt | regex All five models are trained from scratch within the UniTraj framework | exactly 1
C05 | output | T5\cl649_three_model_tech_survey\refs\ba_pdftotext_layout.txt | regex max_num_agents = 32 | exactly 1
C06 | output | T5\cl649_three_model_tech_survey\refs\ba_pdftotext_layout.txt | regex MTR +256 +6/6 +8 +1×10−4 +256 +40 | exactly 1
C07 | output | T5\cl649_three_model_tech_survey\refs\ba_pdftotext_layout.txt | regex we retrain each of the five architectures with three seeds | exactly 1
C08 | output | T5\cl649_three_model_tech_survey\refs\ba_pdftotext_layout.txt | regex giving 15 Waymo | exactly 1
C09 | output | T5\cl649_three_model_tech_survey\refs\ba_pdftotext_layout.txt | regex turning off its valid flag at every timestep | exactly 1
```
