# 固定 Agent 预算研究：两个补充诊断的冻结设计

版本：1.0；日期：2026-10-03。设计和原始结果已知之后的补充探索，不是预注册的新确认实验。

## 共同问题与输入

整体 Top-5% 迁移没有可靠复现以后，仍需要弄清：源模型的好动作在目标模型上，是否至少保留了换出侧、换入侧或具体配对的结构？研究对象是冻结模型对固定预算替换的响应，不是物理 agent 价值。

两个实验共用三个冻结模型：SkillFormer v3、SkillFormer v2、直接 Wayformer。源模型只使用 v3，两个目标分别报告并作同场景配对。直接模型保持已核验的共同19行输入、评分 Top-1 ego XY ADE口径。

新面板：NuPlan-Val-v1.1，100场景/100独立父日志，每模型33624个完整 r=1 动作。旧面板：NuPlan-mini-v1.1，50场景/40父日志，每模型23094个动作。新旧分开计算，不合并成150场景，不按结果筛除场景。新100的这些补充指标已属于后续探索。

固定 K=18邻车，加 ego 一行；历史20步、目标30步。候选范围沿用原完整 eligible pool，包括原 first-seen cap100；不临时增加候选。

场景 s 的基线集合为 S0，换出 o 属于 S0，换入 i 属于其余候选。定义

\[
D_{m,s}(o,i)=J_{m,s}(S_0)-J_{m,s}(S_0\setminus\{o\}\cup\{i\}),\qquad
M_s=K(N_s-K).
\]

J 为单轨迹/原生最高评分轨迹的 ego XY ADE（m），不是 minADE@6。所有矩阵按 track token 对齐后才比较。

仅按源 v3 的 D 选择

\[
q_s=\max\{1,\lceil0.05M_s\rceil\},\qquad
\mathcal T_{A,s}=\operatorname{Top}_{q_s}\{D_{A,s}(o,i)\}.
\]

完整非 no-op shell 中选取，不要求源 gain 为正，不让目标参与选择。精确 ties 按原 outgoing rank、incoming rank稳定排序。U是均匀选择这组动作中一个动作的期望收益，不是将全部动作同时应用。

## 实验一：固定侧条件随机对照

### 目的

已有 U 与全部随机 R 只能看整体策略。条件对照用于进一步区分源模型对换入和换出对象的选择，是否超出固定另一侧之后的随机选择。它并不直接验证部署时能识别哪个动作。

### 方式与公式

设 L=N−K，对每个目标 B：

\[
U_s=\frac1{q_s}\sum_{(o,i)\in\mathcal T_{A,s}}D_{B,s}(o,i),\quad
R_s=\frac1{KL}\sum_{o,i}D_{B,s}(o,i),\quad E_s=U_s-R_s.
\]

固定换出，随机换入：

\[
R_{\mathrm{fixed\ out},s}=\frac1{q_s}\sum_{(o,i)\in\mathcal T_{A,s}}
\frac1L\sum_{i'}D_{B,s}(o,i'),\quad
E_{\mathrm{fixed\ out},s}=U_s-R_{\mathrm{fixed\ out},s}.
\]

这一优势检验换入对象的选择。固定换入，随机换出：

\[
R_{\mathrm{fixed\ in},s}=\frac1{q_s}\sum_{(o,i)\in\mathcal T_{A,s}}
\frac1K\sum_{o'}D_{B,s}(o',i),\quad
E_{\mathrm{fixed\ in},s}=U_s-R_{\mathrm{fixed\ in},s}.
\]

这一优势检验换出对象的选择。精确平均包括原动作，因为它仍属于合法随机动作域。保留 Top-5% 集合里的换出/换入频次，不先去重对象再平均；不使用 Monte Carlo 抽样。

### 结果输出

每场景输出 U、R、E、两个条件随机均值、两个条件优势，以及它们除以目标自身 baseline ADE的比值。总体报告场景等权均值、描述性95%区间、有效场景/父日志分母；两个目标的归一化指标差使用同场景配对。

### 验证与限制

正条件优势表示相对于该条件随机参考有平均优势；不等于实际 U>0，更不等于可部署 selector。区间跨零不证明效应为零。两个条件优势都含配对残差，不能相加作为独立贡献。

## 实验二：平衡矩阵的换出、换入与配对残差

### 目的

检验 swap 响应的变异主要来自哪一侧、源/目标哪一部分有关联，以及源 Top-5% 的目标额外收益由哪些统计分量构成。它不把 r=1 里的配对残差等同 r=2 的额外 headroom。

### 方式与公式

每场景、每个模型分别分解：

\[
\mu=\frac1{KL}\sum_{o,i}D(o,i),\quad
a(o)=\frac1L\sum_iD(o,i)-\mu,\quad
b(i)=\frac1K\sum_oD(o,i)-\mu,
\]

\[
h(o,i)=D(o,i)-\mu-a(o)-b(i),\qquad
D=\mu+a+b+h.
\]

全矩阵的换出/换入每个组合都已经枚举，平衡域下各分量正交。定义中心化总变异：

\[
V=\frac1{KL}\sum_{o,i}(D(o,i)-\mu)^2,
\]

\[
V_{\rm out}=\frac1K\sum_oa(o)^2,\quad
V_{\rm in}=\frac1L\sum_ib(i)^2,\quad
V_{\rm pair}=\frac1{KL}\sum_{o,i}h(o,i)^2,
\quad V=V_{\rm out}+V_{\rm in}+V_{\rm pair}.
\]

报告每场景的 V分量、RMS和 V分量/V；总体取逐场景份额的等权均值，不报告合并所有矩阵的份额作为同一指标。

对于实验一的同一源动作集合，在目标上定义

\[
A_s=\overline{a_B(o)}_{\mathcal T},\quad
B_s=\overline{b_B(i)}_{\mathcal T},\quad
H_s=\overline{h_B(o,i)}_{\mathcal T}.
\]

有以下精确恒等式：

\[
E_s=A_s+B_s+H_s,\quad
E_{\mathrm{fixed\ out},s}=B_s+H_s,\quad
E_{\mathrm{fixed\ in},s}=A_s+H_s.
\]

这些 selected-set lifts可以相加；区间端点不能直接相加，需要用同一bootstrap抽样重新计算组合。

### 跨模型关联

保持原全部动作 Spearman，另外报告对应 outgoing向量、incoming向量和residual矩阵的Spearman/Pearson。它们的相关系数不能相加去解释原Spearman。

辅助定义完整矩阵 Pearson 的协方差贡献。令目标/源中心化变异为 V_B、V_A：

\[
c_{\rm out}=\frac{\frac1K\sum_oa_A(o)a_B(o)}{\sqrt{V_AV_B}},\quad
c_{\rm in}=\frac{\frac1L\sum_ib_A(i)b_B(i)}{\sqrt{V_AV_B}},\quad
c_{\rm pair}=\frac{\frac1{KL}\sum_{o,i}h_A(o,i)h_B(o,i)}{\sqrt{V_AV_B}}.
\]

\[
\operatorname{Pearson}(D_A,D_B)=c_{\rm out}+c_{\rm in}+c_{\rm pair}.
\]

该恒等式在代码里逐场景核验。贡献可能为负，不是百分比；它解释的是新增Pearson口径，不是之前的Spearman结果。

### 验证与限制

统计残差不是因果交互、非因果 agent或skill-latent机制。低残差份额只描述该完整 r=1 矩阵接近两侧可加，不能推出多次替换也可加；也不能推出selector易学或跨模型稳定。组件排序关联与Top-5%实际收益是不同对象，可能出现不同结果。

## 共同统计、退化域与输入核验

- 原bootstrap 2000次、父日志整组有放回抽样；同一组抽样用于两个目标和配对差；旧面板保留组内全部场景和抽样 multiplicity；总体场景等权。
- 新100直接复用原 `bootstrap_plan.json` 并核对 seed/抽样矩阵；复算原8个指标的均值/区间及改善、恶化、tie计数，任何不一致停止。旧50用原panel seed，严格核验P1/P2源v3的一致性，矩阵token、源Top-5%集合必须对应。
- 所有区间是固定checkpoint、固定观察面板的未校正多重比较描述区间，不包训练随机性；不从多指标中挑显著项重写中心结论。
- baseline≤10^-5 m仅使归一化指标NA，保留绝对指标；全常量/组件RMS≤10^-12 m相关为NA。10^-12是代数常量门槛，不是推理噪声界。
- 每组件RMS≤10^-5 m另外标记并计数，辅助识别绝对量很小的组件；不按此删除场景。
- N=19时L=1，incoming和residual结构性为零，相关NA；固定换出优势结构性为零，绝对对照仍保留。新面板有4个此类场景，incoming/residual相关有效分母为96，完整关联/对照为100。
- 只读：核验panel、pool和metadata签名/哈希、run provenance、完整gain NPZ、轨迹token、G1/argmax和repeat audit、replay gate及原主结果；不读DB未来来构造新特征、不加载权重、不训练。
- 输出必须是新目录，禁止覆盖原确认文件；最后一个完成文件为 `summary.json`。

## 代码与证据范围

`statistics.py`：精确对照、矩阵分解、相关及重构；`inputs.py` 和 `_legacy/`：原结果的只读审计；`analysis.py`：聚合、原指标复现、表格；`graphics.py`：两幅原生SVG；`__main__.py`：命令行。仅需要Python≥3.9和NumPy；无PyTorch/GPU依赖。

两个小实验已经能用已上传的确认结果包完成。它们增加的是解释证据，不消除原评估的数据/模型范围局限，不代表已经确定论文路线。
