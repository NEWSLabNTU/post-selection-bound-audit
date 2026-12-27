"""Which rows of the machine list no entry names, and which members of an entry are not in the machine list."""
import json, csv, collections
from pathlib import Path
S = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224/stops')
T = S.parents[1] / 'first_read_s_donor/records/stops47/STOPS_WITH_TRACE.tsv'
rows = list(csv.reader(T.open(encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
head, rows = rows[0], rows[1:]
print(head, len(rows))
have = {r[0] + ':' + r[1]: r for r in rows}
who = collections.defaultdict(list)
ent = {}
for a in 'ABCDEF':
    d = json.loads((S / 'rows' / (a + '.json')).read_text('utf-8'))
    d = d if isinstance(d, list) else d.get('entries') or d.get('rows') or next(v for v in d.values() if isinstance(v, list))
    for e in d:
        ent[e['id']] = e
        for m in e['members']:
            who[m].append(e['id'])
print('entries', len(ent), 'members', len(who))
print('not named by any entry:')
for k, r in have.items():
    if k not in who:
        print('  ', k, r[2:5], r[5:7])
print('member not in the machine list:')
for m in who:
    if m not in have:
        print('  ', m, who[m])
print('named twice:', {m: v for m, v in who.items() if len(v) > 1})
