import json, sys
from pathlib import Path
R, F = Path(sys.argv[1]), Path(sys.argv[2])
J = lambda n: json.loads((R / n).read_bytes())
for s in ('06', '07', '08'):
    p = J('PRELABEL_202610%s.json' % s)
    print(s, 'read GB', p['bytes'] / 1e9, 'read_seconds', p['read_seconds'], 'MB/s', p['bytes'] / 1e6 / p['read_seconds'], 'seconds', p['seconds'], p['seconds'] / 3600, 'files', p['files'], 'windows', p['windows'], 'rules differ', p['cv_rules_differ'])
    if s != '06':
        a = {k: J('ACCEPTED_%s_%s.json' % (s, k))['bytes'] for k in ('F', 'C', 'O', 'O_CERT')}
        one = sum(a.values()); print('   four ledgers', one / 1e9, 'rest', (p['bytes'] - one) / 1e9, 'F twice C O OC', (one + a['F']) / 1e9, 'inputs', (p['bytes'] - 2 * one - a['F']) / 1e9)
print('sum read', sum(J('PRELABEL_202610%s.json' % s)['bytes'] for s in ('06', '07', '08')) / 1e9)
acc = [J(q.name) for q in R.glob('ACCEPTED*.json')]
print('ledgers', len(acc), 'files', sum(a['files'] for a in acc), 'bytes', sum(a['bytes'] for a in acc) / 1e9, 'checked', sum(a['checked_against_the_ledger'] for a in acc), 'without', sum(len(a['without_a_digest_on_record']) for a in acc), 'MB/s', sum(a['bytes'] for a in acc) / 1e6 / sum(a['read_seconds'] for a in acc))
L = (F / 'transfer/t01_241.view').read_text('utf-8', 'replace').split('\n')
for i in (102, 103, 104, 105): print(i + 1, L[i][:160])
