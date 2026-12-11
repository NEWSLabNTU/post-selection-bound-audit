# -*- coding: utf-8 -*-
import json,re
from pathlib import Path
R=Path(__file__).resolve().parents[1]/'raw'
rows=json.loads((R/'facet_results.json').read_text(encoding='utf8'))
M=json.loads((R/'a_reading_manifest.json').read_text(encoding='utf8'))
picks=[
('F2',2,'arxiv',2,'P2','C1/C2：反事实切断轨迹/环境线索并作为plug-and-play模块，需全文区分输入干预与训练去混杂。'),
('F2',2,'arxiv',6,'P2','C1/C5：明确做社交/物理上下文反事实干预检验，需核对删除、替换与预测响应。'),
('F2',3,'arxiv',17,'P2','C2/C4：每节点学习选择邻居及邻域大小，并在轨迹任务验证；需读硬选集与预算对照。'),
('F2',3,'arxiv',21,'P2','C4/C5：随机噪声替代社交输入和L0门控剪掉交互组件，直接检验删除无损与社会信息无用解释。'),
('F2',4,'arxiv',11,'P2','C5：直接质疑非因果agent鲁棒性指标，比较非因果扰动与间接因果作用，可能覆盖敏感性解释。'),
('F2',2,'openalex',10,'P2','C1/C3/C5：明确mask场景元素、增加/移除agent与改轨迹；需核对删除和插入是否已分解。'),
('F2',2,'openalex',12,'P3','C1/C5：驾驶LLM的最小语义反事实输入编辑诊断，可能部分覆盖上下文扰动与真实决策关系。'),
('F2',2,'openalex',14,'P2','C1/C2/C5：选择因果关键agent后进行最小反事实干预，需核对选择准则与最坏结果。'),
('F2',3,'openalex',22,'P2','C2：明确硬邻居上限限制交互复杂度，并评估预测性能，需核对具体选择与基线。'),
('F2',3,'arxiv',13,'P2','C2/C3：冻结host并固定集合大小、从临时候选银行替换冗余条目；虽为输出假设，仍需全文核对收益分解与历史信息限制。'),
('F2',2,'arxiv',25,'P3','C4/C5：学习门控与无上下文基线及打乱/随机上下文比较，可部分覆盖学习删除和无关敏感性解释。'),
('F3',2,'arxiv',13,'P2','C1/C2：聚类质心替代现有预测器的行人输入，可能构成可部署输入替换/压缩先例。'),
('F3',1,'openalex',15,'P2','C1/C5：明确报告interaction-aware perturbation和graph复杂度削减，需核对邻居删除与敏感性实验。'),
('F3',4,'openalex',4,'P2','C2/C4：学习稀疏agent交互图并剪为DAG，需核对选择/剪枝收益及训练/推理边界。')]
new=[]
for f,i,s,k,priority,reason in picks:
 row=next(x for x in rows if x['facet']==f and x['index']==i and x['source']==s)
 v=next(x for x in row['results'] if x['rank']==k)
 u=v['url'];match=re.search(r'(\d{4}\.\d{4,5})',u)
 ident=match.group(1) if match else u.split('doi.org/')[-1]
 if any(x['id']==ident or x['title'].lower()==v['title'].lower() for x in M):continue
 item=dict(id=ident,title=v['title'],authors=v.get('authors',[]),year=v.get('year') or (('20'+ident[:2]) if match else '待核实'),url=u,venue=v.get('venue') or '出处待核实；不推断会议',pages=None,status='A 级候选，未读全文；不据摘要作高度重叠结论',reason=reason,priority=priority,source=f'{f}/{i}/{s}/{k}')
 M.append(item);new.append(item)
(R/'a_reading_manifest.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf8')
(R/'f2_f3_admissions.json').write_text(json.dumps(new,ensure_ascii=False,indent=2),encoding='utf8')
print('Added',len(new),'A total',len(M))
