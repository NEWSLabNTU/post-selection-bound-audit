# 主张与新颖性差异（一页候选）

**DRAFT_NOT_APPROVED / NOT FROZEN / 2026-10-23**

## 本研究实际主张

在两个冻结预测模型、各自固定 K、预先限定的 history-only 策略族和训练预算下，于独立 confirmation 上量化：对含 no-op 的 exact local full-outside one-swap headroom `H`，开发阶段预选固定策略能兑现多少；以及该策略是否优于匹配其历史动作 gate 的均匀随机合法 swap。研究对象是**特定固定流程的局部机会回收审计**，不是所有 history-only 策略的能力极限，也不是一般性的预测效度检验。旧四检验的调整仍只是候选，本页不冻结新统计 family。

## 最近前作与准确差异

**Selective Social-Interaction via Individual Importance for Fast Human Trajectory Prediction** — Yota Urano, Hiromu Taketsugu, Norimichi Ukita（[PDF](https://arxiv.org/pdf/2506.18291)）。§3.3 p3 先训练 trajectory predictor，再训练 importance estimator，但冻结范围的全部细节并不充分，故不能声称本研究首次冻结预测器；§3.2、§4.1 用阈值形成可变人数输入。§5 Table 2 p4 对每个人逐一 mask，以真值选最佳**单删除** oracle，不是固定 K 下从截断外换入；Table 1 的 learned IE 平均误差未改善而 Table 2 oracle 更好，说明 oracle—actual gap 已有明确先例。论文报告 ADE/FDE/FLOPs，但未报告本项目式预选策略独立确认及 vehicle/date 依赖推断。

**Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction** — Daniel Jost et al.（[本次成功读取的未版本化 PDF](https://arxiv.org/pdf/2604.03463)）。本次读取 PDF 页边标注 `arXiv:2604.03463v2, 22 Oct 2026`，首页标 `IROS 2026`；abs/HTML 缓存仍显示 v1，本文不声称已由 IROS 官网或 DOI 独立核实。§III-A–C p3 用真值作 post-hoc ApproShapley、可变人数 Super 子集与 insertion；§IV–V pp4–7 覆盖多模型/数据、训练与推理 seeds，并在 Fig. 4–5 给出随机 attribution-agreement 对照；该随机对照不是匹配同一动作 gate 的随机 swap 效用。Table III 的计算子集至多 24 agents。论文没有本研究所设的 fixed-K 截断外 one-swap 完整账本，也未报告槽位/形变分解。不能泛称此前没有随机对照、冻结 checkpoint、多 seed、独立数据或成本分析。

## 新颖性判断与继续标准

值得继续的是一项**受限评估研究**，但目前新颖性尚不强，不能仅凭设计清单判定可发表。最可辩护的组合差异是：满预算下的截断外替换决策、局部完整动作账本，以及预选策略在独立 confirmation 上的回收与同 gate 随机优势审计。规模、预注册和成本主要提高证据质量，不各自构成方法创新；槽位/形变分解只是顺序依赖的次要诊断，不支持因果结论；`D` 不是噪声剥离，exact oracle 也不是无 hindsight。

推进后应产生超越“oracle 大、策略弱”这一已知 gap 的具体认识，例如：固定流程可靠显示 `D>0` 但回收率低于 1/2，从而界定定向选择存在而兑现仍受限；或高回收结果推翻原先的低回收假设。不能为得到低结果倒推设计。若最终只有大 `H` 与弱策略小 `U`，差异过薄，应重议主张，而不是用两个模型或更大数据包装。

## 能力与族边界

“充分训练”只表述为可审计地完成预定训练与能力检查：每个预算点使用完整 LR 日程，记录全部 seeds、故障、actual updates、训练/内部分组验证曲线，并运行预先定义的 history-only 可学习合成正控制；未达能力检查或曲线仍明显改善时须标为预算受限，末期差异不显著不证明饱和，正控制通过也不证明真实任务充分。学习型 donor 未纳入是显式策略族限制；具体能力阈值另行锁定，本页不编造。
