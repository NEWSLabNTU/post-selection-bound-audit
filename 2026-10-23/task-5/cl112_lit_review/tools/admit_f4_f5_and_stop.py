# -*- coding: utf-8 -*-
import json,re
from pathlib import Path
from datetime import datetime
R=Path(__file__).resolve().parents[1]/'raw'
rows=json.loads((R/'facet_results.json').read_text(encoding='utf8'))
M=json.loads((R/'a_reading_manifest.json').read_text(encoding='utf8'))
picks=[
('F4',1,'openalex',4,'P2','C2/C4：训练可迁移的plug-and-play视觉token剪枝器，驾驶场景比较不同保留预算，可能已有部署选择收益。'),
('F4',1,'openalex',15,'P2','C2/C4：学习动态停止token并回收被停止特征，需全文核对删除与恢复的信息收益和基线。'),
('F4',1,'openalex',21,'P2','C2/C3：联合选择图像token和3D对象query并保存被滤特征待再激活，需核对预算/补回对照。'),
('F4',1,'openalex',23,'P2','C2/C3：驾驶3D感知按语义选patch并注入细节，比较pruning/merging，需核对选择信息与随机对照。'),
('F4',1,'openalex',25,'P2','C2/C4/C5：摘要明确随机删75%token优于全量，再以传感器几何选择；直接涉及删除收益与无关上下文敏感性。'),
('F4',4,'openalex',30,'P2','C2/C4/C6：不更新LLM参数、预测删历史的下游影响以决定保留顺序，在留出驾驶场景评估，需核对选择收益与评估隔离。'),
('F5',1,'arxiv',1,'P3','C2/C4：学习谁可提供有用上下文并在带宽约束下决定连接对象；是输入来源选择先例，原临时B候选现升A全文核对。'),
('F5',1,'arxiv',2,'P2','C2/C4：同时学习通信分组和不通信决策，可能覆盖选择/弃权收益；原临时B候选现升A。'),
('F5',2,'arxiv',1,'P2','C2：车辆候选集合上自适应选择协作者，以性能和带宽权衡评价，需核对预算、公平基线及最优上限。'),
('F5',2,'arxiv',2,'P2','C2/C4：在驾驶数据根据空间confidence动态选择共享上下文区域并评估预算收益；原临时B候选现升A。'),
('F5',2,'arxiv',3,'P2','C2/C4：动态选择有用传感器特征与融合方式，需核对预算下学习选择和删特征收益。'),
('F5',1,'openalex',4,'P2','C2/C4：GNN估计协作者信息重要性，明确排除可能有负面影响的协作者，可能覆盖学习删除相对不删的收益。')]
new=[]
for f,i,s,k,priority,reason in picks:
 row=next(x for x in rows if x['facet']==f and x['index']==i and x['source']==s)
 v=next(x for x in row['results'] if x['rank']==k);u=v['url'];match=re.search(r'(\d{4}\.\d{4,5})',u)
 ident=match.group(1) if match else u.split('doi.org/')[-1]
 if any(x['id']==ident or x['title'].lower()==v['title'].lower() for x in M):continue
 item=dict(id=ident,title=v['title'],authors=v.get('authors',[]),year=v.get('year') or (('20'+ident[:2]) if match else '待核实'),url=u,venue=v.get('venue') or '出处待核实；不推断会议',pages=None,status='A 级候选，未读全文；不据摘要作高度重叠结论',reason=reason,priority=priority,source=f'{f}/{i}/{s}/{k}')
 M.append(item);new.append(item)
 if len(M)>80:break
(R/'a_reading_manifest.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf8')
(R/'f4_f5_admissions.json').write_text(json.dumps(new,ensure_ascii=False,indent=2),encoding='utf8')
if len(M)>80:
 (R/'SCALE_STOP.json').write_text(json.dumps(dict(time=datetime.now().astimezone().isoformat(),count=len(M),reason='用户更新：A 级去重后超过80篇停止；停止继续检索与阅读，整理第7节规模报告。',completed_fulltext=len(json.loads((R/'reviewed_cards.json').read_text(encoding='utf8'))),convergence=False),ensure_ascii=False,indent=2),encoding='utf8')
print('Added',len(new),'A total',len(M),'STOP' if len(M)>80 else '')
