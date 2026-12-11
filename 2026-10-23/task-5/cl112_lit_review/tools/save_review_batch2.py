import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]/'raw'
cards=json.loads((R/'reviewed_cards.json').read_text(encoding='utf8'))
def add(pid,short,title,authors,year,pages,task,budget,actions,oracle,policy,controls,stats,finding,quote,qref,relations):
    c=dict(id=pid,short=short,title=title,authors=authors.split(';'),year=year,venue='arXiv 预印本；正式 venue 待 API/出版方核对',url='https://arxiv.org/abs/'+pid,pages=pages,task=task,budget=budget,actions=actions,oracle=oracle,policy=policy,controls=controls,stats=stats,finding=finding,quote=quote,qref=qref,relations=relations)
    cards[:]=[x for x in cards if x['id']!=pid];cards.append(c)
add('2312.02467','HOIST','Object Importance Estimation using Counterfactual Reasoning for Intelligent Driving','Pranay Gupta;Abhijat Biswas;Henny Admoni;David Held','2023；实读 v2 (2024)','1–9，含全部参考文献，无独立附录',
'CARLA 六条路线中的对象重要度；409 个 13 秒视频，188 名标注者，每视频至少 5 人；642 个重要对象（597 车、45 行人）；以 LAV 预测 ego 路径及人类重要度标签评估。',
'§IV 使用预训练 LAV；K=20 是预测路点数，并非固定邻居预算。没有保持 K 的输入选择器。',
'§IV-A 删除对象框内 LiDAR 点，比较原预测与删除后预测；§IV-B 还模拟停车、加速、45 度变道及 ego 防御动作。没有同场景截断外候选换入。LAV 忽略车后对象时，以过去 5 步常速度替代。',
'Removal Score 是两次预测路点的距离和，不是预测误差对未来真值的收益，更不是合法单次动作的非负最大值。OTF1 是跨分类阈值最佳 F1，不是输入 oracle。',
'移除得分和速度反事实得分可基于观察计算；两者经全数据 min-max 归一化后取最大，行人按距离打分。未部署为输入选择策略或报告 oracle 兑现。',
'Table II 比较 removal-only、velocity-only 与组合：AP .466/.621/.710。无删除后补入、均匀随机候选精确期望或学习单删对随机单删。',
'§IV/V 人类标注评估与最优阈值 F1；未报告预登记、封存 confirmation、vehicle-day 等权、聚类区间或多重比较校正。全数据归一化及最优阈值不能当作前瞻选择器证据。',
'§V-A Table I AP .710；§V-D 明示预测器错误导致错误重要度。删后预测变化与未来真值误差改善必须分开；其“potential importance”还包含运动反事实危险。',
'The Removal Score identifies vehicles that affect the ego vehicle’s trajectory in the current state.','§IV-A，PDF p.4',
[['相邻','§IV-A 删除作用由预测差异定义，非未来真值误差收益 oracle。'],['相邻','§IV 给观察可得重要度，但未评估输入选择策略的留出 oracle 兑现。'],['相邻','§IV 有删除和运动扰动，没有删除后同场景补入分解。'],['相邻','§V 重要度评分评估，不是学习删除策略竞争。'],['部分重叠','§IV/V 区分当前影响与潜在危险并诊断预测错误；未比较日级 H/L。'],['相邻','§V 人类标签评估，没有封存确认和按日相依分析。']])
add('2502.16589','Co-MTP','Co-MTP: A Cooperative Multimodal Trajectory Prediction Framework with Multi-View Temporal Information','Xinyu Zhang;Zewei Zhou;Zhaoyi Wang;Yangjie Ji;Yanjun Huang;Hong Chen','2025；实读 v3','1–7，含全部参考文献，无独立附录',
'V2X-Seq 车路协同多模态周车预测；超过 5 万个 10 秒片段，每片切 20 样本，3 秒历史预测 5 秒、降采样至 5 Hz。异质图融合车端/路端历史、AV 规划和路端未来预测。',
'§III-B 每节点最多 32 邻接边并有距离限制，不是固定 14 邻居单换；保留所有原始路端对象历史节点。端到端训练图融合模型，未冻结既有预测器。',
'多视角特征融合、图邻域限制和注意力；没有定义删除/替换单个输入或截断外同场景候选动作。',
'无合法动作收益穷举或非负 headroom；多模态 minADE 为输出预测评价。§III-A 用 ego 未来真值的五次插值模拟规划输入，不能把完整实验称为历史信息限定。',
'学习时空注意力与规划条件融合，非独立可部署 agent 选择器；无同动作集 oracle 对比。',
'Table II 移除多视角/未来信息组件；没有固定被删者下选入相对随机的对照或学习删谁对随机删谁。',
'§IV 未明确 vehicle-day 封存、等权或聚类推断；切片有重叠但文本不足以断言跨 split 泄漏。无预登记或多重比较校正说明。',
'Table I minADE .76；这反映多视角与未来规划条件框架，不能归为冻结模型的输入选择净收益。Tables III/IV 测 .2m 噪声与 .5s 延迟，没有 H/L 分析。',
'All the original objects’ history trajectories from the infrastructure are encoded in the graph nodes.','§III-B，PDF p.3',
[['相邻','§III/IV 是协同融合，没有动作穷举上限。'],['相邻','§III-A 使用真值模拟规划，不是仅历史输入选择器的 oracle 兑现。'],['相邻','§IV 组件添加消融不等于固定被删对象的 F/F_excess。'],['无关','§III/IV 未定义学习删除竞争策略。'],['相邻','§IV 噪声/延迟鲁棒性没有日级 H—L 或收益关联。'],['相邻','§IV 基准评估未报告预登记、封存或按日处理相依。']])
add('2306.14941','SIMMF','SIMMF: Semantics-aware Interactive Multi-agent Motion Forecasting','Vidyaa Krishnan Nivash;Ahmed H. Qureshi','2023；实读 v2','1–7，含全部参考文献，无独立附录',
'nuScenes 车辆/行人联合预测，按交互 clique 建模，CVAE、全局注意力和时变潜变量；有 closed-loop planning 验证。',
'§III-A clique 由规则动态裁剪，没有固定邻居 K；K×K 在文中还用作地图尺寸，不能误当 agent 预算。训练整体预测模型，非冻结 AutoBot。',
'§III-A 常速度外推得到最近未来距离，按类型阈值、相对方向、道路隔离线及可能未来车道重叠过滤交互边，构造 clique；没有单次删换的槽位协议或截断外换入。',
'没有输入动作 oracle；多模态最优预测误差是输出样本度量，不是选择上限。训练 posterior 使用未来轨迹不等于运行时使用未来真值。',
'§III-A 规则只需历史运动和地图；有去除语义/方向/障碍/重叠等消融，但没有同动作集的 selector-to-oracle 实现比例。',
'Table IV 比较 w/o S/T/A/B/O/D；无均匀随机删除或随机补入，也没有 F 分解。',
'§IV 按 nuScenes 基准报告误差；未见预登记、封存确认或 vehicle-day 聚类统计。',
'常速度最近接近距离结合语义过滤已有先例。Table II 4 秒 FDE 1.18 对 ScePT 2.14，属于多组件模型比较；Table IV 3.5 秒 w/o D .76 优于 full .93，不能声称每个规则在每个时域均改善。',
'These techniques prune the cliques to include only the most relevant agents for decision-making','§III-A，PDF p.3',
[['部分重叠','§III-A/IV 直接裁剪输入交互并评价误差，缺少固定 K 单删换穷举。'],['部分重叠','§III-A 已用常速度最近距离和语义做历史可得选择，缺少 oracle 兑现与封存。'],['相邻','§IV 规则消融没有删后补入和随机候选精确期望。'],['相邻','§III 为规则剪枝及学习预测器，不是学习删除策略对随机删除。'],['相邻','§IV 组件敏感性不等于 H/L 或日级收益排序。'],['相邻','§IV 常规基准未报告预登记与按日相依处理。']])
add('2410.07191','Curb Your Attention','Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving','Ehsan Ahmadi;Ray Mercurius;Soheil Alizadeh;Kasra Rezaee;Amir Rasouli','2024；实读 v2 (2025)','1–8，含全部参考文献，无独立附录',
'CRiTIC 在 WOMD 做 AV/多目标预测（1.1秒→8秒），INTERACTION 做域泛化（1秒→3秒）；MTR 主干、AgentNet 与因果发现网络 CDN。',
'§IV 重训整体模型；对 DAE 的 Stop Gradient 仅阻止辅助损失直接改变表示，不是冻结预测器。推理阈值控制因果图边密度，没有固定邻居 K。',
'§IV-C 训练时因果 attention gating 与非因果通道噪声，推理噪声尺度归零、阈值离散化图；§V 按 CausalAgents 标签 RemoveNonCausal 删除所有非因果对象。无单次替换或截断外候选。',
'§V 的 Δ-metric 是每样本原/扰动误差差的绝对值后平均，不是有符号动作净收益；没有穷举 oracle。',
'CDN 用历史表征推断关系，推理可调图密度；没有同动作集下与未来真值 oracle 的前瞻兑现对比。',
'Table IV 去 DAE/CDN 组件；RemoveNonCausal 使用标签，不等于学习单删与随机单删。没有删除—补入分解。',
'WOMD validation/test 和 INTERACTION 域划分；没有预登记、封存一次性确认、vehicle-day 等权/聚类或多重比较校正。',
'§V/Fig.3 明确指出完全忽略社交也能得到 100% 删除鲁棒性，须结合关注程度判断；此论点对 C5 的敏感性解释是直接先例。Table IV 鲁棒性改善同时有 mAP 下降，不宜等同预测净收益。',
'For instance, for a socially ignorant (zero sparsity), we can achieve 100% robustness, but this is not favorable.','§V-B，PDF p.5',
[['部分重叠','§V 删除非因果输入并测误差变化，没有固定 K 单删换最大非负收益。'],['部分重叠','§IV 推理时由历史估计并门控邻居关系，未报告 oracle 兑现或封存。'],['相邻','§V 仅删除扰动，没有同场景补入分解及精确随机基线。'],['部分重叠','§IV 学习门控并与无门控模型比较，但重训且没有随机单删对照。'],['高度重叠','§V-B/Fig.3 已明确“鲁棒”可能仅因忽略交互；覆盖敏感性解释核心，未做日级 H—L。'],['相邻','§V 留出基准与域泛化不等同预登记、封存和按日统计。']])
(R/'reviewed_cards.json').write_text(json.dumps(cards,ensure_ascii=False,indent=2),encoding='utf8')
print('Saved completed cards:',len(cards))
