# 本对话内的补查记录（主线总表（二），2026-12-23 晚）

用途：交付的检索日志里，范围 1（轨迹预测、运动预测与自动驾驶）有一部分检索式当时没有得到接口答复。下面是我在本对话里用自己的文献连接器补跑的几条，以及由此打开的几条记录。每一行都是连接器返回的内容，不是凭记忆写的；只看到题名的写“按题名”，只读到摘录的写“摘录”。

## 一　补跑的检索

| 序 | 工具与模式 | 检索式 | 返回 | 与本问题有关的内容 |
|---|---|---|---|---|
| 1 | OpenAlex，语义检索，2016 年起 | select neighbours versus correct the output of a frozen trajectory predictor | 共 50，取前 20 | 按题名没有成对比较。出现 Who are my neighbors?（doi:10.1145/3267851.3267875，闭源） |
| 2 | OpenAlex，语义检索 | neighbour selection for trajectory prediction compared with residual refinement of the predictor's outputs | 没有跑成 | 接口答复当日额度用尽；没有重试 |
| 3 | OpenAlex，语义检索 | where should side information enter a frozen driving planner or motion forecaster: as input or as a correction of its output | 没有跑成 | 同上 |
| 4 | OpenAlex，布尔关键词，题名与摘要，2018 年起 | ("trajectory prediction" OR "motion forecasting" OR "trajectory forecasting" OR "motion prediction") AND ("post-hoc" OR "post-processing" OR "test-time" OR "inference time") AND (frozen OR pretrained OR "without retraining" OR "plug-and-play") | 共 18，全部返回 | 按题名没有成对比较。其中 PAMR（arXiv:2612.09020）交付已读过，记为只有输出侧；PIRR（doi:10.1109/icus70319.2026.11800751）交付记录里没有；Peisen Yang 的另一条 Zenodo 记录（doi:10.5281/zenodo.23009640）交付记录里没有 |
| 5 | Lacuna，论文语义检索 | frozen trajectory predictor: selecting which agents to input versus post-hoc residual correction of the output using the same information | 15 | 按题名没有成对比较。出现 Interactive Adjustment（ICLR 2025，已在归档）、Bahari 2021（十三篇之一）、EARefiner（NeurIPS 2026 海报，OpenReview B68WLZ0xU0，交付记录里没有）、arXiv:2611.22998（交付已读，只有输出侧挑选） |
| 6 | Lacuna，论文语义检索 | plug-and-play post-hoc residual correction of a pretrained motion forecasting model without retraining | 15 | 按题名没有成对比较。出现 Forecast-PEFT（arXiv:2407.19564，交付记录里没有）、RetroMotion（arXiv:2505.20414，交付记录里没有）、Xie 等（arXiv:2512.22428，交付已读）、Feng 等（arXiv:2612.02303，交付已读） |
| 7 | Lacuna，论文语义检索 | model-aware neighbor or agent selection for a frozen motion forecaster under a context budget | 15 | 按题名没有在冻结预测器上做对象选择的工作；Peisen Yang 的两条 Zenodo 记录不在这个库里 |

## 二　由此打开的记录

- Forecast-PEFT（arXiv:2407.19564），Lacuna 摘录：主干的编码器和解码器冻结；“Comparison with different PEFT methods”一表把只调输出头（Multi-modal Decoder，minADE 0.905）、输入侧提示加输出头（VPT Shallow 0.852，VPT Deep 0.843）、LoRA（0.828，0.786）、IDPT（0.809）与自己的方法（0.696）并列。目的是比较参数高效微调方法，没有问“输入侧改动是否必要”。按交付的判定口径最多是 B 级（缺 c5）；输入侧是学出来的提示，不是对象选择。只读到摘录。
- EARefiner（OpenReview B68WLZ0xU0），Lacuna 摘录：Table 7 在固定的 PCHGCN 预测上比较几种细化器（不细化、MLP、标准扩散、流匹配、Diff-Refiner、EARefiner），都在输出侧，没有输入侧一臂。只读到摘录。
- OpenAlex 记录 W7214635493：Peisen Yang，单位 Tongji University，ORCID 0009-0006-0214-5301；题名 Selection Bias from Future-Dependent Target Eligibility in Motion-Forecasting Evaluation — Reproduction code；类型 software；发布日期 2026-09-28；doi:10.5281/zenodo.23009640。摘要说明它研究的是：构造预测目标时“未来轨迹必须完整可见”这条规则是否悄悄决定了评测人群，由此得到的基准风险与预测时刻人群的风险是否不同；数据为 inD 与 rounD；用倾向得分加权与双稳健估计做校正。与输入对象选择不是同一个问题，没有输入对输出的比较。
- OpenAlex 记录 W7221164681（由 doi:10.5281/zenodo.23266553 解析到，概念 DOI 为 10.5281/zenodo.23266552）：同一作者、同一 ORCID；题名 Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation；发布日期 2026-10-09；摘要与交付存档的页面一致。

## 三　这些条目在交付记录里有没有

在报告、合并记录 merged.json 和检索日志三处按编号或题名查找（设备上 grep 计数）：10.5281/zenodo.23009640 三处都是 0；EARefiner、RetroMotion、Forecast-PEFT、PIRR 三处都是 0；arXiv:2611.22998、arXiv:2612.02303、PAMR、Xie 等在 merged.json 里有，判定都是“没有输入侧一臂”或“两端都在输出侧”。

## 四　没有做的

- 32 条从未得到答复的范围 1 检索式，我只补了主题最近的 5 条；其余没有补。
- 上面各条命中只看了题名，除 Forecast-PEFT 与 EARefiner 外没有打开正文。
- 第 2、3 条因额度没有跑成。
