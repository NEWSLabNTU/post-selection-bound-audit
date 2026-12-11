# -*- coding: utf-8 -*-
import datetime
import json
import pathlib
import re
from probe_access import ROOT, RAW

lines=['# CL112 v2 检索日志','', '## 0.1 访问探测（Asia/Taipei，UTC+08:00）','', '| 端点 | 时间 | HTTP 状态／工具返回 | 是否可用 |','|---|---|---|---|']
records=json.loads((RAW/'access_probes.json').read_text(encoding='utf-8'))
for r in records:
    a=r['attempts']; status=' → '.join(str(x['status']) if x['status'] is not None else x.get('error','错误') for x in a)
    usable='是' if r['usable'] else '否'
    if r['name']=='optional_scholar': usable='未通过检索可用性核验：200 后转至 Google sgsync，并非可核验的检索结果'
    if r['name']=='optional_s2_web': status+='；空响应'
    if r['name']=='openalex_record': usable+='；referenced_works 含 42 条参考文献'
    lines.append('| '+r['url']+' | '+a[0]['time']+(' 至 '+a[-1]['time'] if len(a)>1 else '')+' | '+status+' | '+usable+' |')
lines+=['| web.run 通用搜索（28 组分面查询） | 2026-11-08；工具未提供原站时间戳 | 返回检索结果；不提供原站 HTTP 状态或全网总命中数 | 搜索可用；不代表每个结果原站可访问 |',
'| https://paul-harvey.org/publication/2026-v2x-computational-offload/2026-v2x-computational-offload.pdf | 2026-11-08T13:14:24+08:00 | 200；有效 PDF，6 页 | 作者原稿可用 |',
'| https://openreview.net/forum?id=UrAfgOOzMd | 2026-11-08（web.run 未给具体时分秒） | 重定向 browser verification | 该论文页面未通过；没有登录或绕过 |',
'','通用网页工具 web.run 可用，已执行 28 组分面网页搜索；它不提供原站 HTTP 状态或搜索总命中数。上述可用性只描述所探测的端点，不代表该平台所有论文端点可用。','', '必需 A 通过：摘要、PDF（校验 %PDF 文件头）、Atom 检索返回均有效。必需 B 通过：OpenAlex 搜索、前向引用和后向 referenced_works 均有效。Semantic Scholar 关键词搜索按 2、4、8、16 秒退避，总计 5 次均 429，分面检索转用 OpenAlex；其论文记录和引用端点单独测试并在滚雪球中作为补充。未使用密钥、token、登录会话、cookie 或 mailto。','', '**当前状态：阶段性。** 41 篇 A 级必读与第 4 节 40 篇上限发生范围问题，已向用户澄清；9 篇完成全文、32 篇未完成。检索请求完成不等于人工筛查完成。不得将本日志解释为查全或满足滚雪球停止条件。','', '## 分面检索','', '截止日期：2026-11-08（当前日期），不将尚未发生的 11 月日期视为已检索。arXiv/OpenAlex 每组取相关性排序前 30 条，不足 30 条则全部取；原始响应、逐条题目及摘要保存在 raw/。网页结果计划按工具返回顺序筛查前 30 条，目前未完成所有分面人工筛查；无总命中数时记为未提供。下列“待人工筛查”保留为明确未完成项，不能把它改写为零相关结果。','']
screen_path=RAW/'screening.json'
screen=json.loads(screen_path.read_text(encoding='utf-8')) if screen_path.exists() else {}
rows=json.loads((RAW/'facet_results.json').read_text(encoding='utf-8'))
for row in sorted(rows,key=lambda r:(r['facet'],r['index'],r['source'])):
    key=f"{row['facet']}_{row['index']}_{row['source']}"
    lines+=['### '+key,'','- 查询词：`'+row['query']+'`','- 日期：'+row['probe']['attempts'][0]['time'],'- 来源／端点：'+row['probe']['url'],'- 命中数：'+str(row['total'])+'；返回 '+str(len(row['results']))+' 条。','- 选中条目：'+screen.get(key,'待人工筛查；不能据此主张已完成该组筛查。'),'','前 30 条返回清单：','']
    for e in row['results']: lines.append(str(e['rank'])+'. ['+e['title'].replace('[','(').replace(']',')')+']('+e['url']+')')
    if not row['results']: lines.append('无返回条目。')
    lines.append('')
for f in range(1,8):
    for i in range(1,5):
        file=RAW/f'F{f}_{i}_web.txt'
        if not file.exists(): continue
        raw=file.read_text(encoding='utf-8')
        items=re.split(r'-{10,}',raw)[:30]
        q=next(r['web_query'] for r in rows if r['facet']==f'F{f}' and r['index']==i)
        key=f'F{f}_{i}_web'
        lines+=['### '+key,'','- 查询词：`'+q+'`','- 来源：web.run；日期：2026-11-08；总命中数：工具未提供；本地保留条目数：'+str(len(items))+'（按工具分隔符统计，个别正文含分隔符者须人工复核）。','- 选中条目：'+screen.get(key,'待人工筛查。'),'- 原始返回：`raw/'+file.name+'`','']
lines+=['## 滚雪球','', 'API 原始记录见 `raw/snowball_*.json`。轮次、前沿、新增条目及停止条件将在人工筛查后记录；当前不得宣称达到连续两轮无新增。','']
(ROOT/'SEARCH_LOG.md').write_text('\n'.join(lines),encoding='utf-8')
print('SEARCH_LOG.md written')
