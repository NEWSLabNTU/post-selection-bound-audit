import json, hashlib
from pathlib import Path
E = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
F = E / 'first_read_final'
a = json.loads((F / 'dress/receipts_4/RELEASE.json').read_text('utf-8')); b = json.loads((F / 'RELEASE_DRAFT_MTR_WOMD_20261224.json').read_text('utf-8'))
def flat(x, p=''):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from flat(v, p + '/' + k)
    else:
        yield p, x
A, B = dict(flat(a)), dict(flat(b))
top = lambda p: '/' + p.split('/')[1]
diff = sorted({top(p) for p in set(A) | set(B) if A.get(p, '(none)') != B.get(p, '(none)')})
print('top-level fields that differ', diff)
print('open in the draft', sorted(p for p, v in B.items() if v == 'TO_BE_FILLED'))
print('science', b['science'], 'counts', b['counts'], 'code same', a['code'] == b['code'], len(a['code']), 'ledgers same', a['ledgers'] == b['ledgers'], 'inputs, tables same', a['inputs'] == b['inputs'], a['tables'] == b['tables'], 'code_root', b['code_root'])
for n, h in b['code'].items():
    if hashlib.sha256((F / 'code' / n).read_bytes()).hexdigest() != h:
        print('code file on the PC is other:', n)
L = json.loads((E / 'first_read_final/transfer/PLAN_TRANSFER_r1.json').read_text())['ledgers']
for it in L:
    s, arm = '202610' + it['name'][:2], it['name'][3:]
    p = b['ledgers'][s][arm]
    print(it['name'], 'pins of the plan are those of the release', it['pins'] == p['pins'], 'CLOSED', it.get('closed', {}).get('CLOSED') == p.get('closed'))
# the number of openings by the count of files
for s in ('20261006', '20261007', '20261008'):
    P = json.loads((F / ('dress/receipts_4/PRELABEL_%s.json' % s)).read_text())
    pins = sum(len(a['ledgers'][s][arm]['pins']) for arm in ('F', 'C', 'O', 'O_CERT'))
    print(s, 'files', P['files'], '= 5858 * 10 +', P['files'] - 58580, '; lists 3, tables 4, pins', pins)
v = E / 'scratch_1224/w/run41/v2/varied_ppp/ledgers/20261006'
print('made-up ledgers copied here:', v.is_dir())
t = (F / 'DRAFT_DELIVERY_20261224.md').read_text('utf-8')
import re
for w in ('outside', 'tied', '平手', '并列', '越界', '界外', '之外的预测', '3,150,786', '3150786'):
    print(w, [i for i, x in enumerate(t.splitlines(), 1) if w in x])
