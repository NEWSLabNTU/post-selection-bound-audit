import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]/'raw'
def read(n):return json.loads((R/n).read_text(encoding='utf8'))
def save(n,x):(R/n).write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf8')
rows=read('r3_classification.json'); C=read('reviewed_cards.json'); edges=read('r4_final_edge_candidates.json')
for num,ei in [(83,85),(84,224),(85,232)]:
 p=edges[ei-1]; pid=p['externalIds']['ArXiv']
 if not any(x['id']==pid for x in rows):
  rows.append(dict(id=pid,title=p['title'],authors=[a['name'] for a in p['authors']],year=str(p['year']),venue=p['venue'] or 'arXiv 预印本',url='https://arxiv.org/abs/'+pid,grade='A',original_index=num,priority='P2',source='最后一轮七起点引用；edge '+str(ei),reclassification_reason=('轨迹预测交互分组/边门控并比较真实分组oracle。' if num==83 else '固定预测模型的单agent历史输入对抗扰动；符合新增A交集标准。')))
save('r3_classification.json',rows)
from r4_cards import add,cards
cards.clear()
add(83,'Inhwan Bae;Jin-Hwi Park;Hae-Gon Jeon','arXiv v1 PDF1–19，全篇（无单列附录）',
'行人预测；ETH/UCY留一场景、SDD、GCS；3.2s历史→4.8s；STGCNN/SGCN/STAR/PECNet四骨干，best-of-20。',
'§3学习分组阈值，组数可变而非固定K；四骨干按原超参数重新训练，未报告冻结同一预测器的单动作比较。',
'组内屏蔽跨组边；组间将成员池化为组节点再unpool；同时保留原始全体agent分支。无截断外输入替换。',
'Table3以人工真实组标签作Oracle，ETH FDE .63→.62、HOTEL .30→.28；这是分组标签oracle，不是未来ADE穷举最佳子集，也未说明该对照固定相同权重。',
'历史轨迹学习可部署分组，与Oracle组别作同数据表格比较；不报告输入动作H或兑现比。',
'Table2/4比较gPool、SAGPool和固定50%池化；无随机单删、空槽补入或条件随机补入。',
'§4 ETH/UCY留一场景，公开基准；未报告预登记、封存车日或车日相依处理。',
'真实组oracle对照与多层级交互压缩已有；全部agent原始分支仍在，不能改写成完全删除输入身份。',
'we additionally provide experimental results using the ground-truth group labels (Oracle).','Table3讨论，PDF p.13',
'部分重叠/部分重叠/相邻/部分重叠/相邻/相邻',[
'§3/4分组边屏蔽/节点压缩，非固定K单删单换穷举。','Table3学习分组对真实组oracle，非ADE动作oracle及封存兑现。','§4无删除后条件补入。','§3学习屏蔽边但原始分支保留，非均匀单删净收益。','§4报告碰撞和预测误差，无日级H/L。','§4标准划分，未报告封存车日纪律。'])
add(84,'Yulong Cao;Danfei Xu;Xinshuo Weng;Z. Morley Mao;Anima Anandkumar;Chaowei Xiao;Marco Pavone','arXiv v1 PDF1–15，正文及附录A/B全读',
'nuScenes车辆预测AgentFormer、mini-AgentFormer和SocialGAN；另10个选定碰撞案例接MPC规划。',
'§3/5对已训练预测器作固定权重攻击评估；另有50/100epoch鲁棒训练，不混同两阶段。无固定K。',
'对一个对抗agent历史轨迹作连续扰动，评估20步PGD、L∞ .5/1m；不删除/替换身份，无截断外候选。',
'攻击用未来真值误差及确定性潜变量均值，PGD是近似最坏搜索；best-of-5为输出指标，不是穷举输入oracle，更没有有益H/no-op。',
'防御为重训后的预测器，不是选择合法单动作的历史selector；碰撞案例中其他agent回放真值。',
'随机自行车方向增强是轨迹增强，非随机agent单删/补入；有攻击与无攻击、鲁棒训练消融。',
'标准nuScenes留出，β/攻击步数消融；10案例不能推为总体零碰撞。未报告预登记或封存车日。',
'Table1在.5m攻击下AF ADE5.09→2.73，clean1.86→1.91；已覆盖固定模型输入扰动的最坏表现诊断，未覆盖有益与有害离散单动作同空间比较。',
'We evaluate the model’s performance on both clean and adversarial data.','§5.1，PDF p.6',
'部分重叠/相邻/相邻/相邻/部分重叠/相邻',[
'§3/5固定预测器单agent历史扰动，但连续PGD非单删单换H。','§5鲁棒重训非历史动作selector兑现输入oracle。','§3/5无删除补入分解。','§4重训防御非学习单删竞争策略。','§3/5近似最坏损失与clean表现；无日级H/L及有益上限。','§5标准划分与选定案例，非封存车日。'])
add(85,'Saeed Saadatnejad;Mohammadhossein Bahari;Pedram Khorsandi;Mohammad Saneian;Seyed-Mohsen Moosavi-Dezfooli;Alexandre Alahi','arXiv v2 PDF1–17正文与参考文献全读；文中所指supplemental未取得，深度未全部完成',
'行人预测：TrajNet++的ETH/UCY/Wildtrack，9→12步；SSTGCNN ETH/UCY8→12，PECNet SDD8→12；LSTM交互模块与上述骨干。',
'§3每个agent轮流作为候选，对冻结预测器攻击；另有对抗微调防御。无固定K输入预算。',
'只连续扰动所选agent观测，其他输入不动；ε=.2m、100步优化，碰撞距离阈值.2m；soft attention选碰撞邻居与时间。无身份替换。',
'目标为预测轨迹之间碰撞，不需未来真值；非ADE最佳动作oracle，PGD不保证全局最坏。',
'攻击可用模型梯度，但不是以改善预测为目标的可部署selector；防御重新微调。',
'Table2随机Gaussian扰动对照：D-Pool碰撞率17.6%对soft88%，平均扰动.199对.042m；不等于随机删除对照，无F。',
'§4不同模型采用各自数据划分，不能直接横比碰撞率；未报告预登记、车日封存。补充材料未核。',
'输入扰动可诱发社会碰撞；冻结其他agent输出的对照说明攻击依赖模型交互反应。§4.6最后观测点敏感；不把敏感性自动当有效社会理解。',
'all agents are considered as the candidate agent one by one.','§3.1.2，PDF p.4',
'部分重叠/相邻/相邻/相邻/部分重叠/相邻',[
'§3.1逐agent固定模型扰动，非离散删换收益上限；补充未读。','§3/4攻击/防御无有益oracle兑现。','§3无条件补入。','§4有随机扰动，非学单删。','§4.3/4.6交互与敏感性诊断，无日级H/L；补充未读。','§4标准基准，不是封存车日。'])
for c in cards:
 C=[x for x in C if x['id']!=c['id']]+[c]
for c in C:
 if c['id']=='2307.10026':
  c['quote']='we simply performed random deletion across all agents.';c['qref']='附录D.2，PDF p.24'
  c['controls']=c['controls'].replace('Table2','Table3');c['relations'][3][1]=c['relations'][3][1].replace('Table2','Table3')
 for k,v in list(c.items()):
  if isinstance(v,str) and c['id']=='2307.10026':c[k]=v.replace('§6.3','§6.3')
save('reviewed_cards.json',C)
print('A',sum(x['grade']=='A' for x in rows),'cards',len(C))
