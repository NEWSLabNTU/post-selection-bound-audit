"""Area F: every row of my three files is a member of exactly one entry; fields and allowed words."""
import json
from collections import Counter
from pathlib import Path
B = Path(__file__).resolve().parents[1]
V = B.parents[1] / 'first_read_s_donor'
mine = ('check_records42.py', 'check_extra42.py', 'check_statistics31.py')
want = Counter('%s:%s' % tuple(x.split('\t')[:2]) for x in (V / 'records/stops47/STOPS_WITH_TRACE.tsv').read_text('utf-8').splitlines()[1:] if x.split('\t')[0] in mine)
rows = json.loads((B / 'rows/F.json').read_text('utf-8'))
have = Counter(m for r in rows for m in r['members'])
FIELDS = ['id', 'members', 'reached', 'kind', 'condition', 'meaning', 'source', 'stops', 'main_state', 'main_depends', 'way_on', 'label_free', 'checked', 'ties', 'note']
bad = [r['id'] for r in rows if sorted(r) != sorted(FIELDS) or r['reached'] not in ('after_open', 'joint', 'acceptance', 'not_after_open') or r['kind'] not in ('LABEL', 'LEDGER', 'BOTH', 'ENV', 'SELF')
       or not set(r['stops'].split(' / ')) <= {'只这一项分析', '这一颗的主结果', '这一颗的交接', '合并', '主表的写出', '补充表', '验收'} or not set(r['main_state'].split(' / ')) <= {'已封存', '没封存', '主表已写出', '主表没写出'}
       or not r['main_depends'].startswith(('依赖', '不依赖')) or not r['label_free'].startswith(('能', '部分', '不能')) or type(r['ties']) is not bool or any(not r[k] for k in FIELDS if k != 'ties')]
print('rows in the list', sum(want.values()), 'distinct', len(want), 'covered', len(set(want) & set(have)), 'missing', sorted(set(want) - set(have)), 'not in the list', sorted(set(have) - set(want)),
      'twice', [k for k, v in have.items() if v > 1], 'entries', len(rows), 'bad fields', bad, 'ids unique', len({r['id'] for r in rows}) == len(rows))
print(Counter(r['kind'] for r in rows), Counter(r['reached'] for r in rows), 'ties', [r['id'] for r in rows if r['ties']])
for r in rows: print(r['id'], r['kind'], ' '.join(r['members']))
