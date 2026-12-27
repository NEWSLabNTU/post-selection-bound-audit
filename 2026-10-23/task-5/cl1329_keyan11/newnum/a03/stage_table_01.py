"""PC, read-only. Full-size synthetic stage seconds side by side: tree A on 118, tree E on 118, the a03 tree on 241.
Usage: python -I -B stage_table_01.py <T5>"""
import json, sys
from pathlib import Path
T = Path(sys.argv[1])


def group(path):
    for line in path.read_text('utf-8').splitlines():
        if '"event": "group"' in line and '"by_stage"' in line:
            i = line.index('"by_stage": ')
            by = json.JSONDecoder().raw_decode(line[i + len('"by_stage": '):])[0]
            j = line.index('"nested_total": ')
            ne = json.JSONDecoder().raw_decode(line[j + len('"nested_total": '):])[0]
            k = line.index('"G_seconds": ')
            g = json.JSONDecoder().raw_decode(line[k + len('"G_seconds": '):])[0]
            return g, by, ne
    raise SystemExit('no group line in %s' % path)


R = T / 'cl1329_keyan11/k6sim/records'
cols = [('A 118', group(R / 'wait118_A01.out')), ('E 118', group(R / 'wait_e2_118_01.out')),
        ('a03 241', group(T / 'cl131_post_seed2_tools/phase_b/ssh_log/9895_10.4.42.241/stdout.txt'))]
print('%-22s' % 'stage (three seeds)' + ''.join('%12s' % c for c, _ in cols))
for k in ('score_both', 'controls', 'cross', 'independent', 'joint_checked', 'seed_start', 'joint_start', 'receipt_checked'):
    print('%-22s' % k + ''.join('%12.1f' % v[1][k] for _, v in cols))
    if k == 'score_both':
        for n in ('fit', 'refit', 'tap'):
            print('%-22s' % ('  of which ' + n) + ''.join('%12.1f' % v[2][n] for _, v in cols))
        print('%-22s' % '  of which rest' + ''.join('%12.1f' % (v[1][k] - sum(v[2].values())) for _, v in cols))
print('%-22s' % 'G' + ''.join('%12.1f' % v[0] for _, v in cols))
