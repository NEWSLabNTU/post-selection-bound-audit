# 周末两项补充诊断：协议审阅

审阅对象：现有 confirmation_experiment_v1 与 transfer_structure_v1 的 analysis.py / statistics.py / result_checks.py。以下是新增、看过既有结果后的诊断分析，不能称为再次独立确认、预注册或对原确认结果的因果解释。

## 共同协议

- 旧 50 场景 / 40 个 parent recordings 与新 100 场景 / 100 个独立 parent recordings 分别报告，不合并、不开 outcome-based 子面板。
- 源固定 SkillFormer v3；目标固定 v2 与 direct Wayformer。新面板只做这两个现有方向，不临时增加反向方向。
- 每个场景完整 K×L gain matrix，K=18，L=N−K；gain D(o,i)=baseline ADE−swap ADE。严格按 token 对齐相同动作域，保持共同 19 行输入与单轨迹/原生最高分 ego XY ADE 合同。
- 源 Top-5% 保留全部非 no-op shell、ceil(0.05 K L)、目标盲、原有 canonical row-major 精确平局规则；不改为 positive-only、不扫百分比、不按目标再次筛动作。
- 每场景等权；禁止 pooled-swap 权重。bootstrap 以 parent recording 为单位保留簇内场景和抽样重数，2000 次，两个目标共享抽样计划。旧面板优先复用其既有 bootstrap_plan；新面板复用新 confirmation bootstrap_plan。旧、新分别抽样。
- 主量保留 m，补充每场景除以该目标 baseline ADE；baseline≤原协议 epsilon 只使归一化项 NA，保留原始数据。两目标差仅在同一有效场景交集上先作逐场景差，再 bootstrap。
- 有效场景数、有效录制日志数、空 bootstrap draws、结构退化、数值退化、Top-5% 恰为一个动作及边界平局拆分数量均需保留。区间为描述性固定 checkpoint 区间，不含训练随机性、不作 agent 或 swap-level 独立抽样。

## 实验 1：固定一侧的条件随机对照

令源 Top-5% 动作集为 T；目标矩阵 B。每场景：

- U=mean_{(o,i)∈T} B(o,i)，R=mean B，E=U−R（完全复现已有主要量）。
- R_out=mean_{(o,i)∈T} mean_{i'} B(o,i')：固定每个源动作的换出对象，均匀遍历全部 eligible 换入对象。
- R_in=mean_{(o,i)∈T} mean_{o'} B(o',i)：固定每个源动作的换入对象，均匀遍历全部原 Top-K 换出对象。
- E_out=U−R_out 检验 **换入对象选择** 相对同一换出对象的平均效果；E_in=U−R_in 检验 **换出对象选择** 相对同一换入对象的平均效果。命名必须明确“固定哪侧”与“检验哪侧”。

精确均匀对照包括原动作本身，这是原 shell 上条件均匀分布的期望，不用随机 Monte Carlo、不做 leave-one-out 对照或 no-op。Top 集中同一 o / i 出现多次时，按动作出现次数加权，而不是对 distinct token 再均匀。这正对应从源 Top-5% 均匀选一个动作的原 U estimand。

E_out 与 E_in 不可相加当成总归因：二者共享配对残差。配合实验 2 的 a,b,h，可另给精确恒等式 E=mean_T a+mean_T b+mean_T h；E_out=mean_T b+mean_T h，E_in=mean_T a+mean_T h。必须核验这些恒等式。优于条件随机与净优于原 Top-K baseline 分别解释。

L=1（N=19）时 R_out=U，E_out=0 是结构性退化，没有换入对象可选。必须记为 structurally_degenerate，禁止用此零值声称换入信号不存在。主描述性均值可保留全部场景以对应原协议，同时预先固定 L≥2 的辅助展示；不可按 gain / CI 再选子组。

## 实验 2：平衡矩阵的统计变异分解

每个模型每个场景独立分解：

μ=mean D；a_o=rowmean_o−μ；b_i=colmean_i−μ；h_oi=D_oi−μ−a_o−b_i。

完整矩阵且每个动作等权，四项精确重构，sum a=sum b=0，h 每行 / 列均值为 0。中心化平方和：

SS_total=sum(D−μ)^2；SS_out=L sum a²；SS_in=K sum b²；SS_res=sum h²；SS_total=SS_out+SS_in+SS_res。

报告各场景 F_c=SS_c/SS_total 的等权均值、分布与描述性 parent bootstrap 区间；同时报告矩阵总体中心化 RMS，避免只有比例却不知道绝对扰动量。μ 是随机 swap 的平均收益，不纳入变异份额，但单独保留。

跨模型同一场景的 a 以 K 个原 Top-K tokens 对齐、b 以 L 个 eligible outside tokens 对齐、h 以完整动作 token 双轴对齐。推荐每部分 Pearson 作为幅度结构一致性，Spearman 作为次要排序描述。不能把三个部分 Spearman 相加来解释已有全矩阵 Spearman。

若要“全矩阵相关性来自哪部分”的精确分解，可另外定义全矩阵 Pearson r（明确区别原 rho/Spearman）：

cov_out=L sum a_A a_B；cov_in=K sum b_A b_B；cov_res=sum h_A h_B。

C_c=cov_c / sqrt(SS_total,A SS_total,B)；r_full=C_out+C_in+C_res。

各 C 可以有正负，不能叫方差占比，负 C 不是计算错误。亦可核验 C_c=r_c sqrt(F_c,A F_c,B)，但退化时不要 NaN×0；直接 covariance 计算最稳妥。该恒等式只对全矩阵 Pearson 成立，不对 Spearman 成立。

常量完整矩阵：SS_total=0，所有 F 与全矩阵相关 NA，不强置 0。常量 / 近数值零的某一部分：该部分相关 NA，SS 份额可以 0，covariance contribution 可以 0；有效场景数需区别。L=1 则 b=h=0，只有 a 可变，F_out=1（如总变异非零）；列 / 残差相关 NA。不要把浮点残差 tiny values 的 Spearman 放进汇总。使用 float64 和固定机器舍入阈值 / 能量审计，数值阈值不要偷偷等同于用于描述 ADE 改善的 1e−5 决策阈值。

## 可支持的解释和边界

- 条件对照与组件统计一致性可定位现有弱关联保留在哪一侧 / 哪类配对响应；无法给出模型无关真实 agent value 或 skill latent 因果机制。
- h 叫配对残差 / additive main effects 未解释的变异，不能叫真实交互、因果协同或证明 r=2 非加性。
- 新旧差异同时涉及日志组成、N/L 分布和 baseline 分布；不能用这些补充诊断单独解释迁移复现失败的原因。
- 全矩阵组件关联是对不同模型响应模式的描述；保留的关联不等于部署信息可得，更不等于实用 selector 收益。
- 不报告“显著 / 非显著之间的差”为两个目标差异；配对差 CI 才检验该比较。对多组件、多指标统一说明探索性，不从众多区间挑一条正值做主要发现。

## 实现验收重点

1. 原 U/E/rho 与既有 CSV/summary 逐场景一致；源 Top5 membership 与既有 selected_top5_actions.csv 精确一致。
2. 旧 / 新表分别核验记录数、K/L、所有矩阵 hashes / tokens / frozen baseline，不重新加载 checkpoint。
3. synthetic additive-only / residual-only / constant / L=1 fixtures 验证重构、SS 正交与 Top5 attribution 恒等式。
4. 成对相关性均在共享有效场景交集 bootstrap，输出 excluded reasons；新旧不池化。
5. 产物写入新目录，不改原输出或推理 code/bindings，避免触发原 code fingerprint 锁或破坏已完成确认。
