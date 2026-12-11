# -*- coding: utf-8 -*-
import json,re,hashlib
from pathlib import Path
P=Path(__file__).resolve().parents[1];R=P/'raw'
br=json.loads((R/'r4_b_reviews.json').read_text(encoding='utf8'))
for b in br:
 if b['id']=='10.1145/3648622':b['read']='作者机构摘要及实验范围；web作者索引502，公开GET200但download链接仍为ACM摘要页；详细实验设定未取得'
(R/'r4_b_reviews.json').write_text(json.dumps(br,ensure_ascii=False,indent=2),encoding='utf8')
script=P/'tools/r4_render_final.py';s=script.read_text(encoding='utf8').replace('作者PDF索引502','作者索引web502、公开GET200但仅链接ACM摘要页').replace('作者CASTNet索引502','作者CASTNet索引web502、公开GET200但仅链接ACM摘要页').replace('CASTNet作者索引502','CASTNet作者索引web502、公开GET200但仅链接ACM摘要页')
script.write_text(s,encoding='utf8')
import r4_render_final
rows=json.loads((R/'final_classification.json').read_text(encoding='utf8'));cards=json.loads((R/'reviewed_cards.json').read_text(encoding='utf8'))
assert len(rows)==107 and len({x['id'].lower() for x in rows})==107
assert len(cards)==51 and all(len(c['relations'])==6 for c in cards)
assert sum(any(v[0]=='高度重叠' for v in c['relations']) for c in cards)==7
assert all(len(c['quote'].split())<=25 for c in cards)
assert sum(x['grade']=='A' for x in rows)==55
mat=(P/'CLAIM_OVERLAP_MATRIX.md').read_text(encoding='utf8');assert len([s for s in mat.splitlines() if s.startswith('|[')])==55
assert len(re.findall(r'^\*\*C[1-6]：',mat,re.M))==6
names=['SEARCH_LOG.md','PAPER_CARDS.md','CLAIM_OVERLAP_MATRIX.md','RED_FLAGS.md','GAPS_AND_ENTRY_POINTS.md','UNVERIFIED.md','REPORT_CL112.md']
manifest=(P/'DELIVERY_SHA256.md').read_text(encoding='utf8');delivery=(P/'DELIVERY_SECTION7.md').read_text(encoding='utf8')
for n in names:
 d=hashlib.sha256((P/n).read_bytes()).hexdigest();assert d in manifest and d in delivery
 assert '\ufffd' not in (P/n).read_text(encoding='utf8')
assert (R/'access_table.md').read_text(encoding='utf8').strip() in delivery
assert (P/'RED_FLAGS.md').read_text(encoding='utf8').strip() in delivery
assert (R/'claim_conclusions.md').read_text(encoding='utf8').strip() in delivery
assert hashlib.sha256((P/'PROMPT_CL112_literature_gap_audit_v2.md').read_bytes()).hexdigest()=='1eb8362c88276ae9170aa4b7ba4a722bb6389ffd7accefdd195b703bd0465b48'
print('Verified counts, six-claim cards, seven high-overlap papers, bounded quotes, full delivery inclusion and all seven file hashes.')
