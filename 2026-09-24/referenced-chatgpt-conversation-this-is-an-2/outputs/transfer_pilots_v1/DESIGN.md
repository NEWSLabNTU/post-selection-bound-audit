# 共享场景面板的 Oracle 组合迁移 Pilot

版本 1.0 · 2026-09-30 · 探索性研究设计

## 1. 研究问题与两个 pilot

研究问题是：**模型 A 用真实未来轨迹选出的最优固定预算组合，对模型 B 是否仍有益？**

| Pilot | 预先指定的模型对 | 检验内容 |
|---|---|---|
| P1：跨 checkpoint | SkillFormer v3 ↔ v2；v1 通过兼容性核查后作为附加模型对 | 同一模型家族的组合偏好能否在训练阶段不同的 checkpoint 间保持 |
| P2：跨预测模型 | SkillFormer v3 ↔ 原直接轨迹 Wayformer | 给定共同输入域和评价目标，组合效应能否跨这两个实现迁移 |

P2 同时报告归一化组合敏感性，作为附属描述。它不构成 skill-latent 的因果消融。
旧 checkpoint 通常来自不同训练阶段，不能视为独立随机训练重复。两个 pilot 共用
同一个 50 场景面板和 v3 结果，不重复做候选池提取或高阶组合搜索。

## 2. 共同实验域与场景面板

只使用已核验的 nuPlan-mini eligible pools：原非 Top-K 过滤、100-track cap、历史
有效性和缺失帧表示全部沿用。ego 固定在第 0 行；可替换预算为 K=18 个邻车，
模型输入共 19 个 agent。完整 pool 持久化的距离全序保持不变；替换后按该全序排列。
保留数值 ID 特征，不重编号。ego 历史、map、坐标变换、未来 30 帧 XY target 不改变。

从 221 个 N>K 场景中抽取 50 个。按完整 timestamp+vehicle recording 分组，把同一
recording 的所有 DB segments 合并。组与场景按 seed=20260930 的 SHA256 固定顺序
进行 round-robin 抽样；若 eligible recording 为 40 个，50 场景覆盖全部 40 组。
仅依据 recording、scene identity 和合法池条件抽样，完全不读取 G1、ADE 或旧 critical 标签。
保存 IDs、pool/metadata hashes、recording 和抽样规则。坏数据或失败模型不得自动换场景。

这是 recording-balanced panel，其均值描述这个固定面板；不能把它当成 221 场景的
简单随机抽样估计。既有 v3 结果已经观察过，pilot 的置信区间仍属于探索性描述。

## 3. 共同目标和完整动作域

对每个场景使用同一个距离 baseline，而不是让 A 和 B 各自生成一个 baseline：

\[
S_0(s)=\operatorname{TopK}_{\mathrm{distance}}(\mathcal A_s),\qquad |S_0|=18.
\]

单轨迹 SkillFormer 的预测直接使用；Wayformer 若输出多个模式，仅使用模型 score
最高的模式。mode 选择不得读取 GT。共同目标为：

\[
J_{s,m}(S)=\frac{1}{30}\sum_{t=1}^{30}
\left\|\widehat{\boldsymbol y}_{s,m,t}(S)-\boldsymbol y_{s,t}\right\|_2,
\qquad m\in\{A,B\}.
\]

每个模型均评估 no-op 加全部合法 1-swap：

\[
\mathcal U_s=\{\varnothing\}\cup
\{(o,i):o\in S_0,\ i\in\mathcal A_s\setminus S_0\},\qquad
|\mathcal U_s|=1+K(N_s-K).
\]

不使用 rank≤40 cutoff。动作身份为 `(scene_id,out_token,in_token)`；跨模型先按 token
对齐矩阵，再读取动作收益，不使用原矩阵行列位置作为身份。

## 4. 源模型 oracle 与双向迁移

\[
D_{s,m}(o,i)=J_{s,m}(S_0)-J_{s,m}(S_0-\{o\}+\{i\}),\qquad
D_{s,m}(\varnothing)=0.
\]

\[
G_{1,m}(s)=\max\left(0,\max_{(o,i)}D_{s,m}(o,i)\right).
\]

预设决策容差 \(\tau=10^{-5}\,\mathrm m\)。该值高于既有跨设备矩阵偏差与 ordering
偏差量级；它是 pilot 数值容差，不是实用收益阈值。每个模型重复 baseline 3 次，
重复最优、最差和最接近容差的干预；超过容差就停止。

若最大收益不超过 τ，源动作选 no-op；否则取最大收益动作。精确 ties 按换出 rank、
换入 rank 的固定顺序处理。原始 G1 仍单独保留，不将微小正收益改写成负数。

\[
a^*_{s,A}=\begin{cases}
\varnothing,&G_{1,A}(s)\le\tau,\\
\arg\max_aD_{s,A}(a),&G_{1,A}(s)>\tau,
\end{cases}
\qquad
T_{A\to B}(s)=D_{s,B}(a^*_{s,A}).
\]

同样计算 B→A。负 T 原样保存。逻辑检查要求 \(T_{A\to B}\le G_{1,B}+\tau\)。
因为 B 也保存完整 D，双向迁移可直接读取，不需要每个方向再跑一轮模型。

## 5. 主指标与零分母处理

| 指标 | 定义/目的 |
|---|---|
| 平均有符号迁移 | \(\overline T=\frac1n\sum_sT_{A\to B}(s)\)，回答目标 baseline 是否实际下降 |
| 改善/恶化/数值持平 | T>τ、T<−τ、其余；整体和 source-active 条件结果均报告 |
| 平均 ADE 的相对下降 | \(\sum_sT_s/\sum_sJ_{s,B}(S_0)\)，目标模型自身 baseline 归一化 |
| 总体 headroom 保留比例 | \(Q_{A\to B}=\sum_sT_s/\sum_sG_{1,B}(s)\)，保留负值 |
| 单场景保留比例 | \(q_s=T_s/G_{1,B}(s)\)，仅当目标 G1>τ；其余写 null 并计数 |
| 精确动作一致率 | A 和 B 的 oracle token pair/no-op 是否相同，只作描述 |

当整个面板没有目标 G1>τ 时，总体 Q 写 null。不能用人为 epsilon 分母制造巨大比例，
也不能把负迁移截断至 [0,1]。逐场景 q 的中位数是附属结果，不用平均 q 替代总体 Q。

## 6. 不增加前向的随机动作对照

穷举 r=1 时，预算 B 等于全部动作数，best-of-B 无放回随机搜索必然与 oracle 一样，
不能检验迁移结构。采用均匀单次合法 swap 的精确期望：

\[
\mu^{\mathrm{random}}_{s,B}
=\frac{1}{K(N_s-K)}\sum_{o,i}D_{s,B}(o,i),\qquad
E^{\mathrm{transfer}}_s=T_{A\to B}(s)-\mu^{\mathrm{random}}_{s,B}.
\]

在源模型 no-op 场景，迁移和配对 random 都执行 no-op、期望为 0。源模型 active
场景才比较随机 swap。必须同时报告 T>0 和 T−random>0；优于负收益 random 本身
不表示改善 baseline。

两个附属对照从同一个 D 计算：固定 A 选择的 out、均匀随机 in；固定 A 选择的 in、
均匀随机 out。前者用于检查跨模型收益是否主要来自移除一个共有的有害邻车；后者
描述收益是否依赖特定换出对象。二者都是干预域内的条件对照，不用于证明真实因果价值。

## 7. P2 的组合敏感性与精度混杂

\[
R_m(s)=\frac{G_{1,m}(s)}{J_{s,m}(S_0)},\qquad
\delta R(s)=R_A(s)-R_B(s).
\]

同时报告原始 G1、R、baseline ADE、beneficial swap fraction。依据目标 baseline
ADE 的预设区间 [0,.1)、[.1,.2)、[.2,.4)、[.4,+∞)，以及 N 的 [19,40)、[40,60)、
[60,+∞) 区间分层。分层不参与场景抽样。所有数字都在共同面板重新计算，不能直接
使用历史 0.2474 和 0.3892 的总体均值作 matched comparison。

归一化与分层只帮助描述精度相关混杂，不能完全控制架构、模态数、训练目标、训练数据
或训练阶段差异。因此 P2 只能支持给定两个实现的迁移和敏感性差异。

## 8. 不确定性、验收与结论边界

按完整 recording 重采样 2000 次，对所有模型和方向使用同一组 cluster draws。
报告 T、T−random、Q、beneficial proportion 和 δR 的配对描述性 95% bootstrap
区间，不把 swaps 当独立样本，不进行择优方向或择优子集的显著性叙述。

代码验收包含 pool/hash、固定 S0、全域矩阵、track alignment、checkpoint strict load、
全局 USE_HISTORY 与保存配置的一致性、eval/frozen 状态、数值重复和恢复签名检查。
v3 的既有矩阵仅在 checkpoint、VAE/stat、完整代码 inventory 与 pool hashes 一致，
且动作重放通过后复用；不能凭文件名复用。v1 若不兼容，明确记录，不跳过 state keys。

| 结果形态 | 本 pilot 能支持的解释 |
|---|---|
| T 稳定为正，同时优于随机动作 | 给定模型对的 oracle 组合效应具有可迁移的对齐 |
| 仅 checkpoint 间稳定，跨模型弱 | 当前信号可能更依赖模型家族及共享训练实现 |
| T 弱或为负 | 这些模型对的最优组合偏好不稳定 |
| T>0 但固定-out 对照几乎相同 | 迁移可能主要由共有的换出效应解释，需要限制 incoming 价值的表述 |

oracle 动作利用未来 GT 选出，迁移评价使用同一 GT；即使迁移稳定，也不能直接证明
部署时能学到 selector，或证明 agent importance 是场景内在因果属性。弱迁移也不证明
selector 不可行。训练数据 provenance 的已有局限继续保留；本设计不扩展成 full
nuPlan 泛化验证、模型重训或 r≥2 搜索。
