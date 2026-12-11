# SkillFormer Agent Selection / Relevance-Ranking 研究交接包

**整理日期：2026-10-07（UTC+8）｜状态截止：原对话最后一轮 BASE reproduction gate 代码设计**

**用途：**供无法读取原聊天记录的新 Work 会话继续核查代码、运行实验、分析结果与撰写研究材料。本文只包含与 candidate selection / relevance-ranking 主线有关的内容。

**来源：**原会话 ID 6ab3d51c-2f6c-83ee-a45d-1f376eddb5e9 的研究讨论、用户贴出的终端日志和代码，以及附件 README.md / DESIGN.md。已读取相关历史分页，排除交换、约谈、邮件及其他无关内容。本文的“已完成”指原记录中已贴出结果；本次整理没有登录服务器、重新训练或验证远端文件仍存在。

> **接手时首先记住：**已完成的最稳妥参照是 184D BCE2RankNet BASE，单 seed、5-fold、100 scenes 的 U=+0.008164 m。COVERAGE 只是有待确认的候选；最新 v3 独立分支代码、BASE reproduction gate 和 5-seed paired validation 均没有在原记录中出现完成结果。下一步先过 BASE gate，再运行完整 paired validation。

## 目录

1. 研究背景与问题定义
2. 公式、指标及评价协议
3. 实验时间线与全部已记录结果
4. 当前最佳方法与最新多 seed 代码设计
5. 失败尝试、已知陷阱与解释边界
6. 服务器、代码、工作目录与迁移
7. 下一步行动清单
8. 尚缺的材料与证据索引
9. 文献动机与贡献定位

---

## 1. 研究背景与问题定义

### 1.1 核心研究目标

SkillFormer 目前按历史空间距离选择有限数量的周边 agents。研究问题是：**在下游预测器和 candidate budget 固定的情况下，能否选到对 ego prediction 更有价值的 agents，兑现已经观察到的 oracle headroom？**

主线属于 agent relevance / interaction pruning / agent selection；当前实现是 **action-level supervised learning-to-rank**。其输出对象为合法的单次 replacement，而非直接对所有 agents 重新排序，也不是强化学习反复试错。

数据为 NuPlan-Val-v1.1 的已观察 Val100：100 scenes，来自100个父录制日志。当前面板已经反复用于探索、方法选择与消融；outer holdout 不参与某一次训练，不意味着这些场景在整个研究过程中仍是未观察测试集。

当前固定条件：

- 周边候选预算 K=18；ego 单独保留。旧讨论有“Top19”的说法，应区分包括 ego 的总数与18个可替换周边 agents。
- 下游 SkillFormer 来自 mini-only 训练，所用冻结模型 seed20261003。
- VAE 权重及 latent 归一化统计冻结。
- 允许最多一次 swap，或 no-op 保留原 Top18。
- 所有动作采用相同下游输入排序、mask、padding、特征与评价对象。
- 在 rank/feature 消融阶段，折内 motion predictors 及其已缓存预测也固定，只训练 scorer。
- Selector 用预测未来辅助选择；下游仍接收所选 agents 的真实历史，候选预测轨迹不会被当作真实未来塞给下游。

### 1.2 从旧 heuristic 到 model-conditioned oracle

最初的几何诊断曾用以下规则定义 outside “critical agent”：

\[
d_{\mathrm{future,min}}<10\mathrm{m},\quad
\Delta d>1\mathrm{m},\quad
d_{\mathrm{travel}}>5\mathrm{m}.
\]

问题：这仍是人工距离阈值，不能充分代表 downstream prediction utility。它只能作为旧诊断的 supporting evidence，不能当本研究的 oracle ground truth。

曾提出把 outside agent 直接加入 TopK、形成 K→K+1 的 insertion test；后来明确放弃其作为主要诊断，因为改变了 token 数、信息量与预算，无法单独归因于 selection quality。

最终收敛为：**完整 eligible candidate pool 内、固定 K、精确 r=1 单替换 oracle**。这里测的是 frozen model 下的 selection headroom，具有 model-conditioned、set-conditioned 性质，不能称模型无关的“真实 agent importance”。

### 1.3 Candidate pool 与排序约束

\[
\mathcal A_s=\{a_1,\dots,a_{N_s}\},\qquad
S_{0,s}=\operatorname{TopK}_{\mathrm{historical\ distance}}(\mathcal A_s).
\]

这里的 all-agent pool 是 **pre-TopK eligible candidate set**：沿用原 pipeline 的类型、历史可用性、特征有效性及其他非 TopK 过滤。它不是 raw scene 中未经处理的所有 actors，也不是下游无限预算输入。

改变 membership 后，重新按原 pipeline 的相同历史距离规则排序；tie-breaking、padding、mask 与索引规则一致。正式实验不能直接让 incoming 占据 outgoing 的原 token 槽位而省略原排序规则，除非已确认原实现就如此。

---

## 2. 公式、指标及评价协议

### 2.1 精确单替换与 gain matrix

对 outgoing \(o\in S_0\) 和 incoming \(i\in\mathcal A_s\setminus S_0\)：

\[
S_{o\to i}=S_0\setminus\{o\}\cup\{i\},\qquad |S_{o\to i}|=18,
\]

\[
D_s(o,i)=J_{0,s}-J_s(S_{o\to i}).
\]

D 为 \(18\times(N_s-18)\) 矩阵；正值表示下游误差减小。实际当前缓存与报告使用冻结模型的 **ego ADE，单位米**；不要把早期 spec 中作为备选的 NLL / minADE 自动当成当前 J。早期设计要求 search objective 的 evaluation target 在不同 subset 间固定，不能随 membership 改变监督对象。

\[
G_{1,s}=\max\left(0,\max_{o,i}D_s(o,i)\right).
\]

包含 no-op，因此 \(G_{1,s}\ge0\) 由搜索定义保证。G1 是完整1-swap邻域的 exact best headroom，**不是任意18-agent subset的全局最优**。使用未来 GT 计算 oracle/gain 是离线诊断及训练监督；不能在线调用它。

缓存动作按 outgoing-major、incoming-minor 顺序：

\[
a=oM+j,\qquad M=N_s-18.
\]

其中 \(o\in[0,17]\)、\(j\in[0,M-1]\)，incoming 在原池的索引为 \(18+j\)。Python 中 D.ravel() 默认 C-order 必须与 X 行顺序一致。

### 2.2 实际 selector 收益与 matched random

令 \(a_s\) 为 scorer 选出的动作：

\[
U_s=\begin{cases}
0,&a_s=\mathrm{noop},\\
D_s(a_s),&a_s\ne\mathrm{noop},
\end{cases}
\qquad J_{\mathrm{selected},s}=J_{0,s}-U_s.
\]

\[
\mu_{\mathrm{rand},s}
=\frac1{18(N_s-18)}\sum_{o,i}D_s(o,i),
\]

\[
E_s=U_s-\mathbf1_{\{a_s\ne\mathrm{noop}\}}\mu_{\mathrm{rand},s}.
\]

E 与 selector 的 swap/no-op 决策匹配；no-op 时 E=0。r=1 已完整枚举，所以随机参照是所有合法 swap 的精确均值，不需额外 Monte Carlo。

**U>0、E>0、优于 CV、优于旧 skill 是不同判据。**例如随机 swap 本身平均有害时，U可能负但E正；反之 U正但E负说明尚未胜过同场景均匀随机 replacement。

场景等权汇总：

\[
\bar U=\frac1n\sum_sU_s,\qquad
\bar E=\frac1n\sum_sE_s,
\]

\[
\mathrm{ADE\ improve}\%=100\frac{\bar U}{\bar J_0},
\qquad
\mathrm{Oracle\ capture}\%=100\frac{\bar U}{\bar G_1}.
\]

两者均是 **均值之比**，不是逐场景相对比例的平均。Capture 可为负；不能用它表示每个 scene 都兑现相同比例。

### 2.3 排序及风险指标

- **Beneficial chosen swaps：**实际执行 swap 的场景中 \(U_s>\epsilon\) 的比例；分母不含 no-op。当前 ranking脚本 \(\epsilon=10^{-5}\) m。
- **Improve / worsen / no-op：**原 v2 报告为场景计数；若新增数值阈值，应标明新定义，不能把改后计数冒充旧报告。
- **P10 / worst U：**所有评价 scenes 的10%分位及最差收益，包括 no-op。平均正值不保证尾部风险可接受。
- **NDCG@10：**当前脚本 relevance \(r_a=\max(D_s(a),0)\)，采用线性 gain：
  \[
  \operatorname{DCG}@10=\sum_{k=1}^{\min(10,A)}\frac{r_{\pi(k)}}{\log_2(k+1)}.
  \]
  NDCG=DCG/ideal DCG；若全部真实 gains≤0，该场景为 NaN并从平均分母排除。没有使用 \(2^r-1\)。
- **Oracle-best action rank percentile：**真实 argmax gain 动作在预测降序中的1-based rank / 动作数，越低越好。现有代码直接对 gain.argmax() 求 rank；若所有 gains≤0，依然给最佳 swap 排名，不等于 no-op 排名。tie 处理沿用 NumPy，需记录。
- **Predicted gain vs actual U Pearson r：**早期 regression诊断针对已选动作/场景报告的相关性；不等于全动作预测相关性。ranking logit 没有米的量纲，不应继续叫 predicted_gain_m。

### 2.4 Outside-agent 结构性诊断

\[
\bar D_{s,i}=\frac1K\sum_oD_s(o,i),\quad
\widetilde D_{s,i}=\operatorname{median}_oD_s(o,i),
\]

\[
P_{\mathrm{beneficial},s,i}
=\frac{\#\{o:D_s(o,i)>\epsilon\}}K,
\]

\[
P_{\mathrm{beneficial},s}
=\frac{\#\{(o,i):D_s(o,i)>\epsilon\}}{K(N_s-K)}.
\]

\(\max_oD_s(o,i)\)只作描述；受到搜索最大化的影响，不适合作为证明“真实价值”的主要推断量。

早期 spec 还提出数值容差与0 / 0.5% / 1% / 2%实用改善阈值敏感性；这是设计要求，原对话未提供全部最终统计结果。

### 2.5 划分、GT边界与统计边界

五个 outer folds：每折80父日志训练、20父日志评价。v2 motion每个 outer-train内部四折 cross-fit：60日志训练motion，为剩余20日志生成训练特征；最终在outer80日志拟合motion，为outer20评价日志生成test features。

必须同时保证：

1. outer父日志不重叠；motion、scorer及所有归一化/校准不能用outer-test。
2. scorer训练用的motion futures为inner out-of-fold预测，不能是该scene自己参与训练后得到的in-sample预测。
3. 任何feature只来自当前/过去观测及可部署预测。future GT、D、J0不进入online feature、阈值或动作决策。
4. 标签可用于训练loss，heldout gains仅用于最终评价；最好先落盘动作，再读gains计算U/E。
5. 新增feature均值/标准差只由当前outer-train拟合；不能先汇总100 scenes再归一化。

原 v2 bootstrap 为2000次，描述性CI条件于已拟合模型；最新 multi-seed方案为5000次scene bootstrap。训练集重叠、重训不确定性、面板反复开发与多重比较未由这些CI全部覆盖。

---

## 3. 实验时间线与全部已记录结果

### 3.1 2026-09：诊断设计收敛到 exact r=1

先从 heuristic future-critical recall 出发，随后排除 K→K+1 混淆，冻结下游并采用完整候选域的 exact 1-for-1 replacement。

截至v2最终核查：**100 scenes / 100 parents、33,624个原始 r1 actions** 已准备并复用；无须再次穷举。

已贴出的前60 scenes oracle参考：

| Outer fold | Mean G1 (m) | Baseline ego ADE (m) |
|---|---:|---:|
| 0 | +0.077976 | 0.404367 |
| 1 | +0.101054 | 0.580394 |
| 2 | +0.179372 | 0.573736 |
| 前60 scenes | +0.119468 | 0.519499 |

100-scene mean G1约 **0.10069 m**，可从已报告 BASE U/capture反推；这只是由四舍五入结果得到的近似，并非找到了原r1精确summary。当前100-scene baseline ADE约 **0.461213 m**，可从最终v2的ADE+U交叉复核，同样以已显示精度为准。

**诊断结论：**固定预算、单次替换仍有明显model-conditioned优化空间；learned selector只兑现其中一小部分。不能对G1直接做“是否大于0”的Wilcoxon显著性证明，因为no-op已纳入优化域，非负是搜索定义保证。

早期设计的后续扩展：

- r=2完整组合数量为 \(\binom K2\binom{m_s}2\)。算力允许才exact，否则明确approximate。
- rank≤40 cutoff仅供r≥2加速；r1必须full eligible pool。
- multi-swap cutoff敏感性比较40 / 60 / full；m_s以实际池和K计，不用固定猜值。
- r≥3可beam search；按实际评价subset预算B对比best-of-B random。
- 固定membership做ordering sanity check。
- structural permutation在scene内按 **outside-agent整列** 打乱features与D(:,i)对应，不能把所有action rows当独立样本打乱。
- rank-controlled分析可用scene×outgoing fixed effect：
  \[
  D_s(o,i)=\alpha_{s,o}+f(r_{s,i})+\beta^\top x_{s,i}+\varepsilon_{s,o,i}.
  \]
  不能同时无处理地塞入有代数依赖的历史距离、future min distance及二者difference。
- Poor/Range与pool size分层为convergent supporting evidence。

**状态：上述扩展有设计讨论，原记录没有足够最终日志证明全部已执行。不要列为完成实验。**

### 3.2 v1 / 坐标修正版 v1.1：控制方法

v2沿用已核验的v1.1 controls：history、CV、单车MLP skill selector。旧v1保留，不覆盖；v1.1是坐标修正后的有效参照。

当前ego anchor坐标以+Y朝前；ego当前body velocity需转换：

\[
v_{\mathrm{scene}}=(-v_y^{\mathrm{body}},v_x^{\mathrm{body}}).
\]

不能把ego历史纵向速度/加速度列当world vx/vy，也不能把candidate历史velocity scalar当vx。历史导数使用valid位置、航向与真实history_times，而不是被取整的时间列。

旧未修正v1数值不可与v1.1/v2直接合并作方法比较。

### 3.3 v2 context_skill + continuous gain regression

**目的：**补足共享历史、ego/context与候选交互，改善future prediction，然后以continuous downstream gain回归选swap；检查更好的前端是否能转化为更高ego utility。

**架构和输入：**

- 输入20历史帧，追加t0，形成21帧；当前不可见agent的追加帧被mask。
- 每帧19D，另有8D当前状态；局部坐标依各token当前航向。
- 位置/时间等使用固定物理尺度，LayerNorm，不对全100 scenes拟合统计。
- estimated acceleration/rotation压缩为asinh(a/5)、asinh(ω/2)，只由过去估计。
- ego为token0，所有N候选被编码，包括outside Top18。
- 共享因果1D卷积3层，hidden64，kernel3，dilation1/2/4；masked mean + last valid读出。
- 一层4-head interaction attention：候选读取ego以及最多8个当前可见其他agents，排除自己，邻域按当前距离构建。
- 64→32→8预测normalized latent，经同一个冻结VAE decoder输出30×2 future。
- 当前可见车辆采用skill prediction；其他类型/当前不可见按现有协议CV fallback。
- motion trainable参数82,088；冻结decoder参数25,916；v2 regression scorer参数6,465（来自实际smoke）。
- motion交互近邻预算8与下游预算K18不同。没有跨帧cache机制，也没有完整global scene encoder。

\[
h_i=T_\phi(H_i),\quad
c_i=A_\phi(h_i,\{h_j,r_{ij}\}_{j\in\mathcal N_i},h_{\mathrm{ego}}),
\]

\[
\hat z_i=\mu_z+\sigma_zg_\phi(h_i,c_i),\quad
\hat Y_i=D_{\mathrm{frozen}}(\hat z_i).
\]

只监督当前可见、完整30步future的vehicles：

\[
z_i^*=E_{\mathrm{VAE},\mu}(Y_i),
\]

\[
L_{\mathrm{motion}}
=\operatorname{MSE}\left(g_\phi,\frac{z_i^*-\mu_z}{\sigma_z}\right)
+2\operatorname{SmoothL1}(D_{\mathrm{frozen}}(\hat z_i),Y_i).
\]

VAE最初从ego轨迹训练，转移到candidate车辆是需要验证的假设；GT→VAE posterior mean重建ADE仅离线诊断，online不运行VAE encoder、不读取GT。

**训练：**motion seed20261005；AdamW lr0.001、weight_decay0.0001、FP32、clip5。最多600次optimizer updates，每次遍历全部拟合日志，4-scene微批梯度累积、场景等权、场景内车辆等权。600不是600个小batch。

每个60/80日志motion训练域内部80/20校准训练长度；每25更新记录，至少100更新后选calibration场景等权ADE，6次未改善停止，改善容差1e-5 m；选完预算重新初始化在完整60/80日志refit。共25个最终motion models，另有最多25次临时校准。

Regression scorer：184→32→16→1，100次full-batch更新，continuous gain target；阈值0。具体loss实现继承v1.1 learning.py的selector_fit；该函数完整源码未作为附件提供，不能仅凭“gain regression”自行猜成MSE或SmoothL1。

**早期读数为什么不能代表最终结论：**

| 评价范围 | Mean U | Mean E | ADE改善 | Capture | 其他 |
|---|---:|---:|---:|---:|---|
| fold0，20 scenes | +0.017171 | +0.020960 | +4.246% | +22.02% | 13改善/6变差/1 no-op；Pearson +0.2119 |
| fold1，20 scenes | -0.018326 | -0.015260 | -3.157% | -18.13% | worst -0.157364；Pearson +0.1289 |
| fold2，20 scenes | +0.005640 | -0.005603 | +0.983% | +3.14% | worst -0.133096；Pearson -0.0421 |
| folds0–2，60 scenes | +0.001495 | +0.000032 | +0.288% | +1.25% | 33/25/2；P10 -0.071526；Pearson +0.0415 |

前40 scenes曾报告selected predicted gain vs actual U Pearson +0.0914。它不是最终100-scene相关性；“r≈0.09”不能在论文中移用为全数据结论。

**2026-10-07最终100-scene结果：**

| 方法 | U(m)，95%描述CI | E(m) | Mean ego ADE(m) | ADE改善 | 改善/变差/no-op |
|---|---|---:|---:|---:|---|
| history | +0.000679 [-0.007115,+0.008189] | +0.001686 | 0.460534 | 0.147% | 52/47/1 |
| CV | +0.002253 [-0.010316,+0.014087] | +0.002910 | 0.458960 | 0.489% | 53/43/4 |
| skill（v1.1） | +0.002839 [-0.009557,+0.014327] | +0.003507 | 0.458375 | 0.615% | 56/41/3 |
| context_skill（v2） | +0.000684 [-0.011971,+0.012755] | +0.001536 | 0.460529 | 0.148% | 53/44/3 |

同场景paired difference：

| 差值 | Mean(m) | 95%描述CI(m) |
|---|---:|---|
| context_skill − history | +0.000004 | [-0.0102181531,+0.0105400256] |
| context_skill − CV | -0.001569 | [-0.0074863475,+0.0040356332] |
| context_skill − skill | -0.002155 | [-0.0071163906,+0.0026064161] |

**原生replay与完整warm pipeline P95：**

| N（计时代码的候选规模字段） | Baseline P95(ms) | Enhanced P95(ms) |
|---:|---:|---:|
| 19 | 13.653 | 46.585 |
| 34 | 16.762 | 62.452 |
| 88 | 18.913 | 121.230 |

100/100原生回放通过；33,624 actions / 5 outer folds complete；exit0。大场景超过100ms参考线；相对baseline额外P95≤10%的目标也没有达到。这里包含前端、传输、scorer、子集组装及下游，未包含数据库、感知、传感器；不能当部署端到端延迟保证。

**结论：**此完整v2增强方案没有稳定改善selection，耗时增加。失败结论针对该具体组合，不能据此证明所有skill-based selectors不可行。停止盲目加强regression前端，转向监督目标与relevance。

### 3.4 RankNet来源、动机与第一版60-scene试验

假设：downstream response高度非线性，预测精确“改善多少米”难；相对优劣与是否优于no-op可能更易学习。

直接复用v2的184D缓存，不重训motion、不加地图/V2X。先学action-level ranking，避免把incoming-only \(\max_oD(o,i)\)标签当绝对agent relevance而忽略outgoing影响。

第一版 run_rank_selector_v1.py，在第一台CPU读缓存，与v2并行探索。最初代码错误假定crossfit motion单独保存；实际训练特征已经直接在features/train/*.npz，修正为读X即可。

| 范围 | U(m) | E(m) | ADE改善 | Capture | Beneficial swaps | NDCG@10 | Oracle rank% |
|---|---:|---:|---:|---:|---:|---:|---:|
| fold0 | +0.004335 | +0.008124 | +1.072% | 5.56% | 57.9% | 0.3701 | 27.12 |
| fold1 | -0.004940 | -0.001156 | -0.851% | -4.89% | 50.0% | 0.2208 | 35.77 |
| fold2 | +0.013273 | +0.000717 | +2.313% | 7.40% | 57.9% | 0.2512 | 44.14 |
| 前60 | +0.004223 | +0.002562 | +0.813% | 3.53% | 55.2% | 0.2807 | 35.68 |

前60：32改善/26变差/2 no-op，median U +0.001145、P10 -0.035321、worst -0.134691。

该第一版与后续BCE_RANK消融的fold1/2结果不同，不能混为同一次实验。原记录认为随机流程差异有关；具体差异需对比实际脚本确认。尚未严格只改变loss：regression和ranking scorer隐藏维度也不同，故ranking优于v2不能完全归因于loss单因素。

### 3.5 第二台四方法3-fold ablation

固定：folds0–2、60 heldout scenes，SEED=20261006，每折seed+fold；184D LayerNorm→64→32→1，SiLU；AdamW lr1e-3、WD1e-4、100 full-batch updates、clip5；每scene每次抽512 pairs，NumPy default_rng(seed+fold)，EPS1e-5。

训练按scene平均loss，不把全部actions拼成一个action等权loss。

\[
b_a=\mathbf1_{\{D_a>0\}},\quad \mathcal V=\{a:|D_a|>\epsilon\},
\]

\[
L_{\mathrm{BCE}}
=\operatorname{mean}_{a\in\mathcal V}
\operatorname{BCEWithLogits}(q_a,b_a),
\]

\[
L_{\mathrm{Rank}}
=\operatorname{mean}_{|D_a-D_b|>\epsilon}
\operatorname{softplus}[-\operatorname{sign}(D_a-D_b)(q_a-q_b)].
\]

pairs仅在同scene内抽，允许重复/自身pair，接着过滤差值近0；不按gain幅度加权。

| 名称 | 原实现loss |
|---|---|
| BCE_ONLY | BCE |
| RANK_ONLY | Rank |
| BCE_RANK | BCE + Rank |
| BCE_RANK_NOOP | BCE + Rank + noop_loss，实际=2BCE+Rank |

原 noop_loss：
\[
L_{\mathrm{noop}}
=\operatorname{mean}_{a\in\mathcal V}
\operatorname{softplus}[-\operatorname{sign}(D_a)q_a].
\]

在同样valid mask、unweighted hard binary targets下，这与BCEWithLogits **完全相同**。因此旧名只是历史名称；后续统一称 **BCE2RankNet**，不能宣称实现了新的独立listwise/no-op ranking机制。

**3-fold逐折 U / E（米）：**

| 方法 | fold0 | fold1 | fold2 |
|---|---|---|---|
| BCE_ONLY | +0.005281 / +0.009070 | -0.003295 / +0.000489 | +0.003351 / -0.007893 |
| RANK_ONLY | +0.011124 / +0.014971 | +0.001324 / +0.005108 | +0.001225 / -0.010018 |
| BCE_RANK | +0.004335 / +0.008124 | +0.002181 / +0.005965 | +0.000013 / -0.011231 |
| BCE_RANK_NOOP | +0.009859 / +0.013648 | -0.005279 / -0.001494 | +0.010794 / -0.000450 |

| 方法 | Mean U | Mean E | ADE改善% | Capture% | Beneficial% | NDCG@10 | Oracle rank% | P10 U | Worst U |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BCE_ONLY | +0.0017786420 | +0.0005551778 | 0.3424 | 1.4888 | 52.5424 | 0.256976 | 36.4549 | -0.0249519 | -0.1346909 |
| RANK_ONLY | +0.0045576709 | +0.0033535291 | 0.8773 | 3.8150 | 61.6667 | 0.302366 | 36.8712 | -0.0291831 | -0.1346909 |
| BCE_RANK | +0.0021761542 | +0.0009526900 | 0.4189 | 1.8215 | 61.0169 | 0.279494 | 36.0131 | -0.0304033 | -0.1346909 |
| BCE_RANK_NOOP | +0.0051247910 | +0.0039013268 | 0.9865 | 4.2897 | 62.7119 | 0.266601 | 36.0593 | -0.0221481 | -0.1346909 |

**重要历史问题：**原3-fold evaluate对所有variants都使用score>0。RANK_ONLY的绝对0没有监督意义，故其3-fold no-op policy不可靠；这是历史读数，不能悄悄改写成修正后结果。该次实际60 scenes全swap（由61.6667%分母及后续相同前三折读数支持）；5-fold版本明确移除了此阈值。

### 3.6 5-fold / 100-scene ranking验证

先在第二台CPU复跑BCE_RANK前三折sanity，完全复现U=+0.0021761542、E=+0.0009526900。随后扩展五折；RANK_ONLY推理修正为永远执行最高分swap，BCE2RankNet仍以最高score>0才swap。

**逐折 U / E（米）：**

| 方法 | fold0 | fold1 | fold2 | fold3 | fold4 |
|---|---|---|---|---|---|
| BCE_RANK | +0.004335 / +0.008124 | +0.002181 / +0.005965 | +0.000013 / -0.011231 | +0.016329 / +0.017396 | -0.001466 / +0.005390 |
| RANK_ONLY | +0.011124 / +0.014971 | +0.001324 / +0.005108 | +0.001225 / -0.010018 | +0.013968 / +0.015815 | -0.001632 / +0.005224 |
| BCE2RankNet（旧NOOP） | +0.009859 / +0.013648 | -0.005279 / -0.001494 | +0.010794 / -0.000450 | +0.019691 / +0.020757 | +0.005756 / +0.012612 |

| 方法 | U(m) | E(m) | ADE改善% | Capture% | Beneficial% | NDCG | Oracle rank% | U正folds |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| BCE_RANK | +0.0042782246 | +0.0051286834 | 0.9276 | 4.2488 | 60.2041 | 0.267175 | 42.6772 | 4/5 |
| RANK_ONLY | +0.00520 | +0.00622 | 1.13 | 5.17 | 58.0 | 0.274 | 43.5 | 4/5 |
| BCE2RankNet | +0.008164（后续BASE日志精度） | +0.009015 | 1.770 | 8.11 | 61.2 | 0.263 | 42.7 | 4/5 |

BCE_RANK：P10=-0.0326689981 m，worst=-0.1621572971 m。
BCE_ONLY完整5-fold结果未在原记录中提供；不能补造。RANK_ONLY/BCE2RankNet的精确未四舍五入summary和完整P10/worst也未贴出，应回服务器读逐scene原始结果。

**结论：**BCE2RankNet为当前最合适的主参照，RANK_ONLY为纯排序baseline。收益仍很小，capture只有8.11%；4/5折正不等于统计显著或跨seed稳定。NDCG更高未必U更高，本轮BCE2RankNet的NDCG低于RANK_ONLY但实际utility更高。

### 3.7 future-conflict feature ablation

**动机：**固定BCE2RankNet，先看future-conflict摘要能否改善relevance，再进入set-conditioned设计。结合nuPlan已有缓存，未新增地图、车道或交通灯。

源码核查确认原184D已经含history/current/context及future geometry；最初笼统提议的relative position/velocity/heading等并非新信息，实际未作为新feature重复添加。

每agent已有16D future descriptor：
\[
F_i=[d_i(t_1{:}t_6),\ d_{0,i}-d_i(t_1{:}t_6),\
\min_td_i(t),\ t_{\arg\min d},\ \max_t(d_0-d),\ \mathrm{lateral}_{\mathrm{final}}],
\]
其中sample indices=[4,9,14,19,24,29]，未来30步、10Hz，sample times约0.5,1,1.5,2,2.5,3s，以PROTOCOL为准；ego参考是修正坐标后的CV轨迹。

实际新增三组：

- **RATE，agent3D/action12D：**closing \(-\Delta d/\Delta t\) 的max、正closing截断后的mean、最后区间closing。这里是距离变化率，单位m/s，不是TTC。
- **EXPOSURE，agent4D/action16D：**六个samples中d<5/10/20m的比例，及mean[1/(1+d)]。这是离散sample比例，不是精确连续暴露时长。
- **SHAPE，agent4D/action16D：**approach=d_first−d_min，recovery=d_last−d_min，min(approach,recovery)，ptp(d)。
- **ALL，agent11D/action44D：**上述合并。

action extra均拼接outgoing、incoming、incoming−outgoing、absolute difference；标准化只用outer-train。总输入BASE184、RATE196、EXPOSURE200、SHAPE200、ALL228D，采用LayerNorm(totalD)→64→32→1。

**结果，逐折 U / E（米）：**

| 方法 | fold0 | fold1 | fold2 | fold3 | fold4 |
|---|---|---|---|---|---|
| BASE | +0.009859 / +0.013648 | -0.005279 / -0.001494 | +0.010794 / -0.000450 | +0.019691 / +0.020757 | +0.005756 / +0.012612 |
| RATE | +0.006625 / +0.010414 | +0.005412 / +0.009196 | +0.016204 / +0.004960 | +0.018179 / +0.019246 | -0.009947 / -0.003091 |
| EXPOSURE | +0.005240 / +0.009029 | -0.009693 / -0.005908 | +0.004376 / -0.006867 | +0.009967 / +0.011034 | -0.008132 / -0.001276 |
| SHAPE | +0.002812 / +0.006601 | +0.002618 / +0.006403 | +0.009981 / -0.001263 | +0.012906 / +0.013973 | -0.008231 / -0.001376 |
| ALL | +0.003448 / +0.007237 | -0.000208 / +0.003576 | +0.005828 / -0.005416 | +0.016924 / +0.017991 | -0.004420 / +0.002436 |

| 方法 | Mean U | Mean E | ADE改善% | Capture% | Beneficial% |
|---|---:|---:|---:|---:|---:|
| BASE | +0.008164 | +0.009015 | 1.770 | 8.11 | 61.2 |
| RATE | +0.007295 | +0.008145 | 1.582 | 7.24 | 60.2 |
| EXPOSURE | +0.000352 | +0.001202 | 0.076 | 0.35 | 55.1 |
| SHAPE | +0.004017 | +0.004867 | 0.871 | 3.99 | 60.2 |
| ALL | +0.004314 | +0.005165 | 0.935 | 4.28 | 58.2 |

**结论：**本次实现没有超过BASE；不继续做ALL的leave-one-out归因。它们从已有六个distance samples派生，新增观测信息有限。**设计限制：**不同总输入维度也改变了参数量、初始化和LayerNorm，故不能把性能下降完全归因于feature内容，也不能宣称future-conflict本身无用。

### 3.8 Set-Conditional Marginal Relevance：NOVELTY / COVERAGE / ALL

**核心假设：**incoming单车“危险度”不足；应看它相对于 \(R_o=S_0\setminus\{o\}\) 的17车集合新增信息，以及移除outgoing造成的损失。

#### NOVELTY：9D

先用outer-train agents的16D descriptor拟合均值/标准差、z-score。对incoming与retained17的Euclidean distances取min / mean / nearest3 mean；对outgoing与retained17同样取三种统计；再取incoming统计−outgoing统计，共9D。

这里的novelty是descriptor空间的相对不重复程度，不自动等于downstream utility。

#### COVERAGE：36D

对六个future times：

\[
m_0(t)=\min_{k\in S_0}d_k(t),\quad m_R(t)=\min_{k\in R_o}d_k(t),
\quad m_{\mathrm{new}}(t)=\min(m_R(t),d_i(t)).
\]

distance覆盖的六维向量：
\[
\mathrm{add}_d=m_R-m_{\mathrm{new}},\quad
\mathrm{remove}_d=m_R-m_0,\quad
\mathrm{net}_d=m_0-m_{\mathrm{new}}.
\]

令 \(c_k(t)=d_{0,k}-d_k(t)\) 为 **distance reduction（米）**，不是closing rate：

\[
c_0=\max_{k\in S_0}c_k,\quad c_R=\max_{k\in R_o}c_k,\quad
c_{\mathrm{new}}=\max(c_R,c_i).
\]

\[
\mathrm{add}_c=c_{\mathrm{new}}-c_R,\quad
\mathrm{remove}_c=c_0-c_R,\quad
\mathrm{net}_c=c_{\mathrm{new}}-c_0.
\]

按 [add_d,remove_d,net_d,add_c,remove_c,net_c]拼接6×6=36D。

这测的是ego-relative最小距离和最大reduction的selected-set摘要变化，不是概率意义的“信息增益”、道路区域面积或true causal coverage。各组三者满足net=add−remove，含确定性冗余；不是36个独立观测量。

ALL为9+36=45D。历史实现BASE184、NOVELTY193、COVERAGE220、ALL229D；新extra按outer-train action stats归一化，再输入LayerNorm(totalD)网络。

**单seed结果，逐折 U / E（米）：**

| 方法 | fold0 | fold1 | fold2 | fold3 | fold4 |
|---|---|---|---|---|---|
| BASE | +0.009859 / +0.013648 | -0.005279 / -0.001494 | +0.010794 / -0.000450 | +0.019691 / +0.020757 | +0.005756 / +0.012612 |
| NOVELTY | +0.004304 / +0.008093 | -0.000807 / +0.002977 | +0.005476 / -0.007079 | +0.007155 / +0.007900 | -0.008610 / -0.001754 |
| COVERAGE | +0.001423 / +0.005212 | -0.001087 / +0.002697 | +0.043015 / +0.031771 | +0.008590 / +0.009657 | -0.005367 / +0.001489 |
| ALL | -0.011312 / -0.007523 | +0.000145 / +0.003929 | +0.044926 / +0.033682 | +0.016161 / +0.017228 | -0.002446 / +0.004410 |

| 方法 | Mean U | Mean E | ADE改善% | Capture% | Beneficial% | U正folds |
|---|---:|---:|---:|---:|---:|---:|
| BASE | +0.008164 | +0.009015 | 1.770 | 8.11 | 61.2 | 4/5 |
| NOVELTY | +0.001504 | +0.002027 | 0.326 | 1.49 | 53.1 | 3/5 |
| COVERAGE | +0.009315 | +0.010165 | 2.020 | 9.25 | 59.2 | 3/5 |
| ALL | +0.009495 | +0.010345 | 2.059 | 9.43 | 57.1 | 3/5 |

COVERAGE−BASE mean U约+0.001151m；ALL−BASE约+0.001331m。ADE改善增加的是约0.25/0.29个百分点，并非额外25/29%改善。

**结论：**NOVELTY当前实现不值得主线继续；COVERAGE/ALL有平均正向信号，但几乎由fold2拉高，稳定性下降。不同网络维度的混淆仍存在。此轮不能证明coverage独立有效，下一轮只做BASE/COVERAGE公平、多seed、scene paired验证；ALL暂作次要参考。

---

## 4. 当前最佳方法与最新多 seed 代码设计

### 4.1 当前固定参照

**BCE2RankNet BASE：**

- 输入184D = 120D shared history/current/context + 64D pair future descriptors。
- future pair64D依次为outgoing F16 / incoming F16 / incoming−outgoing / abs difference。
- 模型LayerNorm(184)→Linear184→64→SiLU→Linear64→32→SiLU→Linear32→1。
- loss=2×BCE+RankNet，EPS1e-5，512 pairs/scene/update。
- 100 full-batch updates，scene equal weight，AdamW1e-3/1e-4，clip5。
- 同scene所有合法swap一起打分，argmax；最高分严格>0才执行，否则no-op。
- 不把logit当gain米数或可靠校准概率。

**这只是当前已完成单seed实验的参照，不是已证明稳健优于所有方法的最终论文方法。**

### 4.2 multi-seed paired validation：拟定方案

只比较BASE / COVERAGE，5 seeds：

\[
20261006,20261007,20261008,20261009,20261010.
\]

每seed完整5-fold / 100 heldout scenes：共50个scorer fits、1000条seed×scene×variant决策。motion caches固定，本轮验证的是 **scorer初始化/pair sampling的seed稳定性**，不覆盖重新训练motion或下游checkpoint的随机性。

同seed、同fold下：

- torch.manual_seed(seed+fold)、torch.cuda.manual_seed_all(seed+fold)。
- NumPy default_rng(seed+fold)用于pair sampling。
- 相同outer-train顺序、相同100 updates、优化器与clip。
- 相同模型参数布局与初始化顺序，唯一输入差别为coverage branch是否非零。
- pair RNG不用PyTorch，避免额外layer初始化改变pair随机序列。
- extra的mu/sd只来自当前fold的outer-train；sd<1e-6置1。

\[
\Delta U_{s,k}=U^{\mathrm{Coverage}}_{s,k}-U^{\mathrm{Base}}_{s,k},
\]

每seed报告mean/median ΔU与strict scene win proportion；ties不算win。

\[
\overline{\Delta U}_s=\frac15\sum_{k=1}^5\Delta U_{s,k}.
\]

先在每scene跨seeds平均，再对100 scenes有放回bootstrap5000次；bootstrap seed20261020；报告mean/median、scene win率、2.5/97.5%分位CI。

**不能把500个scene×seed paired values当500个独立scenes。**当前CI主要描述scene uncertainty，seed uncertainty未被完整建模；同时报告每seed方向。若升级正式统计，考虑层级bootstrap/对训练seed重采样及独立未观察日志，但不要悄悄替换原方案结果。

拟定支持标准：≥4/5 seeds mean ΔU>0，整体paired mean>0，95%CI最好不跨0。原代码方案后来采用更明确的“CI不跨0”作为有把握判据。这是开发性推进标准，不是预注册确认性显著性结论；median/win率亦需解释，原设计没有为其硬设50%阈值。

### 4.3 公平性修订经过：最后以v3为准

| 版本 | 设计 | 问题/状态 |
|---|---|---|
| 初版 | BASE184D、COVERAGE220D | 第一层参数数、初始化尺度、LayerNorm维度不同；弃用作正式paired验证 |
| v2 | 两边固定220D，BASE后36D为0 | 参数布局公平，但LayerNorm(220)仍改变原184D BASE的归一化；不能严格复现原参照 |
| **v3** | 原184D LayerNorm+MLP保留，36D独立无bias branch注入第一hidden层 | 最后经复查的设计；待BASE gate及服务器运行 |

v3：

\[
h=\operatorname{SiLU}\{W_1\operatorname{LN}_{184}(X)+b_1+W_EE\},
\]
\[
q=W_3\operatorname{SiLU}(W_2h+b_2)+b_3.
\]

\(W_E:\mathbb R^{36}\to\mathbb R^{64}\)，bias=False。BASE的E精确全0，不是把raw zero减mu/sd后的值；COVERAGE的E为标准化36D特征。

先创建LN184、fc1、fc2、fc3，再 **最后** 创建extra branch，保留原base layers权重初始化顺序。两variants使用相同Net，因此参数量一致。数学上BASE分支贡献为0；“应复现”需要实际gate证明，不能仅凭代码结构宣称已经复现。

新branch不同于旧220D拼接网络。因此旧COVERAGE U=0.009315 **不是v3的新结果**，v3运行可能更好或更差。

最后命名修正：

| 旧名 | 新名 |
|---|---|
| selected_close / incoming_close | selected_reduction / incoming_reduction |
| old_max_close / retained_max_close / new_max_close | 对应 *_reduction |
| remove_close_loss / add_close / net_close | remove_reduction_loss / add_reduction / net_reduction |

只改命名、不改计算。future-conflict RATE的closing是另一个真正距离变化率，不应一起改成reduction。

### 4.4 已有sanity assertions及空样本保护

- X.shape[1]==184；len(X)==len(D.ravel())；X/y有限。
- len(X)%18==0；reshape(18,M,184)。
- outgoing F16沿incoming维重复，incoming F16沿outgoing维重复，误差<1e-5。
- coverage shape==(len(X),36)，所有值finite。
- 若有效BCE samples为空或有效rank pairs为空，返回score.sum()*0，保留graph、避免NaN。
- paired scenes数assert100。

这些检查不能独自证明动作排序：只验证descriptor的重复结构，仍需从生成代码核对action_axes与ravel一致。

### 4.5 BASE reproduction gate：执行前硬门

只跑seed20261006 / BASE / folds0–4。历史目标：

~~~text
fold0 +0.009859
fold1 -0.005279
fold2 +0.010794
fold3 +0.019691
fold4 +0.005756
mean 约 +0.008164 m
~~~

原讨论给每fold最大绝对差tol=2e-6 m；不能仅匹配mean。若失败，先查：

- 是否还在LN220版本；
- base layers创建顺序与权重初始化；
- CPU历史vsGPU当前的数值路径；
- PyTorch/NumPy/runtime/TF32配置；
- seed+fold、pair RNG、train_ids顺序；
- 更新次数、loss权重、EPS、weight decay；
- copied features/gains/协议是否同一版本。

历史原始fold值只打印到6位小数，gate是容差复现不是bitwise证明。CPU/GPU不必天然bit-identical；如果失败，先用历史CPU路径和旧代码复核，不直接放宽容差掩盖差异。

### 4.6 交付代码与验证状态

code/目录恢复了原讨论中的脚本：

- run_rank_ablation_v1.py：历史3-fold/CPU脚本，保留包括RANK_ONLY阈值问题在内的原实现，供追溯。
- run_rank_final5_v1.py：按历史补丁恢复的两方法5-fold版本，RANK_ONLY永远swap，NOOP使用score>0；供追溯。
- run_rank_sanity.py：历史BCE_RANK副本已扩展至5-fold；供追溯。
- run_future_conflict_ablation.py：历史feature消融，保留不同输入维度限制。
- run_set_conditional_ablation.py：历史NOVELTY/COVERAGE/ALL消融，保留旧拼接网络。
- run_coverage_multiseed_v3.py：最新v3，加上最后要求的reduction变量重命名，计算不改。
- run_coverage_base_gate.py：从v3恢复，单seed/BASE，使用原tol并补每fold20行和finite检查。

**本次只恢复、静态语法核查及核对代码设计，没有Torch/CUDA训练结果。**这些脚本依赖远端Python包与Val100缓存，不是独立可运行的数据包；不要执行历史脚本来“重新开始整个研究”。

最新v3仍有几项实现局限，接手前应记录，必要时做只影响记录/校验的增强：

1. 注释写“save raw paired results”，但实际只保存coverage_multiseed_v3_summary.json，**没有raw rows、per-scene scores/actions或checkpoints**。不能声称已经保存可审计原始配对数据。
2. test load_scene先读gains再forward；没有将y喂给feature或model，算法未用heldout y决策，但不具备v2那种先提交动作再读gains的强隔离。建议正式运行时分离feature读取、动作锁定和gain评价。
3. paired lookup字典会静默覆盖duplicate keys；只有100 unique scenes断言还不够。应增加每fold20 unique scenes、fold disjoint、每seed每variant100 rows、总1000 rows、key唯一、paired J0一致检查。
4. 无checkpoint/resume、循环结束才写summary；中断可能重跑50次fits。建议每fit落盘配置/rows/checkpoint，hash校验后resume，不改变训练随机过程。
5. 未显式锁定所有deterministic/TF32 flags；已有protocol为TF32 False，须从实际runtime确认并记录。新设deterministic flag可能改变历史路径，先gate。
6. v3主输出只有U及paired U，不完整包含E、capture、beneficial、ranking指标与尾部；建议加评价记录字段以便复算，保持原推理不变。

增加记录/隔离以后重过gate；不要先改损失、学习率或训练策略再尝试复现。

---

## 5. 失败尝试、已知陷阱与解释边界

| 陷阱 | 正确处理 |
|---|---|
| heuristic future min distance等于GT relevance | 保留旧规则作背景；真实监督来自frozen downstream swap response |
| K→K+1证明selection提升 | 主诊断保持K18，以1-for-1 membership变化控制预算 |
| exact r1等于global optimum | 仅完整单替换邻域；r≥2是不同搜索任务 |
| 直接对oracle G1做是否>0检验 | no-op使其非负；分析完整D结构及matched controls |
| 33,624 actions作为独立统计样本 | 训练可用actions，但推断以scene/parent依赖结构处理 |
| RANK_ONLY score>0有校准意义 | 纯pair loss对整体logit平移不变；用强制top swap或独立train-only校准 |
| NOOP是一项独立创新loss | 现实现noop_loss=BCE；真实方法名BCE2RankNet |
| BCE score>0就是预测gain>0米 | 这是logit边界，非精确gain、非自动风险保证 |
| outer-test GT用于future feature | 只能用过去/当前和预测未来；GT仅训练监督和离线诊断 |
| outer-training motion采用in-sample futures | 必须inner cross-fit；同scene的motion训练域排除该scene |
| 全100scene normalization | 每outer-train拟合；检查descriptor及extra stats两层均无leakage |
| BASE220D加zero仍等于原184D | LN220改变base路径；使用LN184加无bias独立branch，并过gate |
| 相同seed天然严格公平 | 架构、层创建顺序、RNG来源、scene遍历顺序也必须相同 |
| future descriptor的6:12是closing | 它是distance reduction米；RATE中−Δd/Δt才是变化率 |
| attention connectivity证明真实important peers | smoke只证明计算图连通；不代表实际学到因果agent重要性 |
| 越好的candidate motion ADE必然越高ego U | 是不同目标；最终以U/E/尾部评价selector |
| partial60结果可当最终100结果 | 最终v2反转；明确记录每个统计的分母/折数 |
| NDCG最高方法必然utility最高 | 两者相关但非等价，实际BCE2RankNet U最好而NDCG较低 |
| fold2推高mean就能叫稳定改进 | 看paired scene分布、每seed方向、CI及tail，不能只看mean |
| observed Val100 outer CV等于新unseen测试 | 反复开发仍有面板选择偏差；冻结后需要新日志验证 |
| cuda vs cuda:0是真实CPU算法bug | 实际发现为runtime字典device字符串不匹配；保持cuda:0 |
| NVIDIA-SMI显示CUDA13.2等于Torch CUDA13.2 | 已记录Torch编译栈为cu118/11.8；driver能力显示与Torch runtime不是一项 |
| CUDA_VISIBLE_DEVICES=0自动让脚本用GPU | 旧CPU脚本没有model/data.to(device)，暴露GPU不会自动迁移 |
| source v1可以顶替绑定v1.1 | protocol/source files经过SHA锁定，不改路径绕过；迁移正确依赖 |
| complete.json可以随意伪造来跳fold | 只复用signature/files hash核验通过的完成折；不伪造完成 |
| status=RUNNING证明进程仍在 | status是已提交进度；同时看PID、exitcode、日志及GPU |
| offline positive等于online有效 | 缓存筛选先验证；之后原生replay/在线feature/完整计时另验 |
| mini训练下游的OOD脆弱性已被分离 | oracle为model-conditioned；新subset可能分布外，需保留此解释限制 |
| 无map缓存就直接宣布加入lane novelty | 先检查nuPlan可稳定提供字段和可部署成本，不凭空添加不可用信息 |

失败/搁置路线：

- context_skill continuous gain regression：收益近零、弱于旧skill、延迟显著增加，暂不继续调前端。
- RATE/EXPOSURE/SHAPE/ALL手工future-conflict：本次没有超过BASE；不继续堆相同distance派生摘要。
- NOVELTY：本次明显低于BASE，暂停。
- ALL set features：mean略高但尾部与fold稳定性下降，暂不作为主验证对象。
- learned set encoder、地图/车道语义、多模态预测、V2X通信、RL、r≥2选择：均是候选后续，不是当前已完成方法；不要同时扩散。

---

## 6. 服务器、代码、工作目录与迁移

### 6.1 两台服务器与runtime

| 项目 | 第一台 | 第二台 |
|---|---|---|
| GPU | RTX4090（24GB级，实际日志24564MiB） | RTX4090 |
| SSH | ssh -p 48329 root@connect.bjb1.seetacloud.com | ssh -p 52950 root@connect.bjb2.seetacloud.com |
| 容器日志名称 | autodl-container-cf62499659-e84c6e05 | autodl-container-3qpgehnrj1-d02e8493 |
| 历史分工 | 跑完整v2 motion/regression、第一版RankNet | 缓存迁移后跑ranking/feature ablation；下一轮paired建议在此 |
| Python | /root/autodl-tmp/envs/confirmation/bin/python | 同一路径 |
| 备用环境 | /root/autodl-tmp/envs/skillformer/bin/python（原README fallback） | 有无仍需检查 |

共同已记录runtime：Python3.9目录栈、Torch2.7.1+cu118、NumPy2.0.2、torch CUDA11.8、GPU NVIDIA GeForce RTX4090、device cuda:0、TF32 False。CPU检查仅显示x86_64，未证实精确CPU型号及相关算法bug。

第一台历史GPU日志driver595.71.05 / nvidia-smi CUDA13.2；这不是Torch包编译CUDA版本。服务器开关机状态、SSH地址端口是否仍有效，本次未实时确认；不保存或推测密码。

### 6.2 关键路径

以 /root/autodl-tmp 为根：

| 路径 | 用途 |
|---|---|
| skill_future_selector_v1/ | 旧v1代码，保留 |
| skill_future_selector_workspace_v1/ | 旧v1缓存/结果，第二台最早已有；不能替代修正版本 |
| skill_future_selector_v1_1/ | 坐标修正版依赖，core.py含shared/future/pairs/action |
| skill_future_selector_workspace_v1_1/ | 修正版source protocol、prepared数据、控制结果 |
| skill_context_selector_v2/ | v2代码，__main__.py / core.py / data.py / motion.py / workflow.py / launcher |
| skill_context_selector_workspace_v2/ | v2全部fold motion、X caches、regression输出与报告 |
| confirmation_workspace_v1/ | 旧confirmation研究workspace；附件显示第二台有此目录 |
| confirmation_assets_v1/replay/{direct_wayformer,skillformer_v2,skillformer_v3}/gains.npz | 已列出的旧replay assets，model身份以protocol为准 |
| val_r2_three_seed_v1/ | v2 workflow导入的原生adapter / verify / r1 / load_pool依赖；完整代码需服务器 |
| envs/confirmation/bin/python | 首选解释器 |
| skill_context_selector_results_v2.tar.gz | v2 backup命令约定的结果包，存在与hash待核查 |

相关原仓库：[Real-Skillformer-Master](https://github.com/YatmingLuk/Real-Skillformer-Master)。原对话未锁定commit SHA、具体下游/VAE checkpoint绝对路径和全部SDK路径；应从远端protocol.json及其reference/指纹读出，而不是猜测当前GitHub默认分支就是实验代码。

v2 workspace典型结构：

~~~text
skill_context_selector_workspace_v2/
  protocol.json
  prepared/<scene_id>/
    inputs.npz
    targets.npz
    gains.npz
    complete.json
  smoke/gate.json
  folds/0..4/
    splits.json
    features/train/<scene_id>.npz   # 每折80个，X184
    features/test/<scene_id>.npz    # 每折20个，X184
    motion_inner_0..3.pt (+json训练记录)
    motion_final.pt (+json)
    context_skill.pt
    heldout_motion/<scene_id>.npz
    heldout_scores/<scene_id>.npz
    actions.json
    complete.json
  selected_actions.json
  fit_complete.json
  progress.json
  logs/pilot.log
  logs/run.pid
  logs/run.exitcode
  tables/report.md
  tables/summary.json
  tables/selection_per_scene.csv
  tables/motion_per_scene.json
  tables/replay_latency.json
~~~

prepare/source可能复用原数据；scene_gains(ROOT,sid)按代码处理依赖。RankNet直接读features下的X；不要再搜索不存在的独立crossfit_motion目录。

历史脚本/日志：

~~~text
/root/autodl-tmp/run_rank_selector_v1.py
/root/autodl-tmp/run_rank_ablation_v1.py
/root/autodl-tmp/rank_ablation_v1.log
/root/autodl-tmp/run_rank_sanity.py
/root/autodl-tmp/rank_5fold_bce_rank.log
/root/autodl-tmp/run_rank_final5_v1.py
/root/autodl-tmp/rank_final5_v1.log
/root/autodl-tmp/run_future_conflict_ablation.py
/root/autodl-tmp/future_conflict_ablation.log
/root/autodl-tmp/run_set_conditional_ablation.py
/root/autodl-tmp/set_conditional_ablation.log
/root/autodl-tmp/run_coverage_multiseed_v3.py       # 已给设计，远端是否创建/命名修正待核查
/root/autodl-tmp/run_coverage_base_gate.py          # 已给生成方案，执行结果未知
/root/autodl-tmp/coverage_base_gate.log
/root/autodl-tmp/coverage_multiseed_v3.log
/root/autodl-tmp/coverage_multiseed_v3_summary.json # 尚无结果
~~~

脚本名以讨论中命令为依据；是否仍在远端需检查。第一版还曾给出relevance_rank_selector_v1.py概念骨架，它不是后来稳定使用的脚本名称。

### 6.3 已检查的数据schema

第二台旧v1中某scene N=43的真实inspection：

| 文件/key | shape | dtype/含义 |
|---|---|---|
| inputs/pool | (43,20,9) | float32，完整candidate历史 |
| inputs/ego | (20,9) | float32 |
| inputs/present | (43,7) | x,y,heading,vx,vy,available,vehicle |
| inputs/history_times | (20,) | float32 |
| inputs/ego_present | (5,) | float32 |
| inputs/motion | (43,146) | float32，旧单车motion features |
| inputs/shared | (450,120) | float32，18×25 action shared |
| inputs/skill_eligible | (43,) | bool |
| targets/future_local | (43,30,2) | float32 |
| targets/future_world | (43,30,2) | float32 |
| targets/visible | (43,30) | bool |
| targets/complete_vehicle | (43,) | bool |
| targets/future_times | (30,) | float64 |
| gains/D | (18,25) | float64 |
| gains/J0 | scalar | float64 |
| v2 features/X | (450,184) | 实際N决定行数；scorer读float32 |

这个schema观察来自旧v1，shape可帮助理解，**不能当坐标修正版数据等价性证明**。只有shared120不够跑ranking，还需折内预测生成的最终X184。

附件当时记录旧v1代码168K、workspace109M、confirmation workspace84M；只是历史大小，不代表现在完整v2迁移量。

### 6.4 数据迁移经过及正确做法

1. 第二台最初有原SkillFormer、旧日志、100-scene prepared及gains，但没有完整v2代码和fold3/4 X。
2. 通过SSH/rsync从第一台拷v2代码与已完成fold0–2配置。
3. v2 verified依赖source v1.1的protocol/hash；第二台只有v1导致FileNotFoundError，需迁移真实v1.1 source，不能改protocol硬凑。
4. 拷贝第一台smoke后曾runtime gate失败；实际最终定位为cuda vs cuda:0字符串。统一cuda:0后第二台smoke通过，检查与梯度连通成功。
5. 曾错误建议第二台也训练fold3/4；第一台已经在跑，后来停止第二台fit，改做ranking ablation。最终以第一台完成的fold3/4缓存为准。
6. 迁移fold3/4时目标目录不存在/文件未到齐，出现先缺两折、后只缺fold4；mkdir后重传，最终第二台每折train80/test20全部齐全。
7. 在第二台用历史CPU流程BCE_RANK前三折sanity，数值完全复现后跑5-fold。

从第一台迁移缺失fold，示例（远端Bash）：

~~~bash
for f in 3 4; do
  ssh -p 52950 root@connect.bjb2.seetacloud.com \
    "mkdir -p /root/autodl-tmp/skill_context_selector_workspace_v2/folds/$f/features"
  rsync -avh --progress -e "ssh -p 52950" \
    /root/autodl-tmp/skill_context_selector_workspace_v2/folds/$f/features/ \
    root@connect.bjb2.seetacloud.com:/root/autodl-tmp/skill_context_selector_workspace_v2/folds/$f/features/
  rsync -avh --progress -e "ssh -p 52950" \
    /root/autodl-tmp/skill_context_selector_workspace_v2/folds/$f/splits.json \
    root@connect.bjb2.seetacloud.com:/root/autodl-tmp/skill_context_selector_workspace_v2/folds/$f/
done
~~~

仅做RankNet通常无需复制全部motion checkpoints/重训；但必须保留scene_gains需要的prepared/source及v1.1/v2 Python依赖、protocol、splits。如果完整v2 verification/replay要继续，则SDK、原模型、reference与hash依赖也需齐全。

从第一台同步正确source：

~~~bash
rsync -avh --progress -e "ssh -p 52950" \
  /root/autodl-tmp/skill_future_selector_workspace_v1_1/ \
  root@connect.bjb2.seetacloud.com:/root/autodl-tmp/skill_future_selector_workspace_v1_1/
~~~

不要覆盖正在训练的目录或改写完成折；fit只复用signature与files SHA核验通过的complete.json。

---

## 7. 下一步行动清单

### 阶段A：保全并确认现有实验事实

- [ ] 保存旧logs/scripts/protocol/splits/结果包和SHA256；不要覆盖v1/v1.1/v2。
- [ ] 第二台确认五折X各80 train /20 test，inner motion crossfit记录可追溯。
- [ ] 读取protocol的model identity、checkpoint、VAE stats、reference绝对路径和hash；补入交接文档。
- [ ] 确认Torch/NumPy/runtime/cuda:0/TF32配置及所用解释器。
- [ ] 确认旧BCE2RankNet最终脚本与v3base层等价；核对action-major映射。
- [ ] 如果远端已有multi-seed/gate结果，先读出，避免重复运行；当前交接的状态仅截至原对话。

### 阶段B：先BASE reproduction gate

- [ ] 使用v3独立branch结构及reduction命名，不采用旧LN220。
- [ ] 只seed20261006 / BASE /五折。
- [ ] 每fold20 unique scenes；逐fold差≤2e-6m，mean约+0.008164m。
- [ ] PASS结果、runtime、脚本hash与fold输出落盘。
- [ ] FAIL则停止后续50fits，定位代码/设备/数据/随机过程，不能靠mean吻合跳过。

~~~bash
cd /root/autodl-tmp
set -o pipefail
CUDA_VISIBLE_DEVICES=0 \
/root/autodl-tmp/envs/confirmation/bin/python -u \
/root/autodl-tmp/run_coverage_base_gate.py \
| tee /root/autodl-tmp/coverage_base_gate.log
~~~

这里增加pipefail，避免Python失败但tee成功使shell看起来成功；检查真实退出码与GATE: PASS。若同名日志已有结果，先保留旧版或选新run目录。

### 阶段C：完整5-seed paired validation

- [ ] 若做仅记录/隔离/断点增强，再过gate，保持所有训练参数不变。
- [ ] 同一run落盘全部1000条rows、per-scene action/score、每fit checkpoint及配置/hash。
- [ ] 只BASE/COVERAGE、5seeds×5folds，motion futures固定。
- [ ] 每seed独立mean/median/win统计；100scene跨seed均值后bootstrap5000。
- [ ] 同时报U/E、ADE/capture、beneficial/no-op、P10/worst和fold级ΔU，不只输出mean。
- [ ] 核对paired key唯一性与J0一致，不能让字典静默覆盖重复行。

~~~bash
cd /root/autodl-tmp
set -o pipefail
CUDA_VISIBLE_DEVICES=0 \
/root/autodl-tmp/envs/confirmation/bin/python -u \
/root/autodl-tmp/run_coverage_multiseed_v3.py \
| tee /root/autodl-tmp/coverage_multiseed_v3.log
~~~

仅GATE: PASS且Python成功退出后运行。code目录中的v3仍是历史设计恢复版，未包括上面待补的完整raw logging。

### 阶段D：结果驱动的后续决策

若≥4/5 seeds正、paired mean正且CI不跨0，并且改善不只集中极少数scenes：

1. 固定该配置，分析coverage在哪类scenes有用及伤害尾部。
2. 正式接入observation-only online selector：过去/当前→motion预测→F16→set coverage→scorer→排序组装K18→原生SkillFormer。
3. 原生replay对比缓存gain，误差目标≤1e-5m；评价same100全部动作。
4. 计时完整pipeline，候选规模min/median/max，10warmups、50随机交错计时、CUDA同步，记录P50/P95及raw samples。
5. 另检查约100ms warm pipeline参考与相对baseline额外P95≤10%，不能只测小MLP。
6. 冻结选择后，在未观察父日志以及必要的motion/downstream seeds上验证。
7. 有稳定收益再进入learned set encoder / attention-based marginal relevance，针对集合互补性设计结构。

若多seed不支持：

- 将COVERAGE结论改为“当前手工set摘要无稳健证据”，保留BCE2RankNet基线。
- 分析拒绝策略、risk tail、feature冗余与missing semantics，先提出一个可检验单变量假设。
- 不同时添加地图、V2X、RL、多swap、复杂motion网络。
- 是否继续selector方向由真实结果决定；oracle headroom存在并不保证有限数据下可学。

---

## 8. 尚缺的材料与证据索引

### 8.1 必须从服务器补齐的事实

| 缺项 | 为什么重要 | 读取位置/处理 |
|---|---|---|
| 原r1完整100-scene精确报告及每scene D/J0 | 当前mean G1只可近似反推，缺完整结构统计 | protocol.reference与原oracle/confirmation tables；prepared gains |
| BCE_ONLY完整5-fold | 原会话未跑/未贴此结果 | 如需完整loss ablation再明确补实验 |
| v2 fold3/4单独U/E、motion完整ADE/FDE与分母 | 最终aggregate有，具体分折未贴 | v2 tables与fold动作 |
| v1.1 regression具体loss及模型源码 | DESIGN未写全部实现细节 | skill_future_selector_v1_1/learning.py |
| 下游/VAE/latent stats精确绝对路径与SHA，Git commit | 复现model identity | protocol.json、reference验证器 |
| gate是否已实际PASS、v3是否已运行 | 原对话最后只是代码方案 | coverage_base_gate.log等 |
| multi-seed raw rows/checkpoints | 历史v3设计未保存原始rows | 在正式运行前补记录 |
| 原ranking的原生replay/完整延迟 | v2的replay不等于新scorer版本 | 单独接入验证，不能借用旧通过标记 |

### 8.2 包内证据

evidence/研究原始证据摘录.md：只摘录研究相关的用户结果/源码inspection以及最后gate设计，保留turn IDs和UTC+8日期。

evidence/v2_原始DESIGN.md、evidence/v2_原始README.md：原附件原样保留。README中“本地没有Torch/CUDA”是当时交付边界，与后来服务器完成v2不同；不要把旧文档的待运行语气当当前状态。

重要来源定位：

| 主题 | 原会话turn ID |
|---|---|
| exact oracle最终设计 | e52e92a3-b3e9-46c4-aa75-3b4bf3e39bde |
| v2 100-scene最终与replay | 57bcc318-d5c2-4f22-931c-76056737e1bd |
| v2 前60-scene读数 | 35d84b59-efec-4925-8df5-c70fab4c87c3 |
| 第一版RankNet60-scene | 91da6b29-493e-4c82-989a-55b1443d05d3 |
| 四方法3-fold输出 | 6d3be17b-81ef-4ae1-9934-84d925a4d341 |
| 四方法3-fold完整代码 | 12ca37a4-a5fe-4b85-a0df-1b2ff2077f4e |
| BCE_RANK5-fold | e605a8cd-db9c-485e-9a89-63a064551d75 |
| 选中两方法5-fold summary | d643e5c8-8cd5-4839-b351-9c5b398f346d |
| 选中两方法逐折结果 | 49e3e656-7c29-4bbb-8286-0f0e14624d90 |
| future descriptor核查/消融代码 | f9360c58-94e0-427a-882b-4c1084dd0315 |
| future feature结果 | 6911e76c-619e-46d0-9a45-b8462ca9c275 |
| set-conditioned代码 | fae3805b-510f-422a-9df3-3b846551b836 |
| set-conditioned结果 | 328e7390-8916-4d6d-bf67-7f73236d5862 |
| v3独立branch完整代码 | fc39cc2b-e02b-40bc-83fd-6f645e314ec3 |
| 最后复查 | f040dd66-04ee-4ccc-8b92-898729039bdc |
| 最后reduction命名+BASE gate | fc059ca5-f293-4c4f-b0d2-f6eb143c676e |

此交接包不包含服务器数据、权重、原工程所有源码或100-scene原始NPZ。恢复的实验scripts与文档足以说明方案和接手顺序；实际复现仍需上述远端依赖，不能把本ZIP称完整模型/数据备份。

---

## 9. 文献动机与贡献定位

本节区分“原讨论怎么获得启发”与“本研究实际实现了什么”。整理时补核对主要论文题名/官方或作者来源；没有把摘要启发写成全文方法复现。

| 来源 | 原讨论的启发 | 实际采用/边界 |
|---|---|---|
| RDAR | relevance可由去掉agent对下游行为的影响定义 | 我们用frozen SkillFormer的离线swap gains，未实现其masking RL |
| CaAD | relevance与ego及周边future interaction联系 | 我们用预测future+ego CV；未复现其joint causal/policy alignment，也不用ego未来GT作online input |
| SIMMF | Euclidean距离不足，语义与空间信息可辅助selection | 当前只用已有history/context/future geometry，未完整实现语义/地图模块 |
| RankNet | 用pairwise偏好训练ranking function | 本研究within-scene swap ranking的直接loss来源 |
| Importance is in your attention | agent attention可与ego future importance关联 | 可辅助诊断，attention不是ground-truth downstream utility |
| ASPILin | 手工agent selection与physical coefficient | 作为physical/topology启发，未复现完整模型 |
| HiVT、HPTR、Trajectron++、MultiPath++ | 时序共享、相对状态、交互条件 | v2设计原则参考，新增attention本身不是novelty |

RDAR以agent masking保持预训练行为模型表现，并将选择表述为MDP；本项目用已有离线gains做监督排序。来源：[RDAR作者预印本](https://arxiv.org/abs/2509.19789)。

CaAD研究ego-centric joint scene causal dependencies及policy alignment；其interaction-set构造使用GT ego spatial trajectory及agent marginal predictions，并用于training-only joint branch。这里只借鉴future-conflict动机，不能把论文中的训练期GT路径用于本项目online selection。来源：[CaAD方法3.2节](https://arxiv.org/html/2605.13646v1)。

SIMMF说明单纯Euclidean pruning不足并结合semantic/spatial information做selection；其预印本为2023，原讨论记ICRA2024。来源：[SIMMF作者预印本](https://arxiv.org/abs/2306.14941)。

RankNet直接训练成对对象的相对次序。来源：[Learning to Rank using Gradient Descent，Microsoft Research](https://www.microsoft.com/en-us/research/publication/learning-to-rank-using-gradient-descent/)。

辅助读物：[Importance is in your attention](https://arxiv.org/abs/2204.09121)、[ASPILin作者预印本](https://arxiv.org/abs/2405.13152)。原聊天中的ASPILin会议年份不作为本交接确认信息，以正式版本为准。

**贡献定位：**不能以“首次agent selection”“首次ranking”或“首次使用future interaction”作结论。目前潜在研究切入点是 **fixed-budget、frozen predictor下的model-conditioned action utility，以及set-conditioned marginal relevance能否稳定转化成实际ego prediction收益**。论文贡献需独立数据、更强对照、公平结构和完整runtime证据；现有结果尚不足以直接宣布方法成功或保证发表。

