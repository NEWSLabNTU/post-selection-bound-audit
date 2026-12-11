# -*- coding: utf-8 -*-
import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]/'raw'
cards=json.loads((R/'reviewed_cards.json').read_text(encoding='utf8'))
def add(c):
 cards[:]=[v for v in cards if v['id']!=c['id']];cards.append(c)
add(dict(id='2504.09103',short='IMPACT',title='IMPACT: Behavioral Intention-aware Multimodal Trajectory Prediction with Adaptive Context Trimming',authors=['Jiawei Sun','Xibin Yue','Jiahui Li','Tianle Shen','Chengran Yuan','Shuo Sun','Sheng Guo','Quanyun Zhou','Marcelo H. Ang Jr'],year='2025；实读 v4 (2026)',venue='arXiv 预印本；RA-L 出版信息待 API/出版方核对',url='https://arxiv.org/abs/2504.09103',pages='1–19，正文、参考文献和 Supplementary §§1–9 全部',
task='WOMD marginal/joint motion forecasting，1.1秒历史→8秒未来；Argoverse 1/2 的 SIMPL/HiVT 集成；私有 870万训练/100万验证片段及实车部署。RMP-YOLO 编码、MTR 解码、意图与向量占用联合预测。',
budget='§3.3/附录4：编码器 KNN=16；解码器每模态 top-m=24 agent、top-n=192 map polyline。整体模型联合训练，不是冻结预测器输入端的固定 K 单次交换。',
actions='§3.3.3/4 由预测意图和占用分数剪枝解码上下文；意图权重 [0,1,1,1]，分别对应 ignore/nearby/overtaking/yielding。候选来自场景已编码对象，没有原生 K 外单次换入、保序压紧或删除后尾槽补入协议。',
oracle='无输入动作穷举上限。训练 winner-take-all 选择最接近真值的输出模态；附录算法用未来轨迹构造监督标签，但运行时使用预测意图，不能把训练标签误称推理泄漏或动作 oracle。',
policy='历史及地图生成的意图/占用分数用于推理期选择；Table 3 validation 对 all-agent、braid、二类/四类筛选及地图过滤作比较；没有同动作集的事后 oracle 兑现率和封存确认。',
controls='Table 3 从 all+dynamic 到 YOIN+occupancy，minADE .5718→.5652；没有均匀随机删/补、F 或 F_excess。训练模型参数不同（69.469M 对48.944M），不能当同一冻结模型上的纯输入净收益。',
stats='标准训练/验证/测试，Fig.6 在 validation 扫选择数量；未报告预登记、一次性封存 confirmation 或 vehicle-day 等权/聚类与多重比较校正。',
finding='已有显式固定数量 agent 筛选与预测收益/效率权衡。Fig.6 最佳数量24，平均原始43.85；Table3最终18.27ms比braid23.92ms快，但比all baseline14.67ms慢，不能泛称比全部输入更快。',
quote='We then select the top-m highest-scoring agents for downstream trajectory decoding.',qref='§3.3.3，PDF p.5',
relations=[['部分重叠','§3/4 有固定数量输入上下文裁剪与误差比较，未穷举冻结模型单删换。'],['部分重叠','§3.3/4.3 以历史可得预测意图选择 top-m，并有留出收益；没有同集 oracle 兑现。'],['相邻','Table3 agent/map 组件消融未定义删除与补入分解。'],['部分重叠','§4.3 学习筛选与 all-agent 比较，但重训且缺随机单删。'],['相邻','Fig.6 数量敏感性不是日级 headroom/策略收益或 H/L。'],['相邻','§4 为常规验证测试，未报告预登记及按日相依处理。']]))
add(dict(id='cadet',short='CaDeT',title='CaDeT: a Causal Disentanglement Approach for Robust Trajectory Prediction in Autonomous Driving',authors=['Mozhgan Pourkeshavarz','Junrui Zhang','Amir Rasouli'],year='2024',venue='CVPR 2024（CVF 出版方）',url='https://openaccess.thecvf.com/content/CVPR2024/papers/Pourkeshavarz_CaDeT_a_Causal_Disentanglement_Approach_for_Robust_Trajectory_Prediction_in_CVPR_2024_paper.pdf',pages='正文 PDF 1–11（出版页14874–14884）及 Supplementary 1–3，全读',
task='AGV2 5秒→6秒，WOMD 1秒→8秒，多目标车辆/行人等预测；DyHIN/DyHGT，因果/伪相关潜在表示解耦。',
budget='§4.1 所有100m内 agent/lane，非固定 K；6层DyHGT整体训练。推理只用因果表示；不是冻结既有模型的输入筛选。',
actions='§3 潜在特征软注意力和不确定性驱动干预；§4.3 测全部非因果 agent 删除及历史轨迹对抗扰动。§4.4 M4 随机替换跨节点/时间的潜在 pattern，不是同场景原生 K 外 agent 换入。',
oracle='无合法动作最大收益或穷举 oracle。PRS=[1−平均每样本绝对误差差/原误差]×100，是敏感性指标；minADE_K 的 K 为输出模态数。对抗优化至多100步、最大偏移1，非离散动作穷举。',
policy='推理用已学因果表示；不是历史输入单删换策略，也没有 oracle 兑现比例。训练未来真值用于损失和监督，无证据表明运行时使用未来真值。',
controls='Table4 原始/删除全部非因果；Table5 表示/时空/随机潜在干预消融。没有 F/F_excess、均匀截断外补入或学习单删对随机单删。',
stats='标准train/validation/test，另按城市分离 seen/unseen；表格给±但未说明 vehicle-day 聚类。未见预登记、封存一次确认、按日等权或多重比较校正。',
finding='鲁棒训练及删除敏感性有直接先例；其 PRS 不保留改善/恶化符号，不能替代净收益或 H/L。Supplement §3 明确干预只增加训练开销，推理仍保留解耦 attention。',
quote='In the inference stage, we only use causal patterns to make predictions.',qref='§3.5，PDF p.5 / 出版页14878',
relations=[['部分重叠','§4.3 真实数据上删除非因果输入并测变化，但非固定 K 单动作收益上限。'],['相邻','§3.5 使用学习因果表示，不是冻结输入选择器 oracle 兑现。'],['相邻','§4.4 随机潜在 pattern 替换与固定被删者的同场景 agent 补入不同。'],['相邻','§4.3 是标签删除测试，不是学习单删的竞争策略比较。'],['部分重叠','§4.1/4.3 明确定义绝对误差变化与PRS，覆盖敏感性诊断但无日级H/L。'],['相邻','§4.3 有城市留出，未报告预登记或vehicle-day推断。']]))
add(dict(id='load',short='Load-Aware Agent Selection',title='Load-Aware Agent Selection via Delay Prediction in V2X Cooperative Perception',authors=['Sumiko Miyata','Takamichi Miyata','Yasir Ali','Irfanullah Khan','Paul Harvey'],year='2026（作者稿）',venue='作者公开稿；作者页面称GLOBECOM 2026 to appear，未据此认定正式出版',url='https://paul-harvey.org/publication/2026-v2x-computational-offload/2026-v2x-computational-offload.pdf',pages='1–6，含全部参考文献，无独立附录',
task='车路协同LiDAR 3D车辆检测而非轨迹预测；V2XSet仿真、2–7个合作agent，2833测试帧；PointPillars与V2X-ViT。',
budget='§III 按预测时延≤500ms筛选，数量动态、无固定K；在V2X-ViT融合前筛特征，全文未明确冻结checkpoint或重新训练细节，不能补猜。',
actions='传输前共享标量GPU负载元数据，以M/G/1非抢占队列模型预测端到端时延，跳过预计超时agent并抑制特征传输；无单次删除替换、截断外换入或固定槽位。',
oracle='无误差最优oracle或穷举；队列期望时延是分析模型预测，不是未来真值感知收益最优。',
policy='当前负载/服务时间等决策时信息可得，规则可部署；§IV比较全融合、不融合和时延过滤，无同动作集oracle兑现。',
controls='全融合与ego-only基线；高负载概率p扫描，没有同数量随机删除、随机补入或F分解。',
stats='§IV 2833帧测试及合成负载p=0到1；没有按日相依、封存确认、预登记或多重比较说明。元数据流量未计入通信测量并明确称开销可忽略。',
finding='§IV-C p=.5时AP约提升6个百分点、流量约减50%；p=1所有合作agent被排除，结果回到ego-only。覆盖主动剔除有害输入的宽泛思想，但目标是时延与3D检测。',
quote='Only agents in Nactive are selected for subsequent feature exchange and fusion.',qref='§III-B，PDF p.4（变量排版规范化）',
relations=[['相邻','§III/IV 协作感知过滤非轨迹误差动作oracle。'],['部分重叠','§III/IV 当前信息驱动选择且比较下游收益，但无固定K或oracle兑现。'],['相邻','§IV 有全融合/不融合，没有固定被删者下补入分解。'],['相邻','§III 队列规则过滤不是学习删除策略。'],['相邻','§IV 负载敏感性扫描不同于日级H/L。'],['相邻','§IV 测试帧评估未采用预登记与按日相依纪律。']]))
(R/'reviewed_cards.json').write_text(json.dumps(cards,ensure_ascii=False,indent=2),encoding='utf8')
print('Saved',len(cards),'full-read cards')
