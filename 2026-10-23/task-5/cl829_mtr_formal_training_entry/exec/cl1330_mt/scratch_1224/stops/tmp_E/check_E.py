import collections, csv, json
from pathlib import Path
here = Path(__file__).resolve().parents[1]
MINE = '''staged_r11.py projection39.py profile39.py endpoint40.py decision42.py projection_sign/cl298/cl240_core.py projection_sign/frozen/cl485_core.py projection_sign/womdr/common.py projection_sign/womdr/draws.py
projection_sign/womdr/endpoints.py projection_sign/womdr/inputs.py projection_sign/womdr/projection_sign.py projection_sign/womdr/projection_sign_joint.py projection_sign/womdr/writers.py'''.split()
tsv = here.parents[1] / 'first_read_s_donor' / 'records' / 'stops47' / 'STOPS_WITH_TRACE.tsv'
with open(tsv, encoding='utf-8', newline='') as f:
    machine = [r for r in csv.DictReader(f, delimiter='\t') if r['file'] in MINE]
want = ['%s:%s' % (r['file'], r['line']) for r in machine]
x = json.loads((here / 'rows' / 'E.json').read_text('utf-8'))
have = collections.Counter(m for e in x for m in e['members'])
print('machine rows', len(want), 'different places', len(set(want)), 'entries', len(x), 'members', sum(have.values()))
print('missing', sorted(set(want) - set(have)))
print('too much', sorted(set(have) - set(want)))
print('twice', [k for k, v in have.items() if v > 1])
KEYS = ['id', 'members', 'reached', 'kind', 'condition', 'meaning', 'source', 'stops', 'main_state', 'main_depends', 'way_on', 'label_free', 'checked', 'ties', 'note']
REACHED, KIND = {'after_open', 'joint', 'acceptance', 'not_after_open'}, {'LABEL', 'LEDGER', 'BOTH', 'ENV', 'SELF'}
STOPS, STATE = {'只这一项分析', '这一颗的主结果', '这一颗的交接', '合并', '主表的写出', '补充表', '验收'}, {'已封存', '没封存', '主表已写出', '主表没写出'}
trace = collections.defaultdict(set)
for r in machine:
    trace['%s:%s' % (r['file'], r['line'])] |= set(r['ran_in'])
for e in x:
    bad = [k for k in KEYS if k not in e] + [k for k in e if k not in KEYS]
    if bad or e['reached'] not in REACHED or e['kind'] not in KIND or not set(e['stops'].split(' / ')) <= STOPS or e['main_state'] not in STATE or type(e['ties']) is not bool or not e['label_free'].startswith(('能', '部分', '不能')) \
            or not e['main_depends'].startswith(('依赖', '不依赖')):
        print('form', e['id'], bad)
    seen = set().union(*(trace[m] for m in e['members']))
    if e['reached'] == 'joint' and 'J' not in seen or e['reached'] == 'after_open' and 'S' not in seen or e['reached'] == 'not_after_open' and seen & set('SJ'):
        print('look', e['id'], e['reached'], sorted(seen), e['members'][:3])
print('rows covered', sum(w in have for w in want))
print(collections.Counter(e['reached'] for e in x), collections.Counter(e['kind'] for e in x))
