"""The altered record is taken as sealed (receipts renewed), the registered joint step runs on it, both programs judge."""
from common3 import *
good = J(SEALED / 'jointA/aggregate' / N['projection'])
stat = J(SEALED / 'jointA/aggregate' / N['statistics'])
which = sys.argv[1:]
cases = {
 '1 replicate columns L and K exchanged in seed 06': ('b1_1', 's07', 's08'),
 '2 F_projection replicates hold one value per window': ('b1_2', 's07', 's08'),
 '4 suppressed holds one value per window, one passer': ('b1_4', 's07_refused', 's08_refused'),
 '4 suppressed holds one value per window, three passers': ('b1_4', 's07', 's08'),
 '5 the same in a refused seed': ('s06', 'b1_5', 's08'),
 '6 failure of F_profile holds one value per window': ('b1_6', 's07', 's08'),
 '7 one more value in 25 cells': ('b1_7', 's07', 's08'),
 '8 failure of F_endpoint holds one value per window': ('b1_8', 's07', 's08'),
 '9 replicate rows of F_endpoint in another order': ('b1_9', 's07', 's08'),
 '10 W2 larger by 50 mm': ('b1_10', 's07', 's08'),
 '13 W1..W4 of seed 07': ('b1_13', 's07', 's08'),
 '17 table E moved': ('b1_17', 's07', 's08'),
 '19 C_product values of seed 07': ('b1_19', 's07', 's08'),
}
for name, x in cases.items():
    if which and name.split()[0] not in which: continue
    fs = [(HERE if q.startswith('b1') else SEALED) / q for q in x]
    rec = [K.verdict(f)[0] for f in fs]
    try:
        rc, note, root, r, p = joint(fs, 'b3_' + '_'.join(x))
    except Exception as e:
        print(name, '| records', rec, '| joint step raised', type(e).__name__, e, flush=True); continue
    c, b, h, st = judge(root, fs)
    print(name, '| check_records36', rec, '| writer', rc, '| check_extra36', c, b[:3], '| statistics', st[0], flush=True)
    q = J(root / N['projection'])
    if name[:2] in ('1 ', '2 '):
        print('   joint interval L', q['site']['intervals']['L']['interval'], 'good run', good['site']['intervals']['L']['interval'], '| L of the seeds', [round(q['seeds'][str(s)]['point']['primary']['L'], 3) for s in S])
    if name[:2] in ('6 ', '8 ', '5 ', '4 '):
        text = (root / N[{'6': 'profile', '8': 'endpoint'}.get(name[0], 'projection')]).read_bytes()
        print('   window values standing in the member:', sum(('%s' % round(1000. + 7.3 * i, 1)).encode() in text for i in range(d.n)), 'of', d.n)
    if name[:2] == '19':
        P = lambda x: x['beside_the_tables']['certificate_pairs']['20261006']['W2']['C']
        print('   C, W2 of seed 06', P(J(root / N['statistics'])), 'good run', P(stat))
