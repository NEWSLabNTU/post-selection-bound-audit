# 1 case+5高headroom未获益controls（离线）

严格按用户实验设计执行；不训练、不拟合gate。源数据为先前通过50/50复现gate的原配置复跑。

## 选择口径

固定case为`0473517ac5465df7__0`。其余99个scenes的G1上四分位门槛为0.088468641m；“未改善或接近0”定义为跨5 seeds的meanΔ≤0或abs(meanΔ)≤0.001m。共11个合格候选；按log(J0,G1,action-space size)经全100scene IQR尺度标准化后的欧氏距离选最近5个；同距离按scene ID排序。特征对比未参与匹配或挑选controls。

case J0=3.240m，高于所有合格候选，最高候选J0仅1.463m。这里是最近可用对照，不是充分匹配的因果病例对照；不设置假装通过的caliper，不静默放宽标准。全部11个候选、距离和比例偏差已保存。

## 输出

- `REPORT.md`：1case+5controls关键表、三层比较及结论。
- `six_scene_summary.csv`：J0/G1/action数、gain分布、BASE/COVERAGE U、跨seedΔ及方差、排名、no-op和outgoing列表。
- `selected_actions.csv`：60条实际决策，含每seed的action index/outgoing/incoming、记录U、原cached D、true gain竞争排名（包含与不含no-op）、regret、capture、score和proposed action。
- `action_space_gains.csv`：6scenes全部3366个候选动作的cached D与v3float32 gain，不含no-op。
- `selected_coverage_36d.csv`：每个所选swap的36个raw值、当前scene百分位、对应fold outer-train normalization z；no-op不填0冒充swap。
- `coverage_36d_comparison.csv`：各arm所选swap的跨seed均值及其差值。BASE行是其所选动作对应的coverage描述，BASE本身并不使用该branch。不同fold的z来自各自原outer-train normalization，不重新估计。
- `set_interaction_comparison.csv`：已有预测future距离/距离reduction的覆盖唯一性、closest-outgoing时间持续性、incoming对selected的distance-profile RMS相似度；另列offline oracle outgoing结构。
- `action_gain_rankings.png`：全action+no-op的真实gain排序，以及5seeds的BASE/COVERAGE选择。
- `coverage_36d_contrasts.png`：case内对比绝对值最高12维，随后对比五个controls；这是事后描述，不是验证gate或选择输入的性能结论。
- `matching_specification.json`、`eligible_controls.csv`、`provenance.json`：完整匹配口径、候选池和来源指纹。

排名采用v3同口径float32 gains，competition rank=1+严格更高gain动作数，tie共享名次。未swap的action-only rank为空；no-op的with-noop rank用U=0计算。G1使用原缓存精度，selected_actions另存原D与记录U，二者仅可能有float32取整差异。

候选“冗余”只报告相对ego的六点距离profile RMS相似度；未将其冒称2D轨迹重叠或碰撞。使用的predicted future/36D来自既有缓存，不新加selector输入。J0、G1、D、U、oracle rank与gain-gap只用于匹配或分析，**禁止作为在线gate输入**。

## 复现

服务器：

```bash
cd /root/autodl-tmp/coverage_diagnostics_v1
/root/autodl-tmp/envs/confirmation/bin/python case_control_analysis.py
```

只读缓存、结果和checkpoint normalization，脚本不构造模型或optimizer。原运行环境已有NumPy和PyTorch，不需安装训练依赖。

图可在有NumPy/matplotlib的机器上生成：

```bash
python plot_case_control.py --dir /path/to/case_control_v1
```

本轮没有评估gate准确率、阈值或收益，不训练新模型；是否进入gate验证必须基于这一步的证据另行决定。
