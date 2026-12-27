# -*- coding: utf-8 -*-
"""PC, research 11. Round draft, second version: adds the table readings (section file delivered 12-20) and an empty place for the ten-window check; renumbers the two last sections. The first draft stays as it is.
usage: python -I -B fill5_01.py <T5>"""
import hashlib, sys
from pathlib import Path
T5 = Path(sys.argv[1]); S = T5 / 'cl1329_keyan11/status'; a = (S / 'DRAFT_ROUND_20261220.md').read_bytes(); assert hashlib.sha256(a).hexdigest() == 'fd9a3fbfeeac3975159711b803b9400d0cfa943774d666a3b373a282e4c280b3'; t = a.decode('utf-8')
sec = T5 / 'cl1329_keyan11/TABLES243_SECTION_KEYAN11_20261220.md'; body = sec.read_text(encoding='utf-8'); top = body.split('## 主要读数\n\n')[1].split('\n\n距离都是')[0]
for old, new in (('[C03][C04][C05][C07]', '[C50][C51][C52][C53]'), ('[C03][C04][C05][C08]', '[C50][C51][C52][C39]'), ('[C03][C04][C05]', '[C50][C51][C52]'), ('[C03][C07][C08]', '[C50][C53][C39]')): assert old in top, old; top = top.replace(old, new)
five = f'''## 五、243 四项读表（NDPNet，已单独交过）

全文和各表在 `TABLES243_SECTION_KEYAN11_20261220.md`，这里列主要读数。四项都读到了，没有“未查到”。[C49]

{top}
- **第 18 片异常窗里首选不同的那一行是次序对照**：严格结果里两个模态分数完全相同，正式账本里差 2 个单位，两条首选轨迹相距 1.95 mm。[C54]
- **第 17 片异常窗三行的差随帧数增长，集中在模态 0，不是整体平移**；前 30 帧最大 0.776 mm。[C54]

## 六、243 其余 10 个触发窗的严格鉴别

{{{{TEN}}}}

'''
for old, new in (('## 五、其他\n', five + '## 七、其他\n'), ('## 六、下一步与请裁\n', '## 八、下一步与请裁\n'), ('服务器作业没有受影响。[C25]\n', '服务器作业没有受影响。12 月 20 日 02:30 左右又断一次，03:50 按同一规则重连。[C25][C55]\n')): assert t.count(old) == 1, old; t = t.replace(old, new)
CL = [('C49', 'cl1329_keyan11/TABLES243_SECTION_KEYAN11_20261220.md'), ('C50', 'cl1329_keyan11/ndp243/tables2/result/out/ledger_20261006.json'), ('C51', 'cl1329_keyan11/ndp243/tables2/result/out/ledger_20261007.json'), ('C52', 'cl1329_keyan11/ndp243/tables2/result/out/ledger_20261008.json'), ('C53', 'cl1329_keyan11/ndp243/tables2/result/DERIVED_02.json'), ('C54', 'cl1329_keyan11/ndp243/tables2/result/out/rows.json'), ('C55', 'net_tools/records/reconnect_20261220_035016_vpn_only.txt')]
assert not any(f'\n{c} |' in t for c, _ in CL) and t.endswith('```\n'); t = t[:-4] + '\n'.join(f"{c} | sha | T5\\{p.replace('/', chr(92))} | {hashlib.sha256((T5 / p).read_bytes()).hexdigest()}" for c, p in CL) + '\n```\n'
out = S / 'DRAFT_ROUND_20261220_02.md'; out.open('x', encoding='utf-8', newline='\n').write(t); print('WROTE', out.name, len(t), hashlib.sha256(out.read_bytes()).hexdigest()); print(t[t.index('## 五、'):t.index('## 八、')])
