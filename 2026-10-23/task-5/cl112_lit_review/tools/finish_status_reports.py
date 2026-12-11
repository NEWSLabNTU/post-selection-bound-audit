# -*- coding: utf-8 -*-
"""Record coverage, failures and pending obligations for the interim delivery."""
import json,pathlib,hashlib
ROOT=pathlib.Path(__file__).resolve().parents[1]; RAW=ROOT/'raw'
read=lambda p:json.loads(p.read_text(encoding='utf8'))
m=read(RAW/'a_reading_manifest.json'); reviewed=read(RAW/'reviewed_cards.json'); ids={x['id'] for x in reviewed}
pending=[x for x in m if x['id'] not in ids]
scope='v2 第 4 节规定“超过 40 篇就停下报告，不要缩减阅读深度”。目前 A 级必读清单为 41 篇（含尚待全文验证的可能部分重叠候选），与用户本轮“只有第 0.2 节的两条才停止”的适用范围需澄清；已发出问题，未收到答复。本交付为阶段性证据包，不宣称完成审计，也没有据此降低其余论文的 A 级阅读要求。'
unv=['# CL112 未完成与未核实清单','',scope,'','## A 级未完成（32 篇）','','“全文已获取但未完成审读”与“无法取得全文”是不同状态。以下并不都需要用户提供全文；对未穷尽合法来源者，不写成“找不到全文”。只读摘要者最高只能判部分重叠（未读全文），本轮多数仍保留未判等级。','']
for i,x in enumerate(pending,1):
    unv += [f"### {i}. {x['title']}",'',f"[可点击记录/原文]({x['url']})；{x['year']}。",'','- 当前状态：'+x['status']+'。','- 纳入理由：'+x['reason'],'- 来源/尝试证据：`'+x['source']+'`。']
    if (RAW/('paper_'+x['id']+'.pdf')).exists():
        unv+=['- 获取结果：公开 PDF 已存 `raw/paper_'+x['id']+'.pdf`，全文文本已提取；未完成方法、实验与附录的逐页审读，不能用提取成功代替阅读。']
    else: unv+=['- 获取流程：尚未完成 arXiv→OpenReview→CVF→API OA→作者主页的全部核查；这是待办，不是宣称各来源均访问失败。']
    if x['id']=='10.1007/s13042-025-02973-7': unv+=['- 出版方页面已打开，显示 subscription preview，仅摘要/参考文献可见；未购买、登录或绕过。']
    unv.append('')
unv += ['## 已读论文的版本/出处限制','','- You Mostly Walk Alone：全文阅读的是 arXiv v1（13 页），包含 Appendix B；OpenReview PDF 请求返回 403，作者页另一次请求失效。Semantic Scholar venue 为 ICLR，但 API year=2021；最终出版版及年份仍需核定。用户起始列表的 ICLR 2022 不替代出版方核对。','- CausalAgents：API 标题/年份与 PDF 标题存在版本差别；实读 30 页 arXiv 版本。venue 字段为 ICRA，不能只以 API 的预印本 year 推断会议举办年。','- ASPILin：实读 arXiv v5（2025-06-28），不能假定与早期版本/正式会议版本完全相同。','- Super Agents：PDF 页眉声称 IROS 2026，但本轮 API 只显示 arXiv，故只写预印本。','- RDAR：Submitted to ICLR 2026 不是正式录用，保持预印本。','- Dynamic Model Selection：正文/附录的超参数与部分 ORR 数值矛盾已在卡片标出；未审查作者代码/日志，不能判断原因。','','## 指定 Rethinking：未找到满足全部线索的确切论文','','[ECCV 2026 官方录用名单](https://eccv.ecva.net/Conferences/2026/AcceptedPapers)出现 **Rethinking Training and Inference for Trajectory Forecasting: Linking Winner-Take-All back to GMMs**（Qiyuan Wu、Katie Luo、Bharath Hariharan、Wei-Lun Chao、Mark Campbell）；对应候选 [arXiv:2606.26424](https://arxiv.org/abs/2606.26424) 的标题使用 Training & Inference for Forecasting。已获取 17 页 PDF，尚未全文核对其是否为记录中“提出 C2 宽泛版本”的论文，不能仅因标题前缀及会议匹配就认定。','','另一候选 [Rethinking Foundation Model Collaboration: Enhancing Specialized Models through Proxy Task Reasoning](https://arxiv.org/abs/2606.31157) 有 ProxySelect 和预测输出候选选择线索，已进入 A 级清单，但未确认其 ECCV 2026 正式出处，亦未全文审读。结论写“未找到符合全部条件的确切目标”，而不是断言该论文不存在。','','## B 级/筛选候选未完成','','下列 PDF 已获取，但未完成 B 级要求的摘要与实验设定审阅，不能计作完成的 B 级阅读：','']
for aid in ['2003.09575','2006.00176','2209.12836','2309.03387']:
    d=read(RAW/('paper_'+aid+'_info.json')); unv.append('- ['+d['title']+'](https://arxiv.org/abs/'+aid+')。')
unv += ['','## 引用链与检索质量限制','','- Semantic Scholar keyword search 连续 5 次 429，已改用 OpenAlex 做分面检索；部分后续记录/引用请求也限流，详见逐请求 probe。','- IMPACT 与 Dynamic Model Selection 的前向引用请求未成功；V2X-RECT 后向引用未成功。相应 OpenAlex 兜底尚未完成，零条不能解释为没有引用。','- Load-Aware Agent Selection 的 OpenAlex 关键词结果未精确命中，不能把返回的其他论文引用链套用给它。','- CaDeT 曾错误查询 DOI ...01408，返回的是 Is Ego Status All You Need for Open-Loop End-to-End Autonomous Driving?，该记录及其引用链已排除。OpenAlex 后确认 CaDeT DOI 为 10.1109/CVPR52733.2024.01409；正确 DOI 的引用链尚未执行。原始错误保留以便审计。','- 726 个去重引用链题名字符串中含参考文献解析碎片，不等于 726 篇有效论文；题名初筛已发现新增 A 候选，但整轮人工核查未完成。','- 56 组 API 和 28 组网页检索已执行，所有前 30 条人工筛查尚未完成；OpenAlex 自然语言 search 命中很宽，有大量噪声。','- 仅第一轮部分滚雪球；未完成连续两轮无新增的停止检验。','']
(ROOT/'UNVERIFIED.md').write_text('\n'.join(unv),encoding='utf8')

facets=read(RAW/'facet_results.json'); snow=[]
for p in sorted(RAW.glob('snowball_arXiv_*.json')):
    d=read(p); snow.append(d)
extra=['','## 阶段性滚雪球记录（第 1 轮未完成）','','种子前沿：第 2 节已定位的 arXiv 种子及 Rethinking Foundation Model Collaboration 候选。使用 Semantic Scholar Graph API 公开 GET；逐页原始结果及退避记录见 `raw/s2_*` 和 `raw/snowball_*.json`。本轮并未完成全部种子，不得称为完整第 1 轮。','', '| 起点 | 后向记录数 | 前向记录数 | 两方向请求状态 |','|---|---:|---:|---|']
for d in snow:
    ok=', '.join(p['name'].split('_')[-2]+':'+('成功' if p['usable'] else '未成功') for p in d['edge_probes'])
    extra.append(f"| {d['pid']} | {len(d['references'])} | {len(d['citations'])} | {ok} |")
extra += ['','结果条数为 API 返回记录数，未去除解析碎片；失败方向的 0 不是零引用结论。当前标题去重合并索引 `raw/snowball_round1_index.json` 有 726 条字符串。','','第一轮已识别的新增必读候选（尚未最终判级）：','']
for x in m:
    if x.get('origins'): extra.append('- ['+x['title']+']('+x['url']+')：'+x['reason']+' 起点：'+', '.join(a+' '+b for a,b in x['origins'])+'。')
extra+=['','其他新增筛选来源：PerG 来自 F1/补充网页查询；KnowMTP 来自 F1 OpenAlex 结果及作者主页。新增条目不为零，且仍可能增加。第 2 轮与第 3 轮尚未启动；没有达到连续两轮无新增条件。','','### 错配纠正','','DOI `10.1109/CVPR52733.2024.01408` 误当 CaDeT 查询，实际标题为 Is Ego Status All You Need for Open-Loop End-to-End Autonomous Driving?。该错误记录的 48 条参考文献与 308 条引用全部不纳入本审计。OpenAlex 后确认 CaDeT 正确 DOI 为 `10.1109/CVPR52733.2024.01409`；正确引用链尚待检索。保留原始错误请求，不覆盖来源以掩盖错配。','','## 补充定位查询与来源（非分面最低次数）','','2026-11-08，通过 OpenAlex `works?search=...&per-page=10` 执行：','']
for q in ['KnowMTP','CaDeT causal disentanglement','Enhancing pedestrian trajectory prediction with dynamic interaction pruning','Load-Aware Agent Selection via Delay Prediction']:
    name='focused_'+''.join(c if c.isalnum() else '_' for c in q)[:100]+'_oa'
    d=read(RAW/(name+'.json')); p=read(RAW/(name+'_probe.json'))
    extra.append('- `'+q+'`；'+p['attempts'][0]['time']+'；命中 '+str(d.get('meta',{}).get('count'))+'；返回 '+str(len(d.get('results',[])))+'；端点 '+p['url']+'。'+('未找到精确 Load-Aware 目标，未选中返回的无关论文。' if q.startswith('Load') else '选中同名/对应题目记录，原始返回见 raw/'+name+'.json。'))
extra+=['','补充 web.run 查询（2026-11-08；总命中数未提供；原始结果 `raw/supplement_border_web.json`）：`"KnowMTP" trajectory prediction`、`"Enhancing pedestrian trajectory prediction" "pruning"`、`"PerG" "adaptive perception-guided"`。选中作者主页、OpenReview 目标、Springer 原出版页及 Wiley 原出版页；未使用搜索返回的镜像/二手摘要作为论文结论证据。','','早期种子消歧的额外网页返回保存在 `raw/seed_*_web.txt`、`raw/seed2_*_web.txt`；其逐条原始查询词没有单独持久化，不能凭记忆补写，因此附加查询审计记录仍不完整。28 组协议内分面查询词已全部在前文记录。','','## 范围限制','',''+scope,'']
with (ROOT/'SEARCH_LOG.md').open('a',encoding='utf8') as f:f.write('\n'.join(extra))

sha=hashlib.sha256((ROOT/'PROMPT_CL112_literature_gap_audit_v2.md').read_bytes()).hexdigest()
report=['# CL112 文献缺口审计报告（阶段性，不是完成版）','',scope,'','## 完成范围与数量','',f'- v2 输入 SHA-256 已核验且重新复核：`{sha}`，与用户指定值一致。','- 访问前置门槛通过：arXiv 摘要、PDF、检索 API 可用；OpenAlex 同时支持关键词检索及前/后向引用。未因可选平台拒绝而整体停止。','- 7 个分面，每个 4 组查询：28 次 arXiv、28 次 OpenAlex、28 次通用网页搜索，共 84 次协议内查询。查询执行完成，全面人工筛查未完成。','- API 前 30 条结果合计 1,209 条返回记录（arXiv 369、OpenAlex 840，含重复）；不是 1,209 篇独立论文，也不是全部审读数。','- 已获取 36 篇论文 PDF，另有 CaDeT 补充材料；纯下载不计阅读。A 级必读清单 41 篇：完成 9 篇、未完成 32 篇。B 级完成 0 篇；4 篇邻近候选已下载但摘要＋实验设定核对未完成。Rethinking GMM 候选另列消歧待核。','- 已读 9 篇涵盖方法、实验、参考文献与所提供附录；Selective、Snapshot、ASPILin、Dynamic Model Selection 的关键表格另渲染核对。','- 第一轮滚雪球仅部分完成；17 个 arXiv 起点有请求记录（含候选），其中部分方向失败。没有完成全部种子，更未满足连续两轮无新增。','- 七份文件均明确区分实读结论、摘要线索和未完成项；矩阵只对完成全文的 9 篇给正式等级。','','| 分面 | 查询组数 | arXiv 返回记录 | OpenAlex 返回记录 | 网页查询 | 人工筛查状态 |','|---|---:|---:|---:|---:|---|']
for i in range(1,8):
    rr=[v for v in facets if v['facet']=='F'+str(i)]
    counts=[sum(len(x['results']) for x in rr if x['source']==s) for s in ['arxiv','openalex']]
    report.append(f'| F{i} | 4 | {counts[0]} | {counts[1]} | 4 | 未完成全量前 30 条人工筛查 |')
report+=['','## 目前能够支持的结论','','最直接的红旗是 Selective Social-Interaction 已做逐人单删 oracle；Dynamic Model Selection 已使用 oracle realization rate；RDAR 已冻结驾驶策略学习 agent 筛选并与随机比较。You Mostly Walk Alone 的跨比赛随机替换、CBP 的历史 MI 裁剪、Snapshot 的固定 7 邻居风险选择、ASPILin 的固定四类输入以及 CausalAgents/Super Agents 的扰动与有益子集分析均不能省略。具体证据与不能混同的设定见 RED_FLAGS.md。','','不能据此给出“无人做过”的结论。尤其固定动作空间的输入交换、F_excess 的精确随机期望和封存车日兑现，仍有 32 篇 A 级候选待核对；GAPS_AND_ENTRY_POINTS.md 当前认证缺口为 0 项。','','## 平台与来源限制','','Semantic Scholar 关键词端点连续 5 次 429 后转 OpenAlex；其记录/引用端点部分可用、部分限流。ACM 首页 403；Semantic Scholar 网页 202 空响应；Google Scholar 200 跳转 sgsync，未核验检索有效性。OpenReview 首页可用不代表具体论文可用，已遇 403 和 browser verification。CVF 可取得 CaDeT 正文/补充材料；作者主页可取得 Load-Aware 原稿。Springer Dynamic Interaction Pruning 页面为订阅预览；未绕过付费墙。IEEE 首页可用，但不据此推断各篇全文可用。','','## 最不确定的三处判断','','1. **指定 Rethinking 的身份。** 官方 ECCV 名单中的 GMM 题目与另一篇 ProxySelect 候选分别只满足部分线索，尚未找到“ECCV 2026＋提出 C2 宽泛版本”的确切匹配；不替用户记录作未经证实的认定。','2. **C2/C6 的跨领域覆盖。** Opportunity Is Not Realizability、可靠图像输入选择、oracle/harm 诊断等摘要与目标范式很接近，但尚未完成全文；可能显著收缩可主张的新颖性。','3. **C1/C3 的具体输入动作覆盖。** KnowMTP、IMPACT、V2X-RECT 等尚未完成全文，Deletion and Insertion Tests 的随机期望也待核；因此不能确认固定 K 单换或 F_excess 是未覆盖缺口。','','## A 级清单与阅读状态','','| # | 题目 | 年份 | 状态 |','|---:|---|---|---|']
for i,x in enumerate(m,1): report.append(f"| {i} | [{x['title']}]({x['url']}) | {x['year']} | {x['status']} |")
report+=['','## 合规与可复核性','','所有脚本、PDF、文本、图像和报告只写入本任务 `cl112_lit_review/`。脚本在 `tools/`，API/PDF 原始记录和证据图在 `raw/`；没有安装包、使用凭据、cookie、邮箱参数，或连接实验服务器。公网请求仅用于只读公开文献访问。部分错误与未完成操作（CaDeT DOI 错配、引用请求失败、未筛查结果）均显式保留，未将它们包装为成功。','','本报告未进行方法设计或实验方案设计。若用户取消 40 篇限制，仍需完成其余 A 级全文、全部分面人工筛查、缺失引用方向的 API 兜底、Rethinking 定位和连续两轮滚雪球；当前文件可在原地继续更新。','']
(ROOT/'REPORT_CL112.md').write_text('\n'.join(report),encoding='utf8')
print('Wrote UNVERIFIED.md, REPORT_CL112.md; appended SEARCH_LOG.md')
