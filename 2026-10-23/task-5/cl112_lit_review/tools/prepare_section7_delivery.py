# -*- coding: utf-8 -*-
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'raw'
names=['SEARCH_LOG.md','PAPER_CARDS.md','CLAIM_OVERLAP_MATRIX.md','RED_FLAGS.md','GAPS_AND_ENTRY_POINTS.md','UNVERIFIED.md','REPORT_CL112.md']
lines=['# 七份交付文件 SHA-256','','| 文件绝对路径 | SHA-256 |','|---|---|']
for name in names:
 p=ROOT/name;sha=hashlib.sha256(p.read_bytes()).hexdigest();lines.append(f'| [{p.as_posix()}]({p.as_posix()}) | `{sha}` |')
(ROOT/'DELIVERY_SHA256.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
M=json.loads((R/'r3_a_manifest.json').read_text(encoding='utf8'))
alist=['| # | A级题目/链接 | 年份 | 纳入理由 |','|---:|---|---|---|']
for i,m in enumerate(M,1):alist.append(f"| {m['original_index']} | [{m['title']}]({m['url']}) | {m['year']} | {m['reclassification_reason']} |")
ab=ROOT/'AB_RECLASSIFICATION.md'; abhash=hashlib.sha256(ab.read_bytes()).hexdigest()
content=['# 第7节完整交回内容','','v2 SHA匹配。按最新A>50规模规则停止：51项A候选、25篇全文与附录已读、26项未完成。B35项（8项摘要/实验设定完成，27项实验设定未完成），不计入A。未达到滚雪球收敛，不宣称完成审计。','','## 七文件路径与SHA-256','','\n'.join(lines[2:]),'',f'附加分级表：[{ab.as_posix()}]({ab.as_posix()})；SHA-256 `{abhash}`。','','## 访问探测表全文','',(R/'access_table.md').read_text(encoding='utf8'),'','## RED_FLAGS.md全文','',(ROOT/'RED_FLAGS.md').read_text(encoding='utf8'),'','## 矩阵后六段逐条结论全文','',(R/'claim_conclusions.md').read_text(encoding='utf8'),'','## A级完整清单及逐篇纳入理由','','\n'.join(alist)]
(ROOT/'DELIVERY_SECTION7.md').write_text('\n'.join(content).rstrip()+'\n',encoding='utf8')
print('\n'.join(lines))
print('Section7 complete, chars:',len('\n'.join(content)))
