import json,re
from pathlib import Path
P=Path(__file__).resolve().parents[1];R=P/'raw'
def read(n):return json.loads((R/n).read_text(encoding='utf8'))
def save(n,x):(R/n).write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf8')
rows=read('r3_classification.json'); edges=read('r4_final_edge_candidates.json'); reviews=[b for b in read('r4_b_reviews.json') if not any(x['id']==b['id'] and x['grade']=='A' for x in rows)]
notes={
3:('摘要、§3.6/4.1及Table3/4','JTA/JRDB/ETH等，9→12步@2.5Hz；缺失模态、关键点和时间帧mask。','遮蔽模态/身体关键点/时间步，未选择整个输入agent身份。'),
215:('摘要、§3/4.1及附录A.3','六个预训练数据集；NBA2→4s、JTA3.6→4.8s、AMASS/3DPW姿态；随机关键点与10%帧mask。','预训练缺失身体关键点/时间步，不是选择整agent。'),
271:('摘要、§IV实验设定及干预对象','nuPlan Pittsburgh35058→nuScenes，10%WOMD→nuPlan20756；100epoch、六输出模态。','干预潜在因果变量而非输入agent身份。'),
99:('摘要、§4/消融','ETH/UCY3.2→4.8s，best20，150epochs；端到端学习稀疏图。','有交互边门控，但未见冻结预测器选择实验、输入oracle或随机agent选择对照，不满足新增A交集。'),
95:('摘要、§4.1及输入噪声定义','STGAT/PECNet、ETH/UCY和合成分离距离域，五seed；第三输入特征为曲率噪声α1–64。','域/特征扰动与因果表征学习，非整个输入agent选择或反事实替换。'),
97:('摘要、§4.1及训练图','ETH/UCY/SDD；反事实轨迹表示与交互/环境表示融合，端到端训练。','反事实用于目标轨迹/表示学习；未见冻结/输入oracle/随机agent选择交集。'),
218:('摘要、§4及设定','STGAT、ETH/UCY噪声第三特征，八个合成分离距离域10k/3k/5k。','域生成与潜在因果表示，非输入agent删换选择。'),
82:('摘要、§5','NGSIM/INTERACTION，3→5s，S/CS-LSTM/MFP；域对比和潜变量解耦。','因果域表示与风格迁移，非整agent选择。'),
136:('摘要、§4','冻结编码器配post-hoc重构解码器；Shifts388406/36804及Argoverse1左/右转/速度OOD。','重构历史片段诊断分布漂移，未作用于输入agent身份。'),
133:('作者机构公开稿摘要、§V-A/B，PDFpp.12–17','Argoverse333k五秒片段，minADE/minFDE；曲率噪声训练α2测试α6，测试删除20%内部时间帧而保留首尾。','图注意力/时间帧屏蔽和传感噪声，不是整个agent的删换/反事实；不满足新增A交集。'),
134:('作者预印本摘要、§4.3/4.4及限制','Argoverse2标准focal agent协议，30epochs、batch32；另三seed；validation评估，潜在intent/style交换。','反事实作用于intent/style潜变量，非输入agent身份；无同动作H。')}
nextnum=max(x['original_index'] for x in rows if isinstance(x['original_index'],int))+1
def admit(p,rr,ss,reason,src,read_complete=True):
 global nextnum
 pid=p['id'];old=next((x for x in rows if x['id']==pid),None)
 if old is not None and old['grade']=='A':return
 if old is None:
  old=dict(p,grade='B',original_index=nextnum,priority='P3',source=src,reclassification_reason=reason);rows.append(old);nextnum+=1
 reviews[:]=[x for x in reviews if x['id']!=pid]
 reviews.append(dict(id=pid,original_index=old['original_index'],title=old['title'],url=old['url'],year=old['year'],read=rr,setting=ss,reason=reason,level='B：仅读摘要及实验设定，非全文',reading_complete=read_complete))
for ei,(rr,ss,reason) in notes.items():
 p=edges[ei-1];ex=p.get('externalIds') or {};pid=ex.get('ArXiv') or ex.get('DOI') or p['paperId'];url='https://arxiv.org/abs/'+ex['ArXiv'] if ex.get('ArXiv') else 'https://doi.org/'+ex['DOI']
 if ei==133:url='https://ira.lib.polyu.edu.hk/handle/10397/120309?mode=simple'
 if ei==134:rr+='；https://www.preprints.org/manuscript/202607.2010'
 admit(dict(id=pid,title=p['title'],year=str(p['year']),venue=p.get('venue') or 'arXiv 预印本',url=url),rr,ss,reason,'最后一轮引用edge '+str(ei))
extra=[
('2410.19639','Planning-Aware Diffusion Networks for Enhanced Motion Forecasting in Autonomous Driving','2024','https://arxiv.org/html/2410.19639v1','arXiv 预印本','摘要、§III-A/IV-A–C HTML（PDF404）','Argoverse；§IV-C称训练/验证各载入1000样本，AdamW 1e−5；minADE/FDE/MR/Brier。','全agent多模态融合和规划信息，非输入agent删换选择。'),
('2509.10080','BEVTraj: Map-Free End-to-End Trajectory Prediction in Bird’s-Eye View with Deformable Attention and Sparse Goal Proposals','2025','https://arxiv.org/abs/2509.10080','arXiv 预印本','摘要、§IV-A/B','nuScenes约32k/9k，AV2Sensor28k/6k；2→6s；30epochs，batch8；端到端。','选择BEV位置和输出目标候选，不是整agent身份选择。'),
('2107.10297','Rethinking Trajectory Forecasting Evaluation','2021','https://arxiv.org/abs/2107.10297','arXiv 预印本','摘要、§3.1 PDFpp.3–4','64次预训练GA3C-CADRL rollout拟合CIOC代价，单轮车避碰示例；规划梯度加权ADE。','评估指标加权，不是输入agent选择；不是所找ECCV2026。'),
('2609.04364','Scalable Edge-assisted Fusion and Path Prediction for Connected Autonomous Vehicles','2026','https://arxiv.org/abs/2609.04364','arXiv 预印本','摘要、§V/VI设定及oracle定义','CAV仿真最多31车；Kcav0/2/4/8/N−1，每配置50帧；300ms AoI；对比随机协作者及GT检测增益greedy oracle。','V2X感知贡献者选择，用户指定B；其oracle不是预测输入动作ADE。'),
('10.1145/3648622','CASTNet: A Context-Aware, Spatio-Temporal Dynamic Motion Prediction Ensemble for Autonomous Driving','2024','https://doi.org/10.1145/3648622','ACM Transactions on Cyber-Physical Systems（API）','作者机构摘要及其中实验范围；实验细节未取得，作者PDF索引502','nuScenes，CNN及图预测骨干，动态上下文ensemble/轨迹融合；性能、延迟、模型规模消融。','选择专家输出而非输入agent；新增A严格标准下只计B。'),
('10.3390/s26020479','Atten-LTC-Enhanced MoE Model for Agent Trajectory Prediction in Autonomous Driving','2026','https://doi.org/10.3390/s26020479','Sensors（出版方）','摘要、§4.1 PDF','Argoverse单目标与INTERACTION多目标；随机7:1:2，minADE6/minFDE6；MoE端点生成。','MoE专家/特征融合，非agent删除或输入oracle。'),
('2507.08563','STRAP: Spatial-Temporal Risk-Attentive Vehicle Trajectory Prediction for Autonomous Driving','2025','https://arxiv.org/abs/2507.08563','IEEE ITSC（出版方）','摘要、§III/IV-A PDFp.5','NGSIM7.7M/HighD17.7M目标片段，3→5s，7:1:2；风险损失及attention整体训练。','风险注意力训练，未见冻结输入选择、输入oracle或随机选择基线。'),
('2607.09741','SWIFT: A Small-World Interaction Framework for Flow-Aware Trajectory Prediction in Autonomous Driving','2026','https://arxiv.org/abs/2607.09741','IEEE TPAMI（API）','摘要、Algorithm1、§IV-A/B/C','nuScenes/MoCAD/NGSIM；图结构模拟退火随机增删换边但优化拓扑代价，随后整体训练；噪声ρ0/3/6，60%训练及跨地点评估。','随机增删换是结构优化内部提案，不是随机agent选择对照；拓扑最优不是未来误差oracle，未见冻结预测器的选择比较。')]
for pid,title,yr,url,venue,rr,ss,reason in extra:
 admit(dict(id=pid,title=title,year=yr,url=url,venue=venue),rr,ss,reason,'F6原分面补完及目标范围核验',pid!='10.1145/3648622')
save('r3_classification.json',rows);save('r4_b_reviews.json',reviews)
# Every edge title was inspected; only named candidates received abstract/setting reading.
def norm(s):return re.sub(r'[^a-z0-9]','',s.lower())
idx={norm(x['title']):x for x in rows};seen={};ledger=[]
for p in edges:
 ex=p.get('externalIds') or {};key=ex.get('ArXiv') or ex.get('DOI') or norm(p['title']);ei=p['screen_index']
 url=('https://arxiv.org/abs/'+ex['ArXiv'] if ex.get('ArXiv') else 'https://doi.org/'+ex['DOI'] if ex.get('DOI') else 'https://www.semanticscholar.org/paper/'+p['paperId'] if p.get('paperId') else '')
 x=next((x for x in rows if x['id']==key),None) or idx.get(norm(p['title']))
 if key in seen:state='重复索引';why='与edge '+str(seen[key])+'同arXiv/DOI/规范题名，不另计论文。'
 elif x:state=x['grade'];why=x['reclassification_reason']
 else:state='题名筛除，未列入候选卡';why='题名/已有范围线索未指向输入agent动作及冻结/oracle/随机对照的交集；不声称全文排除。'
 if ei in [36,116,122,130,131,177,214]:state='无效/不完整书目';why='引用解析残片，不能认作可确认论文。'
 seen[key]=ei
 ledger.append(dict(index=ei,title=p['title'],url=url,origins=p['origins'],disposition=state,reason=why,depth=('摘要及实验设定/边界' if ei in notes else '全文（附录限制另记）' if ei in [85,224,232] else '原有阅读卡' if x else '题名')))
oa=read('r4_dynamic_oa_citations.json')
for p in oa.get('results',[]):ledger.append(dict(index='OA-'+p['id'].split('/')[-1],title=p['title'],url=p.get('doi') or p['id'],origins=['2511.00126:citations OpenAlex fallback'],disposition='题名筛除，非新A',reason='时空大模型交通综述，未显示输入agent动作与新增A交集；未读全文。',depth='题名'))
save('r4_final_screening.json',ledger)
print('A/B',sum(x['grade']=='A' for x in rows),sum(x['grade']=='B' for x in rows),'edge records',len(ledger))
