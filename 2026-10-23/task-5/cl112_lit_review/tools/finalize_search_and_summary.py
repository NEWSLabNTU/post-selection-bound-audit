# -*- coding: utf-8 -*-
"""Render query/probe evidence and scale-stop summary without further network calls."""
import json,re,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'raw'
def read(n):return json.loads((R/n).read_text(encoding='utf8'))
def write(n,s):(ROOT/n).write_text(s.rstrip()+'\n',encoding='utf8')
M=read('a_reading_manifest.json');C=read('reviewed_cards.json');B=read('b_foundation_cards.json');facets=read('facet_results.json');done={c['id']:c for c in C}
status='A 级去重候选81项，全文已读20篇、待核实61项；用户新增F7两组各2篇B级，共4篇，均不计入A/80。按用户更新的规模停止条件停止继续检索/阅读，保留未完成事项，不宣称审计完成或检索收敛。'
table=['| 端点 | 时间（2026-11-08，UTC+08:00） | HTTP/工具返回 | 是否可用 |','|---|---|---|---|']
names={'arxiv_abs':'arXiv摘要','arxiv_pdf':'arXiv全文','arxiv_api_http':'arXiv API（HTTP）','arxiv_api_https':'arXiv API（HTTPS）','s2_search':'S2关键词','s2_citations':'S2前向','s2_references':'S2后向','openalex_search':'OpenAlex关键词','openalex_record':'OpenAlex后向记录','openalex_citations':'OpenAlex前向','optional_s2_web':'S2网页','optional_openreview':'OpenReview首页','optional_scholar':'Google Scholar','optional_ieee':'IEEE首页','optional_acm':'ACM首页','optional_cvf':'CVF首页'}
for p in read('access_probes.json'):
 a=p['attempts'];t=a[0]['time'][11:19]+('—'+a[-1]['time'][11:19] if len(a)>1 else '')
 st=' → '.join(str(v.get('status')) for v in a);usable='是' if p['usable'] else '否'
 if p['name']=='optional_scholar':usable='未核验：转Google sgsync，非有效检索结果'
 if p['name']=='optional_s2_web':st+='，空响应'
 if p['name']=='openalex_record':usable+='，referenced_works 42条'
 if p['name']=='arxiv_pdf':usable+='，有效PDF头'
 table.append(f"| [{names[p['name']]}]({p['url']}) | {t} | {st} | {usable} |")
table+=['| web.run 通用搜索 | 当日；工具未给具体时间戳 | 28组原分面均有返回；无HTTP/全网总命中数 | 搜索可用，不代表结果原站可用 |','| [作者原稿PDF](https://paul-harvey.org/publication/2026-v2x-computational-offload/2026-v2x-computational-offload.pdf) | 13:14:24 | 200，有效PDF，6页 | 是 |','| [KnowMTP OpenReview](https://openreview.net/forum?id=UrAfgOOzMd) | 当日；工具未给具体时分秒 | browser verification | 该页不可用，未绕过 |','| [Ko出版方](https://www.sciencedirect.com/science/article/pii/S0031320307004939)、[Cruz出版方](https://www.sciencedirect.com/science/article/pii/S1566253517304074) | 当日；工具未给具体时分秒 | 直接打开403；公开搜索返回摘要/设定片段 | 片段可用，全文未取得 |']
# The exact publisher URLs above must match saved source evidence, not inferred PII.
ds=(R/'f7_ds_primary.json').read_text(encoding='utf8')
if 'S0031320307004939' not in ds or 'S1566253517304074' not in ds:
 table[-1]='| [Ko出版记录](https://doi.org/10.1016/j.patcog.2007.10.015)、[Cruz出版记录](https://doi.org/10.1016/j.inffus.2017.09.010) | 当日；工具未给具体时分秒 | 出版方直接打开403；公开搜索返回摘要/设定片段 | 片段可用，全文未取得 |'
access='\n'.join(table);(R/'access_table.md').write_text(access+'\n',encoding='utf8')
log=['# CL112 v2 检索日志','','## 0.1 访问探测全文','',access,'','必需A通过：arXiv摘要、全文、检索API有效。必需B通过：OpenAlex搜索、前向与后向记录有效。S2关键词5次429，按2/4/8/16秒退避后换OpenAlex；记录/引用端点部分可用。可选平台拒绝只记录，不整体停止。只用无认证公开GET，无key、token、cookie、登录、mailto、镜像或绕过付费墙。','',status,'','## 原协议分面检索','','截止2026-11-08。7分面×4组×3来源，共84次原协议查询请求；56次API返回1209条（含重复），每次最多30条。请求完成不等于全部人工筛查完成。F1–F5的API题名已查看，选中摘要深筛只是部分；F6/F7原分面及网页结果未全面人工核查。规模停止时未筛条目不记为无关。','']
def norm(s):return re.sub(r'\W','',s.lower())
def match(v):
 return [m for m in M if norm(v['title'])==norm(m['title']) or (m['id'] in v['url'] and len(m['id'])>7)]
for row in sorted(facets,key=lambda x:(x['facet'],x['index'],x['source'])):
 key=f"{row['facet']}_{row['index']}_{row['source']}";sel=[]
 for v in row['results']:
  if match(v):sel.append(f"#{v['rank']} [{v['title']}]({v['url']})")
 log+=['### '+key,'','- 查询：`'+row['query']+'`','- 日期：'+row['probe']['attempts'][0]['time'],'- 端点：'+row['probe']['url'],f"- 总命中：{row['total']}；返回：{len(row['results'])}。",'- 已进入A清单的命中：'+('；'.join(sel) if sel else '当前未映射到A；不代表已排除全部相关项。'),'- 筛查范围：'+('API题名已检查，相关摘要部分已读；未完成所有边界项核对。' if row['facet'] in ['F1','F2','F3','F4','F5'] else '原分面结果未全面人工核查；已定位种子/候选另记。'),'','前30条返回清单：','']
 log += [f"{v['rank']}. [{v['title']}]({v['url']})" for v in row['results']] or ['无返回记录。']
 log+=['']
for f in range(1,8):
 for i in range(1,5):
  p=R/f'F{f}_{i}_web.txt'
  row=next(x for x in facets if x['facet']==f'F{f}' and x['index']==i)
  log+=['### '+p.stem,'','- 查询：`'+row['web_query']+'`','- 来源：web.run；日期2026-11-08；总命中数未提供。','- 原始返回：`raw/'+p.name+'`；前30条筛查未完成。','- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。','']
log+=['## 用户新增F7：只追溯范式的两组B级检索','','两组各选2篇，全部不进入A级、不计入80篇。算法选择关键词含per-instance algorithm selection、virtual best solver/single best solver、closed gap和ASlib；动态选择含dynamic classifier selection、dynamic ensemble selection、oracle accuracy upper bound。','']
for row in read('f7_foundation_search.json'):
 p=row['probe'];log+=['### F7新增 '+row['group']+' / '+row['source'],'','- 查询：`'+row['query']+'`','- 日期：'+p['attempts'][0]['time'],'- 端点：'+p['url'],'- 命中：'+str(row.get('total','请求未成功/未提供'))+'；返回：'+str(len(row['results']))+'。','- 状态：'+('成功' if p['usable'] else '5次429后使用OpenAlex兜底')+'；原始记录 `raw/f7_foundation_search.json`。','- 选中：'+('ASlib；Automated Algorithm Selection: Survey and Perspectives（含后续定向题名查询）' if row['group']=='AS' else 'From dynamic classifier selection to dynamic ensemble selection；Dynamic classifier selection: Recent advances and perspectives（含定向查询）'),'']
 for j,v in enumerate(row['results'],1):log.append(f"{v.get('rank',j)}. [{v['title']}]({v.get('url') or v.get('doi') or v.get('id')})")
 log.append('')
log+=['新增网页搜索原始结果：`raw/f7_added_web.json`、`raw/f7_foundation_targetweb.json`、`raw/f7_foundation_web3.json`；出版方片段/403：`raw/f7_ds_primary.json`。日期2026-11-08；总命中数工具未提供。选中四篇的定义、实验设定和可用范围见PAPER_CARDS.md，不将片段称为全文。','']
for q in read('f7_added_web.json').get('queries',[]):log.append('- 新增网页原始查询：`'+q+'`；日期2026-11-08；命中总数未提供；选中结果为上述四篇。')
log+=['','补充定向网页返回的部分查询词未另存，原始返回可审计但查询词记录不完整；不凭记忆补造。','', '## 第一轮滚雪球（未完成）','','17个已定位arXiv起点有S2双向请求记录；不等于17个均成功，也不等于覆盖全部第2节种子。前向重点2024–2026，但整轮人工题名/摘要核查未完成。原始返回见raw/s2_*及snowball_*。','','| 起点 | 后向返回数 | 前向返回数 | 请求状态 |','|---|---:|---:|---|']
for p in sorted(R.glob('snowball_arXiv_*.json')):
 d=json.loads(p.read_text(encoding='utf8'));ok='；'.join(x['name']+':'+('成功' if x['usable'] else '失败') for x in d.get('edge_probes',[]))
 log.append(f"| {d['pid']} | {len(d.get('references') or [])} | {len(d.get('citations') or [])} | {ok} |")
log+=['','失败方向的0不是零引用。合并索引726个去重题名字符串含解析碎片；尚未核实为726篇论文。第一轮已新增A级候选如下：','']
for m in M:
 if m.get('origins'):log+=['- ['+m['title']+']('+m['url']+')：'+m['reason']+'；来源 '+str(m['origins'])+'。']
log+=['','第二轮/第三轮未启动；没有连续两轮零新增。超过1000引用的年份过滤分支未在有效已完成起点触发；错误匹配CaDeT记录全部排除，不能用其引用数充作本审计覆盖。','', '### 错配与部分成功记录','','CaDeT原误查DOI尾号01408，返回另一篇论文，48条参考文献/308条引用均排除。正确DOI为10.1109/CVPR52733.2024.01409；其record和citations_0返回200已保存，references_0返回data:null引发脚本异常，OpenAlex兜底未完成。IMPACT/Dynamic前向、V2X-RECT后向以及Load-Aware准确记录/引用链仍未完成。Curb和FAT新增高度重叠判定后的补充滚雪球尚未执行。','', '## 新增A与规模停止','','初期41项；F1新增13项及GMM消歧1项到55；F2/F3新增14项到69；F4/F5新增12项到81，触发用户规模停止。分批纳入理由保存在raw/f1_admissions.json、f2_f3_admissions.json、f4_f5_admissions.json；去重、ID纠正、完整一句理由见A_READING_PROGRESS.md。','', 'Who2com、When2com、Where2comm、Efficient Baselines原仅临时邻近候选，经相关性复核升A；从未以数量为由将未读A降B。四篇新增算法/动态分类器B文献是用户明确例外，不升A、不计80。','', '两项Zenodo项目按题名/概念版本各计1项；别名不重复计。公开API显示软件与禁运，论文身份待核，仍保留A候选而非未经全文排除。','', '停止时间与计数：`raw/SCALE_STOP.json`。P1已定位18种子+2消歧候选全文已读；P2未完，故未到“P1/P2完成后继续P3”的阶段。INTERIM_RED_FLAGS.md为规模停止时提前快照，并未伪称该阶段完成。','', '## 逐请求审计索引','','下表只索引已产生的probe，不触发新请求。完整响应/错误留在raw；相同名称的历史文件覆盖风险及早期补充网页查询词未单独持久化的限制，不补写缺失历史。','','| probe文件 | 首次时间 | 状态序列 | 端点 |','|---|---|---|---|']
for p in sorted(R.glob('*_probe.json')):
 try:d=json.loads(p.read_text(encoding='utf8'))
 except (ValueError,OSError):continue
 if not isinstance(d,dict) or not d.get('attempts'):continue
 log.append('| '+p.name+' | '+d['attempts'][0]['time']+' | '+'→'.join(str(x.get('status')) for x in d['attempts'])+' | '+d['url']+' |')
write('SEARCH_LOG.md','\n'.join(log))

sha=hashlib.sha256((ROOT/'PROMPT_CL112_literature_gap_audit_v2.md').read_bytes()).hexdigest()
assert sha=='1eb8362c88276ae9170aa4b7ba4a722bb6389ffd7accefdd195b703bd0465b48'
report=['# CL112 文献缺口审计：81项规模停止报告','',status,'','v2 SHA-256重新核验：`'+sha+'`，与用户给定值一致；原始prompt未修改。40篇旧上限已按用户指示取消，0.2只控制访问问题。停止依据是随后更新的A>80规模规则，不是可选平台拒绝。','','## 已完成与未完成','','- 18篇可明确定位的第2节种子全部完成正文、方法、实验和所提供附录阅读；另完成FAT和WTA/GMM两篇Rethinking消歧候选，共20篇A全文。','- A级去重候选81项，待核实61项。包含两项Zenodo软件记录对应的论文线索，书目身份未确认；不冒称81篇已出版或81篇已读。','- 新增F7：算法选择2篇、动态分类器/集成选择2篇B级；读摘要及实验设定/相关定义，未读全文。出版方403项仅使用可公开索引的摘要/实验片段。','- 原协议84次请求已执行：28 arXiv、28 OpenAlex、28网页；API返回1209条（含重复），不是独立论文总数。新增F7另有2 arXiv、2 S2失败后2 OpenAlex及定向网页/书目查询。','- F1–F5 API题名筛查与部分摘要审查已有记录；F6/F7原分面及网页结果未全面人工核查。第一轮引用链只完成部分；不满足连续两轮无新增。','- 全部A项及一句纳入理由、优先级、阅读状态、当前最高等级见A_READING_PROGRESS.md；全部81行也列入CLAIM_OVERLAP_MATRIX.md。未读项留待判，不强填方法或结论。','- P2未读完，因此用户指定的P1/P2完成后中间报告里程碑尚未到达。已提前保存INTERIM_RED_FLAGS.md作为规模停止快照；未继续P3全文阅读。P1中ProxySPEX虽属其他领域，仍依指定种子优先阅读。','','| 分面 | 原查询组数 | arXiv返回 | OpenAlex返回 | 网页查询 | 状态 |','|---|---:|---:|---:|---:|---|']
for f in range(1,8):
 rr=[r for r in facets if r['facet']==f'F{f}'];a=sum(len(r['results']) for r in rr if r['source']=='arxiv');o=sum(len(r['results']) for r in rr if r['source']=='openalex')
 report.append(f"| F{f} | 4 | {a} | {o} | 4 | "+('API题名已查看、摘要部分深筛' if f<=5 else '未全面人工筛查')+' |')
report+=['','## 当前证据能支持什么','','已确认的核心高度重叠：Selective Social-Interaction的单删oracle/学习删减；Dynamic Model Selection的ORR；FAT同候选集oracle/selector对照；RDAR冻结驾驶策略后学习筛选并比较随机；Curb Your Attention关于忽略社交造成伪鲁棒性的解释。它们均不等于整个CL112设定完全相同。','','四篇新增B级将C2宽泛范式追溯到成熟算法选择和动态分类器/集成选择背景，特别是ASlib的SBS/VBS closed gap。不能将“oracle上限 vs 可部署选择器”本身写成新范式。','','**已认证未覆盖缺口：0项。** 未读61项和引用链未收敛阻止了排他性结论；报告只保留已读工作的具体差异和待核风险，不提出新方法或实验方案。','','## 最不确定的三处判断','','1. **两项近似同题Zenodo线索的身份和真实覆盖。** Model-aware摘要接近冻结输入选择/oracle，CauseGuard接近诊断/分组推断；公开记录却是禁运软件，论文全文未取得。两项不因无法阅读而降B，但不能当作已证实结果。','2. **指定Rethinking究竟是哪篇。** 官方ECCV名单与GMM候选对应；FAT内容覆盖宽泛C2但会议身份未证实。两篇均已读，仍不能拼合线索作唯一认定；结论是“未找到满足全部线索的确切目标”。','3. **剩余候选对C1–C6边界的收缩程度。** KnowMTP、输入选择/插入删除检验、选择有效推断与预登记诊断等未读；因此固定K单换、F_excess和封存车日协议都不能认证为无人覆盖。','','## 平台限制与程序记录','','arXiv和OpenAlex必需访问通过。S2关键词429后回退OpenAlex，部分引用方向仍待兜底；ACM403、S2网页202空响应、Google Scholar转sgsync、特定OpenReview403/browser verification均已记录。Springer订阅预览、ScienceDirect直开403及Zenodo禁运未绕过。CVF与作者原稿正常取得若干全文。检索日志首页为完整访问探测表。','','CaDeT错配DOI及null引用响应、Zenodo配对查询脚本异常、未完成筛查和额外查询词记录缺失均保留在SEARCH_LOG/UNVERIFIED，未把失败当零结果。所有产出、脚本和下载仅在cl112_lit_review下；未安装包、使用凭据或连接实验服务器。','','## A级完整清单及逐篇纳入理由','', '| # | 题目 | 年份 | 优先级/状态 | 纳入理由 |','|---:|---|---|---|---|']
for i,m in enumerate(M,1):report.append(f"| {i} | [{m['title']}]({m['url']}) | {m['year']} | {m['priority']}：{m['status']} | {m['reason']} |")
report+=['','## 交付文件','','原协议七文件均已更新；另附A_READING_PROGRESS.md、INTERIM_RED_FLAGS.md与原始证据。七文件SHA-256保存在DELIVERY_SHA256.md，并在交回消息列出。停止时未完成事项属于本次规模停止的明确边界，不声称整项审计完成。','']
write('REPORT_CL112.md','\n'.join(report))
print('Updated SEARCH_LOG and REPORT; verified prompt SHA',sha)
