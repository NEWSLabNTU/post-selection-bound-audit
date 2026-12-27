"""Machine-list lines that stand in no member of any row, and members that are not in the machine list. Reads two named places only."""
import csv
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
STOPS = HERE.parent
TSV = STOPS.parent.parent / 'first_read_s_donor' / 'records' / 'stops47' / 'STOPS_WITH_TRACE.tsv'
code = STOPS.parent.parent / 'first_read_s_donor' / 'code'

members, where = set(), {}
rows = []
for a in 'ABCDEF':
    for r in json.loads((STOPS / 'rows' / (a + '.json')).read_text('utf8')):
        rows.append(r)
        for m in r['members']:
            members.add(m.strip())
            where.setdefault(m.strip(), []).append(r['id'])
with open(TSV, encoding='utf8', newline='') as f:
    lines = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
have = {'%s:%s' % (x['file'], x['line']) for x in lines}
gone = [x for x in lines if '%s:%s' % (x['file'], x['line']) not in members]
print('rows', len(rows), 'members', len(members), 'machine lines', len(lines), 'distinct places', len(have))
print('machine places in no row:', len({(x['file'], x['line']) for x in gone}))
by = {}
for x in gone:
    by.setdefault(x['file'], []).append(x)
for f, xs in sorted(by.items()):
    print('---', f, len(xs))
    for x in xs:
        print('   ', x['line'], x['function'], x['kind'], x['ran_in'], '|', x['text'][:110])
print('members not in the machine list:')
for m in sorted(members - have):
    print('   ', m, where[m])
print('places in more than one row:')
for m, w in sorted(where.items()):
    if len(w) > 1:
        print('   ', m, w)
