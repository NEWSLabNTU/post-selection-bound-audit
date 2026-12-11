# -*- coding: utf-8 -*-
"""Assemble the evidence-backed interim audit; never infer unread-paper findings."""
import json, pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1]
RAW=ROOT/'raw'
read=lambda p: json.loads(p.read_text(encoding='utf8'))
reviewed=read(RAW/'reviewed_cards.json')
done={x['id']:x for x in reviewed}
excluded={'2003.09575','2006.00176','2209.12836','2309.03387','2606.26424'}
seed_ids={'2207.03586','2110.05304','2104.09959','2604.03463','2506.18291','2409.01971','2405.13152','2502.16589','2312.02467','2410.07191','2504.09103','2505.17495','2306.14941','2511.17941','2509.19789','2511.00126','cadet','load'}
titles={'1909.08792':'Agent Prioritization for Autonomous Navigation','2108.01316':'RAIN: Reinforced Hybrid Attention Inference Network for Motion Forecasting','2604.05449':'Not All Agents Matter: From Global Attention Dilution to Risk-Prioritized Game Planning'}
reasons={
 '1909.08792':'C2/C4：根据昂贵的离线 planner 重要度监督学习实时 agent 排序，需核对留出选择收益与 oracle 的区别。',
 '2108.01316':'C2/C4：学习硬/软混合 attention 选择关键输入，需核对冻结、随机删除及上限比较。',
 '2204.09121':'C1/C5：nuPlan agent 重要度与移除影响，需核对误差变化、排序及因果/敏感性区别。',
 '2301.00557':'F7/C2：动态特征选择、oracle 数据分布访问与学习策略之间的差别，不能仅凭摘要排除。',
 '2308.05634':'C2：从同场景邻居选择 predecessor 引导预测，需核对候选预算、决策时信息及选择收益。',
 '2410.16795':'C1/C5：以 Shapley 量化场景输入贡献，需核对扰动范围和性能诊断。',
 '2604.05449':'C2/C4：风险优先稀疏 attention 筛选 agent，需核对是否只属改架构，以及删除/随机基线。',
 '2606.31157':'F7/C2：bounded ProxySelect 在专门预测器输出池上选择，可能覆盖 oracle 与可部署策略的宽泛范式；不是已确认的 ECCV 指定论文。',
 '2607.17531':'F7/C2/C5：固定候选池下 oracle gap、选择收益及 harm 的直接评估。',
 '2608.08265':'F7/C2/C6：区分 outcome oracle、可实现选择与留出 router，并处理选择后推断。',
 '2608.16198':'F7/C1/C2：九个冻结分类器的同病例输入图像 oracle 与可部署输入选择器对比。',
 '2609.13785':'F7/C2：oracle-style partition 分数与可部署 end-to-end utility 的差距。',
 '2609.26976':'F7/C2/C6：有限上下文输入选择、oracle gap、无泄漏 router 与 untouched test 比较。'
}
manifest=[]
for p in sorted(RAW.glob('paper_*_info.json')):
    pid=p.name[len('paper_'):-len('_info.json')]
    if pid in excluded: continue
    d=read(p); c=done.get(pid,{})
    title=c.get('title') or d.get('title') or titles.get(pid)
    if not title: raise ValueError('Missing title '+pid)
    sp=RAW/('snowball_arXiv_'+pid+'.json')
    s=(read(sp).get('paper') or {}) if sp.exists() else {}
    manifest.append({'id':pid,'title':title,'authors':c.get('authors') or d.get('authors') or [v['name'] for v in s.get('authors',[])], 'year':c.get('year') or '20'+pid[:2]+'（预印本）','url':'https://arxiv.org/abs/'+pid,'venue':c.get('venue') or ('API venue: '+s['venue'] if s.get('venue') and s['venue']!='arXiv.org' else 'arXiv 预印本'),'pages':d.get('pages'),'status':'已完成 A 级全文阅读' if pid in done else 'A 级必读，全文已获取但未完成审读','reason':'第 2 节指定种子，必须全文复核。' if pid in seed_ids else reasons[pid],'source':str(p.relative_to(ROOT))})
for pid,title,authors,year in [('cadet','CaDeT: A Causal Disentanglement Approach for Robust Trajectory Prediction in Autonomous Driving',['Mozhgan Pourkeshavarz','Junrui Zhang','Amir Rasouli'],'2024'),('load','Load-Aware Agent Selection via Delay Prediction in V2X Cooperative Perception',['Sumiko Miyata','Takamichi Miyata','Yasir Ali','Irfanullah Khan','Paul Harvey'],'2026（作者稿）')]:
    probe=read(RAW/('paper_'+pid+'_probe.json'))
    manifest.append({'id':pid,'title':title,'authors':authors,'year':year,'url':probe['url'],'venue':'CVPR 2024（CVF 出版方）' if pid=='cadet' else '作者公开稿；GLOBECOM 2026 to appear 仅作者自述，正式发表未核定','pages':11 if pid=='cadet' else 6,'status':'A 级必读，全文已获取但未完成审读','reason':'第 2 节指定种子，必须全文复核。','source':'raw/paper_'+pid+'_probe.json'})
index=read(RAW/'snowball_round1_index.json')
new={80:'C1/C5：反事实责任量度与已有预测器的模块化结合，需查清是否含输入扰动收益及排序。',174:'C2/C4：基于每个观测时刻的规则剪枝和动态交互，可能与历史输入选择部分重叠。',302:'C2/C4：规划器关注相关对象的量化评估，需核对删减/选择基线；不能仅因是规划就排除。',333:'C2/C4：反事实自监督得到实时 relevance 模型，需核对真实决策收益和输入筛选。',684:'C3/C4：删除—插入检验及随机排序 AUC 精确期望，可能覆盖随机对照的数学子主张。',269:'C2：按上下文先预测可靠特征再训练预测器，需区分可部署特征筛选及 oracle 信息。',244:'C5/C6：移除行人/无关光照的诊断与预登记跨域测试，可能覆盖敏感性和评估纪律子主张。',270:'C1/C5：扰动输入可能改善预测，且量化不同扰动下误差变化，需全文排除最坏/最好扰动诊断。'}
for i,reason in new.items():
    v=index[i-1]; ids=v.get('externalIds') or {}; aid=ids.get('ArXiv')
    url='https://arxiv.org/abs/'+aid if aid else 'https://doi.org/'+ids['DOI']
    manifest.append({'id':aid or ids['DOI'],'title':v['title'],'authors':[],'year':str(v.get('year'))+'（API 年份）','url':url,'venue':v.get('venue') or ('arXiv 预印本' if aid else '正式 venue 待核定'),'pages':None,'status':'A 级必读，仅读摘要/题目，未完成全文获取流程','reason':reason,'abstract':v.get('abstract'),'source':'raw/snowball_round1_index.json #'+str(i),'origins':v['origins']})
manifest.extend([
 {'id':'perg','title':'Multi-agent trajectory prediction with adaptive perception-guided transformers','authors':['Ngan Linh Nguyen','Myungsik Yoo'],'year':'2024','url':'https://ietresearch.onlinelibrary.wiley.com/doi/10.1049/itr2.12502','venue':'IET Intelligent Transport Systems 18(7):1196–1209（出版方）','pages':None,'status':'A 级必读，出版方全文可访问但未完成审读','reason':'C2：依速度/旋转调整邻居感受野并与 HiVT 比较；需核对固定预算/冻结与选择效应。','source':'web.run 2026-11-08：出版方 Abstract、§1、§3 检索片段'},
 {'id':'knowmtp','title':'KnowMTP: A Knowledge-Guided Framework for Multi-Agent Trajectory Prediction in Autonomous Driving','authors':['Rufan Bai','Tianyi Xue','Tiantian Zhou','Weiwei Wu','Changle Li','Yuhuan Lu'],'year':'2026','url':'https://doi.org/10.1109/CVPRF71909.2026.00099','venue':'以 OpenAlex 记录中的出版源为准；不把作者主页的 CVPR 简写扩展为主会','pages':None,'status':'A 级必读，未读全文；OpenReview 页面要求 browser verification，其他合法来源流程未完成','reason':'C1/C2：作者称基于驾驶安全/行为知识重组 MTP 输入；是原生 agent 选择设定的直接风险项。二手摘要的冻结/收益数字尚不采用。','source':'raw/focused_KnowMTP_oa.json；作者主页 https://ryanlu32.github.io/；OpenReview https://openreview.net/forum?id=UrAfgOOzMd'}
])
assert len(manifest)==41,len(manifest)
(RAW/'a_reading_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf8')

intro='本文件为范围冲突待澄清时的阶段性证据，不是完成版审计。41 篇进入 A 级必读清单，9 篇完成全文阅读、32 篇未完成。PDF 下载、摘要浏览不计为全文已读。尚未达到连续两轮滚雪球无新增条件，不能据此证明某项贡献无人做过。\n'
cards=['# CL112 文献卡片（阶段性）','',intro,'## 已完成全文阅读的 9 篇','']
for c in reviewed:
    m=next(x for x in manifest if x['id']==c['id']); c['title']=m['title']; c['authors']=m['authors']; c['url']=m['url']
    cards+=['## '+c['short'],'',f"**{m['title']}**。作者：{', '.join(m['authors'])}。年份：{c['year']}。出处：{c['venue']}。",f"[原文]({m['url']})；阅读范围：PDF {c['pages']}。",'']
    for key,label in [('task','任务、数据、模型'),('budget','输入预算、时机、冻结状态'),('actions','动作及候选来源'),('oracle','Oracle/事后最优及穷举'),('policy','可部署策略及留出兑现'),('controls','删除/补入与随机对照'),('stats','统计与评估纪律'),('finding','主要结论')]: cards+=[f'**{label}**：{c[key]}','']
    cards+=['> '+c['quote'],'','原文定位：'+c['qref']+'。','', '| 主张 | 等级 | 依据 |','|---|---|---|']
    cards += [f'| C{i} | {v[0]} | {v[1]} |' for i,v in enumerate(c['relations'],1)]
    cards.append('')
cards+=['## A 级待完成清单（32 篇）','','以下不是 B 级降级阅读；均保留 A 级义务。没有核实的字段不补写，未给出正式重叠等级。','']
for m in manifest:
    if m['id'] in done: continue
    cards += ['### '+m['title'],'',f"- 年份/出处：{m['year']}；{m['venue']}。",f"- 作者：{', '.join(m['authors']) if m['authors'] else '待从原文核对，未猜填'}。",f"- 原文/正式记录：[链接]({m['url']})。",'- 状态：'+m['status']+'。','- A 级纳入依据：'+m['reason'],'- 任务/数据/模型、K/冻结、动作来源、oracle/穷举、可部署兑现、随机对照、统计纪律、原文引文及 C1–C6 逐条等级：均待完成全文审读后填写；摘要线索不充作这些字段的核实结论。','- 发现证据：`'+m['source']+'`。','']
cards+=['## B 级与消歧候选','','Who2com、When2com、Where2comm、Efficient Baselines for Motion Prediction 已获取 PDF，但本轮没有完成“摘要＋实验设定”核对，故 B 级完成数记为 0，不把下载数当阅读数。Rethinking Training & Inference for Forecasting: Linking Winner-Take-All back to GMMs（arXiv:2606.26424）另作指定 Rethinking 的消歧候选；其 PDF 已获取，未完成全文，未排除它与 C2 的关系。','']
(ROOT/'PAPER_CARDS.md').write_text('\n'.join(cards),encoding='utf8')
matrix=['# CL112 主张重叠矩阵（阶段性）','',intro,'等级比较已识别的核心子主张，而非声称整个 CL112 组合被完全复现。高度重叠项仍明确列出不相同的设定；没有一篇被判“完全相同”。“未报告”仅指实读版本中没有找到相应说明。','', '| 已完成 A 级论文 | C1 | C2 | C3 | C4 | C5 | C6 |','|---|---|---|---|---|---|---|']
for c in reviewed: matrix.append('| ['+c['short']+']('+c['url']+') | '+' | '.join(v[0]+'：'+v[1] for v in c['relations'])+' |')
matrix+=['','另有 32 篇 A 级必读尚未完成，清单及纳入依据见 PAPER_CARDS.md/UNVERIFIED.md；本矩阵不包含对未读全文论文的高重叠判断。','', '## C1–C6 逐条结论（全文交回部分）','',(RAW/'claim_conclusions.md').read_text(encoding='utf8')]
(ROOT/'CLAIM_OVERLAP_MATRIX.md').write_text('\n'.join(matrix),encoding='utf8')
(RAW/'reviewed_cards.json').write_text(json.dumps(reviewed,ensure_ascii=False,indent=2),encoding='utf8')
print('A manifest:',len(manifest),'completed:',len(reviewed),'pending:',len(manifest)-len(reviewed))
