# -*- coding: utf-8 -*-
"""Assemble the authorized >80-candidate stop report from saved evidence only."""
import json,re,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]; R=ROOT/'raw'
def read(n):return json.loads((R/n).read_text(encoding='utf8'))
def write(n,s): (ROOT/n).write_text(s.rstrip()+'\n',encoding='utf8')
M=read('a_reading_manifest.json'); C=read('reviewed_cards.json'); B=read('b_foundation_cards.json'); done={c['id']:c for c in C}
seed={'2207.03586','2110.05304','2104.09959','2604.03463','2506.18291','2409.01971','2405.13152','2502.16589','2312.02467','2410.07191','2504.09103','2505.17495','2306.14941','2511.17941','2509.19789','2511.00126','cadet','load','2606.31157','2606.26424'}
p3={'2301.00557','2607.17531','2608.08265','2608.16198','2609.13785','2609.26976','2205.12423','2307.10026','2609.22582','2304.01895'}
for m in M:
 u=m['url'];a=re.search(r'(?:arxiv\.org/(?:abs|pdf)/|doi\.org/10\.48550/arxiv\.)(\d{4}\.\d{4,5})',u,re.I)
 # Correct previous permissive regex that accidentally treated DOI substrings as arXiv IDs.
 if a:m['id']=a.group(1)
 elif 'doi.org/' in u and m['id'] not in {'cadet','load','perg','knowmtp'}:m['id']=u.split('doi.org/')[-1]
 if m['id'] in done:
  c=done[m['id']]
  for k in ['title','authors','year','venue','url','pages']:m[k]=c[k]
  m['status']='已读：全文、实验和所提供附录已完成'
 elif (R/('paper_'+m['id']+'.pdf')).exists():m['status']='待读：PDF已取得，未完成全文审读'
 else:m['status']='待读：全文未取得或未完成获取流程'
 m['priority']='P1' if m['id'] in seed else ('P3' if m['id'] in p3 else m.get('priority','P2'))
 if m['id'].startswith('10.5281/zenodo.'):
  m['status']='待读：公开记录是软件且文件禁运；未取得论文全文，书目身份待核'
  m['venue']='Zenodo 软件记录（不是已核实发表论文）；OpenAlex 摘要线索待原稿复核'
assert len(M)==81 and len({m['id'].lower() for m in M})==81
assert len({re.sub(r'\W','',m['title'].lower()) for m in M})==81
assert {b['id'] for b in B}.isdisjoint({m['id'] for m in M})
(R/'a_reading_manifest.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf8')
pending=[m for m in M if m['id'] not in done]
status='**规模停止报告，非完成版审计。** A 级去重候选 81 项，已全文审读 20 篇，待核实 61 项；按用户“超过 80 篇停下报告”的更新停止继续检索和阅读。81 项包含两项书目身份尚待确认的 Zenodo 软件/论文候选，不冒称它们是已出版论文。F7 新增两组各选 2 篇，共 4 篇 B 级，均不计入 A 级或 80 篇。全部 18 篇可明确定位的第 2 节种子已全文读完；另读完两篇 Rethinking 消歧候选，但尚未确认符合全部线索的确切目标。P2 未读完，尚未进入“P1/P2 完成后继续 P3”里程碑；两轮无新增滚雪球条件未满足。'

conclusions='''**C1：单次输入动作的事后上限。** 最接近的三篇是 [Selective Social-Interaction](https://arxiv.org/abs/2506.18291)（§5/Table 2）、[Super Agents and Confounders](https://arxiv.org/abs/2604.03463)（§III/§V）和 [CausalAgents](https://arxiv.org/abs/2207.03586)（§3.3/4.1）：分别已逐人单删后按真值选最优、分析真值辅助的有益子集、在真实驾驶数据和公开模型中检验删除改善/恶化。它们没有给出“冻结原生距离截断模型、固定 K、含 no-op 的全部单删及同场景截断外单换、ego Top-1 ADE3s、全量 nuPlan”的组合。安全措辞是明确描述这一动作空间与度量；不能称首次发现删邻居有益或首次量化单删最优空间。Model-aware neighbor selection、KnowMTP 等未核实，故该组合只是在这三篇中未见，不能宣布无人做过。

**C2：可部署选择器兑现多少 oracle。** 最接近的三篇是 [Dynamic Model Selection](https://arxiv.org/abs/2511.00126)（p.4/7）、[FAT／ProxySelect](https://arxiv.org/abs/2606.31157)（§4.3/Table 3）和 [CBP](https://arxiv.org/abs/2104.09959)（§V-E/F）。前者已定义并报告 ORR；FAT 已在同输出候选集比较随机、启发式、学习选择与 GT oracle；CBP 已用历史信息为 agent 排序并比较距离截断。差别是前两者选输出/专家，CBP 未对齐单次动作 oracle，且三者均未报告 CL112 的锁定策略、同窗口/动作/日权重、封存车日兑现组合。可以强调这些具体约束，不能称首次区分上限与可部署收益。新增 B 级 [ASlib](https://arxiv.org/abs/1506.02465)（Fig.5）及[算法选择综述](https://arxiv.org/abs/1811.11597)（§2）已明确 SBS/VBS 和 closed gap；[Ko 等](https://doi.org/10.1016/j.patcog.2007.10.015)及[Cruz 等综述](https://doi.org/10.1016/j.inffus.2017.09.010)提供动态分类器/集成选择的更早背景。它们仅用于范式出处，不赋 A 级重叠等级。61 项待核实，C2 的具体缺口仍未封口。

**C3：删除与补入及条件随机超额。** 最接近的三篇是 [You Mostly Walk Alone](https://arxiv.org/abs/2110.05304)（Appendix B）、[Super Agents and Confounders](https://arxiv.org/abs/2604.03463)（§III-C/§V-A）和 [CausalAgents](https://arxiv.org/abs/2207.03586)（§3.3）。它们已分别比较删除与跨比赛随机替换、报告归因排序插入曲线、控制随机删除数量。这三篇未报告固定同一被删对象 o 的空槽补入增量 F，以及相对同场景截断外候选精确均匀期望的 F_excess。安全措辞应直接写清候选来源和条件对照；不能称首次使用删除/插入、首次比较随机替换，也不宜把算术分解称为新方法。Deletion and Insertion Tests、XHGP 及其他增删上下文候选尚未全文核对，因此未认证任何“文献明确未覆盖”的缺口。

**C4：学习删除作为竞争策略。** 最接近的三篇是 [Selective Social-Interaction](https://arxiv.org/abs/2506.18291)（§3/4.2/5）、[RDAR](https://arxiv.org/abs/2509.19789)（§3/5/Table 1）和 [ProxySPEX](https://arxiv.org/abs/2505.17495)（§5.2/附录 C.2）。它们分别已学习删减并与不删比较、冻结驾驶策略后学习 top-k 与随机/距离筛选竞争、训练代理选删 heads 后在留出题目评估。Selective 的 ADE .376→.377 并未改善；ProxySPEX 的 Best-of-5000 是按训练准确率选随机子集，不能写成随机单删精确期望。三篇未覆盖固定 K 至多单删、相对 no-op 净收益及相对均匀随机单删优势、封存车日确认的组合。可以把学习单删定位为特定动作下的竞争策略，不能称首次学习删除或首次设随机筛选基线；新发现的门控/剪枝候选仍待核实。

**C5：headroom、策略收益与最坏损失。** 最接近的三篇是 [Curb Your Attention](https://arxiv.org/abs/2410.07191)（§V-B/Fig.3）、[CausalAgents](https://arxiv.org/abs/2207.03586)（§3.4/Appendix L）和 [CBP](https://arxiv.org/abs/2104.09959)（§V-E）。它们已指出零社交利用也能表现出完美删除鲁棒性、检查因果/非因果移除敏感性、研究历史交互评分与真值收益关系。因此“敏感/不敏感不等于有效利用上下文”的解释并非新意。三篇未报告按 vehicle-day 聚合 H 与策略收益的排序关联，或同一穷举单次动作空间上 L 与 H 的关系。安全定位是特定动作空间和统计单位上的描述性诊断；不能把相关性解释为因果、把 H 大解释为部署可兑现。Sim-to-Real Causal Transfer、CauseGuard 等未读，较宽主张仍有直接先例风险。

**C6：预登记、封存及相依处理。** 已读文献中最接近的三个评估参照是 [ProxySPEX](https://arxiv.org/abs/2505.17495)（附录 C.2）、[FAT／ProxySelect](https://arxiv.org/abs/2606.31157)（Table 1/附录 B）和 [Dynamic Model Selection](https://arxiv.org/abs/2511.00126)（p.6/7/12）：分别明确训练选子集后独立测试、列出训练/评估集合、报告多种子 CI。它们没有报告“40 个 dev 车日锁定、243 个 confirmation 车日一次评估、车日等权并处理同车同日相依”的完整协议；多种子 CI 不能替代按车日处理相依。这只是对实读版本的范围描述，不是评估纪律的首创证明。安全措辞是说明遵循哪些约束并维持其非主贡献地位；不能称首次预登记或首次封存。Beyond the Leaderboard 的摘要明确出现预登记跨域检验，其他选择有效推断论文也待读，故不能作跨领域排他性结论。'''
(R/'claim_conclusions.md').write_text(conclusions+'\n',encoding='utf8')

red='''# CL112 红旗（规模停止报告）

81 项 A 级候选中 20 篇全文已读、61 项待核实；未达到检索收敛。以下“高度重叠”指明示的核心子主张，不表示整个 C1–C6 组合相同。未读项只报疑似，最高暂记部分重叠（未读全文）。没有已读论文被判为整个组合“完全相同”，但不能据此排除先例。

1. **Selective Social-Interaction：C1/C4 高度重叠。** [原文，2025](https://arxiv.org/abs/2506.18291)，§5/Table 2、PDF p.4 已逐人单删并按真值选择最优，ADE .376→.314。引文：“masking each person one at a time and selecting the prediction with the highest accuracy for each test scene.” §3/4.2 另有学习删除，与不删比较的 ADE .376→.377，未兑现精度改善。已覆盖单删 oracle 和学习删减竞争的宽泛主张；缺固定 K 同场景截断外单换、随机单删优势和封存车日兑现，oracle 是否含 no-op 未明确。

2. **Dynamic Model Selection：C2 宽泛范式高度重叠。** [原文，2025](https://arxiv.org/abs/2511.00126)，p.4 定义 ORR，p.7 报 nuPlan-mini 三专家选择兑现 57.8%。引文：“ORR measures the percentage of the total ‘Oracle Gap’ that our learned gate successfully closes”。已覆盖 oracle gap 与选择器兑现比例；动作是选专家输出，非输入 agent。主结果用调参/早停的 validation，正文/附录配置及部分表格数值矛盾，不能当独立封存确认的证据。

3. **FAT／ProxySelect：C2 宽泛范式高度重叠。** [Rethinking Foundation Model Collaboration，2026](https://arxiv.org/abs/2606.31157)，§4.3/Table 3、PDF p.6 在同一候选集比较随机、confidence、heuristic、LoRA selector 和 GT oracle。引文：“the oracle is a non-deployable upper bound over the same candidate set.” 轨迹 ADE：specialist 1.339、selector .812、oracle .594。附录 B.2 明确未来真值不展示给 selector。已覆盖上限与可部署选择的直接对照；对象是 HPNet 输出模态与扰动候选，不是输入 agent。未见封存按日协议，ECCV 2026 身份未核实。

4. **RDAR：C4 冻结模型后学习筛选并比较随机，高度重叠。** [原文，2025](https://arxiv.org/abs/2509.19789)，§1/p.2：“The RDAR scoring policy is trained in the loop with a frozen, pre-trained driving policy and a simulator.” §5/Table 1 有 random-k、closest-k、attribution、不筛选。已覆盖冻结模型后学习 agent 筛选的核心思想；不同在闭环奖励、top-k 多删，非 ego ADE 单删、无穷举 H 或 F_excess。k=10 碰撞率 .77% 仍高于不筛选 .68%。

5. **Curb Your Attention：C5 敏感性解释核心高度重叠。** [原文，2024 预印本，实读 v2](https://arxiv.org/abs/2410.07191)，§V-B/Fig.3、PDF p.5：“For instance, for a socially ignorant (zero sparsity), we can achieve 100% robustness, but this is not favorable.” 已明确指出忽略社交也能获得完全删除鲁棒性。它没有日级 H/L 分析，Δ-metric 是绝对误差变化而非有符号净收益，整体模型需训练；不能把这些差异扩展成“此前没人区分鲁棒性和有效利用”。

6. **C1/C3 的宽泛子主张已有，整体各判部分重叠。** [You Mostly Walk Alone](https://arxiv.org/abs/2110.05304) 的 Appendix B、p.13：“we replace it by a random agent from another game and average over multiple replacements.” 这是跨比赛随机替换，不是同场景截断外精确均匀补入。[Super Agents and Confounders](https://arxiv.org/abs/2604.03463) 的 §III/§V 已以真值辅助 Shapley 找有益子集并做插入曲线；不是单次合法动作穷举。[CausalAgents](https://arxiv.org/abs/2207.03586) 的 §3.4/4.1/Appendix L 已报告删除可改善也可恶化、并检验因果/非因果敏感性。不能称首次量化有益上下文、首次比较删除/随机替换或首次发现不相关邻居有害。

7. **C2 输入选择的近邻先例不能省略，均为部分重叠。** [CBP](https://arxiv.org/abs/2104.09959) §V-E/F 已以历史 MI 选输入并比较距离；[Snapshot](https://arxiv.org/abs/2409.01971) §3.3/4.3 固定 7 邻居，风险选择 ADE .548 对距离 .565；[ASPILin](https://arxiv.org/abs/2405.13152) §III-B/Table III/V 有固定四类邻居与预测/真值车道比较；[IMPACT](https://arxiv.org/abs/2504.09103) §III/IV 有意图引导 top-24 agent/top-192 map 裁剪，但整体训练并改变参数量。它们未覆盖 CL112 完整协议，历史风险选择或预算剪枝思想本身不能主张新颖。

8. **疑似，未读全文：两项 Zenodo 线索非常接近，但书目身份未确认。** [Model-aware neighbor selection](https://doi.org/10.5281/zenodo.23266552) 的 OpenAlex 摘要描述冻结预测器、leave-one-agent-out 蒸馏、validation 锁定 K、穷举子集对照；[CauseGuard](https://doi.org/10.5281/zenodo.23261308) 描述历史/探针归因、机制变化和按 recording 推断。它们可能直接限制 C1/C2/C5/C6。公开 Zenodo API 实际返回软件记录，文件为空且 embargo 至 2027-10-09；不能称为已核实论文或引用摘要数值作结果。Model-aware 另一候选记录 23261714 返回 410。两项各计一个去重 A 候选，版本/概念别名不另计；未绕过禁运。

9. **疑似，未读全文：KnowMTP 是直接输入重组风险项。** [2026 正式记录](https://doi.org/10.1109/CVPRF71909.2026.00099)、[作者页](https://ryanlu32.github.io/)、[OpenReview](https://openreview.net/forum?id=UrAfgOOzMd) 提供基于驾驶安全/行为知识重组 MTP 输入的线索。OpenReview 要求 browser verification；其他合法来源获取流程未完成。不能使用二手摘要的冻结/top-k/收益数字作已核实结论，亦不能在全文未读时宣布 C1/C2 的输入选择缺口。

10. **疑似，未读全文：F7/C3/C6 仍有直接先例风险。** [Oracle Gap and Signal Fidelity](https://arxiv.org/abs/2607.17531)、[Opportunity Is Not Realizability](https://arxiv.org/abs/2608.08265)、[Picking the Right Image to Classify](https://arxiv.org/abs/2608.16198)、[Partition Scores Are Not System Scores](https://arxiv.org/abs/2609.13785)、[When Learned Context Planning Fails to Beat Strong Retrieval](https://arxiv.org/abs/2609.26976) 的摘要分别涉及固定池 oracle/harm、可实现路由与选择有效推断、冻结模型的输入选择、部署效用差距、未触碰测试集上的 router。PDF 已下载但未读完，不是全文不可获取。[Deletion and Insertion Tests](https://arxiv.org/abs/2205.12423) 摘要涉及随机顺序 AUC 期望；[Beyond the Leaderboard](https://arxiv.org/abs/2609.22582) 摘要明确预登记跨域检验。它们保留 A 级，因规模停止未完成，不能仅因跨领域排除。

11. **疑似，未读全文：新检索到的删除/诊断工作。** [Let LiDAR Decide Where to Look](https://arxiv.org/abs/2610.40935) 摘要明确报告随机删 75% token 优于 dense 模型；[Soft Attention: Does it Actually Help…](https://arxiv.org/abs/2106.15321) 摘要包含随机噪声替代社交输入和 L0 门控剪掉交互；[Sim-to-Real Causal Transfer](https://arxiv.org/abs/2312.04540) 摘要直接质疑非因果鲁棒性解释；[Select2Col](https://doi.org/10.1109/tvt.2024.3390414) 摘要明确学习排除可能有害的协作者。这些线索可能收缩 C4/C5；尚不能判正式高度重叠，也不能当作已证实的收益数字。

新增四篇 B 级只追溯范式来源，不计入 A/80，也不凭摘要升级为高度重叠。所有疑似项及其获取/阅读状态均保留在 UNVERIFIED.md；“待核实”不等于“确认无重叠”。'''
write('RED_FLAGS.md',red)
write('INTERIM_RED_FLAGS.md',red.replace('# CL112 红旗（规模停止报告）','# CL112 阶段红旗（80篇规模停止时保存）')+'\n\n本文件提前保存规模停止时的已知红旗；P2 未读完，不冒称已完成用户规定的 P1/P2 里程碑。')

cards=['# CL112 文献卡片','',status,'','## A 级全文已读（20 篇）','']
for c in C:
 cards+=['### '+c['short'],'',f"**{c['title']}**。作者：{', '.join(c['authors'])}。年份：{c['year']}。出处：{c['venue']}。",f"[原文]({c['url']})；阅读范围：PDF {c['pages']}。",'']
 for k,label in [('task','任务、数据、模型'),('budget','预算、选择时机、冻结状态'),('actions','动作及候选来源'),('oracle','事后最优与穷举'),('policy','可部署选择与留出比较'),('controls','删除/补入和随机对照'),('stats','统计与评估'),('finding','结论')]:cards += [f'**{label}**：{c[k]}','']
 cards+=['> '+c['quote'],'','定位：'+c['qref']+'。','','| 主张 | 等级 | 依据 |','|---|---|---|']+[f'| C{i} | {v[0]} | {v[1]} |' for i,v in enumerate(c['relations'],1)]+['']
cards+=['## A 级待核实（61 项，保留全文阅读义务）','','字段未完成是规模停止造成的交付限制；不将其降级为 B。书目身份不确定的候选明确标注，不以下载/提取文本冒充全文阅读。','']
for m in pending:
 authors=m.get('authors') or []; au=', '.join(a if isinstance(a,str) else a.get('name','待核') for a in authors)
 cards+=['### '+m['title'],'',f"- 优先级：{m['priority']}；年份：{m['year']}；出处：{m['venue']}。",f"- 作者：{au or '待从原文核实'}；[原文/记录]({m['url']})。",'- 状态：'+m['status']+'。','- A 级理由：'+m['reason'],'- 发现证据：`'+m['source']+'`。','- 任务/模型/数据、预算/冻结、动作来源、oracle、部署比较、随机对照、统计纪律、结论/页码及 C1–C6 逐条等级：未完成全文核对，不补猜。最高仅允许部分重叠（未读全文）；具体等级待判。','']
cards+=['## B 级：用户新增 F7 范式来源（4 篇）','','仅读摘要及实验设定/相关定义，未读全文；两组各 2 篇，不计入 A 级或 80 篇。','']
for b in B:
 cards+=['### '+b['title'],'',f"{b['authors']}；{b['year']}；{b['venue']}。",f"[原文/出版记录]({b['url']})。{b['level']}。",'','- 阅读范围：'+b['read'],'- 实验/评估设定：'+b['setting'],'- 范式出处结论：'+b['finding'],'','> '+b['quote'],'','定位：'+b['qref']+'。','']
write('PAPER_CARDS.md','\n'.join(cards))

matrix=['# CL112 主张重叠矩阵','',status,'','等级针对卡片说明的核心子主张，不表示整体组合相同。未读项填“待判”以避免用摘要作正式高度重叠结论；所有 A 项均列入。','','| A 级论文 | C1 | C2 | C3 | C4 | C5 | C6 |','|---|---|---|---|---|---|---|']
for m in M:
 c=done.get(m['id']); cells=[v[0]+'：'+v[1] for v in c['relations']] if c else ['待判（未读全文；上限为部分重叠）']*6
 matrix+=['| ['+m['title']+']('+m['url']+') | '+' | '.join(cells)+' |']
matrix+=['','## C1–C6 逐条结论','',conclusions]
write('CLAIM_OVERLAP_MATRIX.md','\n'.join(matrix))
progress=['# A 级进度及纳入理由','',status,'','“当前最高等级”是六条关系中的最高级；待核实项不据摘要定正式等级。','','| # | 题目/链接 | 年份 | 优先级 | 状态 | C1–C6 当前最高等级 | 纳入 A 级的一句理由 |','|---:|---|---|---|---|---|---|']
order={'完全相同':5,'高度重叠':4,'部分重叠':3,'相邻':2,'无关':1}
for i,m in enumerate(M,1):
 c=done.get(m['id']); highest=max((v[0] for v in c['relations']),key=lambda s:order[s]) if c else '待判；最高允许部分重叠（未读全文）'
 progress.append(f"| {i} | [{m['title']}]({m['url']}) | {m['year']} | {m['priority']} | {m['status']} | {highest} | {m['reason']} |")
write('A_READING_PROGRESS.md','\n'.join(progress))
write('GAPS_AND_ENTRY_POINTS.md',f'''# CL112 文献缺口状态

{status}

**目前认证的“文献明确未覆盖”缺口：0 项。** 未完成 61 项 A 级候选及滚雪球收敛，不能把已读 20 篇中未出现的细节升级为全领域缺口。以下仅记录证据边界和先例风险，不是新方法或实验方案。

| 待核对边界 | 对应 | 已读证据与具体差异 | 最直接的待核风险 |
|---|---|---|---|
| 固定 K、单次删/换、同场景截断外候选、no-op 的完整穷举 H | C1 | Selective 已单删oracle；Super Agents 为近似Shapley子集；CausalAgents为扰动鲁棒性 | Model-aware、KnowMTP、XHGP |
| 同窗口/动作/日权重的历史策略兑现与封存确认 | C2/C6 | Dynamic与FAT已做oracle/selector比较，CBP已历史选agent，未报告上述完整组合 | Model-aware、Opportunity Is Not Realizability、输入图像选择 |
| 固定同一 o 的 F 与相对精确均匀补入的 F_excess | C3 | You Mostly Walk Alone为跨比赛随机替换；Super Agents为归因插入曲线 | Deletion and Insertion Tests、XHGP |
| 学习单删相对不动作及均匀随机单删的净优势 | C4 | Selective已学删，RDAR已冻结后选并比较随机，ProxySPEX有留出剪枝 | Soft Attention、Select2Col、GATS及新剪枝候选 |
| 按vehicle-day描述 H/策略收益排序与 L/H | C5 | Curb已解释忽略社交造成伪鲁棒，CBP已做评分/收益关联 | CauseGuard、Sim-to-Real Causal Transfer、oracle/harm诊断 |

这些边界的安全措辞和不能使用的首创表述见 CLAIM_OVERLAP_MATRIX.md。未提出新方法或实验设计。''')

unv=['# CL112 未核实与未完成清单','',status,'','## A 级待核实','']
for i,m in enumerate(pending,1):
 unv += [f"### {i}. {m['title']}",'',f"{m['priority']}；{m['year']}；[记录/原文]({m['url']})。",'- 状态：'+m['status'],'- 理由：'+m['reason'],'- 发现证据：`'+m['source']+'`。']
 if (R/('paper_'+m['id']+'.pdf')).exists():unv+=['- 公开 PDF 已下载并提取文本；未完成全文阅读，无需误称各来源都失败。']
 elif m['id'].startswith('10.5281/zenodo.'):
  unv+=['- 已试 arXiv 精确题名（无匹配）、DOI 与 Zenodo 公开 API。返回软件、空文件列表及禁运日期；未规避。另有配对记录未全部核完；不是宣称所有合法来源失败。']
 elif m['id']=='knowmtp':unv+=['- 作者页及公开书目可查；OpenReview 要求 browser verification，未绕过；arXiv/CVF/API OA/作者原稿完整流程未完成。']
 elif m['id']=='10.1007/s13042-025-02973-7':unv+=['- Springer出版方为subscription preview；全文其他公开来源流程未完成。']
 elif m['id']=='perg':unv+=['- Wiley出版方HTML可见；尚未完成全文审读。']
 else:unv+=['- 尚未完成 arXiv→OpenReview→CVF→API OA→作者主页的完整获取顺序；这是未完成，不是各端点均拒绝。']
 unv+=['- 停止原因：去重 A 级达到81；保留A义务，不据摘要作高度重叠判断。','']
unv+=['## B 级仅读摘要/实验设定（4 篇）','']
for b in B:unv += [f"- [{b['title']}]({b['url']})：{b['read']}；{b['level']}。"]
unv+=['','## Rethinking 消歧：未找到满足全部线索的确切目标','','两篇候选均已全文读完。[ECCV 2026 官方接受列表](https://eccv.ecva.net/Conferences/2026/AcceptedPapers)有 **Rethinking Training and Inference for Trajectory Forecasting: Linking Winner-Take-All back to GMMs**；[arXiv:2606.26424](https://arxiv.org/abs/2606.26424)标题略不同且作者对应，其全文是输出模式合并/概率头微调，没有同动作输入oracle兑现。[FAT/ProxySelect](https://arxiv.org/abs/2606.31157)确实给出宽泛C2对照，但未核实ECCV2026身份。不能把两篇的会议与内容线索拼成一篇。其他检索题名未完成消歧，不据此断言目标不存在。','','## 已读版本/出处限制','','- You Mostly Walk Alone实读arXiv v1；OpenReview PDF曾403，ICLR正式年份未以出版方复核。','- ASPILin实读v5；CausalAgents API与PDF版本题名/年份存在差异；Super Agents稿头会议自述不等同API正式venue。','- Co-MTP/SIMMF题名已按实读原文纠正；V2X-RECT稿头日期XX不是正式出版凭证。','- IMPACT的RA-L DOI已由OpenAlex命中，但本地简化结果不保留venue字段，不仅凭DOI字符串推定正式卷期；卡片保持出处核实限制。','- Load-Aware作者稿称GLOBECOM2026 to appear，未核实正式出版。','- Dynamic Model Selection的正文/附录配置和表格、ProxySPEX正文/附录模型规格、V2X-RECT的validation/test称谓均有版本内不一致；仅记录，不猜原因。','','## 检索与引用链未完成','','- 原协议56次API＋28次网页请求已执行；F1–F5 API题名已检查并选择部分摘要深筛，F6/F7原分面与网页前30条尚未全面人工核查。F7新增两组另完成4篇B级出处核对。','- 第一轮滚雪球部分完成，726个去重题名字符串含解析碎片，不等于726篇有效论文。第二/第三轮未完成，未满足连续两轮无新增。','- IMPACT、Dynamic Model Selection前向请求及V2X-RECT后向请求不完整，OpenAlex兜底尚未完成；失败返回0不能当作零引用。','- CaDeT曾误用DOI尾号01408，错误记录及48参考文献/308引用排除。正确01409的S2记录及前向响应已取得；后向返回data:null触发脚本异常，未做完OpenAlex兜底，不能称双向完成。','- Load-Aware未精确命中OpenAlex记录，不能套用其他论文的引用链；GMM消歧候选未完成引用链。','- 新增Curb/FAT高度重叠项尚未完成追加滚雪球；另有符合条件候选可能继续出现。','- Zenodo配对记录23261714返回410后脚本遇None异常，未执行其后的23255636查询；保留失败记录，不称两者都已探测。','- 早期种子补充网页返回已保存，但部分额外查询词未独立持久化；不凭记忆补写。协议内28组原查询词与F7新增查询保留。','']
write('UNVERIFIED.md','\n'.join(unv))
print('Prepared cards, matrix, flags, progress, gaps, unverified:',len(M),len(C),len(B))
