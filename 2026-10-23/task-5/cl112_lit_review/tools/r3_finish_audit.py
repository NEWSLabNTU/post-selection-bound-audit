# -*- coding: utf-8 -*-
"""Render narrowed-scope scale stop from saved evidence; no network calls."""
import json,re,hashlib,datetime
from pathlib import Path
from collections import Counter
P=Path(__file__).resolve().parents[1];R=P/'raw'
def read(n):return json.loads((R/n).read_text(encoding='utf8'))
def write(n,s):(P/n).write_text(s.rstrip()+'\n',encoding='utf8')
def dump(n,d):(R/n).write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
for n in ['SEARCH_LOG.md','RED_FLAGS.md','UNVERIFIED.md','REPORT_CL112.md']:
 dest=R/('pre_r3_'+n)
 if not dest.exists():dest.write_bytes((P/n).read_bytes())
rows=read('r3_classification.json');C=read('reviewed_cards.json');done={c['id']:c for c in C}
for c in C:
 if c['id']=='2312.04540':c['venue']='CVPR 2025（OpenAlex primary_location.raw_source_name）；实读 arXiv v2';c['year']='2023首版；CVPR 2025'
 if c['id']=='2107.14202':c['venue']='ICCV 2021（S2 引用记录 venue 字段）；实读 arXiv v1'
adv=dict(id='2209.08744',title='AdvDO: Realistic Adversarial Attacks for Trajectory Prediction',authors=['Yulong Cao','Chaowei Xiao','Anima Anandkumar','Danfei Xu','Marco Pavone'],year='2022',venue='arXiv 预印本（摘要页 Comments: To appear in ECCV 2022；未独立核正式出版）',url='https://arxiv.org/abs/2209.08744',grade='A',original_index=82,priority='P2',status='仅读摘要，未读全文；纳入后触发51>50规模停止',reason='轨迹预测的对抗轨迹扰动及规划影响，符合预测输入 agent 扰动范围，可能限制C5最坏损失解释。',source='raw/snowball_arXiv_2312.04540.json references[10]；arXiv摘要页在线复核',reclassification_reason='新增：A论文 Sim-to-Real Causal Transfer 的后向引用；预测任务的对抗轨迹扰动及规划影响，保守纳入A全文候选。')
if not any(x['id']==adv['id'] for x in rows):rows.append(adv)
for x in rows:
 if x['id'] in done:
  c=done[x['id']]
  for k in ['title','authors','year','venue','url','pages']:x[k]=c[k]
  x['status']='已读全文、实验与所提供附录'
  if x.get('original_index') in [41,35,59,60,56]:x['reclassification_reason']='保留 A：用户优先项，已完成全文及附录；'+x.get('reason','预测输入干预/筛选。')
 if x.get('original_index')==32:x['status']='未读全文：arXiv精确题名0；OA/S2无公开PDF；IEEE202空；作者/实验室页仅项目/IEEE'
 if x.get('original_index')==43:x['reclassification_reason']='§III/IV 主要选择地图中心线、社交为全连接；训练随机点增强不等于以 agent 为对象的选择/反事实诊断，降 B。'
A=[x for x in rows if x['grade']=='A'];B=[x for x in rows if x['grade']=='B'];pending=[x for x in A if x['id'] not in done]
assert len(A)==51 and len(B)==35 and len(C)==25 and len(pending)==26
assert len({x['id'].lower() for x in rows})==86
dump('reviewed_cards.json',C);dump('r3_classification.json',rows);dump('r3_a_manifest.json',A)
dump('SCALE_STOP_R3.json',dict(time=datetime.datetime.now().astimezone().isoformat(),reason='用户最新A>50停止点',A=51,A_fulltext=25,A_pending=26,B=35,trigger=adv,old_stop='旧81>80已由用户恢复，非当前停止依据'))
status='**收窄范围后的规模停止报告，非完成版审计。** A 级去重候选 51 项：全文及附录已读 25 篇，未完成 26 项；B 级 35 项：4 篇 F7 范式文献及4篇降级边界项已读摘要/实验设定，其余27项实验设定未完成。A从50增至51，触发用户最新“超过50篇停下报告”。两项Zenodo软件/论文线索的书目身份仍待核，按直接风险候选计数；不冒称51篇均已核实发表。没有达到连续两轮无新增。'
keep='已读20篇按用户要求保留A；其余按输入agent操作或预测中的oracle/部署选择比较筛选，原81项中31项降B、50项保留A；A滚雪球新增AdvDO为第51项。C2宽泛范式和C6纪律不再主张新颖性。'
# Reclassification and per-paper progress.
ab=['# A/B 重新分级表','',status,'',keep,'','|原编号|题目、年份与链接|级别|逐篇保留/降级理由|','|---|---|---|---|']
for x in rows:ab.append(f"|{x['original_index']}|[{x['title']}]({x['url']})；{x['year']}|{x['grade']}|{x['reclassification_reason'].replace('|','/')}|")
write('AB_RECLASSIFICATION.md','\n'.join(ab))
progress=['# A级进度与逐篇纳入理由','',status,'','|原编号|题目|优先级|阅读状态|C1–C6当前最高等级|纳入理由|','|---|---|---|---|---|---|']
order={'无关':0,'相邻':1,'部分重叠':2,'高度重叠':3,'完全相同':4}
for x in A:
 c=done.get(x['id']); highest=max((v[0] for v in c['relations']),key=order.get) if c else '待判；上限部分重叠（未读全文）'
 progress.append(f"|{x['original_index']}|[{x['title']}]({x['url']})|{x.get('priority','P2')}|{x['status']}|{highest}|{x['reclassification_reason']}|")
write('A_READING_PROGRESS.md','\n'.join(progress))
# Updated conclusions: concrete residual differences, no priority on already conceded broad claims.
conclusions='''**C1：单次输入动作的事后上限。** 最接近的三篇是 [Selective Social-Interaction](https://arxiv.org/abs/2506.18291)（§5/Table 2）、[Super Agents and Confounders](https://arxiv.org/abs/2604.03463)（§III/§V）和 [CausalAgents](https://arxiv.org/abs/2207.03586)（§3.3/4.1）。它们已分别做逐人单删后按真值挑最优、真值辅助有益子集归因、真实驾驶预测中的移除扰动。三篇未报告“冻结原生距离截断模型、固定K、含no-op的全部单删及同场景截断外单换、ego Top-1 ADE3s、全量nuPlan”组合。新读KnowMTP已在nuPlan/WOMD做top-K输入筛选，但整合训练、没有单动作oracle；其附录穷举的是K/R超参数。安全措辞是明确描述上述动作空间与度量；不能称首次发现删邻居有益或首次量化单删最优。Model-aware等26项未完成，故不能宣布该具体组合无人做过。

**C2：可部署选择器兑现多少oracle。** 最接近的三篇是 [Dynamic Model Selection](https://arxiv.org/abs/2511.00126)（p.4/7）、[FAT／ProxySelect](https://arxiv.org/abs/2606.31157)（§4.3/Table 3）和 [CBP](https://arxiv.org/abs/2104.09959)（§V-E/F）。前两者已做ORR或同输出候选集的oracle/selector比较；CBP已用历史MI选择输入并对照距离。尚需核对的差别是固定单次输入动作、同窗口/动作/日权重、dev锁定和封存车日确认的组合。KnowMTP（§4/5及附录A）进一步提供历史运动/安全驱动输入筛选先例，但无上限兑现率。按用户裁定，宽泛范式已确认有先例、不再主张新颖性；B级[ASlib](https://arxiv.org/abs/1506.02465)、[算法选择综述](https://arxiv.org/abs/1811.11597)、[Ko等](https://doi.org/10.1016/j.patcog.2007.10.015)、[Cruz等综述](https://doi.org/10.1016/j.inffus.2017.09.010)只追溯SBS/VBS、closed gap和动态选择的来源。可以陈述具体对齐约束，不能称首次区分上限与可部署收益；未完成候选仍阻止排他性缺口结论。

**C3：删除、补入与条件随机超额。** 最接近的三篇是 [You Mostly Walk Alone](https://arxiv.org/abs/2110.05304)（Appendix B）、[Self-Supervised Relevance Modelling](https://arxiv.org/abs/2606.10688)（§II-B）和 [Super Agents and Confounders](https://arxiv.org/abs/2604.03463)（§III-C/§V-A）。它们分别已有跨比赛随机替换、相对完全空场景的逐对象插入、归因排序插入曲线。#35的ADE是两次规划输出之间的距离，不能写成相对未来真值的预测收益。三篇未报告固定同一被删对象o、保留其余K−1输入时的空槽补入增量F，及相对同场景截断外候选精确均匀期望的F_excess。可以强调条件基线与候选来源；不能称首次比较删除/插入/随机替换，也不把算术分解称新方法。XHGP等未完成，以上仅为实读文献的具体差异。

**C4：学习删除作为竞争策略。** 最接近的三篇是 [Selective Social-Interaction](https://arxiv.org/abs/2506.18291)（§3/4.2/5）、[RDAR](https://arxiv.org/abs/2509.19789)（§3/5/Table 1）和 [Soft Attention](https://arxiv.org/abs/2106.15321)（§V/VI/VII）。它们已学习删减并对照不删、冻结驾驶策略后学习top-k并对照随机/距离、学习关闭整块社交输入。Selective的ADE .376→.377未改善；Soft Attention继续训练同时优化整模型，不能将改善全归于删除。三篇未覆盖“固定K至多单删、相对no-op净收益及相对均匀随机单删优势、封存车日确认”组合。安全定位是特定动作下的竞争策略；不能称首次学习删除、首次冻结后筛选或首次设随机筛选基线。未读输入剪枝/门控候选仍是直接风险。

**C5：headroom、策略收益与最坏损失。** 最接近的三篇是 [Curb Your Attention](https://arxiv.org/abs/2410.07191)（§V-B/Fig.3）、[Sim-to-Real Causal Transfer](https://arxiv.org/abs/2312.04540)（§3.2/5/Appendix C）和 [Soft Attention](https://arxiv.org/abs/2106.15321)（§VII/VIII）。它们已指出忽略社交可显得完全鲁棒、单个非因果标签不保证联合移除无效且间接因果效应可能被低估、关闭社交仍可维持预测精度。Sim-to-Real逐个删除后重新模拟真值并比较因果效应，不是在固定真值下计算H。三篇未做vehicle-day聚合H与策略收益的排序关联，或同一单动作穷举空间上的L/H关系。安全定位是具体动作空间与统计单位上的描述性诊断；不能把敏感性理解为有效利用、把H大解释为可兑现、把相关解释为因果。新增AdvDO与未核CauseGuard保留直接风险，不据摘要判高度重叠。

**C6：预登记、封存及相依处理。** 就本次已读预测评估，最接近的三个参照是 [CBP](https://arxiv.org/abs/2104.09959)（§IV/V）、[Soft Attention](https://arxiv.org/abs/2106.15321)（§VI）和 [Sim-to-Real Causal Transfer](https://arxiv.org/abs/2312.04540)（Appendix A/B）：分别报告留出评估/SEM、留一场景及五次重复均值SD、holdout与多种子结果。它们未报告“40个dev车日锁定、243个confirmation车日一次评估、日等权与同车同日相依处理”的完整协议；多seed变异不能替代按车日处理相依。按用户裁定，C6纪律已有先例，不再主张新颖性；可表述为所遵循的评估约束，不能称首次预登记、首次封存或据此声称方法创新。这里对具体组合的未见仅限实读范围，不把跨领域候选降B误写成已经排除所有先例。'''
write('raw/claim_conclusions.md',conclusions)
oldred=(R/'pre_r3_RED_FLAGS.md').read_text(encoding='utf8')
red='# CL112 红旗（收窄范围后的规模停止报告）\n\n'+status+'\n\n等级指明示核心子主张，不代表整个组合相同；C2宽泛范式/C6评估纪律已放弃新颖性，保留其出处而不再扩展跨领域A级。\n\n'+oldred[oldred.index('1. **Selective'):oldred.index('8. **疑似')]
red+='''8. **疑似，未读全文：#47 Model-aware与#48 CauseGuard仍只有禁运线索。** [Model-aware概念记录](https://doi.org/10.5281/zenodo.23266552)的OpenAlex摘要描述冻结预测器、leave-one-agent-out蒸馏、锁定K与子集oracle；[CauseGuard概念记录](https://doi.org/10.5281/zenodo.23261308)描述历史/探针归因、机制扰动及recording推断。2026-11-08再次用完整题名、CauseGuard及作者Peisen Yang／Yang Peisen检索：arXiv API三组均0；网页和OpenReview域名限定搜索未找到匹配公开稿，也未定位可确认的作者论文主页；ORCID页面为动态壳，不能据此声称作者没有其他作品。[Model-aware版本23266553](https://zenodo.org/records/23266553)及[CauseGuard版本23261309](https://zenodo.org/records/23261309)的公开API仍是软件记录、空文件列表、禁运至2027-10-09；另两条旧记录23261714/23255636均410。以上不能证明论文不存在，更不能引用摘要数值作已核实结果。两项保留A，可能限制C1/C2/C5/C6；未绕过禁运。

9. **KnowMTP全文已核：C1/C2/C4部分重叠。** [CVF正式全文与补充材料](https://openaccess.thecvf.com/content/CVPR2026F/html/Bai_KnowMTP_A_Knowledge-Guided_Framework_for_Multi-Agent_Trajectory_Prediction_in_Autonomous_CVPRF_2026_paper.html)，§4.1/p.4：“only the historical states of the most relevant agents are fed into the model.” 已做历史状态/安全嵌入驱动top-K筛选，WOMD与nuPlan评估；附录A最终K=5或10，穷举K/R超参数。§4.4使用原损失训练整合基线，不能当作冻结预测器上的逐窗口单动作oracle；没有F_excess、随机单删净优势或封存车日兑现。安全分支按安全嵌入相似度选，不应简化为直接挑碰撞风险最高。它已封掉“首次历史风险筛选输入”的宽泛说法。

10. **Self-Supervised Relevance：C3部分重叠，空基线插入已有。** [原文2026](https://arxiv.org/abs/2606.10688)，§II-B/p.2：“Instead, we selectively add each object to an empty reference scenario.” 它逐对象加入空场景，用Autoware两条规划轨迹的ADE作相关性，随后训练LightGBM；不是相对未来真值的误差改善，数据中的对象未来由SUMO模拟获得。已覆盖空场景插入及离线干预监督回归；未覆盖保留K−1邻居的条件补入或精确随机超额。

11. **Soft Attention与Sim-to-Real：C5解释核心高度重叠。** [Soft Attention，2021](https://arxiv.org/abs/2106.15321)，§VII-c/p.5：“The attention gate is consistently set to zero whereas the trajectory gate always keeps its original value of one.” 随机社交输入、全社交门关闭均未降低其预测精度；模型仍训练，非冻结逐人删除。[Sim-to-Real，2023首版／CVPR2025](https://arxiv.org/abs/2312.04540)，Appendix C/p.16：“we remove only one agent at a time.” §3.2/5说明间接因果效应及单体/群体移除不一致会改变鲁棒性解释。两者均未给日级H/L，但相关解释不能主张首次。

12. **#32全文未取得；AdvDO新增触发规模停止。** [Counterfactual Responsibility，2023](https://doi.org/10.1109/IROS55552.2023.10341712)的作者项目页有移除查询车辆比较预测的courtesy指标；arXiv无匹配，OpenAlex/S2均无开放PDF，IEEE返回202空内容，作者/实验室页未提供原稿，不能以项目页替代全文。[AdvDO，2022](https://arxiv.org/abs/2209.08744)由Sim-to-Real后向引用检出，摘要涉及预测对抗轨迹扰动和规划影响，作为C5相关候选纳入后A=51，未读全文、不赋高度重叠。其余引用题名和候选尚未全面核查。

跨领域oracle-gap、通用删除/插入、token剪枝、协同感知选择等已按用户新裁定降B，每篇理由见AB_RECLASSIFICATION.md；这不表示它们已全文排除。四篇F7范式出处继续只计B。
'''
write('RED_FLAGS.md',red);write('INTERIM_RED_FLAGS.md',red+'\n本快照为51>50停止点提前保存；P2未读完，不冒称已达到P1/P2全部完成里程碑。')
# Four B boundary checks completed before stop; other downgraded items retain incomplete setting labels.
bsettings={42:('摘要、§III及§IV实验设定（PDF pp.1–5）','CARLO Double Merge/Halting Car各加入20干扰车辆；major训练50、minor为30%或80%，20%验证，各类测试50；另INTERACTION；全连接注意力加时间平滑，非agent筛除。'),43:('摘要、§III-A/B、§IV-A/B（PDF pp.1、4–9）','Argoverse1训练205942/验证39472/测试78143，2s历史预测3s，K=1输出confidence与K=6 min-of-K；图全连接，地图候选3条，含随机历史点增强。'),44:('摘要、§3.2、§4.1/Table3（PDF pp.1、5–8）','Bench2Drive闭环及NAVSIM PDMS；HiP-AD sparse-query骨干、Bench2Drive-mini六epoch消融；训练根据ego GT路径选joint监督对象，其余agent继续marginal监督。'),65:('摘要、§III/IV-A及随机对照说明（PDF pp.1、4–7）','Edinburgh3719测试轨迹/86404在线更新，3seed；MIF64输出hypotheses、每次至多7替换，其他host20或64；wADE/wFDE/NLL，同host配对；无oracle比较。')}
cards=['# CL112 文献卡片','',status,'','## A级全文已读：25篇','']
for c in C:
 cards += ['### '+c['short'],'',f"**{c['title']}**；{', '.join(c['authors'])}；{c['year']}；{c['venue']}。",f"[原文]({c['url']})。阅读：{c['pages']}。",'']
 for k,l in [('task','任务/数据/模型'),('budget','预算/时机/冻结'),('actions','动作/来源'),('oracle','Oracle/穷举'),('policy','部署/留出比较'),('controls','删除补入/随机对照'),('stats','统计纪律'),('finding','结论')]:cards += [f'**{l}**：{c[k]}','']
 cards+=['> '+c['quote'],'','定位：'+c['qref'],'','|主张|等级|依据|','|---|---|---|']+[f'|C{i}|{v[0]}|{v[1]}|' for i,v in enumerate(c['relations'],1)]+['']
cards+=['## A级未完成：26项','','以下不因不可得或数量原因降B；未读字段不得补猜，最高只能部分重叠（未读全文）。','']
for x in pending:
 cards += ['### '+x['title'],'',f"原编号#{x['original_index']}；{x['year']}；{x['venue']}；[记录]({x['url']})。",'状态：'+x['status'],'A级理由：'+x['reclassification_reason'],'作者：'+str(x.get('authors') or '待核'),'来源：'+x.get('source',''),'任务/模型/数据、预算/冻结、动作来源、oracle、部署比较、随机对照、统计纪律、原文页码与六条正式关系：未完成全文核查。','']
cards+=['## B级：35项（仅读摘要；实验设定阅读完成状态逐项列出）','']
found={x['id']:x for x in read('b_foundation_cards.json')}
for x in B:
 cards+=['### '+x['title'],'',f"{x['year']}；{x.get('venue','出处待核')}；[来源]({x['url']})。",'分级理由：'+x['reclassification_reason']]
 if x['id'] in found:
  b=found[x['id']];cards+=['作者：'+b['authors'],'仅读摘要/设定及定义：'+b['read'],'设定：'+b['setting'],'结论：'+b['finding'],'','> '+b['quote'],'','定位：'+b['qref']]
 elif x['original_index'] in bsettings:
  rr,ss=bsettings[x['original_index']];cards+=['阅读：'+rr+'。仅读摘要及设定/范围核验，非全文。','设定：'+ss]
 else:cards+=['状态：已有题名/摘要筛查线索，实验设定未读完；不计为B级阅读完成。','发现来源：'+x.get('source','原检索记录')]
 cards+=['不据B级材料作正式完全相同/高度重叠判定。','']
write('PAPER_CARDS.md','\n'.join(cards))
matrix=['# CL112主张重叠矩阵','',status,'','|A级论文|C1|C2|C3|C4|C5|C6|','|---|---|---|---|---|---|---|']
for x in A:
 c=done.get(x['id']);cells=[v[0]+'：'+v[1] for v in c['relations']] if c else ['待判（未读全文；上限部分重叠）']*6
 matrix.append('|['+x['title']+']('+x['url']+')|'+'|'.join(cells)+'|')
matrix+=['','## C1–C6逐条结论','',conclusions];write('CLAIM_OVERLAP_MATRIX.md','\n'.join(matrix))
write('GAPS_AND_ENTRY_POINTS.md','''# CL112证据边界

'''+status+'''

**已认证“文献明确未覆盖”的缺口：0项。** 下列最多五项仅是实读文献未覆盖的具体组合，未完成26项A及引用收敛前不提升为全领域缺口，不提出新方法/实验方案。

|具体待核边界|对应|已读证据及差异|最直接风险|
|---|---|---|---|
|固定K、单删/同场景截断外单换、no-op穷举H|C1|Selective单删oracle；Super为Shapley子集；KnowMTP为重训后top-K|Model-aware、其余输入选择候选|
|同窗口/动作/日权重、锁定历史选择器、封存确认|C2|Dynamic/FAT已oracle兑现，CBP/KnowMTP已历史输入选择；未见完整组合|Model-aware；C2宽泛范式已放弃新颖性|
|固定同一o的空槽补入F及精确均匀F_excess|C3|YMWA跨比赛替换；#35对完全空场景插入且比较规划输出；Super插入曲线|XHGP等未读候选|
|学习至多单删对no-op与均匀单删净优势|C4|Selective学删；RDAR冻结后top-k；Soft Attention关整块社交并重训|门控/剪枝候选未读|
|车日级H/策略排序、同动作空间L/H|C5|Curb/Soft Attention已无社交也好；Sim-to-Real揭示间接效应与群体移除问题|CauseGuard、AdvDO|

C6只记录遵循的评估纪律，不另列创新缺口；跨领域B降级是范围调整，不是排除先例。
''')
unv=['# CL112未核实与未完成','',status,'','## A级未完成26项','']
for x in pending:
 unv += [f"- **#{x['original_index']} [{x['title']}]({x['url']})**：{x['status']}。{x['reclassification_reason']} 证据：{x.get('source','')}。"]
unv+=['','## 优先获取专项结果','','- #47/#48：见RED_FLAGS第8项；arXiv题名/作者0、网页/OpenReview域名检索未定位稿件；Zenodo两个当前版本200但禁运、两个旧记录410。ORCID动态页面未提供可核的作品链接，不把同名作者主页认作目标作者。','- #41已取得CVF正文10页和Appendix A一页，全部读完，移出未读名单。OpenReview PDF仍403；CVF HTML在web工具403但无认证GET200，PDF与supplemental均200；不是绕过反爬登录。','- #32：arXiv精确题名0，OA closed/oa_url=null，S2 CLOSED/url空；IEEE202空内容；Princeton项目、NVIDIA出版页/ASPIRE、Hsu个人页、UW实验室页只见摘要/项目/IEEE链接。未使用专利或二手摘要代替原论文，未请求付费/登录。','- #35/#59/#60/#56全文及所有随稿附录已读；#60为2025 v2，有CVPR2025 API正式来源；#56为2021 v1含Appendix A/B。','', '## B级阅读限制','']
for x in B:
 state='仅读摘要及实验设定/范式定义，非全文' if x['id'] in found or x['original_index'] in bsettings else '摘要筛查后降B；实验设定未读完，因51>50停止'
 unv.append(f"- [{x['title']}]({x['url']})：{state}；理由：{x['reclassification_reason']}")
oldun=(R/'pre_r3_UNVERIFIED.md').read_text(encoding='utf8');start=oldun.index('## Rethinking 消歧');end=oldun.index('## 检索与引用链未完成')
unv+=['',oldun[start:end],'## 检索与引用链未完成','','原协议84请求已执行，F6/F7原分面和网页前30结果尚未全面人工核对；此前第一轮未完成、726字符串不能当论文数。新增仅对A级#60跑双向：S2记录5次429后OA成功，后向75/前向12成功；人工检查后向前11条摘要，AdvDO首次正式纳入触发上限；余下64后向及12前向只看题名，不作排除。Multi-Transmotion等masking对象仍待判，未因数量归B。','旧CaDeT错DOI01408已排除；正确01409后向data:null历史失败仍待兜底。脚本本轮修正null处理但未重跑这些旧起点，不能称已解决引用覆盖。其他IMPACT/Dynamic/V2X/Load及Curb/FAT滚雪球未完成。','没有连续两轮零新增。停止后没有新增联网检索或阅读，只有交付整理；B不开展滚雪球。','早期额外网页查询词部分未持久化，保留审计缺口；本轮优先专项查询和来源在SEARCH_LOG R3节列出。']
write('UNVERIFIED.md','\n'.join(unv))
# Access table is full original baseline plus this run's diagnostic probes.
access=(R/'access_table.md').read_text(encoding='utf8').strip()
if '| R3' not in access:
 for p in sorted(R.glob('r3_public_*_probe.json')):
  d=read(p.name);at=d['attempts'];access+=f"\n| R3 [{d['name']}]({d['url']}) | {at[0]['time'][11:19]} | {' → '.join(str(z.get('status')) for z in at)} | {'是' if d['usable'] else '否'} |"
 for name in ['r3_knowmtp','r3_know_openreview','r3_know_cvf_page','r3_know_supp','r3_resp_s2','r3_resp_oa','r3_resp_ieee']:
  p=R/(name+'_probe.json')
  if p.exists():
   d=read(p.name);at=d['attempts'];access+=f"\n| R3 [{name}]({d['url']}) | {at[0]['time'][11:19]} | {' → '.join(str(z.get('status')) for z in at)} | {'是' if d['usable'] else '否'} |"
 access+='\n| R3默认沙箱网络 | 14:20:21 | arXiv摘要/PDF/API均DNS失败 | 环境限制；公开GET获准后均200，非必需源不可用 |\n| R3网页检索 | 当日；工具未给时分秒 | 题名/作者/域名查询有返回；精确目标无匹配时另记 | 可用；不把无匹配当不可访问 |'
(R/'access_table.md').write_text(access+'\n',encoding='utf8')
log=['# CL112检索日志（R3最新状态）','','## 0.1访问探测表全文','',access,'','必需A arXiv摘要/全文/API通过；必需B OpenAlex搜索/参考文献/前向通过。公开无认证GET，无key、cookie、mailto、镜像、禁运绕过或实验服务器。','',status,'',keep,'','## R3优先检索与阅读专项','','2026-11-08；详细时间和端点见下列原始probe。#47完整题名、#48 ti:CauseGuard、作者au:Peisen_Yang OR au:Yang_Peisen，arXiv各0；三个查询原文及返回保存在raw/r3_priority_sources.json。','网页查询（总命中数工具未提供）：`"Model-aware neighbor selection" "Peisen"`；`"CauseGuard" "Peisen"`；`"leave-one-agent-out sensitivity distillation"`；`"CauseGuard" "mechanism-consistency"`；`"Model-aware neighbor selection"`；`"CauseGuard" "Yang"`；`"Peisen Yang" trajectory forecasting`；`"Model-aware neighbor selection" OR "CauseGuard"`（arxiv/openreview域）；`"Model-aware neighbor selection" site:arxiv.org OR site:openreview.net`；`"CauseGuard" site:arxiv.org OR site:openreview.net`；`"Peisen Yang" "Tongji" homepage`；`"Yang Peisen" "neighbor"`；`"Model-aware neighbor selection" site:openreview.net`；`"CauseGuard" site:arxiv.org`。选中：Zenodo两条软件记录；未找到可核的公开论文稿/作者主页。raw/r3_priority_web1–3.json保留前12组返回。','KnowMTP查询：`"KnowMTP" trajectory paper`、`"KnowMTP" Lu`，arXiv `all:KnowMTP`0；OpenReview PDF403；第三方目录只作CVF链接发现，不作内容证据。CVF正文/补充PDF及HTML公开GET200；作者主页KnowMTP链接误复用另一论文DOI，不据此核实内容。读10+1页。','其余优先查询：`"Interpretable Trajectory Prediction" "pdf" Hsu`、`"responsibility" "Hsu" site:web.stanford.edu pdf`、`"Interpretable Trajectory Prediction" site:arxiv.org`、`"Interpretable Trajectory Prediction" site:openreview.net`；arXiv题名+responsibility0；OA/S2 closed；IEEE空；Princeton/NVIDIA/Hsu/UW公开页面未见论文原稿。#35/59/60/56 arXiv PDF各200，读5/8/17/11页。','', '## R3 A级滚雪球（第一轮续做，未收敛）','','起点 #60 arXiv:2312.04540。S2单篇记录五次429（14:32:00–14:32:32），OpenAlex关键词备用14:32:50成功并匹配CVPR2025正式记录；后向75、前向12均200。查阅全部题名，后向前11条摘要已筛。新增：AdvDO arXiv:2209.08744（2022），随后arXiv摘要页在线核对题名/作者/任务；A从50到51，立即停止检索和阅读。其他masking/攻击等候选未完成范围判定，不记无关、不擅自降B。','未对B滚雪球；未满足两轮无新增。原始返回raw/snowball_arXiv_2312.04540.json；新停止点raw/SCALE_STOP_R3.json。','', '## R3逐请求索引','','|probe|时间|状态|端点|','|---|---|---|---|']
for p in sorted(R.glob('*_probe.json')):
 if not (p.name.startswith('r3_') or '2312.04540' in p.name or 'Sim_to_Real' in p.name):continue
 d=read(p.name)
 if d.get('attempts'):log.append(f"|{p.name}|{d['attempts'][0]['time']}|{'→'.join(str(z.get('status')) for z in d['attempts'])}|{d['url']}|")
oldlog=(R/'pre_r3_SEARCH_LOG.md').read_text(encoding='utf8')
log+=['','## 之前批次的查询与停止历史（原样保留）','','下文81/80、20篇已读、A/B分级及“未完成KnowMTP”等表述仅描述R3恢复前历史，不代表当前状态；以本文件开头和AB_RECLASSIFICATION为准。保留原查询、命中清单及错误记录以供审计。','',oldlog]
write('SEARCH_LOG.md','\n'.join(log))
report=['# CL112审计：收窄范围后51项规模停止报告','',status,'',keep,'','v2 SHA-256：`'+hashlib.sha256((P/'PROMPT_CL112_literature_gap_audit_v2.md').read_bytes()).hexdigest()+'`，与用户值一致。全部写入cl112_lit_review；未连接实验服务器。','','本轮按优先序核查#47/#48，仍为禁运软件记录线索；完成#41 KnowMTP正文及附录、#35、#59、#60、#56全文；#32无公开全文。累计25篇A完成，26项未完成；B35项仅8项达到摘要/设定阅读要求，27项未读完实验设定。','最新A-only引用检索后向75/前向12，新增AdvDO并在A=51处停止。旧81项中31项降B，20已读全部保留；每项理由见AB_RECLASSIFICATION，51项纳入理由及六条最高等级见A_READING_PROGRESS。','','原协议7分面×4组×3来源=84请求，API返回1209条（含重复）；请求完成不等于筛查完成。新增F7每组2篇B已完成出处核对，未计A。','','|分面|查询组|arXiv返回|OpenAlex返回|网页查询|人工核查状态|','|---|---:|---:|---:|---:|---|']
facets=read('facet_results.json')
for i in range(1,8):
 rr=[v for v in facets if v['facet']==f'F{i}'];report.append(f"|F{i}|4|{sum(len(v['results']) for v in rr if v['source']=='arxiv')}|{sum(len(v['results']) for v in rr if v['source']=='openalex')}|4|"+('API题名与部分摘要已筛；非全部实验设定' if i<=5 else '原分面未全面筛查')+'|')
report+=['','最重要结果：单删oracle、冻结后学习筛选、历史风险选邻居以及弱社交利用造成伪鲁棒性均有直接先例；新读#35还表明相对空场景的单对象插入已有。C2宽泛oracle/selector和C6评估纪律按用户裁定不主张新颖性。具体组合未在已读工作中见到，不等于已证明无人做过。已认证文献缺口0项。','','最不确定的三处判断：','','1. #47/#48到底对应什么论文、实际覆盖何种固定K/oracle或机制诊断：仅软件禁运记录及摘要线索，不能核实。','2. “Rethinking”种子的身份：GMM可匹配ECCV但内容不是所述oracle兑现，FAT有内容但ECCV身份未证；仍未找到同时符合全部线索的目标。','3. 新A边界与未读直接候选：26项未完；AdvDO等扰动/最坏损失证据尚未全文核对，部分新masking线索只读摘要。任何排他性创新判断都未封口。','','平台限制：arXiv/OpenAlex必需链路有效；S2部分429后回退OA；OpenReview特定PDF403、IEEE文档202空、ACM403；Google Scholar转sgsync非有效检索；Zenodo禁运未绕过。KnowMTP CVF HTML经web工具403但公开GET200，正文和补充均可读。','','阅读深度未因数量降低；25已读完整填卡，其余26不伪填。P2未完成，INTERIM_RED_FLAGS只是停止点快照，未伪称达到P1/P2全部完成里程碑。两轮无新增条件未达；本次停止由最新50篇上限触发。','','交付：七主文件、AB_RECLASSIFICATION、A_READING_PROGRESS、INTERIM_RED_FLAGS、DELIVERY_SHA256与DELIVERY_SECTION7。七文件及分级表哈希由最终写入后统一生成。']
write('REPORT_CL112.md','\n'.join(report))
print('Rendered',len(A),'A /',len(C),'complete /',len(B),'B')
