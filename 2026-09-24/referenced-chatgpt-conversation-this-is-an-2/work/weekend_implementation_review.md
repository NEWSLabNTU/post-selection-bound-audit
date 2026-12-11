# swap_followup_v1 独立实现审阅

审阅统计、分析、输入核验与 SVG 输出模块。没有修改实现。

## 已核对正确

- 条件均匀对照包括原动作，且按源 Top-5% 的每个动作频次加权；没有对 distinct outgoing / incoming 再平均。固定换出优势检验 incoming，固定换入优势检验 outgoing，代码与描述一致。
- selected row / column / residual lifts 精确重构 E；两个条件优势分别重构为 incoming+residual 和 outgoing+residual。
- 变异 energy 使用矩阵均方而不是平方和，row / col 均方恰好对应重复到平衡矩阵后的贡献：均方可以直接相加，fractions 正确。
- covariance 对 row / col 向量取均值与平衡矩阵上的均值协方差相等；三项贡献精确重构全矩阵 Pearson。没有错把 Spearman 拆分。
- L=1 时 incoming 和 residual 强制结构零，其相关性 NA；full / outgoing 仍保持。常量全矩阵的 fractions NA，全矩阵 Pearson NA；constant parts 的 rank association NA。
- bootstrap 的每场景等权均值、parent recording 重采样、簇内场景重数和两个目标共享 draws 正确。paired_rows 在同一有效场景交集作差，NA不会变成0。
- 输入包含 panel/pool/token轴、完整shell、manifest/adapter合同、replay gate、fresh exact result、gain hash、原主统计均值及区间回算，没有模型加载或新推理。
- 80 个随机 synthetic 矩阵（18×1、18×2、18×70、1×4）以及常量案例独立执行通过。条件恒等式及 Pearson 重构最大误差为 2.220446049250313e−16；20 个 L=1 案例的 incoming / residual Spearman 均 NA，fixed-out E 均精确为 0。
- residual matrix 内相关 / 重复单元只是同一场景统计量的构成，代码没有把这些 cell 当独立样本 bootstrap，因此不存在把重复残差伪作额外独立样本的推断错误。

## 需要修复的审计缺口

check_original 只遍历 original_summary['directions']，但不检查两个方向是否齐全。若该字典为空或缺一个方向，会跳过对应方向的核验，随后仍标记 original_main_means_intervals_counts_recomputed=True。建议先要求方向键与 recomputed 严格相等，并要求每方向的 measures 键齐全。

这是 schema 完整性漏洞；现有实际实包两方向齐全，正常统计数值不受影响。

## 建议收紧的交付声明

- old_inputs 只核验旧完整矩阵和源 P1/P2 Top5 一致性，没有加载旧 structure summary / selected-actions CSV。因此 old 模式最后统一打印 “Original results reproduced” 表述比实际检查强。改为“原完整矩阵及源Top5协议已核验”；如果确实要声明旧表复现，再显式比较旧表。
- summary.json 的 status=complete 当前在 report 与 SVG 创建之前写入。绘图失败会留下 complete。建议将 complete summary 最后发布。
- 当前 1e−12 m component RMS floor 是浮点代数退化规则，不等于模型推理误差或可用信号阈值。整体 span flag 不覆盖单个微小分量。建议额外报告每分量 RMS≤1e−5 m 的场景数（只做解释标记，不筛数据）；否则极小 residual 的排序关联可能看起来很强但绝对量很小。
- 可在辅助表预先固定 L≥2 口径；当前保留全部场景的 mean 适合复现原等场景协议，但部分 conditional / component 零是 N=19 的结构结果，不能当没有信号的经验发现。

## 非阻塞边界

先固定 post-result exploratory / descriptive 标注、全部指标和无调参协议。小分量相关、方差份额以及 conditional improvement 都不能被解释为真实 agent value、因果交互、latent机制或部署策略。两个目标的相关性单独置信区间差异不能代替代码已提供的 paired contrast。
