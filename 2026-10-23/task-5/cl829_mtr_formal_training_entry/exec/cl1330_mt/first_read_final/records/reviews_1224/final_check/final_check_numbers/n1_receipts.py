import json, sys, statistics as st, datetime as dt
from pathlib import Path
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/dress/receipts_4')
J = lambda n: json.loads((R / n).read_text('utf-8'))
T = lambda s: dt.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')
seeds = (20261006, 20261007, 20261008)
P = {s: J('PRELABEL_%d.json' % s) for s in seeds}
E = {s: J('EXIT_prelabel_%d_01.json' % s) for s in seeds}
B = {s: J('START_prelabel_%d_01.json' % s) for s in seeds}
print('--- runs')
for s in seeds:
    p, e, b = P[s], E[s], B[s]
    print(s, 'rc', e['rc'], 'windows', p['windows'], 'files', p['files'], 'own h %.4f' % (p['seconds'] / 3600), 'EXIT h %.4f' % (e['seconds'] / 3600),
          'start->exit h %.4f' % ((T(e['at']) - T(b['at'])).total_seconds() / 3600), 'peak', p['peak_mb'], e['peak_mb'], 'GB %.4f' % (p['bytes'] / 1e9),
          'read s', p['read_seconds'], 'MB/s in the call %.3f' % (p['bytes'] / 1e6 / p['read_seconds']), 'overall MB/s %.2f' % (p['bytes'] / 1e6 / p['seconds']))
print('span h %.4f' % ((max(T(E[s]['at']) for s in seeds) - min(T(B[s]['at']) for s in seeds)).total_seconds() / 3600), min(B[s]['at'] for s in seeds), max(E[s]['at'] for s in seeds))
pk = [P[s]['peak_mb'] for s in seeds]
print('peaks MiB', pk, 'sum', sum(pk), 'MiB =', sum(pk) / 1024, 'GiB =', sum(pk) * 2**20 / 1e9, 'GB; largest', max(pk) / 1024, 'GiB', max(pk) * 2**20 / 1e9, 'GB')
print('bytes sum GB', sum(P[s]['bytes'] for s in seeds) / 1e9)
print('--- apart')
for s in seeds:
    a = P[s]['apart_mm']
    print(s, {k: '%.3e' % a[k] for k in ('threshold_N6', 'threshold_S', 'C', 'W1', 'W2', 'W4')}, 'feature %.3e' % P[s]['apart_feature'], 'unequal', P[s]['unequal'], 'below', P[s]['below_a_hundredth'])
mm = {k: max(P[s]['apart_mm'][k] for s in seeds) for k in P[seeds[0]]['apart_mm']}
print('max by column', mm)
print('max over mm columns', max(v for k, v in mm.items() if k != 'threshold_N6'), ' N6 threshold as metres -> mm', mm['threshold_N6'] * 1000)
for s in seeds:
    print('  N6 threshold %d: %.3e m = %.3e mm, below 1e-9 mm: %s, below 1e-8 mm: %s, share of 1e-7 mm: %.3f' % (s, P[s]['apart_mm']['threshold_N6'], 1000 * P[s]['apart_mm']['threshold_N6'],
          1000 * P[s]['apart_mm']['threshold_N6'] < 1e-9, 1000 * P[s]['apart_mm']['threshold_N6'] < 1e-8, 1000 * P[s]['apart_mm']['threshold_N6'] / 1e-7))
print('--- S0 F to C, mm')
for s in seeds:
    x = P[s]['S0_F_to_C_mm']
    print(s, x['windows'], '%.4f %.4f %.4f' % (x['mean'], x['median'], x['largest']))
print('cv', [(P[s]['cv_absent'], P[s]['cv_rules_differ']) for s in seeds], 'unrecorded', [P[s]['unrecorded'] for s in seeds])
rel = J('RELEASE.json')
print('--- release', rel['science'], 'labels', rel['labels'], 'counts', rel['counts'], 'mode/kind', rel.get('mode'), rel.get('kind'))
import hashlib
print('release sha', hashlib.sha256((R / 'RELEASE.json').read_bytes()).hexdigest())
print('--- transfer')
A = [J(p.name) for p in sorted(R.glob('ACCEPTED_0*.json'))]
fi, ck, by, un = (sum(a['files'] for a in A), sum(a['checked_against_the_ledger'] for a in A), sum(a['bytes'] for a in A), sum(len(a['without_a_digest_on_record']) for a in A))
print(len(A), 'files', fi, 'checked', ck, 'rest', fi - ck, 'listed without', un, 'GB', by / 1e9, 'accepted', all(a['accepted'] for a in A), 'windows', {a['windows'] for a in A}, 'wrong_extra', {a['wrong_extra'] for a in A})
big = [a for a in A if a['bytes'] > 1e10]; small = [a for a in A if a['bytes'] < 1e10]
for n, g in (('big', big), ('small', small), ('all', A)):
    t = sum(a['read_seconds'] for a in g); b = sum(a['bytes'] for a in g)
    print(n, len(g), 'speeds', sorted(a['read_MB_per_s'] for a in g), 'weighted MB/s %.2f' % (b / 1e6 / t), 'seconds %.1f' % t, 'plain mean %.1f' % st.mean(a['read_MB_per_s'] for a in g))
names = {}
for a in A:
    for n in a['without_a_digest_on_record']:
        names[n] = names.get(n, 0) + 1
print(names)
pins = {}
for s in ('20261006', '20261007', '20261008'):
    L = rel['ledgers'][s]
    for arm in ('F', 'C', 'O', 'O_CERT'):
        print(s, arm, L[arm]['root'], sorted(L[arm]['pins']), {k: v[:8] for k, v in L[arm].items() if isinstance(v, str) and k != 'root'})
print('spare', rel.get('spare_root'), 'root', rel['root'], 'inputs', rel['inputs'], 'tables', {k: {a: b['path'] for a, b in v.items()} for k, v in rel['tables'].items()})
