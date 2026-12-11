# Headroom 顺序效度：证据、反例与未定技术 v0.1

状态：`DRAFT_NOT_APPROVED`。本文件是候选修订的审计依据，不修改冻结协议，不授权读取 confirmation 收益或执行服务器任务。

## A. 正式协议锚点

- v1.2 SHA256：`9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583`。
  - 10–18：研究范围是 fixed-K full-outside oracle headroom、无未来真值策略兑现及成本；signed-response 是待证伪候选，不预设有效。
  - 164–175：`A_all` 为 K 个 inside 槽位与 `max(N−K,0)` 个 outside agent 的全部 one-swap；每窗最多一次 swap 或弃权。
  - 194–198：保存随机 swap、`H_cv`、`G_direct`、signed-response；`B*` 从 `{S0,R_swap,H_cv,G_direct}` 选定。
  - 204–210：`D_w(a)=J_w(S0)−J_w(a)`，`H_w=max(0,max_a D_w(a))`，`U_w=D_w(a_policy)`；`N≤K` 时 H、U 为0。
  - 225–231：窗口→recording均值→同日recording等权→vehicle-day等权；full 中 recording 多不增加日权。
  - 237–243：A 线 confirmation 内部 OOF；B 线在开发40天/146 recordings训练锁定后对243确认日仅评估。
  - 265–277：现有 H–U Spearman 是描述性；正式四参数是两模型下 signed-response 相对 S0/B* 的 utility 比较。
- STAT SHA256：`a7cbd8224031560805994ebc0d566ac164a5eb42b26d05e2a95c79493cfac2ca`。
  - 77–85：A线报告 H、U、U/H、日级 Spearman，但 H/U 共享 J0，相关不是独立预测效度；增量效度需另行问题和模型登记。
  - 93–110：B线动作在确认 oracle 标签产生前，仅凭历史输入封存；随后连接同一动作空间账本评分。
  - 123–175：现四项 family 不含 H 的预测效度参数；三 seed 不集成、不择优；H/U 零方差相关记 NA。
  - 179–185：结构 no-op 保留，无合格窗口日 NA；失败位置不得删除以缩小 family。

## B. 对照文献的有限用途

- [Selective Social-Interaction via Individual Importance](https://arxiv.org/html/2506.18291v1)，Tables 1–2：已有 agent 重要性选择、oracle/学习策略与成本比较；不能把“选择重要 agent”或“同时比较 oracle 与策略”写成本项目原创。
- [Super Agents and Confounders](https://arxiv.org/abs/2604.03463)：已有真值驱动 agent 归因、跨模型 oracle 子集与干预；本候选只登记项目内的 held-out 顺序问题，不把通用影响分析称为新统计方法。

未核实的新文献不得补入。Spearman、midrank、多重校正和分层重抽样均是现成方法，本候选没有证明新的统计定理。

## C. 代数反例（项目内推导）

以下均令 `H∈{1,2}`，四个 legal swap 与单独结构 no-op 并存；no-op 不进入有合法动作时的随机 PMF。

1. **原始 U 有顺序、机会校正 D 无顺序。** legal gains 为 `{H,H/4,−H/4,0}`，策略总选 `H/4`。均匀 `R_swap=H/4`，故 `U=H/4` 随 H 增长，而 `D=U−R_swap=0`。若以 D 替代 U，会抹掉主命题。
2. **原始 U 无顺序、D 产生顺序。** legal gains 为 `{H,0.5,1.5−1.4H,0}`，策略总选 `0.5`。均匀 `R_swap=0.5−0.1H`，故 `U` 恒定，而 `D=0.1H` 随 H 增长。D 的相关不能证明原始策略收益可排序。
3. **族平均掩盖成员伤害。** `U_1=0.8H`、`U_2=−0.4H`，族平均为 `0.2H`。平均呈正相关仍掩盖第二策略随 H 增大的伤害，因此六项必须逐成员报告。

这些反例只证明 U、D、族平均回答不同问题；不证明哪一种推断程序具有正确覆盖率。

## D. no-op、机会集与替代解释

- 主总体保留结构 no-op，可回答登记的全部监督合格窗口/日上的关联；合法-swap敏感性回答不同人口，必须重做完整层级聚合并报告覆盖率。
- H 与 U 共享 S0；H 又随可用动作数、基础难度和预测器敏感性变化。`H–R_swap`、`H–D`、基础损失和动作数分层只能显露替代解释，不能自动消除耦合。
- 正相关可能完全由更大机会集或更大误差尺度产生，也不保证 U 为正、超过 S0/B*、达到1%，或值得部署。utility 分布和成本仍须单独报告。

## E. 依赖结构与尚未锁定的推断

当前登记摘要为 243 vehicle-days、27 vehicles、86 dates；车辆×日期图连通分量规模为 150/92/1。该结构表明按日近似独立并非自动成立。以车辆×日期为重抽/聚类单位、图分量方法或仅作有限集合描述，均只是候选；需结合允许的元数据布局模拟和预先失败规则另审，不能承诺普通 bootstrap 自动可靠。

六个主相关参数可选同时区间或 Holm 校正，但须先明确：估计量、城市权重、零方差/稀疏城市退化、聚类单位、六主与四次要的 family 层级及失败时用语。confirmation 前未锁定则不得给总体确认性结论；可继续报告预登记有限 confirmation 集的描述性完整画像。

## F. 最小正控与停止规则

- oracle 动作回放：验证动作身份、mask、评分及账本连接，无权证明历史策略可学。
- 历史可学线索正控：需在开发数据上预先指定一个方向明确的历史信号及固定训练预算曲线；若失败，优先诊断实现或容量。
- 达到预定预算即停止；不得依据 confirmation 收益扩特征、换层、挑 seed、改 PMF 或追加“更容易成功”的策略。

