# -*- coding: utf-8 -*-
import json,re,hashlib
from pathlib import Path
P=Path(__file__).resolve().parents[1];R=P/'raw'
def read(n):return json.loads((R/n).read_text(encoding='utf8'))
def write(n,s):(P/n).write_text(s.rstrip()+'\n',encoding='utf8')
def dump(n,x):(R/n).write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf8')
def cell(x):return str(x).replace('|','/').replace('\n',' ')
for n in ['SEARCH_LOG.md','RED_FLAGS.md','UNVERIFIED.md','REPORT_CL112.md','INTERIM_RED_FLAGS.md']:
 if not (R/('pre_r4_'+n)).exists():(R/('pre_r4_'+n)).write_bytes((P/n).read_bytes())
rows=read('r3_classification.json');C=read('reviewed_cards.json');done={x['id']:x for x in C};br={x['id']:x for x in read('r4_b_reviews.json')};found={x['id']:x for x in read('b_foundation_cards.json')}
partial={'2604.05449','2108.10879'}
for x in rows:
 c=done.get(x['id'])
 if c:
  for k in ['title','year','authors','venue','url','pages']:x[k]=c[k]
  x['reading_status']='正文已读；补充未取得，深度未完成' if x['id'] in partial else '全文及所提供附录已读'
 elif x['grade']=='A':x['reading_status']='全文未取得；保留A，不作全文排除'
 else:x['reading_status']='仅读摘要与实验设定；非全文' if x['id'] in br or x['id'] in found or x.get('original_index') in [42,43,44,65] else '阅读信息待核'
 if x['id']=='10.1145/3648622':x['reading_status']='摘要及公开实验范围；详细实验设定未取得'
 x['status']=x['reading_status']
A=[x for x in rows if x['grade']=='A'];B=[x for x in rows if x['grade']=='B'];missing=[x for x in A if x['id'] not in done]
assert len(A)==55 and len(B)==52 and len(C)==51 and len(missing)==4
assert len({x['id'].lower() for x in rows})==len(rows)
dump('r3_classification.json',rows);dump('final_classification.json',rows);dump('a_reading_manifest.json',A);dump('r3_a_manifest.json',A);dump('r4_a_manifest.json',A)
status='**最终交付，保留未核实项；未达到收敛。** A级55项：49篇全文及所提供附录已读，2篇正文已读但补充未取得，4项未取得全文；B级52项：49项直接阅读摘要及实验设定，2项仅出版方公开摘要/设定片段，1项仅摘要所述实验范围、详细设定未取得。两项Zenodo记录仍是书目身份未确认的风险候选，不能称55篇均已核实发表。'
rules='按用户最终裁定：A上限60；保留原已读20篇和既有A级；新增A只收轨迹预测的输入agent动作，且有冻结模型/输入oracle或事后最优/随机选择对照之一。#37直接agent删除与随机删除增强，升回A。最后一轮仅从已核实高度重叠的7篇出发；不追查#47/#48/#32，不从新增论文继续滚雪球。C2宽泛范式与C6评估纪律不再主张新颖性。'
# Update the six conclusions without altering the documented prior evidence.
con=(R/'claim_conclusions.md').read_text(encoding='utf8')
con=con.replace('Model-aware等26项未完成，故不能宣布该具体组合无人做过。','新读FJMP附录L.1还比较固定模型的预测交互图与GT图，GP-Graph比较学习分组与真实分组oracle；都不是全动作ADE最优。Model-aware/CauseGuard等访问缺口及本轮3项新增意味着不能宣布该组合无人做过。')
con=con.replace('未完成候选仍阻止排他性缺口结论。','FJMP的GT图和GP-Graph的GT组别也提醒：真实结构oracle、输出oracle与输入动作oracle须区分；未核实项和未收敛状态仍阻止排他性缺口结论。')
con=con.replace('XHGP等未完成，以上仅为实读文献的具体差异。','XHGP全文已核：固定模型解释子图保真目标是原模型输出，不是未来真值收益，也未给上述F_excess。以上仅为实读文献的具体差异。')
con=con.replace('未读输入剪枝/门控候选仍是直接风险。','Contextual Reliability（Table3/附录D）另已有ENP标注指导的agent删除增强与随机删除增强，但会重训；WOMD测试已人工删无关对象，不能写成ENP部署选择收益。未核#33仍是输入剪枝风险。')
con=con.replace('新增AdvDO与未核CauseGuard保留直接风险，不据摘要判高度重叠。','AdvDO与RobustTraj全文已核，已做固定预测器连续历史扰动及近似最坏搜索；S-ATTack正文还有随机扰动和固定其他输出的交互诊断。它们没有同一离散动作空间上的有益H/最坏L；S-ATTack补充与CauseGuard未核，不能据此封口。')
(R/'claim_conclusions.md').write_text(con,encoding='utf8')
# Retain #47/#48/#32 risk statements, correct the superseded scale-stop language.
old=(R/'pre_r4_RED_FLAGS.md').read_text(encoding='utf8')
red='# CL112 红旗（最终交付）\n\n'+status+'\n\n高度重叠去重后为7篇；另有#47/#48两项疑似，未读全文。高度重叠指下述核心子主张，非整个C1–C6组合相同。没有已读论文被判为整个组合完全相同；不能据此排除先例。\n\n'+old[old.index('1. **Selective'):old.index('12. **')]
red+='''12. **#32维持未核；对抗扰动先例已读。** [Counterfactual Responsibility](https://doi.org/10.1109/IROS55552.2023.10341712)仍未取得全文，保持此前来源和判断，不再追查。[AdvDO](https://arxiv.org/abs/2209.08744)正文与附录A–C、[RobustTraj](https://arxiv.org/abs/2208.00094)正文与附录A/B已读；已覆盖固定预测器历史输入扰动与近似最坏损失。RobustTraj §5.1/p.6：“We evaluate the model’s performance on both clean and adversarial data.” [S-ATTack](https://arxiv.org/abs/2108.10879)§3.1.2/p.4：“all agents are considered as the candidate agent one by one.” 它还有随机Gaussian扰动对照，但补充材料未取得。三者是连续攻击/碰撞或预测误差目标，未提供固定K的全部单删/同场景单换H和条件随机补入。均记部分重叠，不扩大为完整C5相同。

#33动态交互剪枝全文仍不可得；GameAD及S-ATTack补充未取得。具体组合只能说“在实读范围未见”，不能说“文献已证明无人做过”。跨领域条目按用户裁定为B，逐项理由见AB_RECLASSIFICATION.md；降级不是排除所有先例。最后一轮新增3项A，因此未收敛，依用户只做一轮的边界结束检索。
'''
write('RED_FLAGS.md',red)
write('INTERIM_RED_FLAGS.md',red+'\n说明：这是最终状态同步副本；此前停止点快照保留在raw/pre_r4_INTERIM_RED_FLAGS.md，未追认P1/P2曾全部完成。')
# Cards and matrix.
bsettings={42:('摘要、§III/IV设定pp.1–5','CARLO Double Merge/Halting Car各20干扰车，major训练50、minor30%/80%，20%验证、每类50测试；另INTERACTION；全图attention时间平滑。'),43:('摘要、§III-A/B与IV-A/B pp.1、4–9','Argoverse1训练205942/验证39472/测试78143，2→3s；社交全连接，地图三条候选中心线；随机历史点增强。'),44:('摘要、§3.2/4.1与Table3','Bench2Drive闭环及NAVSIM PDMS；HiP-AD骨干；按GT路径选joint监督，其余agent保留marginal监督。'),65:('摘要、§III/IV-A与随机对照','Edinburgh3719轨迹/86404在线更新，三seed；MIF64输出候选每次最多换7条；wADE/wFDE/NLL；操作输出假设。')}
pc=['# CL112 文献卡片','',status,'',rules,'','## A级：51篇有原文阅读卡（其中2篇补充未取得）','']
for x in A:
 c=done.get(x['id'])
 if not c:continue
 pc += [f"### #{x['original_index']} {c['title']}",'',f"{'; '.join(c['authors'])}；{c['year']}；{c['venue']}；[原文]({c['url']})。",'阅读：'+c['pages']+'。','']
 for k,l in [('task','任务/数据/模型'),('budget','预算/时机/冻结'),('actions','动作/来源'),('oracle','Oracle/穷举'),('policy','部署/留出比较'),('controls','删除补入/随机对照'),('stats','统计纪律'),('finding','结论')]:pc.extend([f'**{l}**：{c[k]}',''])
 pc+=['> '+c['quote'],'','定位：'+c['qref'],'','|主张|等级|依据|','|---|---|---|']+[f'|C{i}|{v[0]}|{cell(v[1])}|' for i,v in enumerate(c['relations'],1)]+['']
pc+=['## A级：4项未取得全文','','不因不可得而降级；缺失字段不补猜，最高部分重叠（未读全文），#47/#48另报疑似风险。','']
for x in missing:
 pc += [f"### #{x['original_index']} {x['title']}",'',f"{x['year']}；{x['venue']}；[记录]({x['url']})。",'作者：'+str(x.get('authors') or '未核'),'保留理由：'+x['reclassification_reason'],'任务/预算/冻结/动作/oracle/部署/对照/统计/主要结果/页码：未完成全文核查，不填推测。','C1–C6：待判，最高部分重叠（未读全文）；不是六项均已证明部分重叠。','']
pc+=['## B级：52项（仅读摘要及设定，非全文）','']
for x in B:
 pc += [f"### #{x['original_index']} {x['title']}",'',f"{x['year']}；{x['venue']}；[来源]({x['url']})。",'分级理由：'+x['reclassification_reason']]
 if x['id'] in found:
  b=found[x['id']];pc+=['作者：'+b['authors'],'阅读：'+b['read'],'设定：'+b['setting'],'结论：'+b['finding'],'','> '+b['quote'],'','定位：'+b['qref']]
 elif x['id'] in br:
  b=br[x['id']];pc+=['阅读：'+b['read'],'设定：'+b['setting']]
 else:
  rr,ss=bsettings[x['original_index']];pc+=['阅读：'+rr,'设定：'+ss]
 pc+=['不据B级材料作正式完全相同/高度重叠判定。','']
write('PAPER_CARDS.md','\n'.join(pc))
mt=['# CL112主张重叠矩阵','',status,'','|A级论文|C1|C2|C3|C4|C5|C6|','|---|---|---|---|---|---|---|']
for x in A:
 c=done.get(x['id']);vs=[v[0]+'：'+cell(v[1]) for v in c['relations']] if c else ['待判（未读全文；上限部分重叠）']*6
 mt.append('|['+x['title']+']('+x['url']+')|'+'|'.join(vs)+'|')
mt+=['','## C1–C6逐条结论','',con];write('CLAIM_OVERLAP_MATRIX.md','\n'.join(mt))
ab=['# A/B重新分级表','',status,'',rules,'','原已读20篇全部保留；旧81项在收窄时31项降B，#37本轮因直接agent删除/随机删除对照升回A，因此旧81项最终51A/30B；另AdvDO及三项末轮新增A、四篇F7基础B和18项末轮/补筛B。','', '|原编号|题目、年份|级别|逐项理由|阅读状态|','|---|---|---|---|---|']
for x in rows:ab.append(f"|{x['original_index']}|[{x['title']}]({x['url']})；{x['year']}|{x['grade']}|{cell(x['reclassification_reason'])}|{x['reading_status']}|")
write('AB_RECLASSIFICATION.md','\n'.join(ab))
pr=['# A级进度与每篇纳入理由','',status,'','|编号|论文|优先级|阅读状态|C1/C2/C3/C4/C5/C6|当前最高等级|理由|','|---|---|---|---|---|---|---|']
rank={'无关':0,'相邻':1,'部分重叠':2,'高度重叠':3,'完全相同':4}
for x in A:
 c=done.get(x['id']);gr=[v[0] for v in c['relations']] if c else ['待判']*6;hi=max(gr,key=rank.get) if c else '上限部分重叠（未读全文）'
 pr.append(f"|{x['original_index']}|[{x['title']}]({x['url']})|{x.get('priority','P1/P2')}|{x['reading_status']}|{' / '.join(gr)}|{hi}|{cell(x['reclassification_reason'])}|")
write('A_READING_PROGRESS.md','\n'.join(pr))
write('GAPS_AND_ENTRY_POINTS.md','''# CL112证据边界与具体未覆盖组合

'''+status+'''

不能认证全领域“无人做过”的缺口。以下五项仅在本次实读文献中未见完整覆盖；访问缺口和非零新增阻止排他性创新结论。不提出方法或实验方案。

|具体组合|对应|接近证据与差异|已有工作风险|
|---|---|---|---|
|冻结原生距离截断模型、固定K、no-op加全部单删/同场景截断外单换的Top-1 ADE3s上限|C1|Selective单删oracle；Super有益子集；FJMP/GP-Graph是真实图/组标签oracle；都非该完整空间|Model-aware未核；不能称首次单删最优|
|同窗口、动作、日权重，历史策略锁定后封存确认的输入上限兑现|C2|Dynamic/FAT已有兑现范式；CBP/KnowMTP已有历史筛选；未见完整对齐组合|Model-aware；C2宽泛范式已放弃新颖性|
|同一o、保留K−1的空槽补入F和同场景截断外精确均匀期望F_excess|C3|YMWA跨比赛替换；Self-Supervised对完全空场景插入；Super插入曲线；XHGP输出保真|插入/删除分解本身不新；模型输入基线定义须准确|
|至多单删作为竞争策略，no-op净收益与均匀单删优势|C4|Selective学删；RDAR冻结后top-k；Contextual Reliability学习标签删agent但重训；Soft Attention关整块社交并重训|#33剪枝全文未核；不能称首次学删或随机对照|
|日级H/策略收益排序及同一离散动作空间L/H|C5|Curb/Soft/Sim-to-Real已质疑敏感性解释；AdvDO/RobustTraj连续近似攻击；S-ATTack碰撞与随机扰动|CauseGuard未核；S-ATTack补充缺失；诊断哲学不新|

C6仅为遵循的评估纪律，不另立创新缺口。所有“未见”都受已读版本、范围及访问限制约束。
''')
oldun=(R/'pre_r4_UNVERIFIED.md').read_text(encoding='utf8');ambiguity=oldun[oldun.index('## Rethinking 消歧'):oldun.index('## 检索与引用链未完成')].replace('其他检索题名未完成消歧，不据此断言目标不存在。','另核2021年Rethinking Trajectory Forecasting Evaluation为规划感知指标，不符合ECCV2026/兑现线索；仍未找到确切目标，不断言不存在。')
un=['# CL112未核实与阅读限制','',status,'','## A级缺口','','- **#32**：此前arXiv精确题名0，OpenAlex/S2无开放PDF，IEEE202空；Princeton/NVIDIA/作者/UW页只见项目或出版链接。本轮按用户要求不再追查。','- **#33**：[动态交互剪枝](https://doi.org/10.1007/s13042-025-02973-7)。本轮arXiv精确题名未找到，OpenAlex closed、oa_url=null；Springer公开页只有摘要和订阅获取信息，无正文；完整题名网页检索仅书目/摘要，未找到作者开放稿。保留A，不能由摘要判高度重叠。','- **#47/#48**：两项当前Zenodo软件记录禁运、空文件；旧记录410，题名/作者arXiv及OpenReview网页检索此前无可读稿。按用户要求本轮不再追查，维持RED_FLAGS疑似。','- **#23 GameAD**：arXiv正文17页读完，文内所指补充不在PDF；公开项目/作者线索及补充关键词检索未定位独立材料。正文判断有效，但不计完整附录阅读完成。','- **#85 S-ATTack**：arXiv v2正文17页全读，文内所指supplemental未取得；作者项目s-attack.github.io/social-attack与官方GitHub未找到单列补充，DOI直接打开失败。ICCV workshop短稿不替代完整补充。','',ambiguity,'## B级限制','','下列全部只读摘要/设定，不是全文；Ko与Cruz仅出版方公开片段。CASTNet仅作者机构摘要所述nuScenes/骨干/消融范围，作者索引web502、公开GET200但仅链接ACM摘要页，详细实验设定未取得。']
for x in B:un.append(f"- [{x['title']}]({x['url']})：{x['reading_status']}；{x['reclassification_reason']}")
un+=['','## 检索边界','','最终只从七个高度重叠起点做一轮，277个S2去重paperId/题名索引加1个OA前向记录；这不是278篇独立有效论文。逐项题名筛查、去重/残片标注见FINAL_SNOWBALL_SCREENING.md。新增三项A，不再递归，不满足零新增收敛。','先前第2节全种子滚雪球并未全部完成，旧CaDeT null引用、部分起点引用覆盖缺口保留；后续用户明确限为七起点一轮，未擅自补跑其他起点。不能声称完成了原版两轮无新增协议。','原七分面56个API请求返回1209条含重复，前30题名已核，相关候选按卡片与日志记录；网页28组无可用全网命中总数。早期部分额外网页查询未完整持久化；本轮补充检索词和关键来源另列日志。','B范围核验不开展引用滚雪球；一般原理/数据集/普通骨干题名筛除不等于读全文排除。']
write('UNVERIFIED.md','\n'.join(un))
# Access probes are kept verbatim and extended by the six mandatory rerun probes.
access=(R/'access_table.md').read_text(encoding='utf8').strip()
for d in read('r4_access_probes.json'):
 if d['name'] in access:continue
 at=d['attempts'];access+=f"\n| R4 [{d['name']}]({d['url']}) | {at[0]['time'][11:19]} | {' → '.join(str(a.get('status')) for a in at)} | {'是' if d['usable'] else '否'} |"
(R/'access_table.md').write_text(access+'\n',encoding='utf8')
facet=read('facet_results.json');ledger=read('r4_final_screening.json');counts=read('r4_final_edge_counts.json')
ss=['# 最后一轮七起点滚雪球筛查','',status,'','277为S2索引去重数（仍含版本别名和解析残片），加1条OpenAlex前向；逐条题名已核，未将题名筛除写成全文排除。','', '|索引|题目/链接|来源|处置|阅读深度|理由|','|---|---|---|---|---|---|']
for x in ledger:ss.append(f"|{x['index']}|"+(f"[{x['title']}]({x['url']})" if x['url'] else x['title'])+f"|{cell(', '.join(x['origins']))}|{x['disposition']}|{x['depth']}|{cell(x['reason'])}|")
write('FINAL_SNOWBALL_SCREENING.md','\n'.join(ss))
log=['# CL112检索日志（最终状态）','','## 0.1访问探测表全文','',access,'','必需A与B通过；所有请求为公开无认证GET/网页搜索，无API key、token、cookie、mailto或已登录状态；不使用镜像或绕过禁运。','',status,'',rules,'','## 分面请求总账（2026-11-08）','','每个分面4组，每组arXiv+OpenAlex+网页。API前30题名已检查；下表“选中”按最终登记标题匹配，完整原始返回及早期筛查见raw和下方历史记录。网页无HTTP或全网总命中数，不编造。','', '|分面/组|来源|查询词|总命中/实际返回|最终登记匹配条目|','|---|---|---|---|---|']
def norm(s):return re.sub(r'[^a-z0-9]','',s.lower())
names={norm(x['title']):x for x in rows}
for f in facet:
 hits=[]
 for h in f['results']:
  x=names.get(norm(h['title']))
  if x:hits.append('#'+str(x['original_index'])+' '+x['title'])
 log.append(f"|{f['facet']}/{f['index']}|{f['source']}|{cell(f['query'])}|{f.get('total','未提供')}/{len(f['results'])}|{cell('; '.join(hits) or '无最终题名精确匹配；范围筛查见原返回')}|")
for f in facet:
 if f['source']=='arxiv':log.append(f"|{f['facet']}/{f['index']}|web.run|{cell(f['web_query'])}|工具未提供总数；实际条目见raw/{f['facet']}_{f['index']}_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|")
log+=['','## 最后一轮（用户将9篇更正为7篇）','','仅七起点；复用同日已取得的公开API引用边，补齐Soft Attention及Dynamic前向兜底，不冒称所有边重新抓取。','', '|起点arXiv|后向|S2前向|额外来源|','|---|---:|---:|---|']
for c in counts:log.append(f"|{c['seed']}|{c['references']}|{c['citations']}|"+('S2前向五次429后OpenAlex 1条' if c['seed']=='2511.00126' else '原始probe时间见raw/r4_final_edge_counts.json')+'|')
log+=['','新增A：#83 GP-Graph（Curb后向）、#84 RobustTraj与#85 S-ATTack（Sim-to-Real后向）；#82 AdvDO此前已入A，不重复算末轮新增。#37升回A来自原B复核，不是新雪球发现。原已有Human Counterfactual仍保留A，不受新增范围重新降级。','完整278记录筛查见FINAL_SNOWBALL_SCREENING.md及raw/r4_final_screening.json；新候选未再滚雪球。**本轮新增A=3，因此不收敛。**','', '## 本轮补完与范围检索','','原26未完成A：21篇完成正文及附录，GameAD正文完成但补充缺失，4项全文缺失。另#37升A并全读，三篇新增A中GP-Graph/RobustTraj全读、S-ATTack正文读完但补充未取得。','F6/F7剩余API前30题名及网页返回已检查。新增B包括Social/Multi-Transmotion、SGCN、因果域表示/潜变量工作及F6规划/上下文边界；逐项摘要/设定及理由见卡片。SWIFT模拟退火的随机增删换是拓扑代价优化内部提案，不是随机选择基线或未来误差oracle；Conductor是V2X贡献者选择，遵用户指定只记B。','F7附加算法选择两篇：ASlib、Automated Algorithm Selection综述；动态分类器两篇：Ko等、Cruz等。只用于范式出处，不入A，不计60上限。','公开全文补齐优先使用arXiv及出版方；MDPI页面/PDF部分429或403后使用同一出版方公开mdpi-res交付地址；未登录、未使用镜像。','本轮末尾网页查询（工具未给精确时分秒/总数）：完整题名+supplementary检索S-ATTack；Conductor+2609.04364；SWIFT+3709672；四个DOI 3709672/3648622/11423718/3672627；CASTNet Motion Prediction pdf Mortlock；SWIFT Small-World Interaction arxiv；STRAP Risk-Attentive arxiv；SC-Mamba Causal Disentanglement；Atten-LTC-MoE及10.3390/s26020479；Rethinking Trajectory Forecasting Evaluation dataset；#33完整题名pdf；GameAD 2604.05449 supplementary；S-ATTack supplementary Saadatnejad。','关键结果：SWIFT arXiv2607.09741，STRAP2507.08563；CHGNet机构公开PDF22页；SC-Mamba作者预印本preprints.org/manuscript/202607.2010；CASTNet作者索引web502、公开GET200但仅链接ACM摘要页；S-ATTack项目与GitHub无单列supp；#33未找到开放稿。','', '## R4公开GET逐请求索引','','|probe|首次时间|状态序列|端点|','|---|---|---|---|']
for p in sorted(R.glob('*_probe.json')):
 d=read(p.name);at=d.get('attempts',[])
 if at and at[0]['time']>='2026-11-08T14:47':log.append(f"|{p.name}|{at[0]['time']}|{'→'.join(str(a.get('status')) for a in at)}|{cell(d.get('url',''))}|")
log+=['','## 历史批次：仅保留审计轨迹，旧规模停止/未读数量均已被上文更新','','以下为R3交付原文；不代表当前结论。','',(R/'pre_r4_SEARCH_LOG.md').read_text(encoding='utf8')]
write('SEARCH_LOG.md','\n'.join(log))
report=['# CL112文学献缺口审计最终报告'.replace('文学献','文献'),'',status,'',rules,'','v2 SHA-256：`'+hashlib.sha256((P/'PROMPT_CL112_literature_gap_audit_v2.md').read_bytes()).hexdigest()+'`，与用户指定一致。全部产出仅写cl112_lit_review；未连接实验服务器。','', '原未完成26项：21篇全文及所提供附录完成，1篇GameAD仅正文完成，4项全文未取得。另Contextual Reliability升A全读；末轮新增GP-Graph、RobustTraj全读和S-ATTack正文阅读。累计49完整+2正文+4未取得=55A。B52：49直接摘要/设定，Ko/Cruz2篇公开片段，CASTNet1篇详细设定获取受限。不存在仅因数量降级既有A。','', '**是否达到收敛：否。** 仅按用户指定的七起点再做一轮：后向合计290、S2前向25，Dynamic补OA前向1；277个S2索引去重条目加1个OA条目，包含版本别名/解析残片，不等于论文数。新增A三篇，因此不满足“本轮零新增即收敛”；按用户限定不做第二轮。A55未触发60上限。','', '|分面|查询组|arXiv实际返回|OpenAlex实际返回|网页查询|','|---|---:|---:|---:|---:|']
for i in range(1,8):
 rr=[f for f in facet if f['facet']==f'F{i}'];report.append(f"|F{i}|4|{sum(len(f['results']) for f in rr if f['source']=='arxiv')}|{sum(len(f['results']) for f in rr if f['source']=='openalex')}|4|")
report+=['','原七分面共56个API请求、返回1209条含重复，另28组网页；都已题名范围筛查，相关条目按A/B深度核验。F7额外两组各2篇B已记录。详细查询、返回量、原始文件与逐条滚雪球判定均在SEARCH_LOG/FINAL_SNOWBALL_SCREENING。','', '主要结果：7篇对核心子主张高度重叠；#47/#48两项疑似不可核。单删oracle、冻结后学习筛选与随机基线、历史风险选邻居、社交忽略导致伪鲁棒性都有先例。FJMP/GP-Graph的真实图/组别oracle、ENP的训练删除增强和对抗输入扰动已进一步收窄宽泛表述。实读范围未见CL112完整动作空间与F_excess/车日协议组合，但不能认证全领域排他性缺口。','', '最不确定的三处判断：','', '1. #47/#48书目身份及实际覆盖：仅软件禁运记录/摘要线索，#32/#33全文也缺失；不能以摘要作结果核实。','2. “Rethinking”种子确切身份仍未找到：ECCV GMM候选与FAT/ProxySelect内容线索不能拼成同一篇，2021评估论文也不匹配。','3. 覆盖边界：末轮仍新增3A，GameAD/S-ATTack补充缺失，CASTNet详细设定未取得；部分普通骨干仅题名筛除，早期全种子引用链未全补齐。不能称全球查全或完整两轮收敛。','', '平台情况：arXiv摘要/全文/API及OpenAlex搜索/参考/引用必需链可用；S2搜索/部分引用429，五次上限后回退OA；Google Scholar转sgsync；ACM403；IEEE个别202空；OpenReview个别403/browser verification；MDPI网页部分429、官方res PDF可用；作者CASTNet索引web502、公开GET200但仅链接ACM摘要页。Zenodo禁运未绕过。','', 'A/B重新分级表与每篇六项关系已同步；#32/#47/#48按用户指令不再追查。附录不可得项保留A并披露，没有伪称已读。P1/P2并未因访问限制全部完成，INTERIM_RED_FLAGS保留同步状态，不倒填完成里程碑。','', '交付七主文件，以及AB_RECLASSIFICATION、A_READING_PROGRESS、FINAL_SNOWBALL_SCREENING、INTERIM_RED_FLAGS、DELIVERY_SHA256和DELIVERY_SECTION7。']
write('REPORT_CL112.md','\n'.join(report))
files=['SEARCH_LOG.md','PAPER_CARDS.md','CLAIM_OVERLAP_MATRIX.md','RED_FLAGS.md','GAPS_AND_ENTRY_POINTS.md','UNVERIFIED.md','REPORT_CL112.md']
hashes=['# 交付SHA-256','','|文件（绝对路径）|SHA-256|','|---|---|']
for n in files+['AB_RECLASSIFICATION.md','A_READING_PROGRESS.md','FINAL_SNOWBALL_SCREENING.md']:
 hashes.append(f"|[{n}]({(P/n).as_posix()})|`{hashlib.sha256((P/n).read_bytes()).hexdigest()}`|")
write('DELIVERY_SHA256.md','\n'.join(hashes))
delivery=['# 第7节完整交回','',status,'','## 七文件路径及SHA-256','','\n'.join(hashes[2:11]),'','额外[A/B重新分级表]('+str((P/'AB_RECLASSIFICATION.md').as_posix())+')与[A级进度表]('+str((P/'A_READING_PROGRESS.md').as_posix())+')。','','## 访问探测表全文','',access,'','## RED_FLAGS.md全文','',red,'','## 矩阵后六段结论全文','',con,'','## A级清单（含不可得风险候选）','','|编号|题目|年份|状态|','|---|---|---|---|']
for x in A:delivery.append(f"|{x['original_index']}|[{x['title']}]({x['url']})|{x['year']}|{x['reading_status']}|")
write('DELIVERY_SECTION7.md','\n'.join(delivery))
print('Final rendered',len(A),'A',len(B),'B',len(C),'cards; SHA manifest written')
