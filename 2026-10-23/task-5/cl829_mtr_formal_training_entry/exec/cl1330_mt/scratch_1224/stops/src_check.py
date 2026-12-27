"""Rows of the short table that name only a registered source although the entry says the stop is the program's own; and the entries E-33, E-34, G-07, B-21 in full."""
import json, re, sys
from pathlib import Path
N = Path(__file__).resolve().parent
S = N.parents[1] / 'first_read_s_donor/records/stops47'
E = {e['id']: e for k in 'ABCDEF' for e in json.loads((N / 'rows' / (k + '.json')).read_text('utf-8'))}
F = json.loads((N / 'FIX.json').read_text('utf-8'))
for i, v in F['set'].items():
    E[i].update(v)
E.update({e['id']: e for e in F['add']})
t = (S / 'short47.py').read_text('utf-8')
for m in re.finditer(r"^    \('([^']+)', '([^']*)', '([^']*)', '([^']*)'", t, re.M):
    ids, src = re.findall(r'[A-G]-\d+', m[1]), m[3]
    said = [(i, str(E[i].get('registered', E[i].get('source')))[:150]) for i in ids]
    if '自设' not in src and any('自设' in x for _, x in said):
        print(ids, src, '|', said)
print(sorted(E['E-33']))
for i in ('E-33', 'E-34', 'G-07', 'B-21', 'C-17'):
    print(i, json.dumps({k: v for k, v in E[i].items() if k not in ('members', 'quotes')}, ensure_ascii=False)[:1500])
