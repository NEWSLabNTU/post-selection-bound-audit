# Fixed-Budget Oracle Selection-Headroom Diagnostic

## 1. 实验目标

现有 SkillFormer 使用历史空间距离对候选 agent 排序，并仅保留 Top-K。

本实验不预先人为定义“critical agent”，而是直接回答：

> **如果仍然只允许输入 K 个 agent，但允许从完整候选池中重新选择这 K 个 agent，是否能够显著改善 SkillFormer 的预测表现？**

因此，本实验测量的是：

\[
\boxed{\text{Model-Conditioned Selection Headroom}}
\]

即：

> 在当前 frozen SkillFormer 及其既有归纳偏置下，仅改变固定预算内的 agent composition 所能够获得的性能空间。

它不是模型无关的“真实 agent importance”，也不是理论全局上限。

---

# 2. 核心假设

设场景 \(s\) 中经过原始 preprocessing 后、在进入最终 Top-K selection 之前的全部合法候选 agent 为

\[
\mathcal A_s=\{a_1,\dots,a_{N_s}\}.
\]

当前历史距离 selection 得到：

\[
S_0
=
\operatorname{TopK}_{\text{distance}}(\mathcal A_s),
\qquad |S_0|=K.
\]

核心假设为：

\[
\boxed{
S_0
\text{ 并不总是当前模型下最优的 }K\text{-agent subset}
}
\]

即可能存在：

\[
S,\quad
S\subseteq\mathcal A_s,\quad |S|=K
\]

使得：

\[
J(S)<J(S_0).
\]

这里 \(J(\cdot)\) 是固定 evaluation target 上的 prediction objective。

---

# 3. 全局实验约束

### 3.1 Frozen SkillFormer

整个实验期间模型参数保持固定：

\[
\theta=\text{constant}.
\]

不训练、不微调。

因此实验只研究：

\[
\text{agent subset}
\rightarrow
\text{prediction performance}
\]

之间的关系。

原 spec 同样规定整个实验使用 frozen SkillFormer。

---

### 3.2 固定 candidate budget

所有实验始终满足：

\[
|S|=K.
\]

因此不存在：

\[
K\rightarrow K+1
\]

造成的额外信息量、token 数量和计算预算变化。

唯一变化为：

\[
\boxed{\text{哪 K 个 agents 被选择}}
\]

---

### 3.3 Candidate set 的定义

\(\mathcal A_s\) 不是原始场景中的所有 actor，而是：

> 经过原 pipeline 中所有非 Top-K filtering 后，理论上有资格进入 SkillFormer 的 pre-TopK eligible agent set。

因此：

- agent type filtering；
- history availability；
- feature validity；
- 原有 preprocessing；

全部保持不变。

只研究最后的：

\[
\text{distance-based Top-K selection}.
\]

---

### 3.4 Ordering convention

任意新的 K-agent subset 构造完成后，都必须重新按照**原 pipeline 完全相同的历史距离排序规则**排序。

因此：

\[
\text{membership changes}
\]

但：

\[
\text{ordering rule remains unchanged}.
\]

Tie-breaking、padding、mask、indexing 等规则均保持一致。

这样尽可能避免：

\[
\text{membership effect}
+
\text{ordering effect}
\]

同时变化。

---

# 4. Search objective 与 evaluation metrics

## 4.1 Search objective

定义：

\[
J_{\text{search}}(S).
\]

优先使用 SkillFormer 中已有的连续 trajectory validation loss / NLL。

但必须满足：

\[
\boxed{
J_{\text{search}}
\text{ 对不同 subset 使用完全相同的 evaluation target}
}
\]

即改变 selected agents 以后，监督对象本身不能随之改变。

若现有 NLL 不满足这一条件，则使用固定 target 下的 trajectory loss 或 minADE。

---

## 4.2 最终 evaluation metrics

### Trajectory-level

- minADE
- minFDE
- Miss Rate

### Skill-level secondary validation

8 个 skill 各自：

- Raw MAE
- Raw RMSE
- Norm MAE
- Norm RMSE
- Corr

这些指标已经在原 spec 中作为统一 evaluation bundle。

Skill metrics 在这里仅作为**secondary validation**，不用于重新研究 skill–trajectory alignment。

---

# 5. Level 1：Full-Scene Exact 1-Swap Diagnostic

这是整个实验最核心的一层。

---

## 5.1 1-swap 定义

对于：

\[
a_o\in S_0
\]

和：

\[
a_i\in\mathcal A_s\setminus S_0,
\]

构造：

\[
S_{o\rightarrow i}
=
S_0-\{a_o\}+\{a_i\}.
\]

仍然满足：

\[
|S_{o\rightarrow i}|=K.
\]

---

## 5.2 Full-scene exhaustive enumeration

枚举所有：

\[
K(N_s-K)
\]

种 1-swap。

不使用 rank≤40 cutoff。

因此 Level 1 完全不依赖旧 heuristic diagnosis。

---

## 5.3 Exact best 1-swap

定义：

\[
S_1^*
=
\arg\min_
{
S\in \mathcal N_1(S_0)\cup\{S_0\}
}
J_{\text{search}}(S).
\]

其中：

\[
\mathcal N_1(S_0)
\]

为所有合法 1-swap subset。

因此 \(S_1^*\) 是：

> **exact best solution within the complete 1-swap neighborhood**。

注意它不是全局最优 K-subset。

---

## 5.4 Selection headroom

定义：

\[
G_1
=
J_{\text{search}}(S_0)
-
J_{\text{search}}(S_1^*).
\]

\(G_1\) 表示：

> 只允许替换一个 agent 时，distance Top-K 距离当前模型下最佳 1-swap configuration 还有多少性能空间。

---

# 6. Level 1 的完整 swap-response matrix

对每一个 scene 定义：

\[
D_s(o,i)
=
J_{\text{search}}(S_0)
-
J_{\text{search}}(S_{o\rightarrow i}).
\]

因此：

\[
D_s(o,i)>0
\]

表示该 replacement 改善 prediction。

这个矩阵：

- 行：被换出的 Top-K agent；
- 列：被换入的 outside agent。

它是后续所有结构性分析的基础。

---

# 7. Outside agent 的条件效应变量

对于每一个 outside agent \(i\)，不把它直接定义为“critical”。

而是计算：

### Mean conditional gain

\[
\overline{\Delta J}_i
=
\frac{1}{K}
\sum_o D_s(o,i).
\]

### Median conditional gain

\[
\widetilde{\Delta J}_i
=
\operatorname{median}_o D_s(o,i).
\]

### Beneficial replacement ratio

\[
P_{\text{beneficial},i}
=
\frac{
\#\{o:D_s(o,i)>\epsilon\}
}{K}.
\]

### Best conditional gain

\[
\Delta J_i^{\max}
=
\max_o D_s(o,i).
\]

其中最后一个仅作为 descriptive statistic。

因为 max 本身受到 optimizer's curse 影响，不作为主要统计推断依据。

---

# 8. Beneficial swap ratio

全场景级定义：

\[
P_{\text{beneficial},s}
=
\frac{
\#\{(o,i):D_s(o,i)>\epsilon\}
}{
K(N_s-K)
}.
\]

它回答：

> 性能 headroom 是来自极少数幸运 replacement，还是存在一批系统性有价值的 replacement？

这比只报告 \(G_1\) 更重要。

---

# 9. \(\epsilon\) 的定义

不使用单一拍脑袋绝对阈值。

分为两层：

### Numerical tolerance

\[
\epsilon_{\text{num}}
\]

用于排除数值波动、随机 inference noise。

### Practical improvement threshold

报告多个 relative threshold，例如：

\[
0,\quad0.5\%,\quad1\%,\quad2\%.
\]

观察：

\[
P_{\text{beneficial}}
\]

是否对 threshold 稳健。

---

# 10. Level 2：Multi-Agent Interaction Diagnostic

Level 1 只能发现单个 replacement。

但可能存在：

\[
A \text{ 单独无效},
\qquad
B \text{ 单独无效},
\]

而：

\[
A+B
\]

共同进入后有效。

因此需要 multi-swap analysis。

---

## 10.1 r-swap 定义

若新的 subset 与 \(S_0\) 相比替换了 \(r\) 个 agent：

\[
r(S,S_0)
=
|S\setminus S_0|
=
|S_0\setminus S|.
\]

定义：

\[
G_r
=
J(S_0)
-
\min_{
|S|=K,\,
r(S,S_0)\le r
}
J(S).
\]

---

## 10.2 r=2

对于 r≥2，为降低组合数量，outside candidate pool 可以限制为：

\[
\operatorname{rank}\le40.
\]

但这个 cutoff **只用于 Level 2 加速**。

若 rank≤40 范围内实际 outside agent 数为 \(m_s\)，则：

\[
N_{r=2}(s)
=
{K\choose2}
{m_s\choose2}.
\]

算力允许时：

> r=2 使用 exact enumeration。

否则才使用 approximate search。

原 spec 已经采用 rank≤40 仅用于 r≥2，并提出 r=2 在规模允许时穷举。

---

## 10.3 r≥3

采用 beam search 等近似搜索：

\[
\hat S_r^*.
\]

对应：

\[
\hat G_r
=
J(S_0)-J(\hat S_r^*).
\]

此时必须明确：

> approximate oracle，而非 exact optimum。

---

# 11. Rank cutoff sensitivity

由于 rank≤40 来源于旧诊断，因此不能默认它就是正确搜索边界。

在代表性 scene subset 上比较：

\[
M=40,\quad60,\quad full.
\]

观察：

\[
G_r(M)
\]

是否趋于饱和。

目的：

> 验证 rank≤40 是合理的 computational approximation，而不是重新把旧 heuristic 当作 ground truth。

---

# 12. Level 3A：Matched Random Control

目的：

> 判断 oracle improvement 是否只是“随便换几个 agent 都会让模型波动”。

---

## r=1

因为所有 1-swap 已经 exact enumeration，所以直接使用完整：

\[
D_s(o,i)
\]

分布作为随机 replacement reference。

无需额外随机抽样。

---

## r≥2

若 oracle search 实际评价了 \(B\) 个 subsets，则 random search 同样评价：

\[
B
\]

个随机 r-swap subsets。

重复多次得到：

\[
\text{best-of-B random}
\]

null/reference distribution。

这样 oracle search 与 random search 的 evaluation budget 一致。

---

# 13. Level 3B：Ordering Sanity Check

固定完全相同的一组 K agents：

\[
S.
\]

仅改变 token permutation：

\[
\pi(S).
\]

测量：

\[
\operatorname{Var}_{\pi}
J_{\text{search}}(\pi(S)).
\]

目的：

> 判断模型是否对 token ordering 本身高度敏感。

正式 oracle 实验仍始终使用统一 deterministic distance ordering。

---

# 14. Level 3C：Structural Permutation Test

这里不检验：

\[
G_r>0
\]

是否显著，因为：

\[
S^*=\arg\min J(S)
\]

已经通过搜索定义倾向于保证这一点。

真正需要检验的是：

> outside-agent identity / physical features 是否和实测 prediction gain 存在系统性结构。

---

## 14.1 Null hypothesis

\[
H_0:
\text{outside-agent identity/features 与 }D_s(o,i)
\text{ 无系统对应关系}.
\]

---

## 14.2 Permutation unit

不能把所有 swap row 随机打散。

因为同一个 outside agent 对应完整的一列：

\[
D_s(:,i).
\]

所以 permutation 必须在 **scene 内以 outside-agent column 为单位**进行。

即：

> 打乱 outside-agent feature vector 与完整 gain column 的对应关系。

这样保留：

- scene structure；
- out-agent effect；
- 同一 outside agent 的 K 次 replacement dependency。

---

# 15. Level 3D：Rank-Controlled Physical-Feature Analysis

我们进一步问：

> prediction gain 是否仅仅来自 distance rank / OOD 程度，还是与未来 interaction-related physical features 仍存在额外结构关系？

建立：

\[
D_s(o,i)
=
\alpha_{s,o}
+
f(r_{s,i})
+
\beta^\top x_{s,i}
+
\varepsilon_{s,o,i}.
\]

其中：

- \(s\)：scene；
- \(o\)：被换出的 agent；
- \(i\)：被换入的 agent；
- \(\alpha_{s,o}\)：scene × out-agent fixed effect；
- \(r_{s,i}\)：outside agent distance rank；
- \(f(\cdot)\)：允许 rank 非线性影响；
- \(x_{s,i}\)：future physical features。

---

## Physical features

可以使用旧诊断已有：

\[
d_{\text{hist}}
\]

\[
d_{\text{future,min}}
\]

\[
\Delta d
\]

\[
v_{\text{future,avg}}
\]

等。

但因为：

\[
\Delta d
=
d_{\text{hist}}
-
d_{\text{future,min}},
\]

三者不能同时直接进入同一个 regression。

例如可以分别测试：

\[
rank+\Delta d+v_{\text{future,avg}}
\]

或：

\[
rank+d_{\text{future,min}}+v_{\text{future,avg}}.
\]

---

## Interpretation

如果控制 rank 后：

\[
\beta_{\text{future}}>0
\]

仍存在稳定结构，则只能说明：

> selection headroom 不仅与距离 rank 有关，还与未来 interaction-related physical information 系统相关。

不能声称已经把：

> true agent value

和

> model OOD fragility

完全分离。

---

# 16. Level 4：与旧诊断做 Convergent Analysis

旧诊断中的 heuristic critical agent 不作为新实验 ground truth。

它只用于 scene-level cross-diagnostic analysis。

原 spec 已经保留：

- Excellent / Good / Medium / Poor / Range；
- candidate pool size buckets；
- legacy critical-agent-related variables。

---

## 16.1 Performance tier

比较：

- Excellent
- Good
- Medium
- Poor
- Range

场景中的：

\[
G_1,\quad
G_2,\quad
P_{\text{beneficial}}.
\]

---

## 16.2 Candidate pool size

比较：

- \(<20\)
- \(20{-}40\)
- \(40{-}60\)
- \(60+\)

对应的 selection headroom。

---

## 16.3 Interpretation

如果旧诊断中困难的 scenes 同时具有更大的：

\[
G_r
\]

则说明：

> geometric heuristic diagnosis 与 model-driven oracle diagnosis 得到 convergent evidence。

如果二者不一致：

> 则说明旧的 geometric criticality 不一定能够代表真正的 prediction utility。

这同样是有价值的结果。

---

# 17. 最终需要报告的核心变量

### Scene-level

\[
N_s,\quad K,\quad J(S_0)
\]

\[
G_1,\quad G_2,\quad G_3
\]

\[
P_{\text{beneficial}}
\]

以及：

- performance tier
- candidate pool bucket

### Swap-level

\[
D_s(o,i)
\]

以及：

- in-agent rank
- out-agent rank
- \(d_{\text{hist}}\)
- \(d_{\text{future,min}}\)
- \(\Delta d\)
- \(v_{\text{future,avg}}\)

### Outside-agent-level

\[
\overline{\Delta J}_i
\]

\[
\widetilde{\Delta J}_i
\]

\[
P_{\text{beneficial},i}
\]

\[
\Delta J_i^{\max}
\]

---

# 18. 这个实验最终只回答三个问题

### Question 1

固定：

\[
K
\]

以后，distance Top-K 是否存在明显 selection headroom？

看：

\[
G_1,G_2,G_3.
\]

---

### Question 2

这种 headroom 是极少数偶然搜索结果，还是系统性结构？

看：

\[
P_{\text{beneficial}}
\]

matched random search 和 structural permutation test。

---

### Question 3

这种结构是否与未来 interaction-related physical information 有关系？

看：

\[
rank
+
future\ physical\ features
\rightarrow
\Delta J.
\]

如果三层证据都成立，才真正支持：

> **改进现有 distance-based candidate selection 是一个具有实际性能空间的研究问题。**

