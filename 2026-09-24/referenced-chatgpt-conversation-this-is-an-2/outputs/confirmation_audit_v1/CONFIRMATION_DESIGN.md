# 独立录制日志上的组合改善结构迁移确认

## 目标与固定比较

确认旧面板上的弱迁移信号能否在新的录制日志上重复出现。固定源模型 A=SkillFormer v3；固定目标 B₁=SkillFormer v2、B₂=直接 Wayformer。三个 checkpoint、外部 VAE、z buffers 与预测接口沿用已审核 pilot，模型保持 frozen。确认面板不使用旧 mini 的场景或同次录制的其他片段。

当前第一阶段只核查来源及数据可用性。新面板规模与日志覆盖待原始输入可用性核查后、预测前固定；不据新收益改变规模、场景选择或模型。

## 完整 r=1

沿用原预处理后、Top-K 前的 eligible pool A_s；邻车 K=18，ego 固定占一行。原距离排序、first-seen cap100、history 筛选、padding 和 mask 均保持原管线含义。所谓 full 是此 eligible pool，不能写成原场景所有 actor。

令 N_s=|A_s|>18，baseline S₀,s 为原 distance Top-K，完整动作域为

\[
\mathcal U_s=\{(o,i):o\in S_{0,s},\;i\in\mathcal A_s\setminus S_{0,s}\},
\qquad M_s=18(N_s-18).
\]

每次替换固定 18 个邻车，再按原距离顺序排列。统一 objective 为单条 ego-local XY 轨迹 ADE：

\[
J_{m,s}(S)=\frac{1}{30}\sum_{t=1}^{30}
\|\widehat{\mathbf y}_{m,s,t}(S)-\mathbf y_{s,t}\|_2,
\qquad D_{m,s}(o,i)=J_{m,s}(S_0)-J_{m,s}(S_0-o+i).
\]

SkillFormer 输出单轨迹；直接 Wayformer 保留原已验证 `num_query=1` 评分最高轨迹接口及 XY 通道。本比较使用共同 19 行输入，不能与直接模型原生 20 行、minADE@6 混写。新面板每模型完整枚举 M_s 个动作，不使用 rank cutoff 或目标模型辅助选择。

## 固定源模型 Top-5%

\[
q_s=\max(1,\lceil0.05M_s\rceil),\qquad
Q_{A,s}=\operatorname{Top}_{q_s}\{D_{A,s}(a):a\in\mathcal U_s\}.
\]

仅 A 的矩阵决定 Q；两个目标使用同一动作集合。exact ties 按原 outgoing rank、incoming rank 解开。不加入 no-op、不筛掉负源收益，不扫描百分比。q=1 的场景保留并报告数量。

目标实际改善及随机控制：

\[
U_{A\to B,s}=\frac{1}{q_s}\sum_{a\in Q_{A,s}}D_{B,s}(a),\qquad
R_{B,s}=\frac{1}{M_s}\sum_{a\in\mathcal U_s}D_{B,s}(a),\qquad
E_{A\to B,s}=U_{A\to B,s}-R_{B,s}.
\]

U>0 表示优于目标 baseline；E>0 仅表示优于完整 shell 的均匀随机 1-swap。R 是精确期望，既不做 best-of-random，也不包含 no-op。负 U 和负 E 均保留。

保留完整矩阵的逐场景 Spearman 相关性、U/J₀ 与 E/J₀。J₀≤10⁻⁵ m 时只把归一化指标记缺失；常量矩阵的相关性记缺失，原始收益继续报告。Top-1 是此前 epsilon-gated 背景对照，不改变主要 Top-5% 定义。

## 汇总与判断

场景等权汇总；以完整 recording 为重采样单位，沿用 2,000 次 bootstrap 和 95% percentile 区间，两个目标使用相同 draws。目标配对比较保留原定义：B₁−B₂ 的 Spearman、U/J₀、E/J₀，在相同有效场景上计算。两目标原始 U、E 及其区间分别展示。

分别判断实际收益、相对随机优势和两目标配对差，不以某一项为正替代另一项。确认结果与探索性旧面板分开报告，不在看到结果后合并以获得更有利结论。不据区间跨零宣称不可迁移；不将同模型/跨模型差异解释为预测头的因果效应，也不将本确认实验视为可部署 selector。

## 来源证据等级

日志独立于旧诊断，可由录制清单直接验证。相对全部已检查 mini 的独立性也逐日志验证。SkillFormer mini-only 来源保留用户声明；VAE/direct 的历史样本绑定若未恢复，保持 unknown 并在结果中披露。来源未知不会被改写为已认证训练未见，也不妨碍继续获取和核查新日志。
