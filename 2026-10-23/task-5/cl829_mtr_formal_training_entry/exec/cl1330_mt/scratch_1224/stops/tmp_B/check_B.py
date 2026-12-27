# Every machine row of area B is a member of exactly one entry; fields and words are the allowed ones.
import json
from collections import Counter
from pathlib import Path
base = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
files = {'labels41.py', 'ledger41.py', 'downstream.py', 'primary_local/order_view.py', 'primary_local/paired_feed.py'}
tsv = (base / 'first_read_s_donor/records/stops47/STOPS_WITH_TRACE.tsv').read_text(encoding='utf-8').splitlines()
rows = [x.split('\t') for x in tsv[1:]]
mine = Counter('%s:%s' % (r[0], r[1]) for r in rows if r[0] in files)
ran = {'%s:%s' % (r[0], r[1]): r[5] for r in rows if r[0] in files}
e = json.loads((base / 'scratch_1224/stops/rows/B.json').read_text(encoding='utf-8'))
have = Counter(m for x in e for m in x['members'])
print('entries', len(e), 'machine rows', sum(mine.values()), 'places', len(mine))
print('missing', sorted(set(mine) - set(have)))
print('not in the list', sorted(set(have) - set(mine)))
print('twice', [k for k, v in have.items() if v > 1])
keys = ['id', 'members', 'reached', 'kind', 'condition', 'meaning', 'source', 'stops', 'main_state', 'main_depends', 'way_on', 'label_free', 'checked', 'ties', 'note']
for x in e:
    if set(x) != set(keys):
        print(x['id'], 'keys', set(keys) ^ set(x))
    if x['reached'] not in ('after_open', 'joint', 'acceptance', 'not_after_open') or x['kind'] not in ('LABEL', 'LEDGER', 'BOTH', 'ENV', 'SELF'):
        print(x['id'], 'word')
    print(x['id'], x['reached'], x['kind'], x['main_state'], '|', x['stops'], '|', x['main_depends'][:4], '|', ' '.join(m.split('/')[-1].replace('.py', '') for m in x['members']),
          '|', sorted({ran[m] for m in x['members'] if m in ran}))
